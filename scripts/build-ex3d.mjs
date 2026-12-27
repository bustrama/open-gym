#!/usr/bin/env node
// Packs the 3D exercises openGym shows, out of a checkout of
// github.com/cihataykas/talktofit-3d-exercises, into media/ex3d, and writes the tables that say
// which exercise of the catalogue plays which clip. media/ex3d is what the branch ex3d-data holds:
// commit and push it there, then put that commit into scripts/ex3d/data-commit.
//
//   node scripts/build-ex3d.mjs /path/to/talktofit-3d-exercises    (needs ffmpeg)
//   node scripts/ex3d-pics.mjs /path/to/talktofit-3d-exercises     (pictures, for new clips)
//   node scripts/build-ex3d.mjs /path/to/talktofit-3d-exercises    (once more, for their hashes)
//
// Only the clips that scripts/ex3d/map.json names under
// `ship` and `made`, and those of scripts/ex3d/extra.txt, are taken, with the bodies, skins and equipment they need. `made` are clips
// of our own: copy scripts/ex3d/t_opengym.py into motions/sets/ of the library and run
// `python3 motions/build.py <clip …>` there, then `python3 motions/check.py <clip …>`.

import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { copyFileSync, existsSync, mkdirSync, readFileSync, readdirSync, statSync, unlinkSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { gzipSync } from 'node:zlib'
import { pack } from '../frontend/src/lib/ex3d-pack.js'
import { extras, idOf } from './ex3d/extra-list.mjs'

// Clip → the catalogue ids it stands for, from scripts/ex3d/map.json. Only the same movement with
// the same equipment and grip: a wrong demonstration is worse than the plain animation.
const table = JSON.parse(readFileSync(new URL('ex3d/map.json', import.meta.url), 'utf8'))
const MAP = {
  ...Object.fromEntries(table.ship.map(clip => [clip, Object.keys(table.map).filter(id => table.map[id][0] === 'same' && table.map[id][1] === clip)])),
  ...table.made,
}
// And the exercises the app has only because this library has them (scripts/ex3d/extra.txt).
for (const { clip } of extras()) MAP[clip] = [...(MAP[clip] || []), idOf(clip)]

// The library's muscle names that the app already has a translated word for.
const MUSCLE = { 'Upper Back': 'Upper back', 'Lower Back': 'Lower back' }

const root = join(dirname(fileURLToPath(import.meta.url)), '..')
const lib = process.argv[2]
if (!lib || !existsSync(join(lib, 'data/catalog.json'))) {
  console.error('Usage: node scripts/build-ex3d.mjs <checkout of talktofit-3d-exercises>')
  process.exit(1)
}
const from = join(lib, 'data')
const to = join(root, 'media/ex3d')
const wanted = new Set()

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
      // 13 bits of a movement are a quarter of a millimetre.
      bits: name === 'normals' ? 9 : name === 'uv' ? 12 : moving && type === 'f32' && stride > 1 ? 13 : 16 }
  }
  return gzipSync(pack(header, sections, small), { level: 9 })
}
const own = b => b.buffer.slice(b.byteOffset, b.byteOffset + b.length)
let size = 0, before = 0
// `make` is only asked when the source is newer than what is there.
const put = (path, source, make) => {
  wanted.add(path)
  const file = join(to, path), old = existsSync(file) && statSync(file).mtimeMs >= statSync(join(from, source)).mtimeMs
  const bytes = old ? readFileSync(file) : make()
  size += bytes.length
  if (old) return bytes
  mkdirSync(dirname(join(to, path)), { recursive: true })
  writeFileSync(join(to, path), bytes)
  return bytes
}
const shared = {}
const rigs = {}
for (const file of [...files].sort()) {
  const raw = readFileSync(join(from, file))
  before += raw.length
  const [dir, name] = file.split('/'), stem = name.replace(/\.\w+$/, '')
  if (/\.(json)$/.test(name)) continue
  if (dir === 'clips') continue
  if (name.endsWith('.txt')) put(file, file, () => raw)
  else if (dir === 'skins') shared[file] = hash(put(file, file, () => skin(join(from, file))))
  else {
    const header = JSON.parse(readFileSync(join(from, dir, stem + '.json'), 'utf8'))
    if (dir === 'rigs') rigs[stem] = header
    shared[`${dir}/${stem}`] = hash(put(`${dir}/${stem}.bin`, file, () => packed(header, own(raw))))
  }
}
// The skin is drawn in tiles a few hundred pixels high: half the size of the original is plenty.
function skin(path) {
  return execFileSync('ffmpeg', ['-v', 'error', '-i', path, '-vf', 'scale=1024:1024:flags=lanczos', '-q:v', '3', '-f', 'mjpeg', 'pipe:1'], { maxBuffer: 1 << 26 })
}
const noPics = []
for (const [id, clip] of Object.entries(clips)) {
  const parts = ['male', 'female'].map(sex => put(`clips/${id}-${sex}.bin`, `clips/${id}-${sex}.bin`, () => {
    const raw = readFileSync(join(from, `clips/${id}-${sex}.bin`))
    const start = raw.readUInt32LE(4), header = JSON.parse(raw.subarray(8, start).toString('utf8'))
    const paths = Object.values(header.paths)
    const moving = new Set(['depth', ...Object.values(header.timings || {}), ...(header.offsets || []).flatMap(o => [o, o + 'Ramp']),
      ...paths, ...paths.flatMap(p => [p + 'Bar', p + 'Parts', p + 'Rigid'])])
    moving.joints = rigs[header.rig].joints.length
    return packed(header, own(raw.subarray(start)), moving)
  }))
  // Made by scripts/ex3d-pics.mjs.
  const pics = ['male', 'female'].flatMap(sex => ['still', 'thumb'].map(kind => `pics/${id}-${sex}-${kind}.webp`))
  if (pics.every(p => existsSync(join(to, p)))) for (const p of pics) { const b = readFileSync(join(to, p)); size += b.length; wanted.add(p); parts.push(b) }
  else noPics.push(id)
  clip.v = hash(Buffer.concat(parts))
}
// What no clip uses any more.
for (const dir of ['clips', 'rigs', 'skins', 'equipment', 'pics']) if (existsSync(join(to, dir))) for (const f of readdirSync(join(to, dir))) {
  if (!wanted.has(`${dir}/${f}`) && !noPics.some(id => f.startsWith(id))) unlinkSync(join(to, dir, f))
}
if (noPics.length) console.warn(`No pictures yet for ${noPics.length}: run scripts/ex3d-pics.mjs`)
copyFileSync(join(lib, 'LICENSE'), join(to, 'LICENSE.txt'))

const byExercise = Object.fromEntries(Object.entries(MAP).flatMap(([clip, ids]) => ids.map(id => [id, clip])).sort())
const lines = (o, per = v => JSON.stringify(v)) => `{\n${Object.entries(o).map(([k, v]) => `  ${JSON.stringify(k)}: ${per(v)},`).join('\n')}\n}`
writeFileSync(join(root, 'frontend/src/lib/ex3d-data.js'), `// Generated by scripts/build-ex3d.mjs. Do not edit by hand.

// Catalogue id → clip in the data branch.
export const CLIP_OF = ${lines(byExercise)}

// Clip → hash of its files and pictures.
export const CLIPS = ${lines(Object.fromEntries(Object.entries(clips).map(([id, c]) => [id, c.v])))}
`)
writeFileSync(join(root, 'frontend/src/lib/ex3d-details.js'), `// Generated by scripts/build-ex3d.mjs. Do not edit by hand. Loaded with the player.

// muscles: [name, share], in the order of the clip. mistakes: [id, region, label], in English only.
// rig and gear: the files the clip needs, see SHARED.
export const DETAILS = ${lines(clips, ({ v, ...c }) => JSON.stringify(c))}

// Files that clips share → hash of the content.
export const SHARED = ${lines(shared)}
`)
console.log(`${Object.keys(MAP).length} clips for ${Object.keys(byExercise).length} exercises, ${(before / 1e6).toFixed(1)} MB packed to ${(size / 1e6).toFixed(1)} MB`)
