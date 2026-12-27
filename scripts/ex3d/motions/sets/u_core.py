"""openGym: the trunk: crunches, sit-ups, leg raises, planks, twists."""
from opengym import *
import shapes
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP, BLUE
from sets.a_squat import UP_, SIDES_
from sets.h_press import SPLIT, REST, seat_back, SITP, PB
from sets.i_raise import SW, SEATB, bench_seat, R1
from sets.g_push import plank, DIP, DK, bars, bench_x
from sets.k_rows import KN, KNEEL, ropeh, dhandle, ptower
from sets.l_pulls import rack, H, OV
from sets.m_core import *
from sets.m_core import CO, FL, FEET, UPS, UPT, CROSS, LEGF, OVER, SIDEARM, BUG, OUT, decl, flag_bench, ROPEHEAD, crunch_machine, torso_machine, PLEG, L_, elbows_on, fore, eplank, ep, SH, climber, SP, SPK, TILT, HIPR, HIPT, sidep, UPARM, hang, captain, CH, P, chop, side_cable, side_band, PF, matf
from flow import skin_part
S = 'm_core'
def T(app, like): return tag(app, S, like)
def spec(**kw): ALL[-1]['spec'].update(kw)
def based(**kw): b = ALL[-1]['spec']['base']; b.update(kw); [b.pop(k) for k in [k for k, v in b.items() if v is None]]
XCH = dict(u=(.22, -.80, .72), el=(1, -.6, -.2), eb=128, tw=150)      # the arms crossed on the chest
CR = [dict(bend=0), dict(bend=40, lean=-86, nod=12)]; FLAT = dict(hf=92, kb=4, ha=1.5, ap=24); LG = dict(leg='fk')
def fl(app, like, *a, **kw): floor(*a, **kw); return T(app, like)
# --- crunches
fl('3016', 'crunches', 'Curl-Up with One Leg Straight', 'co ob.3', [dict(bend=0), dict(bend=22, lean=-88, nod=4)], 3.2, REP, {**FEET, 'hfL': 92, 'kbL': 4, 'apL': 20, 'u': (.52, -1, -.16), 'el': (1, 0, -.1), 'eb': 66, 'tw': 176}, legL='fk', lf='w')
fl('0267', 'crunches', 'Crunch with Hands Overhead', 'co ob.3', CR, 2.8, REP, {**FEET, 'u': (.02, 1, .16), 'el': (1, 0, .3), 'eb': 8, 'tw': 90})
fl('2429', 'crunches', 'Frog Crunch', 'co ob.5 hf.6', [dict(bend=0, hf=128, kb=96), dict(bend=42, lean=-80, nod=12, hf=166, kb=122)], 3.0, REP, {'ha': 46, 'hr': 34, 'ap': 14, **HEAD}, **LEGF)
fl('0469', 'crunches', 'Groin Crunch', 'co ob.3 ad.2', CR, 2.8, REP, {'hf': 130, 'kb': 92, 'ha': 50, 'hr': 38, 'ap': 14, **XCH}, **LEGF)
fl('3640', 'crunches', 'Knee-Touch Crunch', 'co ob.3', [dict(bend=0, u=(.10, -.82, .62)), dict(bend=40, lean=-82, nod=12, u=(.10, -.50, .90))], 2.8, REP, {**FEET, 'el': (1, -.2, -.2), 'eb': 8, 'tw': 172})
def bench_feet(g): y = g.skin(('footL', 'footR'))[:, 1].min(); a = g.at('ankleR'); g.mat(-1.7, -.35); bench_at(g, -.55, .55, y + .004, a[2] + .02, .34)
fl('1495', 'crunches', 'Oblique Crunch with Feet on a Bench', 'ob co.9', [dict(bend=0), dict(bend=36, lean=-86, nod=10, twist=26, uR=(.50, -1, .55))], 3.0, REP, {'fy': .42, 'fz': -.06, 'fw': .06, 'fo': 5, 'fp': 0, 'kn': (.06, 1, 0), 'hip': (0, 0, -.60), **{k + 'L': v for k, v in HEAD.items()}, 'uR': (.50, -1, -.05), 'elR': (1, 0, -.3), 'ebR': 10, 'twR': 176}, gear=bench_feet)
fl('0635', 'crunches', 'Oblique Crunch on the Floor', 'ob co.8', [dict(bend=2, side=0), dict(bend=26, lean=-84, side=10, nod=8)], 3.0, REP, {'pturn': -52, 'twist': 44, 'hf': 34, 'kb': 40, 'haL': -8, 'haR': 0, 'ap': 16, **{k + 'L': v for k, v in HEAD.items()}, 'uR': (.18, -.86, .55), 'elR': (1, -.3, -.3), 'ebR': 88, 'twR': 150}, leg='fk')
fl('0871', 'crunches', 'Tuck Crunch', 'co ob.3 hf.2', CR, 2.8, REP, {'hf': 178, 'kb': 92, 'ha': 3, 'ap': 10, **XCH}, **LEGF)
BC = dict(hip=(0, .56, -.42), fw=.11, fo=12, fz=.10, kn=(.25, .5, 1), nod=4); BCK = [dict(lean=-78, bend=-10), dict(lean=-74, bend=30, nod=12)]
def back_ball(g): c = g.at('waist'); ball_low(g, ('pelvis', 'waist', 'chest'), .33, z=c[2] - .04, press=.035)
def bc(app, name, keys, base, like='crunches', m='co ob.4', sec=3.0, times=REP, gear=back_ball, **kw): ex(name, m, keys, sec, times, {**BC, **base}, root='fix', af='c', gear=gear, camera=(1, .24, .5), **kw); T(app, like)
bc('0271', 'Crunch on Stability Ball', BCK, XCH); bc('0272', 'Crunch on Stability Ball with Straight Arms', [{**k, 'u': u} for k, u in zip(BCK, ((.02, .12, 1), (.02, .50, 1)))], dict(el=(1, -.2, 0), eb=6, tw=120))
def plate_up(d=.34): return lambda g: disc_on(g, g.mid, lambda i: g.mid(i) - (g.at('shoulderL', i) + g.at('shoulderR', i)) / 2, d)
PLH = dict(u=(.055, .05, 1), el=(1, -.2, 0), eb=10, tw=90)
bc('0840', 'Weighted Crunch on Stability Ball', [{**k, 'u': u} for k, u in zip(BCK, ((.055, .10, 1), (.055, .48, 1)))], {k: v for k, v in PLH.items() if k != 'u'}, gear=both(back_ball, plate_up())); bc('2297', 'Stability Ball Full-Range Crunch', [dict(lean=-94, bend=-18), dict(lean=-52, bend=26, nod=10)], HEAD, 'sit-up', sec=3.6)
fl('0832', 'crunches', 'Weighted Crunch', 'co ob.3', [{**CR[0], 'u': (.055, .05, 1)}, {**CR[1], 'u': (.055, .46, 1)}], 3.0, REP, {'hf': 162, 'kb': 30, 'ha': 2, 'ap': 16, 'el': (1, -.2, 0), 'eb': 10, 'tw': 90}, gear=both(matf(), plate_up()), **LEGF)
fl('3201', 'crunches', 'Quarter Sit-Up', 'co ob.3', [dict(bend=0), dict(bend=30, lean=-78, nod=8)], 3.0, REP, {**FLAT, **SIDEARM}, **LEGF)
hl = lambda s: dict(bend=30, lean=-84, nod=8, side=s * 17); HT = dict(u=(.24, -1, .22), el=(1, 0, -.2), eb=6, tw=176)
fl('0006', 'crunches', 'Alternating Heel Touches', 'ob co.9', [hl(1), hl(-1)], 2.6, [(0, 0), (.06, 0), (.46, 1), (.56, 1), (.96, 0), (1, 0)], {**FEET, 'hip': (0, 0, -.48), **HT})
# --- sit-ups
fl('0001', 'sit-up', 'Three-Quarter Sit-Up', CO, [dict(bend=26, lean=-78, nod=12), dict(bend=18, lean=-22, nod=6)], 3.0, REP, {**FEET, **HEAD}); fl('0508 3679', 'sit-up', 'Sit-Up with Arms Crossed', CO, UPS, 3.4, UPT, {**FEET, **XCH})
UPL = [dict(bend=0), dict(bend=34, lean=-74, nod=14), dict(bend=8, lean=0, nod=2, hf=99, kb=10)]
fl('3202', 'sit-up', 'Half Sit-Up with Straight Legs', CO, [dict(bend=0, u=(.24, -1, .0)), dict(bend=34, lean=-74, nod=14, u=(.24, -1, .15)), dict(bend=6, lean=0, nod=2, u=(.30, -1, .0), hf=99, kb=10)], 3.8, UPT, {**FLAT, 'el': (1, 0, -.3), 'eb': 10, 'tw': 176}, **LEGF); fl('3203', 'sit-up', 'Prisoner Half Sit-Up', CO, UPL, 3.8, UPT, {**FLAT, **HEAD}, **LEGF)
fl('3204', 'sit-up', 'Full Sit-Up with Arms Overhead', CO + ' h.3', [dict(bend=0, u=(.06, 1, .10)), dict(bend=34, lean=-74, nod=14, u=(.05, .8, .7)), dict(bend=42, lean=42, nod=10, u=(.05, 1, .50), hf=101, kb=11)], 4.2, UPT, {**FLAT, 'el': (1, 0, .2), 'eb': 8, 'tw': 120}, **LEGF)
fl('0641', 'press-sit-up', 'Otis Up', CO + ' fd.5 tr.4', [dict(bend=0, u=(.24, -1, .45), eb=122), dict(bend=30, lean=-70, nod=12, u=(.16, -.2, 1), eb=84), dict(bend=8, lean=-12, u=(.055, 1, .10), eb=8)], 3.8, UPT, {**FEET, 'el': (1, -.4, -.2), 'tw': 90}, gear=both(matf(), plate_up()))
decl('Barbell Decline Press Sit-Up', [dict(bend=0, u=(.0, -.05, 1), eb=8), dict(bend=30, lean=-86, nod=14, u=(.0, .15, 1), eb=8), dict(bend=8, lean=-16, u=(.02, 1, .10), eb=8)], 4.0, UPT, dict(el=(1, -.1, .1), tw=90), CO + ' fd.5 tr.5 ch.4', prop='bar-light', rig='grip'); T('0071', 'press-sit-up')
def band_back(g): z = -1.95; g.beam([0, 0, z], [0, 1.1, z], .08); g.box([0, .02, z], [.5, .04, .4]); [(g.stretch(V(s * .03, .74, z), lambda i, k=k: g.grip(k, i), .024), g.handle(k, .045, BAND)) for s, k in SIDES_]; g.mat(-1.6, .4)
fl('0992', 'press-sit-up', 'Band Push Sit-Up', CO + ' fd.4', [dict(bend=0, u=(.02, -.05, 1)), dict(bend=30, lean=-74, nod=14, u=(.02, .0, 1)), dict(bend=8, lean=-6, u=(.02, .02, 1), hf=99, kb=10)], 3.8, UPT, {**FLAT, 'el': (1, -.2, 0), 'eb': 8, 'tw': 100}, gear=band_back, rig='grip', **LEGF)
# --- jack-knives. The band goes from the ankles to a post at the feet
def ankle_band(y=.10, z=1.35, sides='LR'):
    def g_(g):
        g.mat(-1.5, .6); g.beam([0, 0, z], [0, y + .25, z], .07); g.box([0, .02, z], [.5, .04, .4])
        for s, k in SIDES_:
            if k in sides: g.stretch(V(s * .04, y, z), lambda i, k=k: g.at('ankle' + k, i), .024); g.move(0, .125, .125, STRAP, lambda i, k=k: g.at('ankle' + k, i) - shin(g, k, i) * .002, lambda i, k=k: g.at('ankle' + k, i) + shin(g, k, i) * .045)
    return g_
def shin(g, k, i): return unit(g.at('knee' + k, i) - g.at('ankle' + k, i))
VU = [dict(hf=92, **OVER), dict(hf=146, lean=-48, bend=30, nod=6, u=(.04, .10, 1), el=(1, -.3, 0), eb=6, tw=120)]; TUCK = dict(hf=170, kb=112, lean=-48, bend=30, nod=6)
fl('1014', 'v-up', 'Band V-Up', CO + ' hf.8', VU, 3.0, REP, dict(kb=5, ha=1.5, ap=26), gear=ankle_band(), **LEGF); fl('0981', 'v-up', 'Band Jack Knife Sit-Up', CO + ' hf.8', [dict(FLAT, u=(.24, -1, .05)), dict(TUCK, u=(.24, -.9, .55))], 3.0, REP, dict(ha=1.5, ap=16, el=(1, 0, -.2), eb=8, tw=176), gear=ankle_band(), **LEGF)
AV = lambda s, o: {'hf' + s: 150, 'hf' + o: 94, 'lean': -46, 'bend': 26, 'nod': 6, 'u' + s: (.0, .12, 1), 'u' + o: (.02, .06, 1), 'eb': 6}
fl('0969', 'v-up', 'Band Alternating V-Up', CO + ' hf.8', [AV('L', 'R'), AV('R', 'L')], 3.2, [(0, 0), (.08, 0), (.44, 1), (.58, 1), (.94, 0), (1, 0)], dict(kb=5, ha=1.5, ap=26, el=(1, -.3, 0), tw=120), gear=ankle_band(), **LEGF)
fl('0260', 'v-up', 'Cocoons', CO + ' hf.7', [dict(FLAT, **OVER), dict(TUCK, hf=176, u=(.16, -.30, 1), el=(1, -.2, -.2), eb=26, tw=110)], 3.0, REP, dict(ha=1.5, ap=20), **LEGF)
BK1 = dict(hfL=92, kbL=4, hfR=140, kbR=104, apR=30)
fl('0456', 'v-up', 'Flexion Leg Sit-Up with Bent Knee', CO + ' hf.6', [dict(BK1, u=(.24, -1, .05), el=(1, 0, -.2)), dict(hfL=168, kbL=110, hfR=168, kbR=110, apR=12, lean=-48, bend=28, nod=6, u=(.16, -.45, 1), el=(1, -.2, -.2))], 3.0, REP, dict(ha=1.5, apL=16, eb=10, tw=120), **LEGF)
fl('0457', 'v-up', 'Flexion Leg Sit-Up with Straight Arms', CO + ' hf.6', [dict(BK1, **OVER), dict(hfL=168, kbL=110, hfR=168, kbR=110, apR=12, lean=-48, bend=28, nod=6, u=(.06, .28, 1), el=(1, -.3, 0), eb=6, tw=120)], 3.0, REP, dict(ha=1.5, apL=16), **LEGF)
# --- leg and hip raises
def back_pad(g): c = g.pad(('chest',), g.M[0][1][:, :3] @ Z, (.30, 1.05, .08), centre=g.at('waist', 0) + g.M[0][1][:, :3] @ V(0, .10, 0)); n = g.M[0][1][:, :3] @ Z; t = g.M[0][1][:, :3] @ Y; e = c - unit(n) * .10; [(g.beam([0, .03, (e + t * s)[2]], e + t * s, .06), g.box([0, .025, (e + t * s)[2]], [.5, .05, .06])) for s in (-.32, .36)]; g.beam([0, .03, (e - t * .32)[2]], [0, .03, (e + t * .36)[2]], .05); q = g.grip('L', 0) * .5 + g.grip('R', 0) * .5; g.tube([g.grip('L', 0)[0] - .05, *q[1:]], [g.grip('R', 0)[0] + .05, *q[1:]], .016, RUBBER); g.beam([0, *q[1:]], e + t * .45, .035)
HOLDB = dict(h=(.13, 1.02, -.62), th=(-1, 0, 0), el=(.8, .6, .4)); INCP = dict(pin=(0, .74, -.30), h=(.13, 1.16, -.44), th=(-1, 0, 0), el=(1, .3, .5))
PB_ = dict(root='pin', at='back', arm='ik', hand='w', leg='fk', lf='w', rig='grip', camera=(1, .2, .5))
ex('Incline Leg Hip Raise with Straight Legs', 'co hf.8 ob.3', [dict(lean=-62, bend=0, hf=66), dict(lean=-98, bend=34, nod=20, hf=172)], 3.8, LOWER, {**INCP, 'kb': 4, 'ha': 1, 'ap': 26}, gear=back_pad, **PB_); T('0491', 'reverse-crunch')
FBH = dict(pin=(0, .49, 0), h=(.165, .43, -.40), th=(0, 0, 1), el=(1, .4, .2))
ex('Lying Leg and Hip Raise on a Bench', 'co hf.8 ob.3', [dict(lean=-90, hf=92, kb=4), dict(lean=-124, bend=32, nod=20, hf=196, kb=66)], 3.8, LOWER, {**FBH, 'ha': 1.5, 'ap': 22}, gear=flag_bench, **PB_); T('0865', 'reverse-crunch')
ex('Flat Bench Leg Pull-In', 'co hf.8', [dict(hf=96, kb=4), dict(hf=178, kb=116)], 3.2, REP, {**FBH, 'lean': -90, 'ha': 1.5, 'ap': 22}, gear=flag_bench, **PB_); T('0570', 'reverse-crunch')
fl('1002', 'lying-straight-leg-raise', 'Band Lying Straight Leg Raise', 'co hf.9', [dict(hf=93), dict(hf=172)], 3.6, LOWER, dict(kb=5, ha=1.5, ap=10, **SIDEARM), gear=ankle_band(), **LEGF)
RC = dict(root='pin', at='back', axes=(0, 1, 1), **LEGF); RCB = {'ha': 2, 'ap': 12, **SIDEARM, 'pin': (0, .042, -.95)}; UPH = dict(hf=206, kb=92, lean=-124, bend=34)
fl('0484', 'reverse-crunch', 'Hip Raise with Bent Knees', 'co hf.5', [dict(hf=140, kb=104, ap=30), {**UPH, 'hf': 190, 'kb': 70}], 3.2, REP, {**RCB, 'ap': None}, **RC); based(); spec(keys=[dict(hf=140, kb=104, ap=30), {**UPH, 'hf': 190, 'kb': 70, 'ap': 20}]); fl('0138', 'reverse-crunch', 'Bottoms-Up', 'co hf.7', [dict(hf=93, kb=4), dict(hf=214, kb=116, lean=-122, bend=34)], 3.4, REP, RCB, **RC)
def ankle_cable(rope=False):
    def g_(g):
        g.mat(-1.5, .4); p = g.tower(1.30, .30, back=1); m = lambda i: (g.at('ankleL', i) + g.at('ankleR', i)) / 2; g.cable(p, m); [g.move(0, .125, .125, STRAP, lambda i, k=k: g.at('ankle' + k, i), lambda i, k=k: g.at('ankle' + k, i) + shin(g, k, i) * .045) for k in 'LR']
        if rope: q = g.tower(-2.05, .30); g.cable(q, g.rope(q, .20))
    return g_
fl('0873', 'reverse-crunch', 'Cable Reverse Crunch', 'co hf.6', [dict(hf=160, kb=92), dict(hf=214, kb=108, lean=-128, bend=36)], 3.0, REP, RCB, gear=ankle_cable(), **RC)
fl('0242', 'reverse-crunch', 'Cable Tuck Reverse Crunch', 'co hf.7', [dict(hf=93, kb=6, bend=6), dict(hf=184, kb=114, bend=30, lean=-86, nod=8)], 3.2, REP, {'ha': 2, 'ap': 12, 'u': (.40, .30, 1), 'el': (.6, .4, 1), 'eb': 128, 'tw': 90}, gear=ankle_cable(True), rig='grip', **LEGF)
fl('2312', 'reverse-crunch', 'Lying Elbow to Knee', 'co hf.5 ob.4', [dict(hf=142, kb=108), dict(hf=184, kb=116, bend=46, lean=-90, nod=16, el=(.7, -.8, .8))], 3.0, REP, {'ha': 3, 'ap': 14, **HEAD}, **LEGF); ALL[-1]['spec']['keys'][0]['el'] = HEAD['el']; based(el=None)
bk_ = get('bicycle-crunches')['spec']; fl('0972', 'bicycle-crunches', 'Band Bicycle Crunch', 'co ob.9 hf.7', bk_['keys'], 2.8, bk_['times'], bk_['base'], gear=ankle_band(), **LEGF)
A_ = {**BUG}; fl('0276', 'dead-bug', 'Dead Bug with Still Arms', 'co hf.5', alt(BUG, {**BUG, 'hfL': 101, 'kbL': 8}), 5.6, ALT, {'ha': 2, 'ap': 12, 'tw': 92}, **LEGF)
# --- twists, sitting
def pl_side(d=.32): return lambda g: disc_on(g, g.mid, lambda i: g.M[i][1][:, :3] @ X, d)
def tw(app, name, base={}, gear=matf(-.9, .7), like='dumbbell-russian-twist', t=38, sec=3.0, prop=None, arm='ik', m='ob co.9 hf.4', **kw): ex(name, m, [dict(twist=t, look=-t * .35), dict(twist=-t, look=t * .35)], sec, [(0, 0), (.06, 0), (.46, 1), (.56, 1), (.96, 0), (1, 0)], {'lean': -42, 'bend': 22, 'nod': 8, 'hf': 129, 'kb': 66, 'ha': 3, 'ap': 6, 'h': (-.05, -.20, .40), 'th': (0, 1, .1), 'el': (.7, -1, -.1), **base}, **{'root': 'rest', 'on': ('pelvis',), 'af': 'c', 'arm': arm, 'leg': 'fk', 'lf': 'w', 'gear': both(gear, pl_side()) if arm == 'ik' else gear, 'camera': (.9, .26, .9), 'rig': 'grip', **kw}); T(app, like)
def foot_hold(g): matf(-.9, .4)(g); y = g.at('ankleL')[1] + .075; z = g.at('ankleL')[2]; g.tube([-.36, y, z], [.36, y, z], .045, PAD); [g.beam([s * .36, 0, z], [s * .36, y, z], .05) for s in (-1, 1)]; g.beam([-.36, .03, z], [.36, .03, z], .05)
tw('0846 2371', 'Weighted Russian Twist with Feet Held', dict(hf=126, kb=74), foot_hold); tw('0845', 'Weighted Russian Twist with Legs Up', dict(hf=118, kb=18, ap=18, lean=-44), m='ob co.9 hf.6')
def tball(g): ball_low(g, ('pelvis', 'thigh'), .30, z=g.at('hips')[2] + .02, press=.03)
tw('0849', 'Weighted Seated Twist on Stability Ball', {**{k: None for k in ('hf', 'kb', 'ha', 'ap', 'nod')}, 'hip': (0, .60, -.30), 'lean': 0, 'bend': 0, 'fw': .13, 'fo': 14, 'fz': .12, 'kn': (.3, .4, 1), 'h': (-.05, -.26, .40)}, tball, root='fix', leg=None, lf=None, on=None); based(); m_ = ALL[-1]['spec']['modes']; [m_.pop(k) for k in ('leg', 'lf', 'on')]
tw('2329', 'Seated Spine Twist', {'lean': 0, 'bend': 0, 'nod': 0, 'hf': 101, 'kb': 13, 'ha': 2, 'ap': 4, 'h': None, 'th': None, 'u': (.10, -.10, 1), 'el': (1, -.2, 0), 'eb': 96, 'tw': 176}, arm='fk', like='bodyweight-russian-twist', t=42, sec=3.8, m='ob co.7 lb.3', rig='palm'); based()
# --- on a declined bench
decl('Negative Crunch', [dict(bend=20, lean=-66, nod=10), dict(bend=30, lean=-92, nod=12)], 4.0, LOWER, XCH, 'co ob.3 hf.3'); T('0634', 'decline-crunch')
TWS = lambda s: [dict(bend=2), dict(bend=36, lean=-86, nod=14, twist=s * 10), dict(bend=18, lean=-34, nod=6, twist=s * 34)]
decl('Decline Twisting Sit-Up', TWS(1) + TWS(-1)[1:], 6.6, [(0, 0), (.03, 0), (.12, 1), (.23, 2), (.28, 2), (.38, 1), (.48, 0), (.53, 0), (.62, 3), (.73, 4), (.78, 4), (.88, 3), (.98, 0), (1, 0)], HEAD, 'ob co hf.4'); T('0495', 'decline-sit-up')
decl('Weighted Decline Sit-Up', [dict(bend=2, u=(.055, -.05, 1)), dict(bend=36, lean=-86, nod=14, u=(.055, .30, 1)), dict(bend=14, lean=-22, nod=4, u=(.055, 1, .16))], 3.8, UPT, dict(el=(1, -.2, 0), eb=10, tw=90), rig='grip'); ALL[-1]['gear'] = both(lambda g: g.bench(False), plate_up()); T('3670', 'decline-sit-up')
# --- crunches under a pulley
KC = 'kneeling-cable-crunch'
def two_bands(y=2.1, z=-.55): return lambda g: (g.tube([-.6, y * g.S, z], [.6, y * g.S, z], .018, FRAME), [g.beam([s * .6, 0, z], [s * .6, y * g.S + .04, z], .06) for s in (-1, 1)], [g.box([s * .6, .025, z], [.07, .05, .7]) for s in (-1, 1)], [(g.stretch(V(s * .10, y * g.S, z), lambda i, k=k: g.grip(k, i), .024), g.handle(k, .045, BAND)) for s, k in SIDES_])
ALTT = lambda a, b: [a, b, mirror({**b})]
def crn(app, name, keys, base, gear, sec=3.0, times=REP, m='co ob.3', **kw): ex(name, m, keys, sec, times, base, **{'af': 'c', 'rig': 'grip', 'gear': gear, 'camera': (1, .24, .6), **kw}); T(app, KC)
BNH = dict(u=(.36, -.62, .85), el=(.5, -1, .1), eb=138, tw=96); STC = {**SW, 'lean': 0, **BNH}; KNM = dict(root='pin', at='knees', leg='fk', lf='w')
crn('0985', 'Band Kneeling Twisting Crunch', ALTT(dict(lean=4, bend=2), dict(lean=22, bend=46, nod=12, twist=30)), {**KN, **BNH}, both(lambda g: g.mat(-.6, .45), two_bands(2.0)), 5.2, ALT, 'ob co.9', **KNM)
crn('1005', 'Band Standing Crunch', [dict(lean=0, bend=0), dict(lean=10, bend=44, nod=12)], STC, two_bands()); crn('1007', 'Band Standing Twisting Crunch', ALTT(dict(lean=0, bend=0), dict(lean=10, bend=40, nod=10, twist=28)), STC, two_bands(), 5.2, ALT, 'ob co.9')
RB = lambda g, p: g.cable(p, g.rope(p, .27))
crn('0212', 'Cable Seated Crunch', [dict(lean=2, bend=0), dict(lean=16, bend=50, nod=14)], {**SEATB, **ROPEHEAD}, lambda g: (bench_seat(g), RB(g, g.tower(-1.05, 1.95))), root='fix'); crn('0874', 'Cable Standing Crunch with Rope', [dict(lean=4, bend=4), dict(lean=34, bend=54, nod=14)], {**SW, 'drop': .02, **ROPEHEAD}, lambda g: RB(g, g.tower(-.75, 2.1)))
def sbar(g): p = g.tower(.95, 2.05, back=1); g.bar(.12); g.cable(p, lambda i: g.mid(i))
crn('0226', 'Cable Standing Crunch', [dict(lean=0, bend=0, u=(.20, .62, .85), eb=78), dict(lean=30, bend=44, nod=10, u=(.18, .10, 1), eb=66)], {**SW, 'drop': .02, 'el': (.7, -1, .3), 'tw': 168}, sbar)
# --- machines
def legs_roll(g): crunch_machine(g); r = lambda i: (g.at('ankleL', i) + g.at('ankleR', i)) / 2 + V(0, .02, .10); g.move(0, .11, .11, PAD, lambda i: r(i) - X * .20, lambda i: r(i) + X * .20); a = V(.30, *((g.at('kneeL') + g.at('kneeR')) / 2)[1:]); g.move(1, .04, .04, FRAME, lambda i: a, lambda i: V(.30, *r(i)[1:])); g.rod(lambda i: r(i) + X * .20, lambda i: r(i) + X * .30, .014)
mc = get('machine-crunch')['spec']; vary('0600', 'machine-crunch', 'Lever Seated Leg Raise Crunch', 'co hf.6 ob.3 q.3', [dict(lean=-8, bend=0, hf=86, kb=84), dict(lean=2, bend=44, nod=10, hf=104, kb=46)], base=dict({k: None for k in ('fw', 'fo', 'fz', 'kn')}, ha=4, ap=0, hip=(0, .60, -.30)), leg='fk', lf='w', gear=legs_roll)
vary('1452', 'machine-crunch', 'Lever Seated Crunch', keys=[dict(lean=-10, bend=0), dict(lean=4, bend=46, nod=10)], base=dict(u=(.50, .55, .75), el=(1, -.4, .3), eb=126, tw=80)); 
def chest_pad(g):
    c = g.pad(('pelvis', 'thigh'), UP_, (.38, .38, .08), centre=g.at('hips') * V(0, 1, 1) + V(0, 0, .06)); g.beam([0, .03, c[2]], [0, c[1] - .07, c[2]], .08); C = lambda i, v: g.at('waist', i) + g.M[i][1][:, :3] @ V(*v); q = skin_part(g.b, ('chest',), 2); d = float((g.skin(('chest',)) - g.at('waist')) @ (g.M[0][1][:, :3] @ Z) @ np.eye(1)[0] if False else ((g.skin(('chest',)) - g.at('waist')) @ (g.M[0][1][:, :3] @ Z)).max()) + .055
    g.move(0, .11, .11, PAD, lambda i: C(i, (-.22, .30, d)), lambda i: C(i, (.22, .30, d))); ax = g.at('waist') * V(0, 1, 1) + V(0, -.04, 0)
    for s, k in SIDES_: g.move(1, .045, .045, FRAME, lambda i, s=s: V(s * .34, *ax[1:]), lambda i, s=s: C(i, (s * .34, .30, d))); g.rod(lambda i, s=s: C(i, (s * .20, .30, d)), lambda i, s=s: C(i, (s * .34, .30, d)), .016); g.beam([s * .34, 0, ax[2]], [s * .34, ax[1] + .04, ax[2]], .055)
    g.beam([-.34, .06, ax[2]], [.34, .06, ax[2]], .05); g.box([0, .03, c[2] - .1], [.07, .06, 1.0]); g.tower(c[2] - .60, .5, height=1.6)
vary('0595', 'machine-crunch', 'Lever Seated Crunch with Chest Pad', keys=[dict(lean=0, bend=0), dict(lean=14, bend=38, nod=10)], base=dict(u=(.20, -.30, 1), el=(1, -.5, -.2), eb=88, tw=176), gear=chest_pad, rig='palm')
def cable_seat(g): a, c = seat_back(g); p = V(0, 2.05, g.at('shoulderL')[2] - .28); q = g.tower(p[2] - .22, 2.05, height=2.2); g.beam([0, 2.10, q[2]], [0, 2.10, p[2]], .05); g.cable(q, p); g.cable(p, g.rope(p, .20))
vary('3760', 'machine-crunch', 'Lever Seated Crunch Under a High Pulley', keys=[dict(lean=-6, bend=0), dict(lean=10, bend=46, nod=12)], base=dict(ROPEHEAD), gear=cable_seat)
def twist_kneel(g):
    k = lambda i: (g.at('kneeL', i) + g.at('kneeR', i)) / 2; y = g.skin(('kneeL', 'kneeR', 'shinL', 'shinR') if False else ('shinL', 'shinR'))[:, 1].min(); d = lambda i: unit((g.at('kneeL', i) - g.at('kneeR', i)) * V(1, 0, 1)); f = lambda i: np.cross(d(i), Y); c = lambda i: V(0, y - .05, 0) + k(i) * V(1, 0, 1)
    g.move(1, .46, .09, PAD, lambda i: c(i) - f(i) * .42 * np.sign(f(0)[2]), lambda i: c(i) + f(i) * .10 * np.sign(f(0)[2])); h = g.at('hips'); g.tube([h[0], .05, h[2]], [h[0], y - .10, h[2]], .05, FRAME); g.box([0, .03, h[2]], [.7, .06, .7]); z = g.grip('L', 0)[2] + .16; g.beam([0, 0, z], [0, g.grip('L', 0)[1] + .25, z], .08); g.box([0, .03, z], [.6, .06, .3])
    for s, q in SIDES_: g.handle(q, .07); p = g.grip(q, 0); g.tube(p, [p[0], p[1], z], .014, FRAME)
    g.beam([g.grip('L', 0)[0], g.grip('L', 0)[1], z], [g.grip('R', 0)[0], g.grip('R', 0)[1], z], .04)
ex('Lever Kneeling Twist', 'ob co.7', [dict(pturn=34, twist=-34), dict(pturn=-34, twist=34)], 4.0, REP, dict(hip=(0, .96, 0), hf=4, kb=88, ha=3, ap=40, u=(.42, -.45, .75), el=(1, -.7, -.3), eb=62, tw=92), root='fix', leg='fk', af='c', rig='grip', gear=twist_kneel, camera=(.7, .24, 1)); T('0583', 'selectorized-torso-rotation-machine')
# --- planks
def EPK(ang, **m): return ep(0, **m)
a_k = np.degrees(np.arcsin((.042 + .235 - .16) / .93)); KPL = dict(lean=90 - a_k, hf=0, kb=42, ap=50)
def tapk(s): o = 'LR'['RL'.index(s)]; return {**KPL, **{q + o: v for q, v in fore(0).items()}, 'u' + s: (.10, -.55, .85), 'el' + s: (1, -.6, -.2), 'eb' + s: 142, 'tw' + s: 120, 'tw' + o: 180}
kr = {**KPL, **{q + s: v for q, v in fore(0).items() for s in 'LR'}, 'twL': 180, 'twR': 180}
ex('Kneeling Plank Shoulder Tap', 'co ob.6 fd.4 g.3', [kr, tapk('L'), tapk('R')], 4.0, ALT, {'ha': 2, 'nod': -8, 'pin': (0, .112, 0)}, root='pin', at='elbows', leg='fk', gear=matf(-1.5, .45), camera=(1, .22, .4)); T('3239', 'front-plank-on-elbows')
def back_plate(g): q = skin_part(g.b, ('chest', 'pelvis'), 2).pose(g.M[0]); c = g.at('waist') + g.M[0][1][:, :3] @ V(0, .02, 0); m = q[(abs(q[:, 0]) < .1) & (abs(q[:, 2] - c[2]) < .16)]; matf(-1.7, .45)(g); g.fix(0, .36, .36, RUBBER, V(0, m[:, 1].max() - .004, c[2]), V(0, m[:, 1].max() + .032, c[2]))
eplank('Weighted Front Plank', 'co g.4 fd.4 q.3', [ep(0), ep(1)], gear=back_plate); T('2135', 'front-plank-on-elbows')
eplank('Butt-Ups', 'co ob.5 fd.5 hf.3', [ep(0), {**ep(14), 'lean': 118, 'hf': 48, 'ap': -8, 'nod': 10}], 3.0, REP); T('0870', 'front-plank-on-elbows')
def roller_saw(g): matf(-1.9, .45)(g); y = lambda i: skinlow(g, i); 
def shin_roll(g):
    matf(-1.9, .5)(g); m = lambda i: (g.at('ankleL', i) + g.at('ankleR', i)) / 2; r = lambda i: V(0, .075, (m(i) * .5 + (g.at('kneeL', i) + g.at('kneeR', i)) / 2 * .5)[2]); a = r(0)[2]; mid = lambda i: V(0, .075, a + (r(i)[2] - a) * .5); g.move(0, .15, .15, 0x3A5A78, lambda i: mid(i) - X * .24, lambda i: mid(i) + X * .24)
RY = .075 * 2 + .045
def eps(th): s = np.degrees(np.arcsin((.042 + .235 * np.cos(np.radians(th)) - RY) / 1.15)); return dict(lean=90 - s, ap=48, **fore(th))
eplank('Roller Body Saw', 'co fd.6 la.4 g.3', [eps(-8), eps(28)], 3.4, REP, gear=shin_roll); T('2204', 'body-saw')
a, back, L = plank(0); HPB = {'el': (.6, .1, -.8), 'pin': (0, 0, -back - L), **PLEG}; HPM = dict(root='pin', at='tips', leg='fk', gear=matf(-1.7, .9), camera=(1, .22, .45)); hp = dict(lean=90 - a, ap=a - 24)
def pw(s): o = 'R' if s == 'L' else 'L'; return {**hp, 'h' + s: (.13, a and .60, .52), 'fl' + s: 0, 'hf' + o: -14, 'ap' + o: 10}
ex('Power Point Plank', 'co g.7 lb.5 fd.5', [dict(hp), {**hp, 'uL': (.10, 1, .12), 'elL': (1, 0, .2), 'ebL': 6, 'twL': 92, 'hfR': -13, 'apR': 14}, {**hp, 'uL': (.03, -1, .02), 'elL': (0, 0, -1), 'ebL': 6, 'twL': 170}][:2], 4.0, REP, {**HPB, 'h': (.19, 0, 0)}, arm='flat', **HPM); s_ = ALL[-1]['spec']; s_['keys'] = [dict(hp), {**hp, 'hL': (.17, .50, .55), 'hfR': -13, 'apR': 14}, {**hp, 'hR': (.17, .50, .55), 'hfL': -13, 'apL': 14}]; s_['times'] = ALT; ALL[-1]['seconds'] = 5.6; s_['modes'].update(at='shoulders'); s_['base']['pin'] = (0, .556, -.132); T('3665', 'hand-plank')
def st(s): o = 'R' if s == 'L' else 'L'; return {**hp, 'twist': 0, 'hL' if s == 'L' else 'hR': (-.115, .62, .02), 'hy' + s: 60, 'fw': .1}
ex('Shoulder Tap', 'co ob.6 fd.6 tr.4', [dict(hp), st('L'), st('R')], 3.6, ALT, {**HPB, 'h': (.17, 0, 0), 'ha': 7}, arm='flat', **HPM); T('3699', 'hand-plank')
mcb = get('mountain-climber')['spec']; mk = [dict(k) for k in mcb['keys']]; mk[0].update(haL=-16, twist=-8, pturn=10); mk[2].update(haR=-16, twist=8, pturn=-10)
ex('Cross-Body Mountain Climber', 'co ob.8 hf.7 fd.5', mk, 1.7, None, mcb['base'], flow=True, **SH); T('2466', 'mountain-climber')
# --- side planks
ESP = 'elbow-side-plank'
def abd(k): return dict(haR=k)
sidep('Side Bridge Hip Abduction', 'ob ab.9 co.8 g.6', [dict(haR=0), dict(haR=40)], 3.2, REP, HIPT); T('1774', ESP); sidep('Side Bridge with Hip Raise', 'ob co.8 ab.6 g.4', [dict(side=-15, pside=TILT + 11, pin=(.62, .235, 0)), dict(side=0)], 3.0, REP, HIPT); T('0705', ESP)
def bench_el(g): y = g.skin(('fore0L', 'fore1L'))[:, 1].min(); x, _, z = g.at('elbowL'); g.slab([x, y - .04, z + .12], UP_, (.34, 1.0, .08)); [(g.beam([x, 0, q], [x, y - .08, q], .06), g.box([x, .02, q], [.42, .04, .06])) for q in (z - .24, z + .48)]; g.box([.25, .006, .10], [1.3, .012, .75], BLUE, .005)
ex('Bodyweight Incline Side Plank', 'ob co.8 g.4 ab.5', [dict(side=-9, pside=62), dict(side=0, pside=56)], 3.2, REP, {**SP, **HIPT}, root='pin', at='ankleL', leg='fk', camera=(.25, .22, 1), gear=bench_el); T('3544', ESP)
def arc_plank(pt, **m): e = elbows_on(0); return dict(pturn=pt, **m)
e0 = elbows_on(0); RAISE = dict(uR=(1, .0, .05), elR=(0, 0, -1), ebR=5, twR=90)
FPT = dict(uL=(.02, -1, 0), elL=(0, 0, -1), ebL=90, twL=180)
ex('Front Plank with Twist', 'ob co.9 fd.4 g.3', [dict(lean=90 - e0, ap=e0 - 24, **fore(0)), dict(lean=88.5, pturn=80, twist=0, uL=(1, -.02, .06), elL=(0, -.2, -1), ebL=88, twL=180, uR=(1, .02, 0), elR=(0, -.2, -1), ebR=5, twR=90, ap=8)], 4.4, REP, {**PLEG, 'tw': 180, 'pin': (0, .056, 0), 'nod': 0, 'ha': 1.5}, root='pin', at='elbowL', leg='fk', gear=matf(-1.7, .45), camera=(.6, .22, 1)); T('0464', ESP)
ex('Dumbbell Side Plank with Rear Fly', 'ob co.9 rd.8 ub.5 fd.4', [dict(hp, uR=(.02, -.25, 1), elR=(1, 0, .1), ebR=12, twR=90), dict(pin=(0, .13, -back - L), lean=74, pturn=80, ap=8, uR=(1, .02, 0), elR=(0, -.2, -1), ebR=6, twR=90)], 4.0, REP, {**HPB, 'hL': (.02, 0, 0), 'ha': 1.5}, arm='fk', armL='flat', prop='dumbbell-small', held='R', **{**HPM, 'camera': (.6, .22, 1)}); T('3664', 'dumbbell-side-plank')
def leg_bench(g): q = g.at('ankleR'); y = g.skin(('footR',))[:, 1].min(); g.slab([q[0] + .02, y - .042, 0], UP_, (.36, 1.0, .08)); [(g.beam([q[0] + .02, 0, z], [q[0] + .02, y - .10, z], .06), g.box([q[0] + .02, .02, z], [.42, .04, .06])) for z in (-.36, .36)]
cp = get('copenhagen-plank')['spec']; ex('Side Plank Hip Adduction', 'ad ob.8 co.7 g.3', [dict(pside=95, side=-21, haL=2, haR=-2), dict(pside=87, side=0, haL=1, haR=1)], 3.6, REP, {**{k: v for k, v in cp['base'].items() if k not in ('hfL', 'kbL', 'uR', 'elR', 'ebR', 'twR')}, 'hfL': 0, 'kbL': 3, **HIPT}, gear=get('copenhagen-plank')['gear'], **cp['modes']); T('1775', 'copenhagen-plank')
# --- hanging
HK_ = 'hanging-knee-raises'; HL_ = 'hanging-leg-raise'
hang('Hanging Leg Hip Raise', 'co hf.8 fa.3 ob.4', dict(hf=140, kb=120, bend=34, lean=-22, bar=(.68, .20))); T('1764', HK_)
def ankle_db(g): rack(g); f = lambda i: (g.sole('L', i, -.03, .06) + g.sole('R', i, -.03, .06)) / 2; u = lambda i: g.M[i][g.J.index('footL')][:, :3] @ Y; [g.move(0, .115, .115, RUBBER, lambda i, s=s: f(i) + u(i) * s * .075, lambda i, s=s: f(i) + u(i) * s * .145) for s in (-1, 1)]; g.rod(lambda i: f(i) - u(i) * .08, lambda i: f(i) + u(i) * .08, .016)
hang('Weighted Hanging Leg Hip Raise', 'co hf.9 fa.4 ob.4', dict(hf=134, kb=110, bend=32, lean=-20, bar=(.69, .19)), gear=ankle_db); T('0866', HK_)
ob_ = lambda s: dict(hf=104, kb=108, bend=14, side=s * 20, pside=s * 12, twist=-s * 10, bar=(.74, .06), lean=-8); hang('Hanging Oblique Knee Raise', 'ob co.9 hf.7 fa.3', {}); spec(keys=[dict(hf=-2, kb=8, bar=(.75, 0), lean=-1), ob_(1), ob_(-1)], times=ALT); ALL[-1]['seconds'] = 5.4; T('1761', HK_)
def slings(g):
    for s, k in SIDES_: e = lambda i, k=k: g.at('elbow' + k, i); y = 2.55 * g.S; p = V(g.at('elbow' + k)[0], y, g.at('elbow' + k)[2]); g.move(1, .05, .008, STRAP, lambda i, e=e: e(i) + V(0, -.03, 0), lambda i, p=p: p); g.move(1, .15, .02, DARK, lambda i, k=k: g.at('elbow' + k, i) - V(0, .062, 0) - unit(g.at('elbow' + k, i) - g.at('shoulder' + k, i)) * .16, lambda i, k=k: g.at('elbow' + k, i) - V(0, .062, 0) + unit(g.at('elbow' + k, i) - g.at('shoulder' + k, i)) * .02)
    z = g.at('elbowL')[2]; y = 2.55 * g.S; g.tube([-.85, y, z], [.85, y, z], .02, FRAME); [(g.beam([s * .85, 0, z], [s * .85, y + .05, z], .07), g.box([s * .85, .025, z], [.08, .05, 1.1])) for s in (-1, 1)]
SLG = dict(hip=(0, 1.12, 0), u=(.55, .10, .80), el=(.3, -1, .2), eb=112, tw=92, ha=1.5, ap=26, sh=(0, .03, 0)); SLM = dict(root='fix', leg='fk', rig='grip', gear=slings, camera=(1, .14, .8))
ex('Arm Slings Hanging Knee Raise', 'co hf.8', [dict(hf=-1, kb=8), dict(hf=122, kb=108, bend=24, lean=-6, hip=(0, 1.15, .06))], 3.0, REP, SLG, **SLM); T('2355', HK_); ex('Arm Slings Hanging Straight Leg Raise', 'co hf.9 q.3', [dict(hf=-1, kb=6), dict(hf=134, kb=5, bend=28, lean=-10, hip=(0, 1.15, .06))], 3.4, REP, SLG, **SLM); T('2333', HL_)
hang('Wind Sprints', 'co hf.9 fa.3', {}); spec(keys=[dict(hfL=88, kbL=96, hfR=6, kbR=36), dict(hfR=88, kbR=96, hfL=6, kbL=36)], times=None, flow=True); ALL[-1]['spec'].update(times=[0, .5]); ALL[-1]['seconds'] = 1.5; based(bar=(.75, .02), lean=-3); T('0858', HK_)
LSF = {'h': (.21, 0, -.02), 'el': (.25, .2, -1), 'hf': 91, 'kb': 3, 'ha': 1.5, 'ap': 26, 'hy': 0}
ex('L-Sit on the Floor', 'co hf.9 tr.6 q.5 fd.3', [dict(hip=(0, .118, 0), lean=-4), dict(hip=(0, .172, -.03), lean=8, sh=(0, -.03, 0), bend=12)], 4.0, HOLD, LSF, root='fix', arm='flat', leg='fk', lf='w', gear=lambda g: g.mat(-.5, 1.1), camera=(1, .2, .6)); T('3419', 'l-sit-hold-parallel-bars')
cb = get('captains-chair-knee-raise')['spec']
sd = lambda s, h, k: {'hf': h, 'kb': k, 'haL': 2 - s * 24, 'haR': 2 + s * 24, 'bend': 10, 'lean': -3, 'side': s * 8}
def capt(app, name, keys, like, m='ob co.9 hf.8', sec=5.4): ex(name, m, keys, sec, ALT, {k: v for k, v in cb['base'].items() if k != 'ha'}, gear=captain, rig='grip', camera=(.9, .16, .9), **cb['modes']); T(app, like)
capt('0709', 'Side Hip Raise on Parallel Bars', [dict(hf=62, kb=88, ha=2), sd(1, 96, 100), sd(-1, 96, 100)], 'captains-chair-knee-raise'); capt('2802 2801', 'Twisted Leg Raise', [dict(hf=-1, kb=6, ha=2), sd(1, 84, 6), sd(-1, 84, 6)], 'captains-chair-knee-raise', 'ob co.9 hf.9 q.4')
# --- against a pull from the side
def rot(app, name, gear, base, m='ob co.8 fd.3', t=36, **kw): ex(name, m, [dict(twist=t, look=-8), dict(twist=-t, look=8)], 3.6, REP, {'h': (-.150, -.06, .60), 'th': (0, 1, 0), 'el': (.8, -1, -.2), **base}, **{'arm': 'ik', 'af': 'c', 'rig': 'grip', 'gear': gear, 'camera': (-.35, .24, 1), **kw}); T(app, 'cable-wood-chopper')
rot('2399', 'Cable Seated Twist', both(PB, side_cable(1.05)), SITP, root='fix'); rot('0243', 'Cable Twist', side_cable(1.35), {**SW, 'fw': .10, 'lean': 0, 'drop': .02})
def low_band(g): x = 1.25; g.beam([x + .04, 0, .10], [x + .04, 1.2, .10], .07); g.box([x + .04, .02, .10], [.4, .04, .5]); g.stretch(V(x, .55, .10), lambda i: g.mid(i), .024); [g.handle(k, .045, BAND) for k in 'LR']; g.mat(-.4, 1.1)
rot('1011', 'Band Seated Twist', low_band, dict(hip=(0, .135, 0), lean=0, hf=90, kb=8, ha=4, ap=0), root='fix', leg='fk', lf='w')
ex('Band Vertical Pallof Press', 'co ob.9 fd.5', [dict(h=(-.150, -.18, .22)), dict(h=(-.150, .60, .08))], 3.8, REP, {**SW, 'fw': .10, 'drop': .02, 'th': (0, .4, -1), 'el': (.8, -1, .1)}, arm='ik', rig='grip', gear=side_band(1.22), camera=(-.35, .24, 1)); T('1015', 'pallof-press')
ex('Cable Side Crunch', 'ob co.6', [dict(side=6), dict(side=-24, pside=-2)], 3.2, REP, {**SW, 'fw': .085, 'uL': (.42, .30, .35), 'elL': (1, -.8, .1), 'ebL': 118, 'twL': 92, 'uR': HANG['u'], 'elR': HANG['el'], 'ebR': 12, 'twR': 88}, root='balx', rig='grip', gear=lambda g: (lambda p: g.cable(p, g.d_handle('L', p)))(g.side_tower(-.52, 2.15, .10)), camera=(-.2, .22, 1)); T('0223', 'cable-side-bend')
