// 3D exercise demonstrations: which exercise has one, and which one is moving.
// The player itself (src/vendor/ex3d-player, with three.js) is loaded by components/Ex3D.jsx
// the first time a 3D exercise is on screen, so nobody else downloads it.
import { CLIP_OF, CLIPS } from './ex3d-data.js'

const ENV = import.meta.env || {}
export const EX3D_BASE = (ENV.VITE_EX3D_BASE || 'ex3d/').replace(/\/$/, '')

// The setting: 'gif' keeps the plain animation everywhere, any other value (also a profile from
// before the setting existed) shows 3D where there is a clip.
export const wants3d = S => S?.exMedia !== 'gif'

// The clip of a catalogue exercise, or null. A custom exercise never has one, whatever its id.
export function clipFor(ex) {
  const id = ex && !ex.custom && Object.hasOwn(CLIP_OF, ex.id) ? CLIP_OF[ex.id] : null
  return id ? { id, ...CLIPS[id] } : null
}

// Only one demonstration moves at a time: each one bends the body on the processor, and a
// superset shows two exercises while a sheet can lie on top of both. Everyone who wants to move
// is in the stack and the last one does. `join` waits for its turn, `claim` takes it (a tap, or
// a sheet that opens over the page), and `leave` hands it back to whoever was moving before.
export function createStage() {
  let stack = []
  const listeners = new Set()
  const set = next => { stack = next; listeners.forEach(f => f()) }
  return {
    join(key) { if (!stack.includes(key)) set([key, ...stack]) },
    claim(key) { if (stack[stack.length - 1] !== key) set([...stack.filter(k => k !== key), key]) },
    leave(key) { if (stack.includes(key)) set(stack.filter(k => k !== key)) },
    holder: () => stack[stack.length - 1] ?? null,
    subscribe(f) { listeners.add(f); return () => listeners.delete(f) },
  }
}
export const stage = createStage()
