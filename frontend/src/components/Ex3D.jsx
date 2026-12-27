import { useEffect, useRef, useState, useSyncExternalStore } from 'react'
import { EX3D_BASE, stage } from '../lib/ex3d.js'
import Icon from './Icon.jsx'

// The player with three.js, and the bodies and machines that clips share: fetched once, by the
// first 3D exercise on screen. A failed download may be tried again.
let loading = null
const loadPlayer = () => loading ??= import('../vendor/ex3d-player/index.ts')
  .then(m => ({ ExercisePlayer: m.ExercisePlayer, library: new m.Library(EX3D_BASE) }))
  .catch(e => { loading = null; throw e })

// A phone can take the graphics context away while the app is in the background. Starting again
// is normally enough; a device that keeps losing it gets the plain animation instead.
const MAX_LOST = 2

// The canvas with one exercise. It says what went wrong through `onFail` (no WebGL, no network,
// a damaged file) and leaves the fallback to its parent. `inline` is for a canvas in a page that
// scrolls: a finger moving sideways turns the body, up and down still scrolls the page.
export default function Ex3D({ clip, sex, running, inline, speed = 1, muscle = 0, mistake = null, wrong = true, onMuscle, onFail, label }) {
  const host = useRef(null)
  const player = useRef(null)
  const [ready, setReady] = useState(false)
  const [lost, setLost] = useState(0)
  const now = useRef({})
  now.current = { running, speed, muscle, mistake, wrong, onMuscle, onFail }

  useEffect(() => {
    let dead = false
    // Made here and not in JSX: a context belongs to its canvas for good, so every start
    // (StrictMode, a lost context, another body) needs a new one.
    const canvas = document.createElement('canvas')
    canvas.setAttribute('role', 'img')
    canvas.setAttribute('aria-label', label || '')
    host.current.append(canvas)
    const onLost = () => {
      if (dead) return
      if (lost < MAX_LOST) setLost(lost + 1)
      else now.current.onFail?.()
    }
    canvas.addEventListener('webglcontextlost', onLost)
    setReady(false)
    ;(async () => {
      try {
        const { ExercisePlayer, library } = await loadPlayer()
        if (dead) return
        const p = new ExercisePlayer(canvas, { data: EX3D_BASE, library, inline, onMuscle: hit => now.current.onMuscle?.(hit) })
        player.current = p
        if (!now.current.running) p.pause()
        if (!await p.load(clip.id, sex, clip.muscles.map(m => m[1])) || dead) return
        apply(p, now.current)
        setReady(true)
      } catch (e) {
        if (dead) return
        console.warn('3D exercise failed, showing the animation', e)
        now.current.onFail?.()
      }
    })()
    return () => {
      dead = true
      player.current?.dispose()
      player.current = null
      canvas.remove()
    }
  }, [clip.id, sex, inline, lost])

  useEffect(() => { const p = player.current; if (p) running ? p.play() : p.pause() }, [running])
  useEffect(() => { if (player.current) player.current.speed = speed }, [speed])
  useEffect(() => { if (ready) player.current?.select(muscle) }, [muscle, ready])
  useEffect(() => { if (ready) player.current?.compare(toForm(mistake), wrong) }, [mistake, wrong, ready])

  return (
    <div className="ex3d" ref={host} data-nodrag>
      {!ready && <div className="ex3d-wait"><Icon name="dumbbell" /></div>}
    </div>
  )
}

const toForm = m => m && { id: m[0], region: m[1] }
function apply(p, { running, speed }) {
  p.speed = speed
  running ? p.play() : p.pause()
}

// Whether this demonstration is the one that moves: it wants to, it is on screen, and nobody
// else has the stage. `over` takes the stage on arrival (a sheet lies over the page behind it).
export function useStage(ref, wants, over) {
  const key = useRef(null)
  key.current ??= {}
  const [seen, setSeen] = useState(true)
  useEffect(() => {
    if (typeof IntersectionObserver === 'undefined' || !ref.current) return
    const io = new IntersectionObserver(([e]) => setSeen(e.isIntersecting))
    io.observe(ref.current)
    return () => io.disconnect()
  }, [ref])
  const want = wants && seen
  useEffect(() => {
    if (!want) return
    if (over) stage.claim(key.current)
    else stage.join(key.current)
    return () => stage.leave(key.current)
  }, [want, over])
  const holds = useSyncExternalStore(stage.subscribe, () => stage.holder() === key.current)
  return { running: want && holds, claim: () => stage.claim(key.current) }
}
