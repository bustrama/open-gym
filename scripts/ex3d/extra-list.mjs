// Reads scripts/ex3d/extra.txt: the exercises that only the 3D library has.
import { readFileSync } from 'node:fs'

// The id in the app. The prefix keeps it apart from the numbers of the plain set and from the
// ids of custom exercises.
export const idOf = clip => 't3d-' + clip

export const extras = () => readFileSync(new URL('extra.txt', import.meta.url), 'utf8').split('\n')
  .filter(line => line.trim() && !line.startsWith('#'))
  .map(line => {
    const [clip, name, equipment, text] = line.split('|').map(s => s.trim())
    const end = /\s([A-Z])$/.exec(text)?.[1] || ''
    const steps = (end ? text.slice(0, -1) : text).trim().split(/(?<=[.!?])\s+/)
    return { clip, name, equipment, steps, end }
  })
