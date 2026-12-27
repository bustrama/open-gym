#!/usr/bin/env node
// Copies the 3D exercises openGym shows out of a checkout of
// github.com/cihataykas/talktofit-3d-exercises, and writes the table that says which exercise
// of the catalogue plays which clip.
//
//   node scripts/ex3d-pics.mjs /path/to/talktofit-3d-exercises     (pictures, for new clips)
//   node scripts/build-ex3d.mjs /path/to/talktofit-3d-exercises    (needs ffmpeg)
//
// The whole library is about 300 MB, so only the clips that scripts/ex3d/map.json names under
// `ship` and `made` are taken, with the bodies, skins and equipment they need. `made` are clips
// of our own: copy scripts/ex3d/t_opengym.py into motions/sets/ of the library and run
// `python3 motions/build.py <clip …>` there, then `python3 motions/check.py <clip …>`.

import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { copyFileSync, existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { gzipSync } from 'node:zlib'
import { pack } from '../frontend/src/lib/ex3d-pack.js'

// Clip → the catalogue ids it stands for, from scripts/ex3d/map.json. Only the same movement with
// the same equipment and grip: a wrong demonstration is worse than the plain animation.
const table = JSON.parse(readFileSync(new URL('ex3d/map.json', import.meta.url), 'utf8'))
const MAP = {
  ...Object.fromEntries(table.ship.map(clip => [clip, Object.keys(table.map).filter(id => table.map[id][0] === 'same' && table.map[id][1] === clip)])),
  ...table.made,
}

// The library's muscle names that the app already has a translated word for.
const MUSCLE = { 'Upper Back': 'Upper back', 'Lower Back': 'Lower back' }

const root = join(dirname(fileURLToPath(import.meta.url)), '..')
const lib = process.argv[2]
if (!lib || !existsSync(join(lib, 'data/catalog.json'))) {
  console.error('Usage: node scripts/build-ex3d.mjs <checkout of talktofit-3d-exercises>')
  process.exit(1)
}
const from = join(lib, 'data')
const to = join(root, 'frontend/public/ex3d')
for (const dir of ['clips', 'rigs', 'skins', 'equipment']) rmSync(join(to, dir), { recursive: true, force: true })

const files = new Set(['skins/male.jpg', 'skins/female.jpg'])
const catalogue = new Map(JSON.parse(readFileSync(join(from, 'catalog.json'), 'utf8')).map(e => [e.id, e]))
const clips = {}
let machines = false
for (const id of Object.keys(MAP)) {
  const entry = catalogue.get(id)
  if (!entry) throw new Error(`No clip "${id}" in the library`)
  clips[id] = {
    muscles: entry.muscles.map(m => [MUSCLE[m.name] || m.name, table.muscles[id]?.[m.name] ?? m.share]),
    mistakes: entry.mistakes.map(m => [m.id, m.region, m.label]),
  }
  for (const sex of ['male', 'female']) {
    const file = `clips/${id}-${sex}.bin`
    files.add(file)
    const bytes = readFileSync(join(from, file))
    const h = JSON.parse(bytes.subarray(8, bytes.readUInt32LE(4)).toString('utf8'))
    for (const ext of ['bin', 'json']) files.add(`rigs/${h.rig}.${ext}`)
    clips[id].rig = h.rig.replace(/-(fe)?male$/, '')
    const equipment = [h.prop, h.stationary, ...(h.pieces || []).map(p => p[0]), ...(h.rigid || [])].filter(Boolean)
    clips[id].gear = [...new Set([...(clips[id].gear || []), ...equipment])]
    for (const name of equipment) {
      if (name.startsWith('gym')) machines = true
      for (const ext of ['bin', 'json']) files.add(`equipment/${name}.${ext}`)
    }
  }
}
// The gym machines come from gym3d, whose licence has to travel with them.
if (machines) files.add('equipment/gym3d-LICENSE.txt')

// ---- pack (frontend/src/lib/ex3d-pack.js) ----
const F32 = /^(depth|bind|positions|normals)$/
const small = bytes => gzipSync(bytes, { level: 6 }).length
const hash = bytes => createHash('sha256').update(bytes).digest('hex').slice(0, 8)

function packed(header, buffer, moving = null) {
  const sections = {}
  for (const [name, [offset, length]] of Object.entries(header.layout)) {
    const part = buffer.slice(offset, offset + length)
    // In a clip every section is numbers but the faces and the regions of the mistakes.
    const type = name === 'spans' || name === 'bones' ? 'u8'
      : (moving ? name !== 'faces' && !(/[LR]$/.test(name) && !moving.has(name)) : F32.test(name)) ? 'f32' : 'u16'
    const stride = type !== 'f32' || name === 'depth' ? 1
      : name === 'bind' ? 4 : name === 'positions' || name === 'normals' || /Bar$/.test(name) ? 3
      : /Parts$/.test(name) ? 6 : /Rigid$/.test(name) ? 7 : name in (header.timings || {}) || Object.values(header.timings || {}).includes(name) ? 1 : 12
    const data = type === 'f32' ? new Float32Array(part) : type === 'u16' ? new Uint16Array(part) : new Uint8Array(part)
    const pose = moving && stride === 12 ? [12, 12 * moving.joints] : []
    sections[name] = { type, stride, data, tries: name === 'uv' ? [0, 2] : [0, 1, stride, ...pose],
      // Normals of smooth equipment, and places in a picture of 1024 pixels.
      bits: name === 'normals' ? 9 : name === 'uv' ? 12 : 16 }
  }
  return gzipSync(pack(header, sections, small), { level: 9 })
}
const own = b => b.buffer.slice(b.byteOffset, b.byteOffset + b.length)
let size = 0, before = 0
const put = (path, bytes) => {
  mkdirSync(dirname(join(to, path)), { recursive: true })
  writeFileSync(join(to, path), bytes)
  size += bytes.length
  return hash(bytes)
}
const shared = {}
const rigs = {}
for (const file of [...files].sort()) {
  const raw = readFileSync(join(from, file))
  before += raw.length
  const [dir, name] = file.split('/'), stem = name.replace(/\.\w+$/, '')
  if (/\.(json)$/.test(name)) continue
  if (dir === 'clips') continue
  if (name.endsWith('.txt')) put(file, raw)
  else if (dir === 'skins') shared[file] = put(file, skin(join(from, file)))
  else {
    const header = JSON.parse(readFileSync(join(from, dir, stem + '.json'), 'utf8'))
    if (dir === 'rigs') rigs[stem] = header
    shared[`${dir}/${stem}`] = put(`${dir}/${stem}.bin`, packed(header, own(raw)))
  }
}
// The skin is drawn in tiles a few hundred pixels high: half the size of the original is plenty.
function skin(path) {
  return execFileSync('ffmpeg', ['-v', 'error', '-i', path, '-vf', 'scale=1024:1024:flags=lanczos', '-q:v', '3', '-f', 'mjpeg', 'pipe:1'], { maxBuffer: 1 << 26 })
}
for (const [id, clip] of Object.entries(clips)) {
  clip.v = ['male', 'female'].map(sex => {
    const raw = readFileSync(join(from, `clips/${id}-${sex}.bin`))
    const start = raw.readUInt32LE(4), header = JSON.parse(raw.subarray(8, start).toString('utf8'))
    const paths = Object.values(header.paths)
    const moving = new Set(['depth', ...Object.values(header.timings || {}), ...(header.offsets || []).flatMap(o => [o, o + 'Ramp']),
      ...paths, ...paths.flatMap(p => [p + 'Bar', p + 'Parts', p + 'Rigid'])])
    moving.joints = rigs[header.rig].joints.length
    return put(`clips/${id}-${sex}.bin`, packed(header, own(raw.subarray(start)), moving))
  })
  // Made by scripts/ex3d-pics.mjs.
  const pics = ['male', 'female'].map(sex => ['still', 'thumb'].map(kind => join(to, `pics/${id}-${sex}-${kind}.webp`)))
  if (pics.flat().every(existsSync)) clip.pics = pics.map(two => hash(Buffer.concat(two.map(f => readFileSync(f)))))
  else console.warn(`No pictures for ${id}: run scripts/ex3d-pics.mjs first`)
}
copyFileSync(join(lib, 'LICENSE'), join(to, 'LICENSE.txt'))

const byExercise = Object.fromEntries(Object.entries(MAP).flatMap(([clip, ids]) => ids.map(id => [id, clip])).sort())
const json = value => JSON.stringify(value, null, 2)
writeFileSync(join(root, 'frontend/src/lib/ex3d-data.js'), `// Generated by scripts/build-ex3d.mjs. Do not edit by hand.

// Catalogue id → clip in public/ex3d.
export const CLIP_OF = ${json(byExercise)}

// muscles: [name, share], in the order of the clip. mistakes: [id, region, label], in English only.
// rig and gear: the files the clip needs, see SHARED. v and pics: hashes, male and female.
export const CLIPS = {
${Object.entries(clips).map(([id, c]) => `  ${JSON.stringify(id)}: {\n    muscles: ${JSON.stringify(c.muscles)},\n    mistakes: ${JSON.stringify(c.mistakes)},\n    rig: ${JSON.stringify(c.rig)}, gear: ${JSON.stringify(c.gear)}, v: ${JSON.stringify(c.v)}, pics: ${JSON.stringify(c.pics)},\n  },`).join('\n')}
}

// Files that clips share → hash of the content.
export const SHARED = ${json(shared)}
`)
console.log(`${Object.keys(MAP).length} clips for ${Object.keys(byExercise).length} exercises, ${(before / 1e6).toFixed(1)} MB packed to ${(size / 1e6).toFixed(1)} MB`)
