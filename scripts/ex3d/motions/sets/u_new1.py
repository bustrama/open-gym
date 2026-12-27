"""openGym: movements that the library has nothing close to. Part one: trunk and arms."""
from opengym import *
import shapes
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP
from sets.a_squat import smith, UP_, SIDES_
from sets.h_press import SPLIT, REST, STAND, SITP, PB, under
from sets.i_raise import SW, SEATB, bench_seat, R1, one_arm, steer
from sets.g_push import plank
from sets.k_rows import KN, KNEEL, ropeh, ptower, tbar, OV, UN
from sets.l_pulls import rack, neutral_rack, H, LOW, UPP, LEGSP, CHIN, NEUT
from sets.m_core import matf, ROPEHEAD, rack as _r, L_
from sets.n_power import seq, sq, AIR, PL, LOWP, BU, BK, KR, DS, OA, onearm, IN
from sets.u_arms import c, BI, HM, IN2, U, LEANB, ballsit, BALLS, two_, DB1, straight, FT
from sets.u_bench import BALLB, ball_back
from sets.u_rows import under_bar
def ne(app, set_, like, name, m, keys, sec=3.4, times=REP, base=None, **kw): return new(app, set_, name, m, keys, sec, times, base or {}, like=like, **{'camera': (1, .22, .6), **kw})
def spec(**kw): ALL[-1]['spec'].update(kw)
def based(**kw): b = ALL[-1]['spec']['base']; b.update(kw); [b.pop(k) for k in [k for k, v in b.items() if v is None]]
MC, NP, QM, JA, LP, GP_ = 'm_core', 'n_power', 'q_mobility', 'j_arms', 'l_pulls', 'g_push'
TWT = [(0, 0), (.06, 0), (.46, 1), (.56, 1), (.96, 0), (1, 0)]
# --- the trunk with a bar on the back
BB = dict(prop='bar', arm='bar', barf='back', rig='grip', camera=(.6, .24, 1)); WB = {**back_bar(gw=.26), 'el': (.6, -1, -.6)}
ne('0094', MC, 'selectorized-torso-rotation-machine', 'Barbell Seated Twist', 'ob co.7 lb.3', [dict(twist=42, look=-14), dict(twist=-42, look=14)], 3.8, TWT, {**SEATB, 'fw': .14, 'lean': 0, **WB}, root='fix', gear=bench_seat, **BB)
ne('0112', MC, 'selectorized-torso-rotation-machine', 'Barbell Standing Twist', 'ob co.7 lb.3', [dict(twist=44, pturn=8, look=-16), dict(twist=-44, pturn=-8, look=16)], 3.6, TWT, {**SW, 'fw': .16, 'fo': 14, 'kn': (.2, 0, 1), 'drop': .012, 'lean': 0, **WB}, **BB)
ne('0096', MC, 'dumbbell-side-bend', 'Barbell Side Bend with the Bar on the Back', 'ob co.6 lb.4', [dict(side=0), dict(side=-27, pside=-4)], 3.4, REP, {**SW, 'fw': .10, 'lean': 0, **back_bar(gw=.40), 'el': (.2, -1, -.4)}, **{**BB, 'root': 'balx', 'camera': (.3, .22, 1)})
# --- cables for the trunk
JH = dict(u=(.10, -.62, .92), el=(.7, -1, .1), eb=128, tw=96)
ne('0174', MC, 'kneeling-cable-crunch', 'Cable Judo Flip', 'co ob.8 la.3', [dict(lean=2, bend=0, twist=8), dict(lean=38, bend=46, twist=-22, nod=8)], 3.4, REP, {**SPLIT, 'drop': .03, **JH}, af='c', root='high', rig='grip', gear=lambda g: (lambda p: (g.cable(p, lambda i: g.mid(i) + unit(p - g.mid(i)) * .12), [g.rod(lambda i, k=k: g.grip(k, i), lambda i: g.mid(i) + unit(p - g.mid(i)) * .12, .0135, 0x4A4F57) for k in 'LR']))(g.tower(-.95, 1.9)))
LBALL = {**BALLB(0), 'fw': .15, 'fz': .10}
def one_side(x, y, z): return lambda g: (lambda p: (g.cable(p, lambda i: g.mid(i) + unit(p - g.mid(i)) * .08), g.rod(lambda i: g.mid(i) + unit(p - g.mid(i)) * .09, lambda i: g.mid(i) - unit(p - g.mid(i)) * .09, .0135, 0x4A4F57)))(g.side_tower(x, y, z))
ne('0211', MC, 'cable-wood-chopper', 'Cable Russian Twist on Stability Ball', 'ob co.9 fd.3 g.3', [dict(twist=0), dict(twist=52)], 3.4, REP, {**LBALL, 'h': (-.150, .0, .58), 'th': (0, 1, 0), 'el': (.8, -.6, -.3)}, root='fix', arm='ik', af='c', rig='grip', gear=both(ball_back, one_side(1.2, 1.9, -1.0)), camera=(.8, .3, .8))
ne('0221', MC, 'cable-side-bend', 'Cable Side Bend Crunch on Bosu Ball', 'ob co.8', [dict(side=12), dict(side=-20)], 3.2, REP, {'hip': (0, .34, -.10), 'lean': -30, 'bend': 16, 'hf': 118, 'kb': 86, 'ha': 8, 'ap': 10, 'nod': 8, 'uL': (.30, -.80, .55), 'elL': (1, -.6, -.2), 'ebL': 132, 'twL': 92, 'uR': (.22, -.9, .4), 'elR': (1, 0, -.4), 'ebR': 60, 'twR': 150}, root='fix', leg='fk', lf='w', af='c', rig='grip', gear=lambda g: (bosu(g, 0, float(g.at('hips')[2])), (lambda p: g.cable(p, g.d_handle('L', p)))(g.side_tower(-1.0, .20, -.45))), camera=(-.4, .24, 1))
# --- on a bar
PB_ = dict(arm='bar', barf='sh', root='pin', at='hands', leg='fk', rig='grip', camera=(.8, .10, 1))
def hb(app, like, name, m, keys, sec=3.4, times=REP, base={}, set_=LP, **kw): return ne(app, set_, like, name, m, keys, sec, times, {**LEGSP, 'pin': (0, H, 0), 'gw': .165, 'th': OV, 'el': (1, -.7, -.1), **base}, **{**PB_, 'gear': rack, **kw})
hb('0467', 'chin-ups', 'Gorilla Chin-Up', 'la bi.9 co.8 hf.6 ub.7', [{**LOW, 'hf': 0, 'kb': 30}, {**UPP, 'hf': 122, 'kb': 126, 'bend': 26, 'lean': -30, 'nod': -4}], base={**CHIN, 'hf': None, 'kb': None}); based()
tt = lambda s: dict(hf=128, kb=5, bend=22, lean=-52, bar=(.56, .36), nod=8, pturn=s * 24, twist=-s * 20, side=s * 12)
hb('0476', 'toes-to-bar', 'Hanging Straight-Leg Twisting Hip Raise', 'ob co hf.8 la.3 fa.4', [tt(1), tt(-1)], 3.0, TWT, dict(hf=None, kb=None, ha=2, ap=26), set_=MC); based()
BP = dict(bar=(.52, .30), lean=-89, hf=2, nod=6)
hb('3296', 'l-sit-pull-up', 'Front Lever', 'la co.9 rd.6 tr.5 ub.6 fa.4', [BP, dict(BP, lean=-87)], 4.0, HOLD, {**{k: v for k, v in NEUT.items() if k != 'gear'}, 'hf': None, 'kb': 3, 'ha': 1.5, 'ap': 34}, gear=neutral_rack, camera=(1, .14, .5)); based()
hb('3295', 'l-sit-pull-up', 'Front Lever Pull-Up', 'la co.9 ub.9 rd.7 bi.7 fa.5', [BP, dict(bar=(.17, .26), lean=-88, hf=0, nod=8, el=(.5, -1, .1))], 3.6, REP, {**{k: v for k, v in NEUT.items() if k != 'gear'}, 'hf': None, 'kb': 4, 'ha': 1.5, 'ap': 34}, gear=neutral_rack, camera=(1, .14, .5)); based()
hb('3297', 'l-sit-pull-up', 'Back Lever', 'la co.8 ch.6 bi.5 fd.6 ub.4', [dict(bar=(.52, -.24), lean=90, hf=0, nod=-10), dict(bar=(.52, -.24), lean=92, hf=0, nod=-10)], 4.0, HOLD, {'hf': None, 'kb': 3, 'ha': 1.5, 'ap': 34, 'el': (1, .3, 0), 'th': OV}, camera=(1, .14, .5)); based()
# --- on the hands, the feet in the air
def plan(app, name, y, z, lean, h, legs, m='fd co.9 tr.5 tp.5 ch.5 ub.4', keys=None, sec=4.0, times=HOLD, **kw): k = dict(pin=(0, y, z), lean=lean, **legs); return ne(app, MC, 'hand-plank', name, m, keys or [k, {**k, 'lean': lean + 1.2}], sec, times, {'h': h, 'el': (.6, .4, -.7), 'nod': -10, 'hy': -18}, root='pin', at='shoulders', leg='fk', arm='flat', camera=(1, .2, .6), **kw)
STR = dict(hf=-2, kb=3, ap=34)
plan('3298', 'Straddle Planche', .53, .22, 92, (.19, 0, 0), dict(STR, ha=38)); plan('3299', 'Full Planche', .53, .24, 92, (.19, 0, 0), dict(STR, ha=1.5)); plan('3301', 'Frog Planche', .53, .20, 98, (.19, 0, 0), dict(hf=128, kb=138, ha=26, ap=34, bend=12))
plan('3314', 'Straddle Maltese', .33, .26, 91, (.44, 0, 0), dict(STR, ha=38), 'fd ch.8 co.9 bi.5 tp.5'); plan('3315', 'Full Maltese', .33, .28, 91, (.44, 0, 0), dict(STR, ha=1.5), 'fd ch.8 co.9 bi.5 tp.5')
lp = np.degrees(np.arcsin((.50 - .10) / 1.40)); ne('3300', MC, 'hand-plank', 'Lean Planche', 'fd co.9 tr.5 tp.5 ch.5', [dict(lean=90 - lp, ap=lp - 24), dict(lean=90 - lp + .4, ap=lp - 24)], 4.0, HOLD, {'h': (.19, 0, 0), 'hy': -18, 'el': (.6, .4, -.7), 'pin': (0, 0, -1.10), 'kb': 3, 'ha': 2, 'nod': -10}, root='pin', at='tips', leg='fk', arm='flat', camera=(1, .2, .6))
def pole(g): x = g.grip('L', 0)[0]; g.tube([x, 0, 0], [x, 2.45, 0], .021, STEEL); g.box([x, .03, 0], [.7, .06, .7], DARK)
ne('3303', MC, 'elbow-side-plank', 'Human Flag', 'ob co.9 la.8 fd.7 sd.5 tr.4 fa.5', [dict(hip=(0, 1.12, 0)), dict(hip=(0, 1.135, 0))], 4.0, HOLD, {'pside': 90, 'hf': 0, 'kb': 2, 'ha': 1, 'ap': 34, 'hL': (.99, .78, 0), 'hR': (-.99, 1.56, 0), 'thL': (0, 1, 0), 'thR': (0, 1, 0), 'elL': (.3, -.6, -.8), 'elR': (.2, .6, -.8), 'nod': 0}, root='fix', leg='fk', arm='ik', hand='w', rig='grip', gear=pole, camera=(.12, .14, 1))
def toe_bar(g):
    c_ = lambda i: (g.sole('L', i, .012, .02) + g.sole('R', i, .012, .02)) / 2 * V(0, 1, 1); z = c_(0)[2]; g.rod(lambda i: c_(i) - X * .86, lambda i: c_(i) + X * .86, .0145); [(g.move(0, .42, .42, RUBBER, lambda i, s=s: c_(i) + X * s * .70, lambda i, s=s: c_(i) + X * s * .75), g.beam([s * .62, 0, z], [s * .62, 2.1, z], .05), g.box([s * .62, .03, z], [.09, .06, 1.1])) for s in (-1, 1)]; g.beam([-.64, 2.08, z], [.64, 2.08, z], .06); g.mat(-1.5, .35)
SDA = dict(u=(.30, -1, -.02), el=(1, 0, -.2), eb=8, tw=176); RV = dict(root='pin', at='back', axes=(0, 1, 1), leg='fk', lf='w', af='c')
ne('0756', MC, 'reverse-crunch', 'Smith Machine Hip Raise', 'co hf.4 g.3', [dict(lean=-90, hf=180, bend=0), dict(lean=-114, hf=180, bend=20)], 3.2, REP, {**SDA, 'kb': 5, 'ha': 1.5, 'ap': -4, 'nod': 6, 'pin': (0, .042, -.55)}, gear=toe_bar, **RV)
# --- kettlebell and landmine
ne('0524', NP, 'kettlebell-windmill', 'Kettlebell Bent Press', 'ob sd.8 tr.7 g.5 h.5 co.7', [dict(uL=(.30, -1, .10), elL=(.8, -.6, -.3), ebL=138, twL=70, uR=(.30, -1, .05), ebR=12), dict(pside=-50, lean=22, twist=8, hip=(-.02, 0, 0), drop=.03, uL=(.10, .55, .1), elL=(1, -.5, .1), ebL=70, twL=60, uR=(.0, -1, .06), ebR=6, look=16, nod=-6), dict(pside=-64, lean=26, twist=8, hip=(-.02, 0, 0), drop=.04, uL=(.02, 1, .0), elL=(1, -.1, .2), ebL=5, twL=60, uR=(.0, -1, .06), ebR=6, look=20, nod=-8), dict(drop=.004, uL=(.02, 1, .0), elL=(1, -.1, .2), ebL=5, twL=60, uR=(.30, -1, .05), ebR=12)], 6.4, [0, .30, .48, .74], dict(fw=.15, foL=2, foR=30, knR=(.5, 0, 1), knL=(.1, 0, 1), elR=(.4, 0, -1), twR=90, th=IN), flow=True, prop='kettlebell-rack', held='L', root='balx', rig='grip', load=.1, camera=(.35, .20, 1))
def bell_path(hold, sl=.10):
    """A kettlebell that goes from hand to hand. hold(t) -> 0 for the left hand, 1 for the right one."""
    def f(g):
        n = g.n - 1
        def at_(i):
            w = hold((i % n) / n); p = g.grip('L', i) * (1 - w) + g.grip('R', i) * w; k = 'L' if w < .5 else 'R'; d = g.across(k, i); d = d if d[2] > 0 else -d; y = -unit(p - g.at('elbow' + k, i)); y = unit(y * .5 + Y * .5); x = unit(np.cross(y, d)); return np.stack([x, y, np.cross(x, y)], 1), p
        g.carry('kettlebell', at_)
    return f
def hold8(t): e = .035; r = lambda q: min(1, max(0, q)); return r((t - .5 + e) / (2 * e)) if t < .75 else 1 - r((t - 1 + e) / e) * .5 if t > 1 - e else 1. if t > .5 + e else r((t - .5 + e) / (2 * e))
F8 = dict(fw=.165, fo=22, kn=(.5, 0, 1), drop=.16, lean=52, nod=-10, th=(0, 0, 1), el=(.6, -.2, -.8)); MIDH = dict(h=(-.13, -.56, -.10))
ne('0532', NP, 'kettlebell-swing' if any(e['id'] == 'kettlebell-swing' for e in ALL) else 'kettlebell-windmill', 'Kettlebell Figure Eight', 'co ob.9 g.7 h.5 fa.5 q.5', [dict(MIDH), dict(hL=(.13, -.48, .16), hR=(.02, -.40, .30), twist=10, side=4), dict(hL=(.02, -.54, -.06), hR=(-.12, -.56, .02)), dict(MIDH), dict(hR=(.13, -.48, .16), hL=(.02, -.40, .30), twist=-10, side=-4), dict(hR=(.02, -.54, -.06), hL=(-.12, -.56, .02))], 3.6, [0, .22, .40, .5, .72, .90], F8, flow=True, arm='ik', root='bal', rig='grip', gear=bell_path(hold8), camera=(.6, .22, 1))
def lm(z=1.75, k='mid'): return tbar((0, .06, z), .12, k, d=.40)
CHB = dict(fw=.13, fo=14, kn=(.3, 0, 1), th=(0, .8, -.6), el=(.7, -.8, -.3)); PQ = lambda x, y, z: dict(hL=(-x + .0, y - .03, z), hR=(x, y + .03, z))
ne('0562', MC, 'cable-wood-chopper', 'Landmine 180', 'ob co.9 fd.6 sd.4', [dict(PQ(.46, .86, .22), twist=34, pturn=14, drop=.05), dict(PQ(.0, 1.34, .50), drop=.012), dict(PQ(-.46, .86, .22), twist=-34, pturn=-14, drop=.05), dict(PQ(.0, 1.34, .50), drop=.012)], 3.8, [0, .25, .5, .75], CHB, flow=True, arm='ik', hand='w', soft=True, far=.93, root='high', rig='grip', gear=lm(), camera=(.7, .24, 1))
# --- ball slam with one hand
def one_ball(k, r=.105, free=None, color=0x8C4A3A):
    def f(g):
        n = g.n - 1; hp = lambda i: g.grip(k, i) + unit(g.grip(k, i) - g.at('wrist' + k, i)) * .02 + unit(np.cross(g.across(k, i), unit(g.grip(k, i) - g.at('elbow' + k, i)))) * (.05 if k == 'L' else -.05)
        def at_(i):
            t = (i % n) / n
            if not free or not free[0] < t < free[1]: return hp(i)
            a, b = hp(int(free[0] * n)), hp(int(free[1] * n)); s = (t - free[0]) / (free[1] - free[0]); fl = V((a[0] + b[0]) / 2, r * g.S, (a[2] + b[2]) / 2); q = s / .3 if s < .3 else (s - .3) / .7; return a + (fl - a) * q ** 1.4 if s < .3 else fl + (b - fl) * q + Y * .10 * np.sin(np.pi * q)
        g.move(2, 2 * r, 2 * r, color, lambda i: at_(i) - Y * r, lambda i: at_(i) + Y * r)
    return f
ne('0640', NP, 'medicine-ball-throw', 'One-Arm Medicine Ball Slam', 'co ob.8 la.7 sd.4 g.4', [dict(drop=-.01, fp=12, lean=-6, uL=(.10, 1, -.05), ebL=24, twL=172), dict(drop=.06, lean=34, bend=14, uL=(.10, -.1, 1), ebL=20, twL=172), dict(drop=.10, lean=58, bend=22, uL=(.10, -1, .22), ebL=10, twL=172), dict(drop=.14, lean=60, bend=22, uL=(.06, -1, .16), ebL=8, twL=100), dict(drop=.03, lean=14, bend=4, uL=(.16, -.5, .8), ebL=88, twL=60)], 3.0, [0, .14, .22, .52, .76], dict(fw=.11, fo=14, kn=(.3, 0, 1), elL=(1, .1, .2), uR=(.45, -1, .1), elR=(.4, 0, -1), ebR=24, twR=80), flow=True, fast=True, rig='palm', gear=one_ball('L', free=(.20, .50)), camera=(.8, .2, 1))
# --- on the hands and feet
a_, b_, L__ = plank(0, 0, .512); a2, _, _ = plank(0, 0, .20, share=.3); Z0 = -b_ - L__
hw = dict(hw=(.20, 0, 0), fl=1); PLK = dict(lean=90 - a_, ap=a_ - 24, **hw); LOWK = dict(lean=90 - a2, ap=a2 - 24, **hw)
ne('0664', GP_, 'push-up', 'Push-Up to Side Plank', 'ch ob.9 tr.8 co.8 fd.7', [PLK, LOWK, PLK, dict(pin=(0, .15, Z0), lean=77, pturn=80, ap=8, hwL=(.02, 0, 0), flL=1, flR=0, hR=(.62, .02, 0), elR=(0, -.5, -1))], 4.8, [0, .24, .46, .72], dict(pin=(0, 0, Z0), hf=0, kb=3, ha=1.5, nod=-6, el=(.7, .1, -.75), th=(0, .2, 1)), flow=True, root='pin', at='tips', leg='fk', arm='mix', palm=True, af='c', rig='palm-flat', camera=(.7, .22, 1))
def b_side(g): c_ = g.pad(('pelvis',), UP_, (.36, 1.1, .08), centre=g.at('hips') * V(0, 1, 1) - V(0, 0, .30)); g.feet(c_, c_[2] - .36, c_[2] + .36)
ne('0689', MC, 'lying-straight-leg-raise', 'Seated Leg Tuck on a Bench', 'co hf.9', [dict(lean=-34, hf=72, kb=16), dict(lean=-12, bend=16, hf=128, kb=84)], 3.2, REP, {'hip': (0, .545, -.02), 'ha': 1.5, 'ap': 16, 'h': (.17, .455, -.26), 'th': (0, 0, 1), 'el': (.4, .3, -1), 'nod': 4}, root='fix', leg='fk', lf='w', arm='ik', hand='w', rig='grip', gear=b_side, camera=(1, .22, .6))
ne('0691', MC, 'dumbbell-side-bend', 'Seated Side Crunch at the Wall', 'ob co.7 q.8 g.4', [dict(side=0), dict(side=22), dict(side=0), dict(side=-22)], 4.0, [0, .25, .5, .75], dict(hip=(0, .50, -.30), lean=0, fw=.10, fo=10, fz=.14, kn=(.2, .3, 1), **LOOSE), flow=True, root='fix', gear=lambda g: wall_at(g, g.skin(('pelvis', 'chest'))[:, 2].min()), camera=(.7, .2, 1))
SC = lambda s: [dict(twist=s * 34, drop=.07, lean=26, hL=(.0 if s > 0 else .22, -.56, -.05 if s > 0 else -.22), hR=(.22 if s > 0 else .0, -.56, -.22 if s > 0 else -.05)), dict(drop=.004, lean=-1, hL=(.02, .10, .60), hR=(.02, .10, .60))]
ne('0777', NP, 'kettlebell-swing' if any(e['id'] == 'kettlebell-swing' for e in ALL) else 'medicine-ball-throw', 'Spell Caster', 'ob co.9 sd.7 fd.8 q.5 g.5', SC(1) + SC(-1), 3.6, [0, .25, .5, .75], dict(fw=.13, fo=14, kn=(.3, 0, 1), th=(-.8, .3, .3), el=(.8, -.3, -.7)), flow=True, prop='dumbbell', held='LR', arm='ik', root='bal', rig='grip', camera=(.7, .22, 1))
CRB = dict(hip=(0, .34, .02), lean=-46, fw=.115, fo=8, fz=.46, fl=1, hw=(.24, 0, -.44), nod=16, kn=(.2, 1, .3), el=(.4, .2, -1), th=(0, .2, -1))
crb = lambda s, o: {'hip': (0, .42, .02), 'lean': -30, 'bend': 16, 'twist': (26 if s == 'R' else -26), 'fz' + s: .46, 'fy' + s: .92, 'fp' + s: -10, 'fl' + o: 0, 'h' + o: (-.10, .06, .62), 'kn' + s: (0, 1, .4)}
ne('1468', MC, 'v-up', 'Crab Twist Toe Touch', 'ob co.9 g.7 tr.5 hf.5', [dict(), crb('R', 'L'), crb('L', 'R')], 4.4, ALT, CRB, root='fix', arm='mix', palm=True, rig='palm-flat', camera=(.9, .22, .8))
STAND_ = dict(hip=(0, .950, -.015), lean=2, h=(.06, -.56, .12)); BEND = dict(hip=(0, .90, -.16), lean=122, nod=20, fl=1, hw=(.15, 0, .16)); PIKE = dict(hip=(0, .82, .30), lean=132, fp=10, fl=1, hw=(.17, 0, .95), nod=10); PLF = dict(hip=(0, .405, .86), lean=78, fp=52, fl=1, hw=(.19, 0, 1.34), nod=-10); LOF = dict(hip=(0, .235, .885), lean=91, fp=56, fl=1, hw=(.19, 0, 1.30), nod=-14, el=(.75, .1, -.75))
BUB = dict(fw=.065, fo=5, kn=(.1, -.1, 1), th=(0, .2, 1), el=(.6, -.2, -.9)); BKK = dict(flow=True, root='fix', arm='mix', palm=True, rig='palm-flat', camera=(1, .20, .55), gear=None)
ne('1471', NP, 'burpee', 'Inchworm', 'co fd.8 ch.6 h.7 tr.5', [STAND_, BEND, PIKE, PLF, LOF, PLF, PIKE, BEND], 6.4, [0, .15, .29, .43, .54, .65, .78, .90], BUB, **BKK)
ne('3698', NP, 'burpee', 'Inchworm Walk to Plank', 'co fd.8 h.7 ch.4', [PLF, dict(hip=(0, .62, .67), lean=100, fp=36, fl=1, hw=(.19, 0, 1.20), nod=0), PIKE, dict(hip=(0, .62, .67), lean=100, fp=36, fl=1, hw=(.19, 0, 1.20), nod=0)], 4.6, [0, .28, .5, .76], BUB, **BKK)
PSR = lambda s: {'fz' + s: -.34, 'fp' + s: 34, 'hip': (0, 0, -.10), 'drop': .02, 'lean': -8, 'bend': -6, 'u': (.12, 1, .04), 'eb': 6, 'nod': -10}
ne('1687', NP, 'jump-squats', 'Step Back with Overhead Reach', 'hf co.7 la.4 sd.4 g.4', [dict(u=(.16, -1, .05), eb=10), PSR('L'), PSR('R')], 5.0, ALT, dict(fw=.055, fo=5, el=(.6, .1, -.3), tw=90, kn=(.08, 0, 1)), root='high', camera=(1, .18, .7), stepping=True)
def hug_ball(g): ball_low(g, ('chest', 'waist'), .33, dz=.02, press=.035)
ne('1707', MC, 'supermans' if any(e['id'] == 'supermans' for e in ALL) else 'hand-plank', 'Prone Twist on Stability Ball', 'ob co.7 lb.6', [dict(twist=26, pside=7), dict(twist=-26, pside=-7)], 4.0, TWT, dict(hip=(0, .56, -.42), lean=70, hf=-66, kb=4, ha=9, ap=46, u=(.62, -.35, 1), el=(1, .2, -.4), eb=62, tw=150, nod=6), root='fix', leg='fk', lf='w', rig='palm', gear=hug_ball, camera=(.9, .24, .8))
def calf_roll(g): m = lambda i: (g.at('ankleL', i) * .75 + g.at('kneeL', i) * .25 + g.at('ankleR', i) * .75 + g.at('kneeR', i) * .25) / 2; z = lambda i: m(0)[2] + (m(i)[2] - m(0)[2]) * .5; g.mat(-.8, 1.1); g.move(0, .13, .13, 0x3A5A78, lambda i: V(-.24, .065, z(i)), lambda i: V(.24, .065, z(i)))
ne('2206', MC, 'reverse-crunch', 'Seated Roller Reverse Crunch', 'co hf.6 tr.4 fd.3', [dict(hip=(0, .118, 0), lean=-36, hf=88, kb=3), dict(hip=(0, .170, .15), lean=-6, bend=14, hf=106, kb=46)], 3.4, REP, dict(ha=2, ap=10, h=(.24, 0, -.32), hy=160, el=(.3, .2, -1), nod=4), root='fix', leg='fk', lf='w', arm='flat', gear=calf_roll, camera=(1, .22, .6))
ne('2799 2800', MC, 'dead-bug', 'Barbell Seated Alternating Leg Raise', 'co hf.9 fd.6 tr.5 q.3', [dict(hfL=138, hfR=108), dict(hfL=108, hfR=138)], 2.8, TWT, dict(lean=-26, bend=10, kb=5, ha=2, ap=26, nod=4, u=(.10, 1, .28), el=(1, -.4, .3), eb=12, tw=90), root='rest', on=('pelvis',), leg='fk', lf='w', rig='overhead', prop='bar', gear=matf(-.8, .9), camera=(1, .22, .6))
TTC = lambda x, tw_: dict(hip=(0, .915, -.14), lean=112, bend=10, twist=tw_, nod=14, hL=(-x + .02, .25, .10), hR=(x + .02, .25, .10))
ne('3213', QM, 'worlds-greatest-stretch', 'Side-to-Side Toe Touch', 'h ob.7 lb.7 g.5 ca.4', [dict(hip=(0, .950, -.01), lean=-2, hL=(.14, 2.15, .04), hR=(.14, 2.15, .04)), TTC(.18, 14), TTC(-.18, -14), TTC(0.06, 0)], 6.0, [0, .32, .55, .74], dict(fw=.075, fo=6, kn=(.1, 0, 1), th=(0, .2, 1), el=(.8, .1, -.3)), flow=True, root='fix', arm='ik', hand='w', rig='palm', camera=(1, .2, .7))
ne('3420', MC, 'l-sit-hold-parallel-bars', 'V-Sit on the Floor', 'co hf q.6 tr.6 fd.4', [dict(hip=(0, .118, 0), lean=-4, hf=92), dict(hip=(0, .185, .02), lean=-16, bend=24, hf=162, sh=(0, -.03, 0))], 4.6, HOLD, {'h': (.21, 0, -.02), 'el': (.25, .2, -1), 'kb': 3, 'ha': 1.5, 'ap': 26, 'hy': 0}, root='fix', arm='flat', leg='fk', lf='w', gear=lambda g: g.mat(-.5, 1.1), camera=(1, .2, .6))
RPB = dict(hip=(0, .455, .02), lean=-84, fw=.075, fo=5, fz=.46, h=(.20, 0, -.48), hy=0, nod=14, kn=(.1, 1, .3), el=(.4, .2, -1)); rl_ = lambda s: {'fz' + s: .20, 'fy' + s: 1.12, 'fp' + s: 24, 'kn' + s: (0, 1, .5)}
ne('3663', MC, 'glute-bridge', 'Reverse Plank with Leg Lift', 'g h.8 co.7 tr.6 hf.5 fd.3', [dict(), rl_('L'), rl_('R')], 4.6, ALT, RPB, root='fix', arm='flat', gear=lambda g: g.mat(-1.0, .8), camera=(1, .22, .6))
ne('1494', QM, 'seated-lateral-neck-flexion-hold', 'Butterfly Yoga Pose', 'ad g.4 lb.3', [dict(lean=2, bend=6), dict(lean=26, bend=30, nod=16)], 5.6, HOLD, dict(hip=(0, .105, 0), hf=88, ha=58, hr=90, kb=132, ap=8, u=(.42, -.78, .62), el=(1, -.4, -.4), eb=62, tw=140), root='fix', leg='fk', lf='w', gear=lambda g: g.mat(-.5, .8), camera=(.35, .24, 1))
# --- curls: the bar between the knees, the arms out to the sides
def cg(app, name, keys, base, prop, gear=None, m=BI, like='dumbbell-concentration-curl', sec=3.2, times=REP, **kw): return ne(app, JA, like, name, m, keys, sec, times, base, prop=prop, **{'rig': 'grip', 'gear': gear, 'camera': (1, .24, .7), **kw})
CC = c((-.02, -1, .30), (-.02, -1, .36), (.24, 0, -1), (.24, 0, -1), tw=(2, 2), eb=(12, 124)); BC_ = lambda tw: [{**k, 'tw': tw} for k in CC]
cg('0089', 'Barbell Seated Close-Grip Concentration Curl', CC, LEANB, 'bar-light', bench_seat, root='fix'); cg('1682', 'EZ Bar Seated Close-Grip Concentration Curl', BC_(14), LEANB, 'ez', bench_seat, root='fix')
STB = dict(fw=.115, fo=16, kn=(.3, 0, 1), drop=.06, lean=58, nod=-4)
cg('2414', 'Barbell Standing Concentration Curl', c((-.02, -1, .10), (-.02, -1, .16), (.24, 0, -1), (.24, 0, -1), tw=(2, 2), eb=(10, 122)), STB, 'bar-light')
RK_ = {'uR': (.10, -.72, .72), 'elR': (.8, 0, -.5), 'ebR': 36, 'twR': 115}
cg('0418', 'Dumbbell Standing Concentration Curl', [dict(uL=(-.10, -1, .06), elL=(.30, 0, -1), ebL=8, twL=30), dict(uL=(-.10, -1, .12), elL=(.45, 0, -1), ebL=128, twL=4)], {**STB, 'fw': .16, 'fo': 20, 'lean': 72, **RK_}, 'dumbbell', held='L', camera=(-.5, .22, 1))
cg('0421', 'Dumbbell Standing One-Arm Concentration Curl', [dict(uL=(.02, -1, .16), elL=(.30, 0, -1), ebL=8, twL=30), dict(uL=(.02, -1, .20), elL=(.45, 0, -1), ebL=124, twL=4)], {'fwL': .07, 'fwR': .10, 'fzL': .20, 'fzR': -.24, 'fpR': 26, 'fo': 6, 'kn': (.15, 0, 1), 'drop': .12, 'lean': 56, 'nod': -4, **RK_, 'uR': (.10, -.6, .8)}, 'dumbbell', held='L', root='high', camera=(-.6, .22, 1))
WD = lambda y=.0, y1=.10: [dict(u=(1, y, .12), eb=12), dict(u=(1, y1, .14), eb=126)]; WDB = dict(el=(.15, -1, -.1), tw=4)
def high_two(y=2.0, x=1.25): return lambda g: [(lambda p: g.cable(p, g.d_handle(k, p)))(g.side_tower(s * x, y, .08)) for s, k in SIDES_]
cg('0229', 'Cable Standing Inner Curl', WD(), {**SW, **WDB}, None, high_two(1.95), camera=(.35, .22, 1)); cg('1636', 'Cable Overhead Curl', WD(.36, .42), {**SW, 'fw': .10, **WDB}, None, high_two(2.1), camera=(.35, .22, 1))
cg('1637', 'Cable Overhead Curl on Exercise Ball', WD(.36, .42), {**BALLS, 'fw': .15, 'lean': 0, **WDB}, None, both(ballsit, high_two(1.95)), root='fix', camera=(.35, .22, 1)); cg('1643', 'Cable Seated Overhead Curl', WD(.36, .42), {**SEATB, 'fw': .14, 'lean': 0, **WDB}, None, both(bench_seat, high_two(1.9)), root='fix', camera=(.35, .22, 1))
cg('1664', 'Dumbbell High Curl', WD(.0, .06), {**SW, 'fw': .10, **WDB}, 'dumbbell', held='LR', camera=(.35, .22, 1))
def side_b(g): x = 1.25 * np.sign(g.grip('L', 0)[0]); y = g.grip('L', 0)[1]; g.beam([x, 0, 0], [x, 1.9, 0], .07); g.box([x, .02, 0], [.4, .04, .5]); g.stretch(V(x, y, 0), lambda i: g.grip('L', i), .024); g.handle('L', .045, BAND)
cg('0986', 'Band One-Arm Overhead Biceps Curl', [R1(k) for k in WD()], {**one_arm, 'elL': (.15, -1, -.1), 'twL': 4}, None, side_b, camera=(.35, .22, 1))
under_bar('Biceps Narrow Pull-Up Under a Low Bar', 'bi ub.7 la.6 fa.5 co.4', gw=.07, th=UN, el=(.05, -1, .5), a1=30); tag('0139', JA, 'suspension-inverted-biceps-curl'); ALL[-1]['spec']['keys'][1].update(nod=2)
ne('0232', JA, 'suspension-biceps-curl', 'Cable Standing Rope Pulldown to the Face', 'bi la.6 fa.6 rd.4 ub.4', [dict(h=(-.10, .40, .42)), dict(h=(-.06, .10, .22))], 3.2, REP, {**SW, 'drop': .02, 'th': (0, .7, -.7), 'el': (.55, -1, .15)}, arm='ik', rig='grip', gear=ptower(2.1, ropeh, 1.10))
cg('1638', 'Cable Seated Pulldown Biceps Curl', [dict(eb=14), dict(eb=104)], {**SEATB, 'lean': -4, 'u': (.04, .72, .70), 'el': (.10, .5, 1), 'tw': 4}, None, lambda g: (bench_seat(g), straight(g, g.tower(.75, 2.15, back=1, height=2.3))), like='cable-bar-curl', root='fix')
cg('1644', 'Cable Squatting Curl', c((-.05, -1, .62), (-.05, -1, .68), (0, 0, -1), (0, 0, -1), tw=(2, 2), eb=(16, 122)), dict(fw=.125, fo=24, kn=(.55, 0, 1), drop=.30, lean=30, nod=-6), None, FT(straight, .78), like='cable-bar-curl', root='bal')
# --- a curl with something for the legs
K_ = c((.14, -1, .0), (.12, -1, .12), tw=(88, 4)); LUNGE = dict(fzR=.36, fzL=-.40, fpL=52, foL=0, knL=(.05, -.5, 1), drop=.225, lean=4)
FRR = {'q.8': 0}
ne('1651', JA, 'dumbbell-standing-single-arm-curl', 'Dumbbell Lunge with Bowling Motion and Curl', 'q bi.9 g.8 h.4', [dict(**K_[1]), dict(LUNGE, u=(.16, -1, -.12), el=(.3, 0, -1), eb=8, tw=88)], 3.8, REP, dict(fw=.06, fo=5, kn=(.1, 0, 1), el=(.05, 0, -1)), prop='dumbbell', held='LR', root='high', rig='grip', stepping=True)
ne('1658', JA, 'dumbbell-standing-single-arm-curl', 'Dumbbell Lunge with Biceps Curl', 'q bi.9 g.8 h.4', [dict(**K_[0]), dict(LUNGE, **K_[1])], 3.8, REP, dict(fw=.06, fo=5, kn=(.1, 0, 1), el=(.05, 0, -1)), prop='dumbbell', held='LR', root='high', rig='grip', stepping=True)
ne('1653', JA, 'dumbbell-standing-single-arm-curl', 'Dumbbell Curl in Stork Stance', 'bi h.5 g.5 co.4 fa.4', c((.08, -1, .10), (.06, -1, .18), tw=(20, 4), eb=(10, 118)), 3.2, REP, dict(fwR=.03, foR=5, drop=.05, lean=54, hfL=-24, kbL=62, apL=34, haL=0, nod=-10), prop='dumbbell', held='LR', rig='grip', legL='fk', lf='w', stand='R')
ne('1655', JA, 'dumbbell-standing-single-arm-curl', 'Dumbbell Biceps Curl Squat', 'q bi.9 g.9 fa.4', [dict(drop=.235, lean=38, u=(.18, -1, .04), eb=8, tw=88), dict(drop=.004, lean=0, **K_[1])], 3.6, REP, dict(fw=.10, fo=16, kn=(.4, 0, 1), el=(.1, 0, -1)), prop='dumbbell', held='LR', rig='grip')
def pre_ball(g): e = (g.at('elbowL') + g.at('elbowR')) / 2; y = g.skin(('upperL', 'upperR', 'fore0L', 'fore0R'))[:, 1].min() + .02; ball_low(g, ('upperL', 'upperR', 'fore0L', 'fore0R', 'chest'), .33, z=e[2] - .06, press=.03); g.mat(-1.0, .9)
KBB = {**KN, 'lean': 34, 'bend': 8, 'hf': 22, 'kb': 79, 'nod': 6}
cg('1660', 'Dumbbell Kneeling Biceps Curl over an Exercise Ball', [dict(eb=14), dict(eb=124)], {**KBB, 'u': (.0, -.80, .62), 'el': (0, -.6, -.9), 'tw': 4}, 'dumbbell', pre_ball, like='dumbbell-preacher-curl', held='LR', **KNEEL); cg('1673', 'Dumbbell Preacher Curl over an Exercise Ball', [dict(eb=14), dict(eb=122)], {**KBB, 'lean': 46, 'hf': 30, 'kb': 75, 'u': (.02, -.62, .82), 'el': (0, -.7, -.7), 'tw': 4}, 'dumbbell', pre_ball, like='dumbbell-preacher-curl', held='LR', **KNEEL)
seq('Kettlebell Bottoms-Up Clean from the Hang', 'fa bi.9 fd.6 sd.5 co.4', onearm([(0, dict(drop=.03, lean=16, u=(.16, -1, .06), eb=8, tw=92, el=(.3, 0, -1))), (.14, dict(drop=.03, lean=16, u=(.16, -1, -.10), eb=8, tw=92, el=(.3, 0, -1))), (.30, dict(drop=.0, lean=-1, u=(.16, -.95, .30), eb=74, tw=92, el=(.3, -.3, -1))), (.42, dict(drop=.012, u=(.18, -.80, .62), eb=136, tw=92, el=(.3, -.8, -.4))), (.68, dict(drop=.004, u=(.18, -.80, .62), eb=136, tw=92, el=(.3, -.8, -.4))), (.84, dict(drop=.01, lean=4, u=(.16, -.95, .20), eb=62, tw=92, el=(.3, -.2, -1)))]), 3.4, dict(fw=.10, fo=10, kn=(.2, 0, 1), uR=HIPS['u'], elR=HIPS['el'], ebR=121, twR=40), rig='grip', prop='kettlebell', held='L', camera=(-.6, .2, 1)); tag('0525', NP, 'kettlebell-turkish-get-up')
for k in ALL[-1]['spec']['keys']: [k.__setitem__(q + 'L', k.pop(q)) for q in ('u', 'eb', 'tw') if q in k]
