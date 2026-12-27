// The files in public/ex3d, smaller: scripts/build-ex3d.mjs packs them and the app unpacks them.
// The library's own files are plain float32 and uint16 arrays, which hardly compress. Here every
// number becomes 16 bits within the range its column really uses (0.03 mm for a body), is stored
// as the step from the one before where that helps, and its two bytes lie apart; then gzip. A
// clip is a fifth of its size that way, a body half. gzip is part of the file, not of the server's
// answer, so it works the same from nginx, a CDN and inside the phone app.
//
// File: gzip of [uint32 length of the header][header JSON][sections]. The header is the one of the
// original plus `$pack`: name → [type, stride, delta, ranges]. unpack() gives back the original
// layout, so the player reads it as if nothing had happened.

const BYTES = { f32: 4, u16: 2, u8: 1 }

const split = u16 => {
  const out = new Uint8Array(u16.length * 2)
  for (let i = 0; i < u16.length; i++) { out[i] = u16[i] & 255; out[u16.length + i] = u16[i] >> 8 }
  return out
}
// Signed steps as small unsigned numbers: 0, -1, 1, -2, … become 0, 1, 2, 3, …
const steps = (a, by) => a.map((v, i) => { const s = (v - (i >= by ? a[i - by] : 0)) << 16 >> 16; return (s << 1) ^ (s >> 15) })

function toU16(f, stride) {
  const out = new Uint16Array(f.length), ranges = []
  for (let c = 0; c < stride; c++) {
    let lo = Infinity, hi = -Infinity
    for (let i = c; i < f.length; i += stride) { lo = Math.min(lo, f[i]); hi = Math.max(hi, f[i]) }
    const step = (hi - lo) / 65535
    for (let i = c; i < f.length; i += stride) out[i] = step ? Math.round((f[i] - lo) / step) : 0
    ranges.push(lo, step)
  }
  return [out, ranges]
}

// sections: { name: { type, data (typed array), stride, tries } }. `size` measures a candidate
// (gzip, handed in by the build script); the smallest way to store a section wins. `bits` keeps
// fewer than 16 where nobody can see the difference.
export function pack(header, sections, size) {
  const spec = {}, parts = []
  for (const [name, { type, data, stride = 1, tries = [0, 1], bits = 16 }] of Object.entries(sections)) {
    if (type === 'u8') { spec[name] = ['u8', 1, 0]; parts.push(new Uint8Array(data)); continue }
    const [u16, ranges] = type === 'f32' ? toU16(data, stride) : [new Uint16Array(data), null]
    if (bits < 16) for (let i = 0, unit = 1 << 16 - bits; i < u16.length; i++) u16[i] = Math.min(65536 - unit, Math.round(u16[i] / unit) * unit)
    let best = null
    for (const by of tries) {
      const bytes = split(by ? steps(u16, by) : u16), n = size(bytes)
      if (!best || n < best.n) best = { n, by, bytes }
    }
    spec[name] = ranges ? [type, stride, best.by, ranges] : [type, 1, best.by]
    parts.push(best.bytes)
  }
  const { layout, ...rest } = header
  const head = new TextEncoder().encode(JSON.stringify({ ...rest, $size: Object.fromEntries(Object.entries(sections).map(([k, s]) => [k, s.data.length])), $pack: spec }))
  const out = new Uint8Array(4 + head.length + parts.reduce((n, p) => n + p.length, 0))
  new DataView(out.buffer).setUint32(0, head.length, true)
  out.set(head, 4)
  let at = 4 + head.length
  for (const p of parts) { out.set(p, at); at += p.length }
  return out
}

// bytes: the file after gunzip → { header, buffer } as in the original, `layout` included.
export function unpack(bytes) {
  const view = new DataView(bytes)
  const headLength = view.getUint32(0, true)
  if (!headLength || 4 + headLength > bytes.byteLength) throw new Error('Not a packed 3D file')
  const { $size, $pack, ...header } = JSON.parse(new TextDecoder().decode(new Uint8Array(bytes, 4, headLength)))
  const layout = {}
  let total = 0
  for (const [name, [type]] of Object.entries($pack)) {
    layout[name] = [total, $size[name] * BYTES[type]]
    total += Math.ceil(layout[name][1] / 4) * 4
  }
  const buffer = new ArrayBuffer(total)
  let at = 4 + headLength
  for (const [name, [type, stride, by, ranges]] of Object.entries($pack)) {
    const n = $size[name], start = layout[name][0]
    if (at + n * (type === 'u8' ? 1 : 2) > bytes.byteLength) throw new Error(`Damaged section "${name}"`)
    if (type === 'u8') { new Uint8Array(buffer, start, n).set(new Uint8Array(bytes, at, n)); at += n; continue }
    const low = new Uint8Array(bytes, at, n), high = new Uint8Array(bytes, at + n, n)
    at += 2 * n
    const u16 = type === 'u16' ? new Uint16Array(buffer, start, n) : new Uint16Array(n)
    for (let i = 0; i < n; i++) {
      const v = low[i] | high[i] << 8
      u16[i] = by ? ((v >> 1) ^ -(v & 1)) + (i >= by ? u16[i - by] : 0) : v
    }
    if (type === 'u16') continue
    const out = new Float32Array(buffer, start, n)
    for (let c = 0; c < stride; c++) {
      const lo = ranges[2 * c], step = ranges[2 * c + 1]
      for (let i = c; i < n; i += stride) out[i] = lo + u16[i] * step
    }
  }
  return { header: { ...header, layout }, buffer }
}
