// @vitest-environment happy-dom
import React, { act } from 'react'
import { createRoot } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

globalThis.IS_REACT_ACT_ENVIRONMENT = true

const mocks = vi.hoisted(() => {
  const state = { S: {}, players: [], fail: false, sheets: [] }
  state.snapshot = () => ({ S: state.S, update: mut => { const next = structuredClone(state.S); mut(next); state.S = next } })
  return state
})
vi.mock('../store/useStore.js', () => {
  const useStore = selector => selector(mocks.snapshot())
  useStore.getState = mocks.snapshot
  return { useStore }
})
vi.mock('../store/useUI.js', () => ({ useUI: { getState: () => ({ openSheet: render => mocks.sheets.push(render) }) } }))
vi.mock('../lib/ex3d-pool.js', () => {
  const idle = []
  const make = () => {
    if (mocks.fail) throw new Error('no WebGL')
    const canvas = document.createElement('canvas')
    const slot = { canvas, lost: false, ready: null }
    const player = {
      running: true, calls: [], setInline(v) { this.inline = v }, resize() {},
      async load(id, sex) { Object.assign(this, { id, sex }); return true },
      play() { this.running = true }, pause() { this.running = false },
      select(m) { this.calls.push(['select', m]) }, compare(m, wrong) { this.calls.push(['compare', m, wrong]) },
    }
    canvas.addEventListener('webglcontextlost', () => { slot.lost = true; slot.onLost?.() })
    mocks.players.push(player)
    return Object.assign(slot, { player })
  }
  mocks.idle = idle
  return {
    library: { fetchAll: async () => {} },
    sharesOf: () => [],
    take: async () => idle.pop() ?? make(),
    give: slot => { slot.canvas.remove(); slot.onLost = null; if (!slot.lost) { slot.player.pause(); idle.push(slot) } },
  }
})
import Media from './Media.jsx'

const BENCH = { id: '0025', n: 'barbell bench press', gif: 'b.gif', img: 'b.jpg' }
const ONLY3D = { id: 't3d-belt-squat', n: 'belt squat' }
const OTHER = { id: 'no-clip', n: '3/4 sit-up', gif: 's.gif', img: 's.jpg' }

let host, root
beforeEach(() => {
  Object.assign(mocks, { S: { gifSize: 'full', exMedia: '3d', body: 'male' }, players: [], fail: false, sheets: [] })
  if (mocks.idle) mocks.idle.length = 0
  host = document.createElement('div')
  document.body.appendChild(host)
  root = createRoot(host)
})
afterEach(() => { act(() => root.unmount()); host.remove(); vi.restoreAllMocks() })

const show = el => act(async () => { root.render(el); await new Promise(r => setTimeout(r, 60)) })
const press = (el, from, to = from) => act(async () => {
  el.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, clientX: from[0], clientY: from[1] }))
  el.dispatchEvent(new MouseEvent('click', { bubbles: true, clientX: to[0], clientY: to[1] }))
})

describe('Media in 3D', () => {
  it('plays the clip of a mapped exercise on the body from the settings, and no GIF', async () => {
    mocks.S.body = 'female'
    await show(<Media ex={BENCH} minimizable />)
    expect(mocks.players).toHaveLength(1)
    expect(mocks.players[0]).toMatchObject({ id: 'barbell-bench-press', sex: 'female', running: true })
    expect(host.querySelector('img')).toBeNull()
  })

  it('shows the picture of the first frame until the body can move', async () => {
    act(() => root.render(<Media ex={BENCH} minimizable />))
    expect(host.querySelector('.ex3d-still').getAttribute('src')).toContain('barbell-bench-press-male-still.webp')
    await show(<Media ex={BENCH} minimizable />)
    expect(host.querySelector('.ex3d-still')).toBeNull()
  })

  it('goes to the next exercise with the same player', async () => {
    await show(<Media key="a" ex={BENCH} minimizable />)
    await show(<Media key="b" ex={{ ...BENCH, id: '0662' }} minimizable />)
    expect(mocks.players).toHaveLength(1)
    expect(mocks.players[0]).toMatchObject({ id: 'push-up', running: true })
    expect(host.querySelectorAll('canvas')).toHaveLength(1)
  })

  it('keeps the GIF for an exercise without a clip, and for everything when the setting is GIF', async () => {
    await show(<Media ex={OTHER} minimizable />)
    expect(host.querySelector('img').getAttribute('src')).toContain('s.gif')
    mocks.S = { ...mocks.S, exMedia: 'gif' }
    await show(<Media ex={BENCH} minimizable />)
    expect(host.querySelector('img').getAttribute('src')).toContain('b.gif')
    expect(mocks.players).toHaveLength(0)
  })

  it('falls back to the GIF when 3D cannot start', async () => {
    vi.spyOn(console, 'warn').mockImplementation(() => {})
    mocks.fail = true
    await show(<Media ex={BENCH} minimizable />)
    expect(host.querySelector('.is3d')).toBeNull()
    expect(host.querySelector('img').getAttribute('src')).toContain('b.gif')
  })

  it('starts again on a lost context, and gives up after a few', async () => {
    await show(<Media ex={BENCH} minimizable />)
    for (let i = 0; i < 3; i++) {
      expect(host.querySelector('canvas')).toBeTruthy()
      await act(async () => { host.querySelector('canvas').dispatchEvent(new Event('webglcontextlost')); await new Promise(r => setTimeout(r, 20)) })
    }
    expect(mocks.players).toHaveLength(3)
    expect(host.querySelector('img').getAttribute('src')).toContain('b.gif')
  })

  it('pauses on a tap but not at the end of a drag', async () => {
    await show(<Media ex={BENCH} minimizable />)
    const canvas = host.querySelector('canvas')
    await press(canvas, [100, 100], [160, 104])
    expect(mocks.players[0].running).toBe(true)
    await press(canvas, [100, 100])
    expect(mocks.players[0].running).toBe(false)
  })

  it('moves one of a superset, and the other when it is tapped', async () => {
    await show(<><Media ex={BENCH} compact minimizable /><Media ex={{ ...BENCH, id: '0662' }} compact minimizable /></>)
    expect(mocks.players.map(p => p.running)).toEqual([true, false])
    await press(host.querySelectorAll('canvas')[1], [5, 5])
    expect(mocks.players.map(p => p.running)).toEqual([false, true])
  })

  it('keeps the size toggle and lets go of the player on leaving', async () => {
    await show(<Media ex={BENCH} minimizable />)
    act(() => host.querySelector('.giftoggle').click())
    expect(mocks.S.gifSize).toBe('mini')
    await show(<Media ex={BENCH} minimizable />)
    expect(host.querySelector('.is3d.mini')).toBeTruthy()
    expect(mocks.players).toHaveLength(1)
    await show(null)
    expect(mocks.players[0].running).toBe(false)
    expect(mocks.idle).toHaveLength(1)
  })

  it('opens the full view, which selects muscles and compares mistakes', async () => {
    await show(<Media ex={BENCH} minimizable />)
    act(() => host.querySelector('.ex3d-open').click())
    await show(<><Media ex={BENCH} minimizable />{mocks.sheets[0](() => {})}</>)
    const [page, full] = mocks.players
    expect([page.running, full.running]).toEqual([false, true])
    const chip = label => [...host.querySelectorAll('.chip')].find(b => b.textContent === label)
    await vi.waitFor(() => expect(chip('Triceps')).toBeTruthy(), 5000)
    act(() => chip('Triceps').click())
    expect(full.calls.at(-1)).toEqual(['select', 3])
    act(() => chip('Elbows flare out').click())
    expect(full.calls).toContainEqual(['compare', { id: 'flare', region: 'elbows' }, true])
    act(() => [...host.querySelectorAll('.seg button')].find(b => b.textContent === 'Correct').click())
    expect(full.calls.at(-1)).toEqual(['compare', { id: 'flare', region: 'elbows' }, false])
  })
})

describe('an exercise that has nothing but its clip', () => {
  it('shows it even when the setting says GIF', async () => {
    mocks.S.exMedia = 'gif'
    await show(<Media ex={ONLY3D} id="m" />)
    expect(mocks.players).toHaveLength(1)
    expect(host.querySelector('canvas')).toBeTruthy()
  })
  it('leaves its picture where the player cannot run', async () => {
    mocks.fail = true
    vi.spyOn(console, 'warn').mockImplementation(() => {}); vi.spyOn(console, 'error').mockImplementation(() => {})
    await show(<Media ex={ONLY3D} id="m" />)
    expect(host.querySelector('canvas')).toBeNull()
    expect(host.querySelector('img').getAttribute('src')).toMatch(/pics\/belt-squat-male-still\.webp/)
    expect(host.querySelector('.gifhint')).toBeNull()
  })
  it('has no media at all without a clip', async () => {
    await show(<Media ex={{ id: 'c1', n: 'mine', custom: true }} id="m" />)
    expect(host.innerHTML).toBe('')
  })
})
