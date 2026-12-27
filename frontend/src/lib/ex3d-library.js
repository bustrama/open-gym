// Where the 3D player gets its files: the data branch, packed (ex3d-pack.js), each fetched once and
// kept on the device. It stands in for the player's own Library, with the same four methods.
import { unpack } from './ex3d-pack.js'
import { CLIPS } from './ex3d-data.js'
import { DETAILS, SHARED } from './ex3d-details.js'
import { EX3D_BASE, fileOf, filesOf } from './ex3d.js'
import { Asset } from '../vendor/ex3d-player/asset.ts'

// Files carry the hash of their content as ?v=, so what is kept never goes stale and a new
// version of the app downloads only what changed.
const CACHE = 'opengym-ex3d'

async function kept(url) {
  let cache = null
  try { cache = typeof caches === 'undefined' ? null : await caches.open(CACHE) } catch { /* private window, full disk */ }
  const hit = await cache?.match(url).catch(() => null)
  if (hit) return hit
  const res = await fetch(url)
  // Some servers answer with the app's own page for a file they do not have.
  if (!res.ok || res.headers?.get('content-type')?.includes('html')) throw new Error(`${res.status} for ${url}`)
  if (cache) {
    const copy = res.clone()
    // The older version of the same file goes when the new one comes.
    cache.delete(url, { ignoreSearch: true }).then(() => cache.put(url, copy)).catch(() => {})
  }
  return res
}

async function open(path, version) {
  const res = await kept(fileOf(path, version))
  const bytes = await new Response(res.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
  const { header, buffer } = unpack(bytes)
  return new Asset(header, buffer)
}

const MAX_CLIPS = 24   // a long workout; a clip is some 200 KB once unpacked

export function createLibrary() {
  const got = new Map()
  const once = (path, version) => {
    let file = got.get(path)
    if (!file) {
      file = open(path, version)
      // A failed download may be tried again.
      file.catch(() => got.delete(path))
      got.set(path, file)
      const old = [...got.keys()].filter(k => k.startsWith('clips/'))
      if (old.length > MAX_CLIPS) got.delete(old[0])
    }
    return file
  }
  const shared = path => once(path, SHARED[path])
  return {
    base: EX3D_BASE,
    clip: (id, sex) => once(`clips/${id}-${sex}`, CLIPS[id]),
    rig: name => shared(`rigs/${name}`),
    equipment: name => shared(`equipment/${name}`),
    skin: sex => fileOf(`skins/${sex}.jpg`, SHARED[`skins/${sex}.jpg`]),
    // Everything an exercise needs, side by side. Without this the clip has to arrive before
    // anyone knows which body and machine it wants.
    fetchAll(id, sex) {
      return Promise.all([once(`clips/${id}-${sex}`, CLIPS[id]), ...filesOf(DETAILS[id], sex).map(shared)])
    },
  }
}
