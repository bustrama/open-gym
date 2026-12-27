import { describe, expect, it } from 'vitest'
import table from '../../../scripts/ex3d/map.json'
import { CLIP_OF, CLIPS } from './ex3d-data.js'
import { EXDB } from './exercises-data.js'
import { EX3DDB } from './exercises-3d-data.js'

const ids = EXDB.map(e => e.id)
const library = new Set(table.library)

describe('scripts/ex3d/map.json', () => {
  it('decides every exercise of the catalogue once, and names none that is not there', () => {
    expect(Object.keys(table.map).sort()).toEqual([...ids].sort())
  })

  it('points only at clips the library has', () => {
    const near = new Set(['same', 'variation', 'unclear'])
    for (const [id, [level, clip, note]] of Object.entries(table.map)) {
      expect(['same', 'variation', 'new', 'machine', 'unsuitable', 'unclear'], id).toContain(level)
      if (near.has(level)) expect(library.has(clip), `${id} → ${clip}`).toBe(true)
      else expect(clip, id).toBe(null)
      // Whatever is not the same says why.
      if (level !== 'same') expect(note, id).toBeTruthy()
    }
    for (const clip of [...table.ship, ...Object.keys(table.muscles)]) expect(library.has(clip), clip).toBe(true)
  })

  it('gives a clip only to exercises it is right for', () => {
    const made = Object.fromEntries(Object.entries(table.made).flatMap(([clip, list]) => list.map(id => [id, clip])))
    for (const [clip, list] of Object.entries(table.made)) {
      expect(library.has(clip), `${clip} is already in the library`).toBe(false)
      for (const id of list) expect(table.map[id]?.[0], id).toMatch(/^(variation|new|machine|unsuitable)$/)
    }
    const only3d = new Set(EX3DDB.map(e => e.id))
    for (const [id, clip] of Object.entries(CLIP_OF)) {
      expect(CLIPS[clip], clip).toBeTruthy()
      if (only3d.has(id)) expect(id).toBe('t3d-' + clip)
      else if (made[id]) expect(clip).toBe(made[id])
      else expect(table.map[id].slice(0, 2)).toEqual(['same', clip])
    }
    expect(Object.keys(CLIPS).sort()).toEqual([...table.ship, ...Object.keys(table.made), ...[...only3d].map(id => id.slice(4))].sort())
  })
})
