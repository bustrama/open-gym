"""openGym: exercises with a second person, who stands or kneels still and is drawn lighter, and the last few that were missing."""
from sets.u_new4 import *
from flow import Flow, Part
LIGHT = 0xD5DBE1; COARSE = .026
def second(b, spec, turn=0, at=(0, 0, 0)):
    """The skin of another figure in one pose, with fewer points: (vertices, normals, triangles)."""
    M = Flow(b, dict(base=spec['base'], keys=[{}, {}], times=HOLD, flow=False, modes=spec['modes']), 4).run()[0][0]; n = len(b.rig.rest); v = Part(b.rig, np.arange(n)).pose(M) @ rot_y(turn).T + V(*at) * (b.h / 1.82) * V(1, 0, 1) + V(0, at[1], 0)
    q = np.floor(v / COARSE).astype(int); _, k = np.unique(q, axis=0, return_inverse=True); k = k.ravel(); m = k.max() + 1; c = np.zeros((m, 3)); np.add.at(c, k, v); c /= np.bincount(k)[:, None]
    t = k[np.asarray(b.rig.tri).reshape(-1, 3)]; t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]; t = np.unique(np.sort(t, 1), axis=0, return_index=True)[1]; full = k[np.asarray(b.rig.tri).reshape(-1, 3)]; full = full[(full[:, 0] != full[:, 1]) & (full[:, 1] != full[:, 2]) & (full[:, 0] != full[:, 2])]; t = full[t]
    f = np.cross(c[t[:, 1]] - c[t[:, 0]], c[t[:, 2]] - c[t[:, 0]]); w = np.zeros_like(c); [np.add.at(w, t[:, j], f) for j in range(3)]; return c, w / np.maximum(np.linalg.norm(w, axis=1), 1e-9)[:, None], t
def rot_y(a): a = np.radians(a); return np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
def partner(base, turn=0, at=(0, 0, 0), **modes): return lambda g: g.mesh.add(*second(g.b, dict(base=base, modes=modes), turn, at), LIGHT)
# --- how the other person is placed. Hands are given in the axes of that person: out, up, forward
KNEE1 = {**HK, 'th': (-1, .1, 0), 'el': (.8, -.5, -.4)}; ONK = dict(root='fix', arm='ik', hand='w'); UPS = dict(hip=(0, .93, -.03), fw=.09, fo=8, fzR=.16, fzL=-.18, fpL=16, kn=(.15, 0, 1), th=(-1, .1, 0), el=(.7, -.6, -.4))
def kn_(lean, hL, hR, nod=8, **k): return {**KNEE1, 'lean': lean, 'hL': hL, 'hR': hR, 'nod': nod, **k}
def st_(lean, hL, hR, nod=8, **k): return {**UPS, 'lean': lean, 'hL': hL, 'hR': hR, 'nod': nod, **k}
QMV = 'supine-overhead-shoulder-flexion-test'; PMAT = lambda *p: both(matf(-1.05, 1.0), *p)
PRN = {**PRL, 'u': (.45, .9, .10), 'el': (1, .2, -.2), 'eb': 100, 'tw': 160, 'hf': 0, 'kb': 4, 'ha': 3}; PRNW = dict(root='rest', on=('pelvis', 'thigh', 'chest'), leg='fk', rig='palm')
# Prone: the head is at +z. Supine: the head is at -z.
ne('0016', 'c_legs', 'lying-leg-curl', 'Partner-Assisted Prone Hamstring Curl', 'h ca.4', [dict(kbR=4), dict(kbR=84)], 3.6, REP, PRN, gear=PMAT(partner(kn_(44, (.0, .44, .44), (.10, .52, .42)), 0, (.13, 0, -1.42), **ONK)), camera=(1, .24, .3), **PRNW)
def towel(g):
    a, c = np.asarray(V(-.06, 1.36, -1.02)) * V(1, 1, 1), None; [g.stretch(V(s * .09, 1.33 * g.S, -.62 * g.S), lambda i, k=k: g.grip(k, i), .05, 0xC9CED1) for s, k in SIDES_]
ne('0018', JA, 'dumbbell-standing-overhead-tricep-extension', 'Partner-Assisted Towel Triceps Extension', 'tr', [dict(eb=118), dict(eb=12)], 3.4, REP, {**STAND, 'u': (-.02, 1, .10), 'el': (.12, .3, 1), 'tw': 92, 'lean': 2}, rig='overhead', gear=both(towel, partner(st_(4, (.09, 1.33, .52), (.09, 1.33, .52), th=(0, 1, 0)), 0, (0, 0, -1.14), **ONK)), camera=(1, .18, .5))
SITB = dict(hip=(0, .105, 0), lean=-4, hf=128, kb=78, ha=6, ap=0, el=(1, -.25, .5), hd=HEAD['hd'])
ne('1259', QM, 'standing-wall-shoulder-opening-stretch', 'Partner-Assisted Behind-the-Head Chest Stretch', 'ch fd.7 bi.3', [dict(el=(1, -.2, .55)), dict(el=(1, -.1, -.25), bend=-6, nod=-4)], 5.6, SLOW, SITB, root='fix', leg='fk', lf='w', arm='ik' if False else None, rig='palm', gear=both(matf(-.5, .95), partner(st_(30, (.30, .88, .36), (.30, .88, .36), th=(0, .2, 1), fzR=.10, fzL=-.34), 0, (0, 0, -.62), **ONK)), camera=(1, .2, .6)); ALL[-1]['spec']['modes'].pop('arm')
ne('1716', QM, 'standing-wall-shoulder-opening-stretch', 'Partner-Assisted Seated Chest Stretch with a Stability Ball', 'ch fd.7 bi.3', [dict(el=(1, -.2, .45)), dict(el=(1, -.1, -.30), bend=-9, nod=-6, lean=-14)], 5.6, SLOW, {**SITB, 'lean': -10}, root='fix', leg='fk', lf='w', rig='palm', gear=both(matf(-.75, .95), lambda g: (lambda r: shapes.ball(g.mesh, [0, r, float(g.skin(('chest', 'waist'))[:, 2].min()) - r + .05], r, BALLC, 28))(.26 * g.S), partner(st_(36, (.30, .84, .52), (.30, .84, .52), th=(0, .2, 1), fw=.20, fo=14, fzR=.02, fzL=-.24), 0, (0, 0, -.84), **ONK)), camera=(1, .2, .6))
SUP = {**FLAT, 'u': (.34, -1, -.02), 'el': (1, 0, -.2), 'eb': 12, 'tw': 175}
def sup(app, name, m, keys, gear, base={}, cam=(1, .22, .5), sec=5.6, **kw): ne(app, QM, QMV, name, m, keys, sec, SLOW, {**SUP, **base}, **{**SLK, 'gear': PMAT(gear), 'camera': cam, **kw})
sup('1708', 'Partner-Assisted Lying Calf Stretch', 'ca h.7', [dict(hfR=146, kbR=4, apR=8), dict(hfR=150, kbR=3, apR=-20)], partner(st_(16, (.0, .98, .30), (.02, .82, .26)), 180, (.12, 0, 1.16), **ONK))
sup('1709', 'Partner-Assisted Lying Glute Stretch', 'g h.5', [dict(hfR=196, kbR=104, apR=10), dict(hfR=222, kbR=118, apR=10)], partner(kn_(30, (-.04, .56, .52), (.10, .44, .42)), 180, (.13, 0, .72), **ONK))
sup('1710', 'Partner-Assisted Lying Glute and Piriformis Stretch', 'g ab.5', [dict(hf=176, kb=92), dict(hf=202, kb=104)], partner(kn_(24, (.16, .50, .46), (.06, .44, .50)), 180, (0, 0, .92), **ONK), {'haL': 42, 'hrL': 66, 'kbL': 98, 'haR': 4, 'ap': 6})
ne('1712', QM, 'open-book-rotation', 'Partner-Assisted Side-Lying Adductor Stretch', 'ad h.4', [dict(haR=28), dict(haR=52)], 5.6, SLOW, {'shL': (-.05, 0, 0), 'pside': 90, 'hip': (0, .21, 0), 'hf': 2, 'kb': 3, 'haL': 0, 'ap': 24, 'uL': (.0, 1, .30), 'elL': (0, .2, 1), 'ebL': 110, 'twL': 90, 'uR': (.02, -.55, .85), 'elR': (1, 0, -.3), 'ebR': 70, 'twR': 90, 'tilt': -6}, root='fix', leg='fk', af='c', rig='palm', gear=both(lambda g: g.mat(-.55, .45, 2.1), partner(kn_(26, (.10, .62, .46), (.02, .50, .40)), 0, (.52, 0, -.55), **ONK)), camera=(.15, .26, 1))
def prq(app, name, m, a, b, pk): ne(app, QM, 'half-kneeling-hip-flexor-rock', name, m, [a, b], 5.6, SLOW, PRN, gear=PMAT(partner(pk, -90, (.86, 0, -.22), **ONK)), camera=(-1, .30, .35), **PRNW)
prq('1713', 'Partner-Assisted Prone Quad Stretch', 'q hf.6', dict(kbR=96), dict(kbR=128), kn_(40, (-.20, .44, .56), (.02, .34, .60))); prq('1714', 'Partner-Assisted Prone Rectus Femoris Stretch', 'q hf.9', dict(kbR=92, hfR=0), dict(kbR=112, hfR=-16), kn_(40, (.02, .40, .60), (-.26, .30, .60)))
vary('1758', 'sit-up', 'Partner-Assisted Sit-Up', gear=lambda g: (g.mat(-1.0, .8), partner(kn_(66, (.12, .13, .56), (.12, .13, .56), th=(0, .2, 1), nod=-10), 180, (0, 0, float(g.at('ankleL')[2]) / g.S + .60), **ONK)(g)))
def toss(g):
    n = g.n - 1; r = .13; q = V(0, .62, 1.62 * g.S); g_ = lambda i: g.mid(i); a, c = .40, .60
    def at_(i):
        t = (i % n) / n
        if a <= t <= c: s = 1 - abs((t - .5) / .1); A, B = g_(int(a * n)), g_(int(c * n)); p = A if t < .5 else B; return p + (q - p) * s + Y * .22 * np.sin(np.pi * s)
        return g_(i)
    g.move(2, 2 * r, 2 * r, 0x8C4A3A, lambda i: at_(i) - Y * r, lambda i: at_(i) + Y * r)
VS = dict(hip=(0, .110, 0), lean=-30, bend=14, hf=132, kb=78, ha=3, ap=0)
ne('0014', MC, 'bodyweight-russian-twist', 'Partner Russian Twist with a Medicine Ball', 'ob co.9 hf.5 fd.4', [dict(h=(-.03, -.04, .50), twist=0), dict(h=(-.04, -.26, .36), twist=42, look=-14), dict(h=(-.03, -.02, .52), twist=0), dict(h=(-.03, -.02, .52), twist=0), dict(h=(-.04, -.26, .36), twist=-42, look=14)], 4.6, [0, .20, .40, .60, .80], {**VS, 'th': (-.35, 1, 0), 'el': (.8, -.8, 0), 'nod': 4}, flow=True, root='fix', leg='fk', lf='w', arm='ik', af='c', rig='palm', gear=both(matp(-.6, 2.3), toss, partner({**VS, 'h': (-.03, .0, .48), 'th': (-.35, 1, 0), 'el': (.8, -.8, 0)}, 180, (0, 0, 1.72), root='fix', leg='fk', lf='w', arm='ik', af='c')), camera=(1, .24, .35))
vary('0833', 'bodyweight-donkey-calf-raise', 'Weighted Donkey Calf Raise', gear=lambda g: (get('bodyweight-donkey-calf-raise')['gear'](g), (lambda c: disc_on(g, c, lambda i: g.M[i][1][:, :3] @ -Z, .42, .045))(g.lay(lambda i: g.at('waist', i) + g.M[i][1][:, :3] @ V(0, -.02, -.12) * g.S, lambda i: g.M[i][1][:, :3] @ -Z, ('pelvis', 'waist', 'chest'), .15, .03, press=.004))))
# --- the last two
vary('0065', 'dumbbell-floor-press' if any(e['id'] == 'dumbbell-floor-press' for e in ALL) else 'barbell-floor-press', 'Barbell One-Arm Floor Press', 'ch tr.9 fd.7 co.5 fa.4', prop='bar-light', held='L'); q_ = ALL[-1]['spec']
q_['keys'] = [{(k + 'L' if k in PAIR else k): v for k, v in K.items()} for K in q_['keys']]; bs_ = q_['base']; [bs_.__setitem__(k + 'L', bs_.pop(k)) for k in list(bs_) if k in PAIR and k not in ('ha', 'hf', 'kb', 'ap', 'sh')]; bs_.update({'uR': (.55, -1, -.02), 'elR': (1, 0, -.2), 'ebR': 12, 'twR': 175, 'twL': 92}); [K.pop('twL', 0) for K in q_['keys']]
def hold_pass(t): e = .03; r = lambda q: min(1., max(0., q)); return r((t - .25 + e) / (2 * e)) if t < .5 else 1 - r((t - .75 + e) / (2 * e))
LGE = lambda s: {'fz' + s: .62, 'fp' + ('L' if s == 'R' else 'R'): 50, 'hip': (0, 0, .31), 'drop': .205, 'lean': 34, 'kn' + ('L' if s == 'R' else 'R'): (.06, -.35, 1), 'nod': -6}
def under_leg(s):      # both hands meet below the thigh of the leg in front
    x = .115 if s == 'R' else -.115; return dict(LGE(s), hL=(-(x + (-.01 if s == 'R' else .03)), .33, .42), hR=(x + (.03 if s == 'R' else -.01), .33, .42), thL=(-1, 0, .1), thR=(-1, 0, .1))
SD_ = dict(hL=(.25, .80, .03), hR=(.25, .80, .03), thL=(0, .1, 1), thR=(0, .1, 1))
ne('0536', 'b_lunge', 'walking-lunge', 'Kettlebell Lunge Pass-Through', 'q g.9 h.4 co.6 fa.4 fd.3', [SD_, under_leg('R'), under_leg('L')], 5.6, [(0, 0), (.03, 0), (.22, 1), (.28, 1), (.47, 0), (.53, 0), (.72, 2), (.78, 2), (.97, 0), (1, 0)], {**ON_, 'drop': .004, 'lean': 2, 'el': (.7, -.3, -.7)} if 'ON_' in globals() else {'fw': .058, 'fo': 5, 'kn': (.1, 0, 1), 'drop': .004, 'lean': 2, 'el': (.7, -.3, -.7)}, stepping=True, root='high', arm='ik', hand='w', soft=True, rig='grip', gear=bell_path(hold_pass), camera=(1, .22, .7))
