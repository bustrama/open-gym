import { useEffect, useRef, useState } from 'react'
import { useStore } from '../store/useStore.js'
import { useUI } from '../store/useUI.js'
import { t, exerciseNameFor } from '../lib/i18n.js'
import { bodyOf, loadDetails } from '../lib/ex3d.js'
import Ex3D, { useStage } from './Ex3D.jsx'
import Icon from './Icon.jsx'
import { Button, Segmented } from './ui.jsx'

// A drag that turned the body ends in a click as well. Only a still press is a tap.
const TAP_SLOP = 6

// The 3D version of the exercise tile (Media.jsx): same box, same tap, same size toggle.
export default function Media3D({ ex, clip, id, compact, mini, minimizable, toggleSize, onFail }) {
  const sex = useStore(s => bodyOf(s.S))
  const box = useRef(null)
  const down = useRef(null)
  const [playing, setPlaying] = useState(true)
  // Outside the workout screen the tile is in a sheet, on top of whatever moved behind it.
  const { running, claim } = useStage(box, playing, !minimizable)
  const onTap = e => {
    const d = down.current
    if (d && Math.hypot(e.clientX - d[0], e.clientY - d[1]) > TAP_SLOP) return
    if (running) setPlaying(false)
    else { setPlaying(true); claim() }
  }
  return (
    <div className={'exmedia is3d' + (compact ? ' compact' : '') + (mini ? ' mini' : '')} id={id} ref={box}
      onPointerDownCapture={e => { down.current = [e.clientX, e.clientY] }} onClick={onTap}>
      <Ex3D clip={clip} sex={sex} running={running} inline label={exerciseNameFor(ex)} onFail={onFail} />
      <button className="ex3d-open" aria-label={t('Full screen')} title={t('Full screen')}
        onClick={e => { e.stopPropagation(); ex3dSheet(ex, clip) }}><Icon name="expand" /></button>
      {minimizable && (
        <button className="giftoggle" onClick={toggleSize}>
          <Icon name={mini ? 'expand' : 'minimize'} />{mini ? t('Expand') : t('Minimize')}
        </button>
      )}
      {!mini && !compact && (
        <span className="gifhint"><Icon name={running ? 'pause' : 'play'} />{running ? t('tap to pause') : t('tap to play')}</span>
      )}
    </div>
  )
}

export const ex3dSheet = (ex, clip) => useUI.getState().openSheet(close => <Ex3DSheet ex={ex} clip={clip} close={close} />)

function Ex3DSheet({ ex, clip, close }) {
  const sex = useStore(s => bodyOf(s.S))
  const box = useRef(null)
  const [playing, setPlaying] = useState(true)
  const [speed, setSpeed] = useState(1)
  const [muscle, setMuscle] = useState(0)
  const [mistake, setMistake] = useState(null)
  const [wrong, setWrong] = useState(true)
  const { running } = useStage(box, playing, true)
  const [{ muscles, mistakes }, setDetail] = useState({ muscles: [], mistakes: [] })
  useEffect(() => { loadDetails().then(m => setDetail(m.DETAILS[clip.id]), () => {}) }, [clip.id])
  const pickMuscle = i => { setMistake(null); setMuscle(muscle === i ? 0 : i) }
  const pickMistake = m => { setMuscle(0); setWrong(true); setMistake(mistake === m ? null : m) }
  return <>
    <h3 className="capitalize">{exerciseNameFor(ex)}</h3>
    <div className="exmedia is3d big" ref={box}>
      <Ex3D clip={clip} sex={sex} running={running} speed={speed} muscle={muscle} mistake={mistake} wrong={wrong}
        label={exerciseNameFor(ex)} onMuscle={i => pickMuscle(i)} onFail={close} />
    </div>
    <div className="row" style={{ gap: 10, marginBottom: 12 }}>
      <Button size="sm" icon={playing ? 'pause' : 'play'} onClick={() => setPlaying(!playing)}>{playing ? t('Pause') : t('Play')}</Button>
      <Segmented className="seg-inline" value={speed} onChange={setSpeed}
        options={[{ value: 0.25, label: '¼×' }, { value: 0.5, label: '½×' }, { value: 1, label: '1×' }]} />
    </div>
    <div className="small dim" style={{ marginBottom: 4 }}>{t('Drag to turn. Tap a muscle to show only that one.')}</div>
    <div className="chips">
      {muscles.map(([name], i) => (
        <button key={name} className={'chip' + (muscle === i + 1 ? ' on' : '')} aria-pressed={muscle === i + 1} onClick={() => pickMuscle(i + 1)}>{t(name)}</button>
      ))}
    </div>
    <div className="row between" style={{ gap: 10, margin: '10px 0 4px', minHeight: 32 }}>
      <span className="small dim">{t('Common mistakes')}</span>
      {mistake && <Segmented className="seg-inline" value={wrong} onChange={setWrong}
        options={[{ value: true, label: t('Wrong') }, { value: false, label: t('Correct') }]} />}
    </div>
    <div className="chips ex3d-mistakes">
      {mistakes.map(m => (
        <button key={m[0]} className={'chip' + (mistake === m ? ' on' : '')} aria-pressed={mistake === m} onClick={() => pickMistake(m)}>{m[2]}</button>
      ))}
    </div>
  </>
}
