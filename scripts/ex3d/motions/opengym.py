"""Exercises of openGym as variations of one that the library has."""
from lib import *
from flow import mirror
import mistakes, shapes
from body import V, X, Y, Z, unit
import numpy as np

LIKE = {}
TURN = np.array([[0, 0, 1], [0, 1, 0], [-1., 0, 0]])
HELD['bar-side'] = G('bar', TURN)       # a long bar held in the middle by one hand
HELD['kettlebell-side'] = K((0, -1, 0))
_of = mistakes.of
def of_(e):
    """The common mistakes go by the name of an exercise, so a variation asks for those of the exercise it comes from."""
    o = LIKE.get(e['id']); return _of({**e, 'id': o[0], 'set': o[1]} if o else e)
mistakes.of = of_

get = lambda id: next(e for e in ALL if e['id'] == id)
def vary(app, old, name, muscle=None, keys=None, base=None, like=None, **kw):
    """The exercise `old` with something else about it, for the exercises `app` of the app's catalogue ('0123 0456').
    keys: a list, or a dict that goes into every pose, or f(poses). base: goes into what all poses share. A mode that is None goes away. like: the exercise with the right common mistakes."""
    o = get(old); s = o['spec']; K = [dict(k) for k in s['keys']]
    if callable(keys): K = keys(K)
    elif isinstance(keys, dict): K = [{**k, **keys} for k in K]
    elif keys is not None: K = keys
    drop = lambda d: {k: v for k, v in d.items() if v is not None}
    a = {**{k: o[k] for k in ('seconds', 'rig', 'camera', 'prop', 'held', 'gear', 'bar')}, 'times': s['times'], 'flow': s['flow'], **s['modes'], **kw}
    m = {k: v for k, v in a.items() if v is not None or k in ('prop', 'held', 'gear', 'rig')}
    ex(name, muscle or 'q', K, base=drop({**s['base'], **(base or {})}), **m)
    e = ALL[-1]; e['app'] = app.split(); e['set'] = o['set']; assert sum(q['id'] == e['id'] for q in ALL) == 1, e['id']
    if not muscle: e['muscles'] = o['muscles']
    l = get(like) if like else o; LIKE[e['id']] = LIKE.get(l['id'], (l['id'], l['set'])); return e
def new(app, set_, name, muscle, keys, *a, like=None, **kw):
    """An exercise of its own, written as in lib.ex."""
    ex(name, muscle, keys, *a, **kw); e = ALL[-1]; e['app'] = app.split(); e['set'] = set_
    if like: l = get(like); LIKE[e['id']] = LIKE.get(l['id'], (l['id'], l['set']))
    return e
at = lambda i, **d: (lambda K: [{**k, **d} if j == i else k for j, k in enumerate(K)])       # one pose changes
def poses(*ds): return lambda K: [{**k, **d} for k, d in zip(K, ds)]                          # each pose changes
def alternating(K, a=0, b=1):
    """Rest, then one side, then the other: for times=ALT."""
    r, w = K[a], K[b]; side = lambda k, s: {q + s if q in PAIR else q: v for q, v in k.items()}
    one = {**{q: v for q, v in r.items() if q not in PAIR}, **side(r, 'L'), **side(w, 'R')}; two = {**{q: v for q, v in r.items() if q not in PAIR}, **side(r, 'R'), **side(w, 'L')}
    return [r, one, two]
PAIR = {'u', 'el', 'eb', 'tw', 'h', 'th', 'wr', 'ha', 'hf', 'kb', 'ap', 'sh', 'hd'}

# --- equipment
UPW = V(0, 1, 0)
GREY, BLACK, BALLC = 0xBAC1C2, 0x1F2328, 0x5B7FA6
def bosu(g, x=0, z=0, h=.21, r=.32, up=True):
    """Half a ball on the floor: the dome up, or its flat side."""
    S = g.S; t = np.linspace(0, np.pi / 2, 9); dome = [(h * S * (1 - np.cos(a)) + .03, r * S * np.sin(a)) for a in t][1:]
    if up: shapes.lathe(g.mesh, V(x, 0, z), UPW, [(0, 0), (0, (r + .02) * S), (.03, (r + .02) * S)] + [(.03 + h * S - (y - .03), q) for y, q in dome[::-1]] + [(.03 + h * S, 0)], BALLC)
    else: shapes.lathe(g.mesh, V(x, 0, z), UPW, [(0, 0)] + [(y - .03, q) for y, q in dome] + [(h * S, (r + .02) * S), (h * S + .03, (r + .02) * S), (h * S + .03, 0)], BALLC)
def ball_under(g, names, n=(0, 1, 0), r=.30, slide=0., centre=None):
    """A gym ball that the skin of `names` presses into a little. n: from the ball to the body."""
    n = unit(V(*n)); r = r * g.S; p = g.skin(names); c = p.mean(0) if centre is None else np.asarray(centre, float); t = np.cross(X, n); c = c + t * slide; q = p[np.linalg.norm((p - c) - np.outer((p - c) @ n, n), axis=1) < r * .6]; d = (q @ n).min() + .035; o = c + n * (d - r - c @ n); o[1] = max(o[1], r); shapes.ball(g.mesh, o, r, BALLC, 28); return o
def bench_at(g, x0, x1, y, z, wide=.30, along='x'):
    """A plain flat bench with its top at y, from x0 to x1 (or z0 to z1 with along='z' and z as the middle of x)."""
    m, l = (x0 + x1) / 2, x1 - x0
    if along == 'x':
        g.slab([m, y, z], UPW, (l, wide, .08)); g.beam([x0 + .15, y - .10, z], [x1 - .15, y - .10, z], .05)
        for x in (x0 + .18, x1 - .18): g.beam([x, .03, z], [x, y - .06, z], .05); g.box([x, .02, z], [.05, .04, .42])
    else:
        g.slab([z, y, m], UPW, (wide, l, .08)); g.beam([z, y - .10, x0 + .15], [z, y - .10, x1 - .15], .05)
        for q in (x0 + .18, x1 - .18): g.beam([z, .03, q], [z, y - .06, q], .05); g.box([z, .02, q], [.42, .04, .05])
def sat_on(g):
    """Height and place of what the pelvis sits on at the lowest pose."""
    from flow import skin_part
    i = int(np.argmin([w['hips'][1] for w in g.W])); q = skin_part(g.b, ('pelvis', 'thigh'), 2).pose(g.M[i]); m = q[:, 2] < g.W[i]['hips'][2] + .03; return q[m, 1].min() - .002, g.W[i]['hips'][2]
def bench_behind(g): y, z = sat_on(g); bench_at(g, -.60, .60, y, z - .08)
def wall_at(g, z, wide=1.6, h=2.3): g.box([0, h / 2, z + (.03 if z > 0 else -.03)], [wide, h, .06], 0xDDE3E6, .01)
def both(*fs):
    def run(g):
        for f in fs: f(g)
    return run
def tag(app, set_, like=None, id=None, muscle=None, name=None):
    """The last exercise was made with a helper of the set: which exercises of the app it is for."""
    e = ALL[-1]; e['app'] = app.split(); e['set'] = set_
    if name: e['name'], e['id'] = name, slug(name)
    if like: l = get(like); LIKE[e['id']] = LIKE.get(l['id'], (l['id'], l['set']))
    assert sum(q['id'] == e['id'] for q in ALL) == 1, e['id']; return e
def smith_for(k=None): from sets.a_squat import smith; return lambda g: smith(g, k)
def disc_on(g, c, n, d=.36, t=.035, color=0x2B2F36):
    """A weight plate that goes where c(i) says, facing n(i)."""
    n0 = n if callable(n) else (lambda i: n); g.move(0, d, d, color, lambda i: c(i) - unit(np.asarray(n0(i), float)) * t / 2, lambda i: c(i) + unit(np.asarray(n0(i), float)) * t / 2)
def on_chest(g, y=.30, z=.17): return lambda i: g.at('waist', i) + g.M[i][1][:, :3] @ V(0, y, z) * g.S
def chest_way(g): return lambda i: g.M[i][1][:, :3] @ Z
def ball_low(g, names, r=.29, dz=0., press=.03, z=None):
    """A gym ball on the floor under `names`: as high as it is, its middle under the middle of that skin."""
    p = g.skin(names); z0 = p[:, 2].mean() + dz if z is None else z; r_ = r * g.S; q = p[(abs(p[:, 0]) < r_ * .5) & (abs(p[:, 2] - z0) < r_ * .9)]; R = r_
    # The largest ball on the floor that the body does not go into by more than `press`.
    for R in np.arange(r_ * 1.25, .12, -.005):
        d = np.linalg.norm(q - V(0, R, z0), axis=1)
        if d.min() > R - press: break
    shapes.ball(g.mesh, [0, R, z0], R, BALLC, 28); return V(0, R, z0)
