import { useState } from 'react'
import { imgSrc, gifSrc } from '../lib/exercises.js'
import { useStore } from '../store/useStore.js'
import { t, exerciseNameFor } from '../lib/i18n.js'
import { bodyOf, clipFor, picOf, shows3d, thumbOf } from '../lib/ex3d.js'
import Icon from './Icon.jsx'
import Media3D from './Media3D.jsx'

// Big autoplaying animation; tap toggles to the still frame. `compact` shrinks it (superset cards).
// Custom exercises have no media — the animation stays blank by design (issue #11).
// `minimizable` (workout view) adds a persistent minimize/expand control so the animation stops
// eating the screen; the chosen size is saved to settings and carries across exercises and
// future workouts (issue #12). Settings can also turn workout media off entirely
// (gifSize 'off') — then nothing renders here and the exercise card closes up, exactly like
// a custom exercise without media. Any other/legacy value behaves as 'full'.
// An exercise with a 3D clip shows that instead (Media3D.jsx), unless Settings says GIF or the
// clip cannot play here: then everything below is as it always was. The exercises that came with
// the 3D set (no `gif`) have only that.
export default function Media({ ex, id, compact, minimizable }) {
  const [playing, setPlaying] = useState(true)
  // 'gif' → the animation failed, the still is showing; 'all' → the still failed too. Media is
  // fetched from wherever the build points (a mount, a CDN): a dropped connection, an expired
  // session on a gated instance or a CDN hiccup used to leave the browser's broken-image glyph
  // on a white block. Now the still stands in for the animation, a neutral tile stands in for
  // both, and a tap tries again — no text, so nothing new to translate.
  const [failed, setFailed] = useState(null)
  const [no3d, setNo3d] = useState(false)
  const gifSize = useStore(s => s.S.gifSize)
  const in3d = useStore(s => shows3d(ex, s.S))
  const sex = useStore(s => bodyOf(s.S))
  const update = useStore(s => s.update)
  const clip3d = clipFor(ex)
  if (!ex.gif && !clip3d) return null
  if (minimizable && gifSize === 'off') return null
  const mini = minimizable && gifSize === 'mini'
  const toggleSize = e => { e.stopPropagation(); update(s => { s.gifSize = mini ? 'full' : 'mini' }) }
  const clip = in3d && !no3d && clip3d
  if (clip) return <Media3D {...{ ex, clip, id, compact, mini, minimizable, toggleSize }} onFail={() => setNo3d(true)} />
  // Without an animation of the plain set the picture of the clip is what is left, standing still.
  const showGif = !!ex.gif && playing && failed == null
  const onError = () => setFailed(showGif ? 'gif' : 'all')
  const onTap = () => {
    if (failed) { setFailed(null); setPlaying(true); return }
    setPlaying(p => !p)
  }
  return (
    <div className={'exmedia' + (compact ? ' compact' : '') + (mini ? ' mini' : '') + (failed === 'all' ? ' broken' : '')} id={id} onClick={onTap}>
      {failed === 'all'
        ? <div className="exmedia-x"><Icon name="dumbbell" /></div>
        : <img decoding="async" draggable={false} src={showGif ? gifSrc(ex) : ex.img ? imgSrc(ex) : picOf(clip3d, sex, 'still')} alt={exerciseNameFor(ex)} onError={onError} />}
      {minimizable && (
        <button className="giftoggle" onClick={toggleSize}>
          <Icon name={mini ? 'expand' : 'minimize'} />{mini ? t('Expand') : t('Minimize')}
        </button>
      )}
      {!mini && !failed && ex.gif && (
        <span className="gifhint">
          <Icon name={playing ? 'pause' : 'play'} />{playing ? t('tap to pause') : t('tap to play')}
        </span>
      )}
    </div>
  )
}

export function Thumb({ ex }) {
  const [broken, setBroken] = useState([])
  // Without the 3D picture (not downloaded yet, or no network) the plain one is still right.
  const first = useStore(s => thumbOf(ex, s.S, imgSrc)?.src)
  const pic = broken.includes(first) && ex.img ? imgSrc(ex) : first
  const is3d = useStore(s => !!thumbOf(ex, s.S, imgSrc)?.is3d) && pic === first
  if (!pic || broken.includes(pic)) return <div className="thumb thumb-x"><Icon name="dumbbell" /></div>
  return <img className={'thumb' + (is3d ? ' is3d' : '')} loading="lazy" decoding="async" draggable={false} src={pic} alt="" onError={() => setBroken([...broken, pic])} />
}
