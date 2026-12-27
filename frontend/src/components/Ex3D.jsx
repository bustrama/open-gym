import { useEffect, useRef, useState, useSyncExternalStore } from 'react'
import { picOf, stage } from '../lib/ex3d.js'
import Icon from './Icon.jsx'

// The player with three.js, fetched by the first 3D exercise on screen (or by prepare() before
// it). A failed download may be tried again.
let loading = null
const loadPool = () => loading ??= import('../lib/ex3d-pool.js').catch(e => { loading = null; throw e })

// A phone can take the graphics context away while the app is in the background. Starting again
// is normally enough; a device that keeps losing it gets the plain animation instead.
const MAX_LOST = 2

// The canvas with one exercise, over a picture of its first frame until it can move. It says what went wrong through `onFail` (no WebGL, no network,
// a damaged file) and leaves the fallback to its parent. `inline` is for a canvas in a page that
// scrolls: a finger moving sideways turns the body, up and down still scrolls the page.
export default function Ex3D({ clip, sex, running, inline, speed = 1, muscle = 0, mistake = null, wrong = true, onMuscle, onFail, label }) {
  const host = useRef(null)
  const player = useRef(null)
  const [ready, setReady] = useState(false)
  const [lost, setLost] = useState(0)
  const [noPic, setNoPic] = useState(false)
  const now = useRef({})
  now.current = { running, speed, muscle, mistake, wrong, onMuscle, onFail }

  useEffect(() => {
    let dead = false, pool = null, slot = null
    setReady(false)
    ;(async () => {
      try {
        pool = await loadPool()
        if (dead) return
        const files = pool.library.fetchAll(clip.id, sex)
        const got = await pool.take(sex)
        if (dead) { pool.give(got); return }
        slot = got
        const { canvas, player: p } = slot
        slot.onLost = () => lost < MAX_LOST ? setLost(lost + 1) : now.current.onFail?.()
        slot.onMuscle = hit => now.current.onMuscle?.(hit)
        canvas.setAttribute('aria-label', label || '')
        p.setInline(!!inline)
        canvas.style.opacity = 0
        host.current.append(canvas)
        await Promise.all([files, slot.ready])
        if (dead) return
        p.resize()
        if (!now.current.running) p.pause()
        if (!await p.load(clip.id, sex, clip.muscles.map(m => m[1])) || dead) return
        player.current = p
        apply(p, now.current)
        canvas.style.opacity = 1
        setReady(true)
      } catch (e) {
        if (dead) return
        console.warn('3D exercise failed, showing the animation', e)
        now.current.onFail?.()
      }
    })()
    return () => {
      dead = true
      player.current = null
      if (slot) pool.give(slot)
    }
  }, [clip.id, sex, inline, lost])

  useEffect(() => { const p = player.current; if (p) running ? p.play() : p.pause() }, [running])
  useEffect(() => { if (player.current) player.current.speed = speed }, [speed])
  useEffect(() => { if (ready) player.current?.select(muscle) }, [muscle, ready])
  useEffect(() => { if (ready) player.current?.compare(toForm(mistake), wrong) }, [mistake, wrong, ready])

  return (
    <div className="ex3d" ref={host} data-nodrag>
      {!ready && (noPic
        ? <div className="ex3d-wait"><Icon name="dumbbell" /></div>
        : <img className="ex3d-still" src={picOf(clip, sex, 'still')} alt="" draggable={false} onError={() => setNoPic(true)} />)}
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
