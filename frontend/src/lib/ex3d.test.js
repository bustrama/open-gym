import { existsSync, readFileSync } from 'node:fs'
import { describe, expect, it } from 'vitest'
import { clipFor, createStage, wants3d } from './ex3d.js'
import { CLIP_OF, CLIPS } from './ex3d-data.js'
import { CATALOGUE } from './exercises.js'
import { readClip, Skin } from '../vendor/ex3d-player/index.ts'
import { Asset } from '../vendor/ex3d-player/asset.ts'

const DATA = new URL('../../public/ex3d/', import.meta.url)
const bytes = path => { const b = readFileSync(new URL(path, DATA)); return b.buffer.slice(b.byteOffset, b.byteOffset + b.length) }
const pair = name => new Asset(JSON.parse(readFileSync(new URL(name + '.json', DATA), 'utf8')), bytes(name + '.bin'))

describe('clipFor', () => {
  it('gives the clip of a mapped exercise and nothing for the rest', () => {
    expect(clipFor({ id: '0025' })).toMatchObject({ id: 'barbell-bench-press' })
    expect(clipFor({ id: '0001' })).toBeNull()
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

// The files that ship: every clip opens on both bodies, with everything it names beside it, and
// every mistake offered in the app is one the clip can play.
describe.each(Object.keys(CLIPS))('clip %s', id => {
  it.each(['male', 'female'])('plays on the %s body', sex => {
    const clip = readClip(bytes(`clips/${id}-${sex}.bin`))
    const h = clip.header
    for (const name of [h.prop, h.stationary, ...(h.pieces || []).map(p => p[0]), ...(h.rigid || [])].filter(Boolean)) {
      expect(existsSync(new URL(`equipment/${name}.bin`, DATA)), name).toBe(true)
    }
    expect(h.counts.length - 1).toBe(CLIPS[id].muscles.length)
    const skin = new Skin(clip, pair(`rigs/${h.rig}`))
    for (const form of ['good', ...CLIPS[id].mistakes.map(m => m[0])]) {
      if (form !== 'good') expect(skin.modes).toContain(form)
      skin.pose(Math.floor(skin.frames / 2), { [form]: 1 })
      expect(skin.points.every(Number.isFinite), form).toBe(true)
    }
  })
})
