import { describe, expect, it } from 'vitest'
import { BODYPARTS, CATALOGUE, EXDB, EXIDX, isCardio, searchExercises } from './exercises.js'
import { EX3DDB } from './exercises-3d-data.js'
import { clipFor, shows3d } from './ex3d.js'
import { MUSCLES, musclesOf } from './muscles.js'
import { matchExercise } from './import-csv.js'

const equipment = new Set(EXDB.map(e => e.eq)), targets = new Set(EXDB.map(e => e.tg)), parts = new Set(EXDB.map(e => e.bp))

describe('the exercises that only have a 3D demonstration', () => {
  it('come after the plain set and share no id or name with it, or with each other', () => {
    expect(CATALOGUE.length).toBe(EXDB.length + EX3DDB.length)
    expect(CATALOGUE.slice(0, EXDB.length).map(e => e.id)).toEqual(EXDB.map(e => e.id))
    expect(new Set(CATALOGUE.map(e => e.id)).size).toBe(CATALOGUE.length)
    const names = new Set(EXDB.map(e => e.n.toLowerCase()))
    for (const e of EX3DDB) { expect(names.has(e.n.toLowerCase()), e.n).toBe(false); names.add(e.n.toLowerCase()) }
    for (const e of EX3DDB) expect(BODYPARTS).toContain(e.bp)
  })

  it('have everything a built-in exercise has', () => {
    for (const e of EX3DDB) {
      expect(e.id).toMatch(/^t3d-[a-z0-9-]{1,59}$/)
      expect(parts.has(e.bp) && equipment.has(e.eq) && targets.has(e.tg), e.n).toBe(true)
      expect(e.st.length, e.n).toBeGreaterThan(1)
      for (const step of e.st) expect(step, e.n).toMatch(/^[A-Z].*[.]$/)
      if (!isCardio(e.id)) {
        expect(Object.keys(musclesOf(EXIDX[e.id])).length, e.n).toBeGreaterThan(0)
        for (const m of [...e.primaries, ...e.secondaries]) expect(MUSCLES, e.n).toContain(m)
      }
    }
  })

  it('all have a clip, which shows whatever the setting says', () => {
    for (const e of EX3DDB) expect(clipFor(e), e.n).toEqual({ id: e.id.slice(4), v: expect.any(String) })
    expect(shows3d(EX3DDB[0], { exMedia: 'gif' })).toBe(true)
    expect(shows3d(EXDB[0], { exMedia: 'gif' })).toBe(false)
  })

  it('are found by the search and by their own name in an import', () => {
    const e = EXIDX['t3d-belt-squat']
    expect(searchExercises(CATALOGUE, 'belt squat').map(x => x.id)).toContain(e.id)
    expect(matchExercise('Belt Squat')).toBe(e.id)
  })
})
