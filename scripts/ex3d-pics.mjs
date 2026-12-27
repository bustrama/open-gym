#!/usr/bin/env node
// Draws the pictures of the 3D exercises with the player itself: 'still', the first frame as a
// tile shows it, and 'thumb', a square one where the movement is furthest, for the lists. Both
// are transparent, so one picture fits the light and the dark theme.
//
//   node scripts/ex3d-pics.mjs /path/to/talktofit-3d-exercises [clip …]
//
// Without names it draws what is missing. It draws without a browser, so it needs, besides
// `npm ci` in frontend/, the package `gl` (10 or newer, for WebGL 2) and ffmpeg. `gl` is not a
// dependency of the app; GL_MODULE names it if it is installed elsewhere. On a machine without
// a screen: xvfb-run -a node scripts/ex3d-pics.mjs …

import { execFileSync } from 'node:child_process'
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { DETAILS } from '../frontend/src/lib/ex3d-details.js'

const root = join(dirname(fileURLToPath(import.meta.url)), '..')
const need = createRequire(join(root, 'frontend/package.json'))
const { build } = await import(pathToFileURL(join(dirname(need.resolve('vite/package.json')), 'dist/node/index.js')))
const { Window } = await import(pathToFileURL(need.resolve('happy-dom')))
const createGL = (await import(pathToFileURL(process.env.GL_MODULE || need.resolve('gl')))).default
const [lib, ...only] = process.argv.slice(2)
const data = join(lib, 'data')
const out = join(root, 'media/ex3d/pics')
const temp = mkdtempSync(join(tmpdir(), 'ex3d-'))
mkdirSync(out, { recursive: true })

// Just enough of a page for the player.
const win = new Window()
Object.assign(globalThis, {
  document: win.document, window: win, self: globalThis, devicePixelRatio: 1,
  matchMedia: () => ({ matches: true }), requestAnimationFrame: () => 1, cancelAnimationFrame() {},
  ResizeObserver: class { observe() {} disconnect() {} },
  fetch: async file => { const b = readFileSync(file); return { ok: true, json: async () => JSON.parse(b), arrayBuffer: async () => b.buffer.slice(b.byteOffset, b.byteOffset + b.length) } },
})
const element = document.createElement.bind(document)
document.createElement = tag => {
  const el = element(tag)
  // The soft shadow on the floor is left out: it would be a grey smudge on a transparent picture.
  if (tag === 'canvas') el.getContext = () => ({ createRadialGradient: () => ({ addColorStop() {} }), fillRect() {}, getImageData: (x, y, w, h) => ({ data: new Uint8ClampedArray(w * h * 4) }) })
  return el
}

const entry = join(root, 'frontend/src/ex3d-pics-entry.${process.pid}.tmp.js')
writeFileSync(entry, "export { ExercisePlayer } from './vendor/ex3d-player/index.ts'\nexport * as THREE from 'three'\n")
try {
  await build({ configFile: false, root: join(root, 'frontend'), logLevel: 'error', publicDir: false, ssr: { noExternal: true }, build: { ssr: entry, outDir: temp, minify: false, rollupOptions: { output: { entryFileNames: 'player.mjs' } } } })
} finally { rmSync(entry) }
const { ExercisePlayer, THREE } = await import(pathToFileURL(join(temp, 'player.mjs')))

const skins = {}
for (const sex of ['male', 'female']) {
  const raw = execFileSync('ffmpeg', ['-v', 'error', '-i', join(data, `skins/${sex}.jpg`), '-vf', 'scale=1024:1024', '-pix_fmt', 'rgba', '-f', 'rawvideo', 'pipe:1'], { maxBuffer: 1 << 26 })
  const t = skins[sex] = new THREE.DataTexture(new Uint8Array(raw), 1024, 1024)
  t.magFilter = THREE.LinearFilter
  t.minFilter = THREE.LinearMipmapLinearFilter
  t.generateMipmaps = true
}
THREE.TextureLoader.prototype.loadAsync = async url => skins[url.includes('female') ? 'female' : 'male']

const SIZE = 960
const gl = createGL(SIZE, SIZE, { alpha: true, antialias: true, preserveDrawingBuffer: true, premultipliedAlpha: true }, { contextType: 'webgl2' })
const canvas = {
  width: SIZE, height: SIZE, clientWidth: SIZE, clientHeight: SIZE, style: {},
  addEventListener() {}, removeEventListener() {}, getContext: () => gl,
  getRootNode: () => ({ addEventListener() {}, removeEventListener() {} }), ownerDocument: document,
}
const player = new ExercisePlayer(canvas, { data })

// Draws `w` × `h` pixels and gives back straight (not premultiplied) RGBA, top row first.
function draw(frame, w, h) {
  Object.assign(canvas, { clientWidth: w, clientHeight: h })
  player.resize()
  player.seek(frame)
  player.renderer.render(player.scene, player.camera)
  const px = new Uint8Array(w * h * 4), flat = Buffer.alloc(w * h * 4)
  gl.readPixels(0, 0, w, h, gl.RGBA, gl.UNSIGNED_BYTE, px)
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const a = 4 * ((h - 1 - y) * w + x), b = 4 * (y * w + x), alpha = px[a + 3]
    for (let c = 0; c < 3; c++) flat[b + c] = alpha ? Math.min(255, Math.round(px[a + c] * 255 / alpha)) : 0
    flat[b + 3] = alpha
  }
  return flat
}
const save = (file, rgba, w, h, filter, q) => execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${w}x${h}`, '-i', 'pipe:0', '-vf', filter, '-c:v', 'libwebp', '-quality', String(q), '-compression_level', '6', '-frames:v', '1', join(out, file)], { input: rgba })

let made = 0
for (const [id, clip] of Object.entries(DETAILS)) for (const sex of ['male', 'female']) {
  if (only.length ? !only.includes(id) : ['still', 'thumb'].every(k => existsSync(join(out, `${id}-${sex}-${k}.webp`)))) continue
  await player.load(id, sex, clip.muscles.map(m => m[1]))
  const { header } = player.loaded.skin.clip
  // The shape of the exercise's own frame: laid over a tile with `object-fit: contain` it falls
  // exactly where the player draws.
  const aspect = header.camera.width / header.camera.height
  const even = n => Math.min(SIZE, 2 * Math.round(n / 2))
  const [w, h] = aspect > 1 ? [SIZE, even(SIZE / aspect)] : [even(SIZE * aspect), SIZE]
  save(`${id}-${sex}-still.webp`, draw(0, w, h), w, h, aspect > 1.4 ? 'scale=600:-2:flags=lanczos' : 'scale=-2:450:flags=lanczos', 65)
  // Where the body is furthest from how it starts.
  const { skin } = player.loaded
  skin.pose(0)
  const start = skin.points.slice()
  let far = 0, most = 0
  for (let f = 0; f < skin.frames; f += 3) {
    skin.pose(f)
    let sum = 0
    for (let i = 0; i < start.length; i += 21) sum += Math.abs(skin.points[i] - start[i]) + Math.abs(skin.points[i + 1] - start[i + 1]) + Math.abs(skin.points[i + 2] - start[i + 2])
    if (sum > most * 1.001) { most = sum; far = f }
  }
  const rgba = draw(far, SIZE, SIZE)
  let [x0, y0, x1, y1] = [SIZE, SIZE, 0, 0]
  for (let i = 0; i < SIZE * SIZE; i++) if (rgba[4 * i + 3] > 40) { const x = i % SIZE, y = i / SIZE | 0; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y) }
  const side = Math.min(SIZE, Math.round(Math.max(x1 - x0, y1 - y0) * 1.08))
  const at = (lo, hi) => Math.max(0, Math.min(SIZE - side, Math.round((lo + hi - side) / 2)))
  save(`${id}-${sex}-thumb.webp`, rgba, SIZE, SIZE, `crop=${side}:${side}:${at(x0, x1)}:${at(y0, y1)},scale=160:160:flags=lanczos`, 72)
  made++
}
rmSync(temp, { recursive: true, force: true })
console.log(`${made} pairs of pictures`)
process.exit(0)
