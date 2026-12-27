// 3D exercise demonstrations: which exercise has one, and which one is moving.
// The player itself (src/vendor/ex3d-player, with three.js) is loaded by components/Ex3D.jsx
// the first time a 3D exercise is on screen, so nobody else downloads it.
import { CLIP_OF, CLIPS } from './ex3d-data.js'

const ENV = import.meta.env || {}
// Next to the app, like img/ and gif/ (see docker-compose.yml). A build without a server of its
// own takes the files from the data branch (vite.config.js).
export const EX3D_BASE = (ENV.VITE_EX3D_BASE || 'ex3d/').replace(/\/$/, '')

// The setting: 'gif' keeps the plain animation everywhere, any other value (also a profile from
// before the setting existed) shows 3D where there is a clip.
export const wants3d = S => S?.exMedia !== 'gif'

// What an exercise shows: some have nothing but the 3D (exercises-3d-data.js), whatever the setting.
export const shows3d = (ex, S) => wants3d(S) || !(ex?.gif || ex?.img)

// The clip of a catalogue exercise, or null. A custom exercise never has one, whatever its id.
export function clipFor(ex) {
  const id = ex && !ex.custom && Object.hasOwn(CLIP_OF, ex.id) ? CLIP_OF[ex.id] : null
  return id ? { id, v: CLIPS[id] } : null
}

export const bodyOf = S => S?.body === 'female' ? 'female' : 'male'

// A file of the data branch. The hash of its content goes along, so it can be kept for good.
export const fileOf = (path, version) => `${EX3D_BASE}/${path}${/\.\w+$/.test(path) ? '' : '.bin'}${version ? '?v=' + version : ''}`

// What a player needs to know about a clip (ex3d-details.js) is not part of the app's first load.
let details = null
export const loadDetails = () => details ??= import('./ex3d-details.js').catch(e => { details = null; throw e })

// The body and equipment of a clip, as keys of SHARED.
export const filesOf = (detail, sex) => [`rigs/${detail.rig}-${sex}`, ...(detail.gear || []).map(name => `equipment/${name}`)]

// Pictures of the 3D body, transparent so that they fit both themes. 'still' is the exact first
// frame of the player and stands in for it until it is ready; 'thumb' is a square one at a
// telling moment, for the lists.
export const picOf = (clip, sex, kind) => fileOf(`pics/${clip.id}-${sex}-${kind}.webp`, clip.v)

// The picture an exercise has in a list: { src, is3d }.
export function thumbOf(ex, S, imgSrc) {
  const clip = shows3d(ex, S) && clipFor(ex)
  if (clip) return { src: picOf(clip, bodyOf(S), 'thumb'), is3d: true }
  return ex.img ? { src: imgSrc(ex), is3d: false } : null
}

// Get ready for exercises that are about to be shown, in the background and once the page has
// settled. Not for someone who asked their browser to save data.
let warmed = ''
export function prepare(exs, S, most = 24) {
  if (!wants3d(S) || typeof window === 'undefined' || typeof WebGL2RenderingContext === 'undefined') return
  if (navigator.connection?.saveData) return
  const ids = [...new Set(exs.map(clipFor).filter(Boolean).map(c => c.id))].slice(0, most)
  const sex = bodyOf(S), key = sex + ids.join()
  if (!ids.length || key === warmed) return
  warmed = key
  const later = window.requestIdleCallback || (f => setTimeout(f, 300))
  later(() => { import('./ex3d-pool.js').then(m => m.warm(sex, ids)).catch(() => { warmed = '' }) })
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
