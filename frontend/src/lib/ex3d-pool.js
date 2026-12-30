// One player goes from exercise to exercise. A new one costs a graphics context, compiled
// shaders and the skin on the graphics card, which on a phone is most of the wait; a player that
// is handed back keeps all three. A sheet over a workout needs a second one, so two are kept.
//
// This file is loaded on demand, together with the player and three.js (see components/Ex3D.jsx).
import { ExercisePlayer } from '../vendor/ex3d-player/index.ts'
import { DETAILS } from './ex3d-details.js'
import { createLibrary } from './ex3d-library.js'

const MAX_IDLE = 2
export const library = createLibrary()
export const sharesOf = id => DETAILS[id].muscles.map(m => m[1])
const idle = []
let warming = null

function create() {
  const canvas = document.createElement('canvas')
  canvas.setAttribute('role', 'img')
  const slot = { canvas, player: null, ready: null, lost: false, onLost: null, onMuscle: null }
  slot.player = new ExercisePlayer(canvas, { data: '', library, onMuscle: hit => slot.onMuscle?.(hit) })
  // A phone can take the context away while the app is in the background.
  canvas.addEventListener('webglcontextlost', () => {
    slot.lost = true
    const at = idle.indexOf(slot)
    if (at >= 0) idle.splice(at, 1)
    slot.onLost?.()
  })
  return slot
}

// The next player for a tile: { …, ready }, where ready is the promise of its shaders and skin.
// One that is still being warmed up is worth waiting for.
export async function take(sex) {
  await warming
  const slot = idle.pop() ?? create()
  slot.ready ??= slot.player.warm(sex)
  slot.ready.catch(() => {})
  return slot
}

export function give(slot) {
  slot.onLost = slot.onMuscle = null
  slot.canvas.remove()
  if (slot.lost) return
  slot.player.pause()
  idle.push(slot)
  if (idle.length > MAX_IDLE) { const old = idle.shift(); old.lost = true; old.player.dispose() }
}

// Ready before it is needed: a player with its shaders compiled and the body on the graphics
// card, then the files of the exercises that are coming up.
export async function warm(sex, ids = []) {
  const [first, ...rest] = ids
  const files = first && library.fetchAll(first, sex)
  files?.catch(() => {})
  if (!idle.length) {
    const slot = create()
    slot.ready = slot.player.warm(sex)
    warming = slot.ready.then(() => { if (!slot.lost) idle.push(slot) }, () => { slot.lost = true; slot.player.dispose() })
    await warming
  }
  await files
  for (const id of rest) await library.fetchAll(id, sex)
}
