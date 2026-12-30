import { existsSync, readFileSync } from 'node:fs'
import { describe, expect, it } from 'vitest'
import { clipFor, createStage, filesOf, thumbOf, wants3d } from './ex3d.js'
import { CLIP_OF, CLIPS } from './ex3d-data.js'
import { DETAILS, SHARED } from './ex3d-details.js'
import { CATALOGUE } from './exercises.js'
import { Skin } from '../vendor/ex3d-player/index.ts'
import { Asset } from '../vendor/ex3d-player/asset.ts'
import { gunzipSync, gzipSync } from 'node:zlib'
import { createHash } from 'node:crypto'
import { pack, unpack } from './ex3d-pack.js'

const DATA = new URL('../../../media/ex3d/', import.meta.url)
const file = path => readFileSync(new URL(path, DATA))
const asset = path => { const b = gunzipSync(file(path + '.bin')); const { header, buffer } = unpack(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)); return new Asset(header, buffer) }
const hash = bytes => createHash('sha256').update(bytes).digest('hex').slice(0, 8)

describe('clipFor', () => {
  it('gives the clip of a mapped exercise and nothing for the rest', () => {
    expect(clipFor({ id: '0025' })).toMatchObject({ id: 'barbell-bench-press' })
    expect(clipFor({ id: 'no-clip' })).toBeNull()
    expect(clipFor(null)).toBeNull()
    expect(clipFor({ id: 'constructor' })).toBeNull()
  })
  it('leaves a custom exercise alone, even one that took a built-in id', () => {
    expect(clipFor({ id: '0025', custom: true })).toBeNull()
  })
  it('only maps exercises the catalogue has', () => {
    const ids = new Set(CATALOGUE.map(e => e.id))
    for (const id of Object.keys(CLIP_OF)) expect(ids.has(id), id).toBe(true)
  })
})

describe('wants3d', () => {
  it('is on unless the profile says GIF', () => {
    expect(wants3d({ exMedia: 'gif' })).toBe(false)
    expect(wants3d({ exMedia: '3d' })).toBe(true)
    expect(wants3d({})).toBe(true)
  })
})

describe('thumbOf', () => {
  const src = ex => 'img/' + ex.img
  it('shows the 3D body where there is one, on the body of the profile', () => {
    expect(thumbOf({ id: '0025', img: 'b.jpg' }, { body: 'female' }, src)).toMatchObject({ is3d: true, src: expect.stringContaining('barbell-bench-press-female-thumb.webp?v=') })
  })
  it('keeps the picture for the rest and for GIF, and has none for a custom exercise', () => {
    expect(thumbOf({ id: '0025', img: 'b.jpg' }, { exMedia: 'gif' }, src)).toEqual({ is3d: false, src: 'img/b.jpg' })
    expect(thumbOf({ id: 'no-clip', img: 's.jpg' }, {}, src)).toEqual({ is3d: false, src: 'img/s.jpg' })
    expect(thumbOf({ id: 'mine', custom: true }, {}, src)).toBeNull()
  })
})

describe('pack', () => {
  it('gives back the layout, whole numbers exactly and fractions within the range of their column', () => {
    const f = Float32Array.from({ length: 300 }, (_, i) => i % 3 === 0 ? Math.sin(i) : i % 3 === 1 ? 1000 + i : 5)
    const u = Uint16Array.from({ length: 101 }, (_, i) => i * 7919 % 65536)
    const b = Uint8Array.from([3, 1, 255])
    const layout = { f: [0, 1200], u: [1200, 202], b: [1402, 3] }
    const out = pack({ layout, name: 'x' }, { f: { type: 'f32', data: f, stride: 3, tries: [0, 1, 3] }, u: { type: 'u16', data: u, tries: [0, 1, 2] }, b: { type: 'u8', data: b } }, x => gzipSync(x).length)
    const { header, buffer } = unpack(out.buffer)
    const a = new Asset(header, buffer)
    expect(header.name).toBe('x')
    expect([...a.array('u', Uint16Array)]).toEqual([...u])
    expect([...a.array('b', Uint8Array)]).toEqual([...b])
    a.floats('f').forEach((v, i) => expect(Math.abs(v - f[i])).toBeLessThan(0.003))
  })
  it('refuses a damaged file', () => {
    expect(() => unpack(new ArrayBuffer(16))).toThrow()
  })
})

describe('stage', () => {
  it('moves one at a time: the first of two tiles, until the other is tapped', () => {
    const s = createStage()
    s.join('a'); s.join('b')
    expect(s.holder()).toBe('a')
    s.claim('b')
    expect(s.holder()).toBe('b')
    s.leave('b')
    expect(s.holder()).toBe('a')
    s.leave('a')
    expect(s.holder()).toBeNull()
  })
  it('gives the stage back when a sheet closes', () => {
    const s = createStage()
    s.join('page'); s.claim('sheet'); s.join('late')
    expect(s.holder()).toBe('sheet')
    s.leave('sheet')
    expect(s.holder()).toBe('page')
  })
  it('tells its listeners only about changes', () => {
    const s = createStage()
    let calls = 0
    const off = s.subscribe(() => calls++)
    s.join('a'); s.join('a'); s.claim('a'); s.leave('x')
    expect(calls).toBe(1)
    off(); s.leave('a')
    expect(calls).toBe(1)
  })
})

it('has the details of every clip, and none more', () => {
  expect(Object.keys(DETAILS).sort()).toEqual(Object.keys(CLIPS).sort())
  for (const [id, d] of Object.entries(DETAILS)) {
    expect(d.muscles.length, id).toBeGreaterThan(0)
    for (const sex of ['male', 'female']) for (const path of filesOf(d, sex)) expect(SHARED[path], `${id}: ${path}`).toBeTruthy()
  }
})

// The files themselves are on a branch of their own (scripts/ex3d/fetch-data.sh media/ex3d), so
// this runs where they are there, which is wherever they are made. Every clip opens on both bodies, with everything it names beside it, and
// every mistake offered in the app is one the clip can play.
describe.skipIf(!existsSync(DATA)).each(Object.keys(CLIPS))('clip %s', id => {
  it.each(['male', 'female'])('plays on the %s body', sex => {
    const clip = asset(`clips/${id}-${sex}`)
    const h = clip.header
    for (const name of [h.prop, h.stationary, ...(h.pieces || []).map(p => p[0]), ...(h.rigid || [])].filter(Boolean)) {
      expect(DETAILS[id].gear, name).toContain(name)
    }
    expect(h.rig).toBe(`${DETAILS[id].rig}-${sex}`)
    for (const path of filesOf(DETAILS[id], sex)) expect(hash(file(path + '.bin')), path).toBe(SHARED[path])
    const pics = ['male', 'female'].flatMap(s => ['still', 'thumb'].map(kind => file(`pics/${id}-${s}-${kind}.webp`)))
    expect(hash(Buffer.concat([file(`clips/${id}-male.bin`), file(`clips/${id}-female.bin`), ...pics]))).toBe(CLIPS[id])
    expect(h.counts.length - 1).toBe(DETAILS[id].muscles.length)
    const skin = new Skin(clip, asset(`rigs/${h.rig}`))
    for (const form of ['good', ...DETAILS[id].mistakes.map(m => m[0])]) {
      if (form !== 'good') expect(skin.modes).toContain(form)
      skin.pose(Math.floor(skin.frames / 2), { [form]: 1 })
      expect(skin.points.every(Number.isFinite), form).toBe(true)
    }
  })
})
