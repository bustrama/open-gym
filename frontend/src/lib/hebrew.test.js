import { afterEach, describe, expect, test } from 'vitest'
import { readFileSync } from 'node:fs'
import he, { more, terms } from '../locales/he.js'
import steps from '../instr/he.js'
import names from '../exercise-names/he.js'
import { EXDB } from './exercises-data.js'
import { EX3DDB } from './exercises-3d-data.js'
import {
  EXERCISE_NAME_LANGS, INSTR_LANGS, RTL_LANGS, _setLangState, exerciseNameFor, exerciseNameSearchText,
  instrFor, isRtl, signed, t, term
} from './i18n-core.js'
import { fmtDur, fmtVol } from './format.js'
import { exLine, setLabel } from './history.js'

const ALL = [...EXDB, ...EX3DDB]
const HEBREW = /[\u05d0-\u05ea]/
const digits = s => (s.match(/\d+/g) || []).sort().join()
const on = () => _setLangState('he', { ...he, ...more }, steps, names, terms)

describe('Hebrew', () => {
  afterEach(() => _setLangState('en', {}, null, null))

  test('has a name and every step of every exercise', () => {
    expect(INSTR_LANGS).toContain('he')
    expect(EXERCISE_NAME_LANGS).toContain('he')
    expect(Object.keys(names).sort()).toEqual(ALL.map(e => e.id).sort())
    expect(Object.keys(steps).sort()).toEqual(ALL.map(e => e.id).sort())
    for (const e of ALL) {
      expect(names[e.id], e.id).toMatch(HEBREW)
      expect(steps[e.id], e.id).toHaveLength((e.st || []).length)
      for (const s of steps[e.id]) expect(s, e.id).toMatch(HEBREW)
    }
    expect(new Set(Object.values(names)).size).toBe(ALL.length)
  })

  test('keeps every number and the side of every step', () => {
    // Feet and inches are given in metric, and a few counts are written the other way round.
    const converted = new Set(['about 6 inches', 'about two feet', 'three to five seconds', '30 seconds to 1 minute'])
    for (const e of ALL) (e.st || []).forEach((en, i) => {
      if ([...converted].some(c => en.includes(c))) return
      const s = steps[e.id][i]
      expect(digits(s), `${e.id}: ${en}`).toBe(digits(en))
      if (/\bright (arm|leg|hand|foot|knee|elbow|side)\b/i.test(en)) expect(s, `${e.id}: ${en}`).toMatch(/ימין|ימנ|ימינ/)
      if (/\bleft (arm|leg|hand|foot|knee|elbow|side)\b/i.test(en)) expect(s, `${e.id}: ${en}`).toMatch(/שמאל/)
    })
  })

  test('keeps the placeholders of every string', () => {
    const holes = s => (s.match(/\{\d\}/g) || []).sort().join()
    for (const [en, s] of Object.entries({ ...he, ...more })) expect(holes(s), en).toBe(holes(en))
  })

  test('names what the exercise is done with', () => {
    const rules = [[/barbell/, /מוט/], [/dumbbell/, /משקול/], [/kettlebell/, /קטלבל/], [/\bcable\b/, /כבל|פולי/], [/smith/, /סמית/], [/\bband\b/, /גומי/]]
    for (const e of ALL) for (const [en, h] of rules) if (en.test(e.n)) expect(names[e.id], `${e.id} ${e.n}`).toMatch(h)
  })

  test('is found by its Hebrew and by its English name, and custom names stay', () => {
    on()
    const e = EXDB.find(x => x.n === 'barbell bench press')
    expect(exerciseNameFor(e)).toBe(`לחיצת חזה עם מוט (\u2066${e.n}\u2069)`)
    expect(exerciseNameSearchText(e)).toContain('barbell bench press')
    expect(instrFor(e)[0]).toMatch(HEBREW)
    expect(exerciseNameFor({ id: 'custom-1', n: 'My lift' })).toBe('My lift')
  })

  test('runs from right to left, with units in Hebrew and signs in front of the number', () => {
    expect(isRtl()).toBe(false)
    expect(signed('+5')).toBe('+5')
    on()
    expect(RTL_LANGS).toEqual(['he'])
    expect(isRtl()).toBe(true)
    expect(signed('+5')).toBe('\u200e+5')
    expect(setLabel('0025', { w: 60, r: 8, done: true })).toBe('\u206660×8\u2069')
    expect(term('kg')).toBe('ק"ג')
    expect(t('Weight ({0})', 'kg')).toBe('משקל (ק"ג)')
    expect(fmtVol(60, 'kg')).toBe('60 ק"ג')
    expect(fmtDur(80 * 60000)).toBe('1 ש׳ 20 דק׳')
    expect(exLine({ id: '0025', sets: 3, reps: 10, weight: 60 }, 'kg')).toBe('3 × 10 · 60 ק"ג')
  })

  test('the styles name sides by the reading direction', () => {
    // A physical side in the sheets puts the thing on the wrong side in Hebrew.
    for (const f of ['index.css', 'coach.css', 'admin.css']) {
      const css = readFileSync(new URL(`../${f}`, import.meta.url), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '')
      expect(css.match(/(?<![\w-])(margin|padding|border)-(left|right)(?=[:-])(?!:-\d+px;width)[^;}]*/g) || [], f).toEqual([])
      expect(css.match(/text-align:\s*(left|right)/g) || [], f).toEqual([])
    }
  })
})
