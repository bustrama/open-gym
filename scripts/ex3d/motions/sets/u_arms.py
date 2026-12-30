"""openGym: curls, extensions of the elbow and wrists."""
from opengym import *
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP
from sets.a_squat import smith, UP_, SIDES_
from sets.h_press import under, seat_back, STAND, SPLIT, REST, SITP, PB
from sets.i_raise import SW, SEATB, bench_seat, one_arm, R1, prone_incline, PRONEI, PIK
from sets.f_bench import lying, LIE
from sets.j_arms import *
from sets.j_arms import U, c, CAM, FT, HI, ROPEP, PRE, PU_, PE, OEB, SA, KB, BK, WR, SLOW, INCL, HAM
from sets.k_rows import KN, KNEEL
from sets.u_shoulders import flat_prone, PRF, seat_band
J = 'j_arms'
def cu(app, like, name, *a, **kw): curl(name, *a, **kw); return tag(app, J, like)
def spec(**kw): ALL[-1]['spec'].update(kw)
def based(**kw): b = ALL[-1]['spec']['base']; b.update(kw); [b.pop(k) for k in [k for k, v in b.items() if v is None]]
alt_ = lambda K: dict(keys=alternate(*K), times=ALT, sec=5.2)
one_ = lambda K: [R1(k) for k in K]
IN2 = ((0, 0, -1), (0, 0, -1)); CLOSE = ((.24, 0, -1), (.24, 0, -1)); WIDE = ((-.32, 0, -1), (-.32, 0, -1))
def blaster(g):
    """The arm blaster: a plate on a strap round the neck that keeps the elbows in front of the body."""
    e = (g.at('elbowL') + g.at('elbowR')) / 2; q = g.skin(('waist', 'chest')); z = q[(abs(q[:, 1] - e[1]) < .05) & (abs(q[:, 0]) < .06), 2].max() + .018; w = abs(g.at('elbowL')[0]) + .05
    g.box([0, e[1] + .01, z], [w * 1.55, .10, .012], STEEL); [g.beam([s * w * .76, e[1] + .01, z], [s * (w + .02), e[1] + .01, z - .075], .02, color=STEEL) for s in (-1, 1)]
    n = g.at('neck'); [g.beam([s * w * .55, e[1] + .05, z], [s * .075, n[1] - .02, n[2] + .115], .016, color=STRAP) for s in (-1, 1)]
BL = (.02, -1, .10), (.02, -1, .16)
def ballsit(g): y, z = sat_on(g); ball_low(g, ('pelvis', 'thigh'), .30, z=g.at('hips')[2] + .02, press=.03)
BALLS = {**SEATB, 'hip': (0, .60, -.30), 'fz': .14}; BS = dict(root='fix', gear=ballsit, base=BALLS)
UPL = dict(hfL=80, kbL=4, haL=4, apL=0); BSL = dict(root='fix', gear=ballsit, base={**BALLS, **UPL}, legL='fk', lf='w')
S1 = {**{k: v for k, v in REST.items()}}
KNEE = {'uR': (.30, -1, .42), 'elR': (1, 0, -.4), 'ebR': 46, 'twR': 120}     # the free hand on the thigh
SEAT_K = c((.16, -1, .0), (.12, -1, .12), tw=(70, 4)); SEAT_H = c((.16, -1, .0), (.12, -1, .12), tw=(88, 88))
OPEN = lambda y=.02, eb=122: [dict(u=(.30, -1, y), el=(-.80, 0, -1), eb=9, tw=20), dict(u=(.30, -1, y + .08), el=(-.95, 0, -1), eb=eb, tw=2)]
DB1 = dict(prop='dumbbell', held='L')
# --- standing
cu('2407', 'barbell-curl', 'Barbell Curl with Arm Blaster', keys=c(*BL, *IN2, tw=(2, 2)), gear=blaster); cu('2404', 'barbell-curl', 'EZ Bar Curl with Arm Blaster', keys=c(*BL, *IN2, tw=(14, 14)), prop='ez', gear=blaster)
cu('0446', 'close-grip-barbell-curl', 'Close-Grip EZ Bar Curl', keys=c(*U, *CLOSE, tw=(14, 14)), prop='ez'); cu('2741', 'wide-grip-barbell-curl', 'Wide-Grip EZ Bar Curl', keys=c(*U, *WIDE, tw=(14, 14)), prop='ez')
cu('0451', 'reverse-grip-barbell-curl', 'Reverse-Grip EZ Bar Curl', 'fa bi.7', c(*U, *IN2, tw=(164, 164), eb=(9, 122)), prop='ez')
cu('1683', 'barbell-drag-curl', 'Smith Machine Biceps Curl', keys=c((.06, -1, .0), (.10, -1, -.62), (0, 0, -1), (0, .2, -1), (14, 118), (2, 2)), prop='bar-heavy', gear=smith)
def hammer_bar(g):
    """A short bar with two handles across it, plates at both ends."""
    for s, k in SIDES_:
        g.handle(k, .06); o = lambda i, s=s, k=k: g.grip(k, i); f = lambda i, k=k: g.across(k, i); z = .075
        [g.rod(lambda i, e=e, o=o, f=f: o(i) * V(0, 1, 1) + f(i) * e * z + X * -.20, lambda i, e=e, o=o, f=f: o(i) * V(0, 1, 1) + f(i) * e * z + X * .20, .011) for e in (-1, 1)] if s > 0 else None
        g.rod(lambda i, o=o, f=f, s=s: o(i) * V(0, 1, 1) + X * s * .20 - f(i) * z, lambda i, o=o, f=f, s=s: o(i) * V(0, 1, 1) + X * s * .20 + f(i) * z, .013)
        g.rod(lambda i, o=o, s=s: o(i) * V(0, 1, 1) + X * s * .20, lambda i, o=o, s=s: o(i) * V(0, 1, 1) + X * s * .42, .020)
        g.move(0, .34, .34, RUBBER, lambda i, o=o, s=s: o(i) * V(0, 1, 1) + X * s * .26, lambda i, o=o, s=s: o(i) * V(0, 1, 1) + X * s * .305)
cu('0636', 'dumbbell-hammer-curl', 'Hammer Bar Curl', HM, c(*U, (.10, 0, -1), (.10, 0, -1), tw=(90, 90)), prop=None, gear=hammer_bar)
cu('2402', 'dumbbell-hammer-curl', 'Dumbbell Hammer Curl with Arm Blaster', HM, c(*BL, tw=(88, 88)), gear=blaster, **two_)
cu('0285', 'dumbbell-standing-single-arm-curl', 'Alternating Dumbbell Curl', **alt_(c(tw=(70, 4))), **two_); cu('2403', 'dumbbell-standing-single-arm-curl', 'Alternating Dumbbell Curl with Arm Blaster', gear=blaster, **alt_(c(*BL, tw=(4, 4))), **two_)
cu('2401', 'dumbbell-standing-single-arm-curl', 'Dumbbell Curl with Arm Blaster', keys=c(*BL, tw=(4, 4)), gear=blaster, **two_)
cu('2321', 'dumbbell-standing-single-arm-curl', 'Dumbbell Standing Inner Biceps Curl', keys=OPEN(), **two_)
cu('0023', 'dumbbell-standing-single-arm-curl', 'Barbell One-Arm Curl', keys=[R1(k) for k in c((.04, -1, .06), (.04, -1, .12), *IN2, tw=(2, 2))], base={**SW, 'uR': HIPS['u'], 'elR': HIPS['el'], 'ebR': 121, 'twR': 40}, prop='bar-light', held='L')
cu('0425', 'reverse-grip-barbell-curl', 'Dumbbell Standing One-Arm Reverse Curl', 'fa bi.7', one_(c(tw=(174, 174), eb=(9, 122))), base=one_arm, **DB1)
from sets.i_raise import steer
ex('Weight Plate Curl', BI, [dict(h=(.0, -.58, .16)), dict(h=(.0, -.38, .47)), dict(h=(.0, -.04, .36)), dict(h=(.0, -.38, .47))], 3.4, [0, .26, .5, .76], {**SW, 'th': (0, .85, .6), 'el': (.25, -1, -.6)}, gear=steer, arm='ik', rig='grip', flow=True); ALL[-1]['spec']['keys'][0]['th'] = (0, 1, .3); ALL[-1]['spec']['keys'][2]['th'] = (0, 1, .25); tag('0853', J, 'kettlebell-goblet-curl')
cu('0968', 'band-curl', 'Band Alternating Biceps Curl', prop=None, gear=under, **alt_(c(tw=(30, 4)))); cu('3123', 'band-curl', 'Resistance Band Seated Biceps Curl', keys=c((.16, -1, .06), (.14, -1, .14), tw=(30, 4)), base={**SITTING, 'lean': 0}, prop=None, root='fix', gear=seat_band)
# --- sitting
cu('1659', 'dumbbell-hammer-curl', 'Dumbbell Hammer Curl on Exercise Ball', HM, SEAT_H, **BS, **two_); cu('1669', 'dumbbell-standing-single-arm-hammer-curl', 'Dumbbell One-Arm Seated Hammer Curl', HM, one_(SEAT_H), base={**SITP, **KNEE}, root='fix', gear=PB, **DB1)
cu('1676', 'alternating-hammer-curl', 'Dumbbell Alternating Hammer Curl on Exercise Ball', HM, **alt_(SEAT_H), **BS, **two_); cu('1648', 'alternating-hammer-curl', 'Dumbbell Alternating Seated Hammer Curl', HM, **alt_(SEAT_H), base=SITP, root='fix', gear=PB, **two_)
cu('1649', 'seated-dumbbell-curl', 'Dumbbell Alternating Curl on Exercise Ball with Leg Raised', 'bi fa.5 co.4', **alt_(SEAT_K), **BSL, **two_); cu('1652', 'seated-dumbbell-curl', 'Dumbbell Curl on Exercise Ball with Leg Raised', 'bi fa.5 co.4', SEAT_K, **BSL, **two_)
cu('1679', 'seated-dumbbell-curl', 'Dumbbell One-Arm Curl on Exercise Ball with Leg Raised', 'bi fa.5 co.4', one_(SEAT_K), **{**BSL, 'base': {**BSL['base'], **KNEE}}, **DB1); cu('1650', 'seated-dumbbell-curl', 'Dumbbell Alternating Seated Curl on Exercise Ball', **alt_(SEAT_K), **BS, **two_)
cu('1668', 'seated-dumbbell-curl', 'Dumbbell One-Arm Seated Curl on Exercise Ball', keys=one_(SEAT_K), **{**BS, 'base': {**BALLS, **KNEE}}, **DB1); cu('0390', 'seated-dumbbell-curl', 'Dumbbell Seated Curl on Exercise Ball', keys=SEAT_K, **BS, **two_)
cu('1656', 'seated-dumbbell-curl', 'Dumbbell Curl in a V-Sit on Bosu Ball', 'bi co.7 fa.5 hf.4', c((.20, -1, .10), (.16, -1, .24), tw=(88, 6), eb=(20, 126)), base=dict(hip=(0, .34, -.10), lean=-24, bend=10, hf=74, kb=42, ha=5, ap=10, lf=None), root='fix', leg='fk', gear=lambda g: bosu(g, 0, float(g.at('hips')[2])), **two_)
cu('0393', 'seated-dumbbell-curl', 'Dumbbell Seated Inner Biceps Curl', keys=OPEN(.0), base=SITP, root='fix', gear=PB, **two_); cu('1458', 'barbell-curl', 'EZ Bar Seated Curl', keys=c((.03, -1, .24), (.03, -1, .22), *IN2, tw=(14, 14), eb=(50, 128)), base=SEATB, prop='ez', root='fix', gear=bench_seat)
def ball_in(k):
    def f(g):
        o = lambda i: g.grip(k, i) + unit(np.cross(g.across(k, i), g.grip(k, i) - g.at('elbow' + k, i))) * .06 * (1 if k == 'L' else -1)
        for r, h in ((.150, .02), (.140, .06), (.110, .095), (.06, .118)): g.move(0, r * 1.0, r * 1.0, 0x8C4A3A, lambda i, h=h: o(i) - Y * h * .6, lambda i, h=h: o(i) + Y * h * .6)
    return f
cu('0847', 'seated-dumbbell-curl', 'Medicine Ball One-Arm Curl on Exercise Ball', keys=one_(c((.16, -1, .0), (.12, -1, .12), tw=(4, 4))), **{**BS, 'base': {**BALLS, **KNEE}, 'gear': both(ballsit, ball_in('L'))}, prop=None)
# --- cables
def one_low(z=.55, y=.18, x=-.24): return lambda g: (lambda p: g.cable(p, g.d_handle('L', p)))(g.tower(z, y, x=x, back=1 if z > 0 else -1))
cu('1630', 'cable-bar-curl', 'Cable Close-Grip Curl', keys=c(*U, *CLOSE, tw=(2, 2)), prop=None, gear=FT(straight), camera=CAM); cu('1632', 'barbell-drag-curl', 'Cable Drag Curl', keys=c((.06, -1, .0), (.10, -1, -.80), (0, 0, -1), (0, .2, -1), (14, 118), (2, 2)), prop=None, gear=FT(straight), camera=CAM)
cu('0190', 'cable-bar-curl', 'Cable One-Arm Curl', keys=one_(c(tw=(20, 4))), base=one_arm, prop=None, gear=one_low(), camera=(-1, .24, .6)); cu('1413', 'cable-bar-reverse-grip-curl', 'Cable One-Arm Reverse Curl', 'fa bi.7', one_(c(tw=(174, 174), eb=(9, 122))), base=one_arm, prop=None, gear=one_low(), camera=(-1, .24, .6))
cu('1634', 'cable-bar-curl', 'Cable Lying Biceps Curl', keys=c((.05, -1, .10), (.05, -1, .16), *IN2, tw=(2, 2), eb=(12, 128)), base=lying(0), prop=None, gear=lambda g: (g.bench(False), straight(g, g.tower(1.15, .60, back=1))), **{**LIE(), 'camera': (1, .26, .45)})
cu('0182', 'cable-bar-curl', 'Cable Lying Close-Grip Curl', keys=[dict(u=(-.04, .02, 1), eb=12), dict(u=(-.04, .10, 1), eb=122)], base={**lying(0), 'el': (.12, -1, 0), 'tw': 2}, prop=None, gear=lambda g: (g.bench(False), straight(g, g.tower(g.at('neck')[2] - .75, 2.05))), **{**LIE(), 'camera': (1, .26, .45)})
LEANB = dict(hip=(0, .50, -.30), lean=36, bend=6, fw=.20, fo=24, fz=.10, kn=(.75, .4, .9))
cu('1641', 'cable-bar-curl', 'Cable Seated Curl', keys=c((.0, -1, .34), (.0, -1, .40), *IN2, tw=(2, 2), eb=(14, 124)), base=LEANB, prop=None, root='fix', gear=lambda g: (bench_seat(g), straight(g, g.tower(.75, .18, back=1))), camera=(1, .24, .7))
def two_low(z, y=.35, x=1.0): return lambda g: [(lambda p: g.cable(p, g.d_handle(k, p)))(g.side_tower(s * x, y, z)) for s, k in SIDES_]
cu('1645', 'dumbbell-incline-curl', 'Cable Two-Arm Incline Curl', keys=c((.42, -1, -.10), (.40, -1, .0), (-.5, 0, -1), (-.7, 0, -1), tw=(30, 4)), base=INCL, prop=None, root='fix', gear=lambda g: (g.bench(False), two_low(-.55)(g)), camera=(1, .3, .75))
# --- on an incline, flat on the back, on the belly
IB = dict(root='fix', gear=lambda g: g.bench(False), camera=(1, .26, .6)); IK = c((.16, -1, -.06), (.14, -1, .06), tw=(50, 4)); IH = c((.16, -1, -.06), (.14, -1, .06), tw=(88, 88)); IR = {'uR': (.30, -1, .40), 'elR': (1, 0, -.4), 'ebR': 40, 'twR': 110}
cu('0317', 'dumbbell-incline-curl', 'Dumbbell Incline One-Arm Curl', keys=one_(IK), base={**INCL, **IR}, **IB, **DB1); cu('0320', 'dumbbell-incline-hammer-curl', 'Dumbbell Incline One-Arm Hammer Curl', HM, one_(IH), base={**INCL, **IR}, **IB, **DB1)
cu('0322', 'dumbbell-incline-curl', 'Dumbbell Incline Inner Biceps Curl', keys=OPEN(-.04), base=INCL, **IB, **two_)
FLATK = c((.22, -1, -.34), (.18, -1, -.10), tw=(40, 4), eb=(9, 120))
cu('1661 0350', 'dumbbell-incline-curl', 'Dumbbell Lying Biceps Curl', keys=FLATK, base=lying(0), gear=lambda g: g.bench(False), **{**LIE(), 'camera': (1, .26, .6)}, **two_)
cu('1662', 'dumbbell-incline-curl', 'Dumbbell Lying Wide Curl', keys=[dict(u=(.62, -1, -.24), el=(-.5, 0, -1), eb=12, tw=10), dict(u=(.60, -1, -.10), el=(-.7, 0, -1), eb=118, tw=4)], base=lying(0), gear=lambda g: g.bench(False), **{**LIE(), 'camera': (1, .3, .6)}, **two_)
def front_end(g): c_ = g.pad(('chest', 'pelvis'), UP_, (.28, 1.25, .08), centre=V(0, 0, g.at('shoulderL')[2] - .66)); g.feet(c_, c_[2] - .42, c_[2] + .30, .5)
cu('0059', 'spider-curl', 'Barbell Lying Prone Curl', keys=[dict(eb=8), dict(eb=112)], base={**PRF, 'u': (.03, .16, 1), 'el': (0, -1, .1), 'tw': 2}, root='rest', on=('pelvis', 'chest'), leg='fk', af='c', gear=front_end, camera=(1, .24, .5)); based(floor=.62)
P1 = {**PRONEI, 'uR': (.26, -1, .16), 'elR': (.6, 0, -1), 'ebR': 24, 'twR': 90}; PW = {**PIK, 'af': 'w'}; PKEY = lambda tw, e=(0, 0, -1), eb=118: c((.02, -1, .06), (.02, -1, .16), e, e, tw=tw, eb=(8, eb))
cu('1665', 'spider-curl', 'Dumbbell One-Arm Prone Curl', keys=one_(PKEY((2, 2))), base=P1, **PW, **DB1); cu('1666', 'spider-curl', 'Dumbbell One-Arm Prone Hammer Curl', HM, one_(PKEY((88, 88))), base=P1, **PW, **DB1); cu('1667', 'spider-curl', 'Dumbbell One-Arm Reverse Spider Curl', 'fa bi.7', one_(PKEY((174, 174), eb=110)), base=P1, **PW, **DB1)
OUT_ = (-.10, 0, -1)
cu('0374', 'spider-curl', 'Dumbbell Prone Incline Curl', keys=PKEY((2, 2), OUT_), base=PRONEI, **PW, **two_); cu('1674', 'spider-curl', 'Dumbbell Prone Incline Hammer Curl', HM, PKEY((88, 88)), base=PRONEI, **PW, **two_); cu('1675', 'spider-curl', 'Dumbbell Reverse Spider Curl', 'fa bi.7', PKEY((174, 174), eb=110), base=PRONEI, **PW, **two_)
cu('0454', 'spider-curl', 'EZ Bar Spider Curl', keys=PKEY((14, 14)), base=PRONEI, prop='ez', **PW)
def stand_pad(sides=.50, names=('upperL', 'fore0L')):
    def f(g):
        u = unit(g.at('elbowL') - g.at('shoulderL')); n = unit(np.cross(u, X)); n = n if n[1] > 0 else -n; n = unit(n * V(0, 1, 1)); m = (g.at('elbowL') + u * .05) * V(0, 1, 1); k = g.pad(names, n, (sides, .28, .07), centre=m); b = k - n * .09
        g.beam([0, .03, b[2] + .10], b, .06); g.beam([0, .03, b[2] - .02], [0, .03, b[2] + .42], .06); [g.box([0, .025, z], [.5, .05, .06]) for z in (b[2] + .06, b[2] + .42)]
    return f
SPB = {**SW, 'lean': 20, 'drop': .02, 'u': (0, -.95, .50), 'el': (0, -.5, -.9), 'nod': 8, 'fw': .10}; SPO = dict(gear=stand_pad(), camera=(1, .26, .6))
cu('1628', 'spider-curl', 'EZ Bar Standing Spider Curl', keys=[dict(eb=12), dict(eb=122)], base={**SPB, 'tw': 14}, prop='ez', **SPO)
SP1 = {**SPB, 'u': None, 'el': None, 'uL': (-.04, -.95, .50), 'elL': (0, -.5, -.9), 'uR': (-.10, -.95, .55), 'elR': (.6, -.4, -.8), 'ebR': 62, 'twR': 120}
SP1 = {k: v for k, v in SP1.items() if v is not None}
ZOT = lambda s='': [dict([('eb' + s, 14), ('tw' + s, 4)]), dict([('eb' + s, 122), ('tw' + s, 4)]), dict([('eb' + s, 116), ('tw' + s, 172)]), dict([('eb' + s, 14), ('tw' + s, 172)])]
ZT = [(0, 0), (.03, 0), (.32, 1), (.35, 1), (.48, 2), (.51, 2), (.84, 3), (.87, 3), (.98, 0), (1, 0)]
cu('0428', 'dumbbell-preacher-curl', 'Dumbbell Standing One-Arm Preacher Curl', keys=[dict(ebL=12), dict(ebL=122)], base={**SP1, 'twL': 4}, **SPO, **DB1); cu('2293', 'dumbbell-preacher-curl', 'Dumbbell Standing Zottman Preacher Curl', 'bi fa.9', ZOT('L'), base=SP1, times=ZT, sec=5.2, **SPO, **DB1)
# --- concentration
CB = next(e for e in ALL if e['id'] == 'dumbbell-concentration-curl')['spec']; CK, CBASE = CB['keys'], CB['base']; CMOD = dict(root='fix', camera=(-.5, .22, 1))
def box_seat(g): y, z = sat_on(g); g.box([0, y / 2, z - .10], [.52, y, .42], 0x8A6B4A, .015)
cu('0976', 'dumbbell-concentration-curl', 'Band Concentration Curl', keys=CK, base=CBASE, prop=None, gear=lambda g: (box_seat(g), g.wrap(g.underfoot('L'), lambda i: g.grip('L', i), V(-.6, 0, 1)), g.handle('L')), **CMOD)
cu('1631 1642', 'dumbbell-concentration-curl', 'Cable Concentration Curl', keys=CK, base=CBASE, prop=None, gear=lambda g: (bench_seat(g), (lambda p: g.cable(p, g.d_handle('L', p)))(g.tower(.95, .16, x=0, back=1))), **CMOD)
cu('0353', 'dumbbell-concentration-curl', 'Dumbbell Concentration Curl on Exercise Ball', keys=CK, base={**CBASE, 'hip': (0, .57, -.30), 'fw': .22}, gear=ballsit, **CMOD, **DB1); cu('0403', 'dumbbell-concentration-curl', 'Dumbbell Reverse-Grip Concentration Curl', 'fa bi.8', [{**CK[0], 'twL': 160}, {**CK[1], 'twL': 172, 'ebL': 112}], base=CBASE, gear=bench_seat, **CMOD, **DB1)
# --- preacher bench
def preacher(g, sides=.50):
    """Like the one of the set, with the pad further down the arms, so that it stays clear of the chest."""
    u = unit(g.at('elbowL') - g.at('shoulderL')); n = unit(np.cross(u, X)); n = n if n[1] > 0 else -n; n = unit(n * V(0, 1, 1)); m = (g.at('elbowL') + u * .05) * V(0, 1, 1); k = g.pad(('upperL', 'fore0L'), n, (sides, .28, .06), centre=m); t = np.cross(X, n); g.beam([0, .03, k[2]], k - n * .10, .06)
    h = g.pad(('pelvis', 'thigh'), UP_, (.36, .34, .08), centre=g.at('hips') * V(0, 1, 1) + V(0, 0, .04)); g.beam([0, .03, h[2]], [0, h[1] - .07, h[2]], .07); g.beam([0, .03, h[2] - .15], [0, .03, k[2] + .12], .06); [g.box([0, .025, z], [.55, .05, .07]) for z in (h[2] - .15, k[2] + .12)]
def pr(app, like, *a, **kw): pre(*a, **{'gear': preacher, **kw}); return tag(app, J, like)
P1A = {'uL': (.02, -.80, .72), 'elL': V(*PE), 'uR': (.02, -.80, .72), 'elR': V(*PE) + V(.4, 0, 0), 'ebR': 60, 'twR': 120}
def pr1(app, like, name, m=BI, tw=2, eb=(14, 122), keys=None, **kw):
    pre(name, m, tw, **{'prop': 'dumbbell', 'held': 'L', 'gear': preacher, **kw}); spec(keys=keys or [dict(ebL=eb[0]), dict(ebL=eb[1])]); based(u=None, el=None, tw=None, twL=tw, **P1A); return tag(app, J, like)
def pgear(f, z=1.25, y=.18, x=0): return lambda g: (preacher(g), f(g, g.tower(z, y, x=x, back=1)))
ONEH = lambda g, p: g.cable(p, g.d_handle('L', p)); PC, HP, RP = 'ez-bar-preacher-curl', 'dumbbell-hammer-preacher-curl', 'ez-bar-reverse-preacher-curl'
pr('0070', PC, 'Barbell Preacher Curl', prop='bar-light'); pr('0195', PC, 'Cable Preacher Curl', prop=None, gear=pgear(straight)); pr('1627', PC, 'EZ Bar Close-Grip Preacher Curl', tw=14, e=(.24, 0, 0)); based(u=(-.05, -.80, .72))
pr('0081', RP, 'Barbell Reverse Preacher Curl', 'fa bi.7', 176, 'bar-light', eb=(14, 112)); pr('0209', RP, 'Cable Reverse Preacher Curl', 'fa bi.7', 176, None, eb=(14, 112), gear=pgear(straight)); pr('0384', RP, 'Dumbbell Reverse Preacher Curl', 'fa bi.7', 174, 'dumbbell', 'LR', eb=(14, 112))
pr1('1635', RP, 'Cable One-Arm Reverse Preacher Curl', 'fa bi.7', 174, (14, 112), prop=None, held=None, gear=pgear(ONEH, x=-.18)); pr1('1414', RP, 'Dumbbell One-Arm Reverse Preacher Curl', 'fa bi.7', 174, (14, 112)); pr1('1633', PC, 'Cable One-Arm Preacher Curl', prop=None, held=None, gear=pgear(ONEH, x=-.18))
pr1('0372', PC, 'Dumbbell One-Arm Preacher Curl'); pr1('1663', HP, 'Dumbbell One-Arm Hammer Preacher Curl', HM, 88); PALT = [dict(eb=14), dict(ebL=14, ebR=122), dict(ebL=122, ebR=14)]
def pal(app, like, name, m, tw): pre(name, m, tw, 'dumbbell', 'LR'); spec(keys=alternating([dict(eb=14), dict(eb=122)]), times=ALT); ALL[-1]['seconds'] = 5.2; tag(app, J, like)
pal('1647', PC, 'Dumbbell Alternating Preacher Curl', BI, 4); pal('1646', HP, 'Dumbbell Alternating Hammer Preacher Curl', HM, 88)
pr('2294', PC, 'Dumbbell Zottman Preacher Curl', 'bi fa.9', 4, 'dumbbell', 'LR'); spec(keys=ZOT(), times=ZT); ALL[-1]['seconds'] = 5.2; based(tw=None)
pr('1639', HP, 'Cable Rope Hammer Preacher Curl', HM, 90, None, gear=pgear(lambda g, p: g.cable(p, g.rope(p, .11)))); based(u=(-.06, -.80, .72))
def rope1(g, p): t = lambda i: g.grip('L', i) + unit(p - g.grip('L', i)) * .16; g.rod(t, lambda i: g.grip('L', i) - unit(p - g.grip('L', i)) * .08, .0135, 0x4A4F57); g.cable(p, t)
pr1('1640', HP, 'Cable Rope One-Arm Hammer Preacher Curl', HM, 88, prop=None, held=None, gear=pgear(rope1, x=-.18))
pr('1615', 'machine-preacher-curl', 'Lever Hammer-Grip Preacher Curl', HM, 88, None, gear=lambda g: tri_like(g)); pr('1616', 'machine-preacher-curl', 'Lever Reverse-Grip Preacher Curl', 'fa bi.7', 174, None, eb=(14, 112), gear=preacher_machine)
def tri_like(g):
    preacher(g); ax = (g.at('elbowL') + g.at('elbowR')) / 2; [g.lever(ax, lambda i: g.mid(i), s * .34) for s in (-1, 1)]; [g.handle(k) for k in 'LR']; g.rod(lambda i: V(-.34, *g.mid(i)[1:]), lambda i: V(.34, *g.mid(i)[1:]), .013); [g.beam([s * .34, 0, ax[2]], [s * .34, ax[1], ax[2]], .05) for s in (-1, 1)]; g.tower(ax[2] + .62, .5, back=1, height=1.5)
def high_curl(g):
    a, c_ = seat_back(g); e = g.at('elbowL') * .5 + g.at('elbowR') * .5; k = g.pad(('upperL', 'fore0L'), UP_, (.62, .22, .07), centre=(g.at('elbowL') * .75 + g.at('shoulderL') * .25) * V(0, 1, 1)); g.beam([0, .03, k[2] + .20], [0, k[1] - .05, k[2] + .05], .07); [g.lever(e, lambda i: g.mid(i), s * .38) for s in (-1, 1)]; [g.beam([0, e[1] - .06, k[2]], [s * .38, e[1], e[2]], .04) for s in (-1, 1)]; [g.handle(q) for q in 'LR']; g.rod(lambda i: V(-.38, *g.mid(i)[1:]), lambda i: V(.38, *g.mid(i)[1:]), .013); g.tower(e[2] + .75, .5, back=1, height=1.5); g.box([0, .03, (k[2] + .20 + e[2] + .7) / 2], [.10, .05, .6])
ex('Lever Biceps Curl with Elbows High', BI, [dict(eb=16), dict(eb=118)], 3.2, REP, {**SITTING, 'u': (.22, .02, 1), 'el': (0, -1, 0), 'tw': 4}, root='fix', rig='grip', gear=high_curl, camera=(1, .26, .7)); tag('0575', J, 'machine-preacher-curl')
OB = next(e for e in ALL if e['id'] == 'dumbbell-single-arm-incline-bench-preacher-curl')['spec']
cu('1672', 'dumbbell-single-arm-incline-bench-preacher-curl', 'Dumbbell One-Arm Zottman Preacher Curl', 'bi fa.9', ZOT('L'), base={k: v for k, v in OB['base'].items() if k != 'twL'}, times=ZT, sec=5.2, root='high', gear=lambda g: over_x(g), camera=(-1, .24, .5), **DB1)
cu('0422', 'dumbbell-single-arm-incline-bench-preacher-curl', 'Dumbbell Standing One-Arm Curl Over Incline Bench', keys=[dict(ebL=12), dict(ebL=118)], base={**OB['base'], 'lean': 14, 'uL': (.02, -.95, .42), 'elL': (0, -.45, -.9)}, root='high', gear=lambda g: over_x(g), camera=(-1, .24, .5), **DB1)
# --- triceps
def pu(app, like, *a, **kw): push(*a, **kw); return tag(app, J, like)
pu('2406', 'reverse-grip-tricep-pushdown', 'Reverse-Grip Tricep Pushdown with Arm Blaster', 12, both(blaster, HI(straight)), base=dict(lean=4, u=(.02, -1, .14)), e=(104, 8)); pu('2405', 'machine-cable-v-bar-push-downs', 'V-Bar Tricep Pushdown with Arm Blaster', 132, both(blaster, HI(vbar)), base=dict(lean=4, u=(-.02, -1, .14)), e=(104, 8))
pu('0231 1723', 'cable-single-arm-rope-pushdown', 'Cable One-Arm Tricep Pushdown', None, lambda g: (lambda p: g.cable(p, g.d_handle('L', p)))(g.tower(.56, 1.98, x=-.2, back=1)), keys=[dict(ebL=106), dict(ebL=8)], base={**REST, 'tw': None, 'u': None, 'el': None, 'uL': (.05, -1, .10), 'elL': (0, 0, -1), 'twL': 176}); based()
def ov(app, like, *a, **kw): over(*a, **kw); return tag(app, J, like)
FAR = dict(lean=62, drop=.07, u=(-.02, 1, .10), nod=-4); FARK = [dict(eb=108), dict(eb=8)]
ov('1724', 'cable-rope-overhead-tricep-extension', 'Cable Rope High-Pulley Overhead Tricep Extension', BK(ROPEP, 1.98), base={**FAR, 'u': (-.08, 1, .10)}, keys=FARK, af='c'); ov('1722', 'cable-overhead-straight-bar-extensions', 'Cable High-Pulley Overhead Tricep Extension', BK(straight, 1.98), tw=172, base=FAR, keys=FARK, af='c')
IT = dict(hip=(0, .53, -.40), lean=-42, fw=.135, fo=18, fz=.0, kn=(.35, .8, .8), nod=10, bend=-3, drop=None); BKI = lambda at, y=.95: (lambda g: (g.bench(False), at(g, g.tower(g.at('neck')[2] - 1.0, y))))
def ovi(app, like, name, gear, tw=92, prop=None, held=None, keys=None, base={}, **kw): ex(name, 'tr', keys or [dict(eb=112), dict(eb=10)], 3.2, REP, {**{k: v for k, v in IT.items() if v is not None}, 'u': (.0, .80, .62), 'el': (.12, .8, -.4), 'tw': tw, **base}, root='fix', rig='overhead', gear=gear, prop=prop, held=held, camera=(1, .26, .5), **kw); tag(app, J, like)
ovi('1725', 'cable-rope-overhead-tricep-extension', 'Cable Rope Incline Tricep Extension', BKI(ROPEP), base=dict(u=(-.06, .80, .62))); ovi('0173', 'cable-overhead-straight-bar-extensions', 'Cable Incline Tricep Extension', BKI(straight), tw=172); ovi('1733', 'dumbbell-seated-overhead-tricep-extension', 'Dumbbell Incline Two-Arm Extension', lambda g: g.bench(False), prop='dumbbell', held='LR')
def across_bench(g): e = (g.at('elbowL') + g.at('elbowR')) / 2; y = min(g.skin(('upperL', 'fore0L'))[:, 1]) - .002; bench_at(g, -.60, .60, y, e[2] + .02); g.mat(-1.0, .2); straight(g, g.tower(g.at('hips')[2] - .45, 2.1))
ex('Cable Kneeling Tricep Extension', 'tr', [dict(eb=112), dict(eb=10)], 3.2, REP, {**KN, 'lean': 74, 'hf': 74, 'kb': 100, 'u': (.0, .42, 1), 'el': (.1, 1, -.35), 'tw': 172, 'nod': -4}, af='c', rig='overhead', gear=across_bench, camera=(1, .24, .5), **KNEEL); tag('0176', J, 'cable-overhead-straight-bar-extensions'); based(lean=78, hf=78)
ov('0194', 'cable-overhead-tricep-press', 'Cable Standing Rope Overhead Tricep Extension', BK(ROPEP, .20), base=dict(u=(-.06, 1, .10), lean=2, nod=0), keys=[dict(eb=122), dict(eb=10)])
def alt_ov(g):
    for s, k in SIDES_: p = g.tower(g.at('hips')[2] - .95, .25, x=s * .2, stack=s > 0); g.cable(p, g.d_handle(k, p))
ov('0149', 'single-arm-overhead-cable-extension', 'Cable Alternating Tricep Extension', alt_ov, base=dict(u=(.06, 1, .12), lean=4), keys=alternating([dict(eb=120), dict(eb=8)]), camera=(1, .24, .5)); spec(times=ALT); ALL[-1]['seconds'] = 5.2
ov('1727', 'single-arm-overhead-cable-extension', 'Cable Reverse-Grip One-Arm Overhead Tricep Extension', lambda g: (lambda p: g.cable(p, g.d_handle('L', p)))(g.tower(g.at('hips')[2] - .95, .30, x=-.2)), base={**SA, 'lean': 6, 'twL': 4}, keys=[dict(ebL=118), dict(ebL=8)], camera=(-1, .24, .5))
SAS = {k: v for k, v in SA.items() if k != 'lean'}
def sitov(app, like, name, keys, base, gear, seat=SEATB, **kw): ex(name, 'tr', keys, 3.2, REP, {**seat, 'lean': 0, 'nod': 4, **base}, root='fix', rig='overhead', gear=gear, camera=(1, .24, .6), **kw); return tag(app, J, like)
sitov('0362', 'single-arm-tricep-extension', 'Dumbbell One-Arm Seated Tricep Extension', [dict(ebL=122), dict(ebL=8)], SAS, bench_seat, **DB1); sitov('1738', 'single-arm-tricep-extension', 'Dumbbell Seated Reverse-Grip One-Arm Tricep Extension', [dict(ebL=122), dict(ebL=8)], {**SAS, 'twL': 6}, PB, SITP, **DB1)
FP = [dict(eb=118), dict(eb=10)]; FB = lambda tw=172, w=.02: dict(u=(w, 1, .14), el=(.12, .3, 1), tw=tw); DSO = 'dumbbell-seated-overhead-tricep-extension'
sitov('1747', DSO, 'EZ Bar French Press on Exercise Ball', FP, FB(164), ballsit, BALLS, prop='ez'); sitov('0453', DSO, 'EZ Bar Seated Tricep Extension', FP, FB(164), bench_seat, prop='ez'); sitov('1718', DSO, 'Barbell Seated Close-Grip Behind-the-Neck Tricep Extension', FP, FB(172, -.06), bench_seat, prop='bar-light'); sitov('0092', DSO, 'Barbell Seated Overhead Tricep Extension', FP, FB(172, .06), bench_seat, prop='bar-light')
sitov('2189', DSO, 'Dumbbells Seated Tricep Extension', FP, FB(92, .04), PB, SITP, prop='dumbbell', held='LR'); sitov('0637', DSO, 'Hammer Bar Seated Tricep Extension', FP, FB(90, -.02), both(bench_seat, hammer_bar))
for app, name, tw, prop in (('1749', 'EZ Bar Standing French Press', 164, 'ez'), ('0109', 'Barbell Standing Overhead Tricep Extension', 172, 'bar-light')): ex(name, 'tr', FP, 3.2, REP, {**SW, 'lean': 0, 'nod': 4, **FB(tw, .03)}, rig='overhead', prop=prop, camera=(1, .24, .6)); tag(app, J, DSO)
old = next(e for e in ALL if e['id'] == DSO); vary('0389', DSO, 'Dumbbell Seated Bench Tricep Extension', gear=bench_seat, base=dict(SEATB, lean=-2))
# --- kickbacks
KM = 'tr rd.3'; KO = dict(af='c', camera=(1, .24, .5)); KU = dict(u=(.10, -1, -.10), el=(0, 0, -1), tw=90); K2 = [dict(eb=92), dict(eb=6)]; K1 = [dict(ebL=92), dict(ebL=6)]; DKB = 'dumbbell-tricep-kickback'
def kb(app, name, keys, base, sec=3.0, times=REP, **kw): ex(name, KM, keys, sec, times, base, **{**KO, 'rig': 'grip', **kw}); return tag(app, J, DKB)
SEATK = dict(hip=(0, .50, -.34), lean=62, bend=6, fw=.10, fo=8, fz=.10, kn=(.2, .5, 1), nod=-8, **KU); sk = dict(root='fix', gear=bench_seat); RKN = {'uR': (.10, -.62, .8), 'elR': (.8, 0, -.5), 'ebR': 40, 'twR': 120}
split_ = lambda b: {**{k: v for k, v in b.items() if k not in ('u', 'el', 'tw')}, 'uL': (.10, -1, -.10), 'elL': (0, 0, -1), 'twL': 90}
kb('0394 1737', 'Dumbbell Seated Kickback', K2, SEATK, prop='dumbbell', held='LR', **sk); kb('1730', 'Dumbbell Seated Alternating Kickback', alternating(K2), SEATK, 5.2, ALT, prop='dumbbell', held='LR', **sk); kb('0398', 'Dumbbell Seated One-Arm Kickback', K1, {**split_(SEATK), **RKN}, **DB1, **sk)
kb('1739', 'Dumbbell Standing Alternating Kickback', alternating(K2), KB, 5.2, ALT, prop='dumbbell', held='LR'); kb('1740', 'Dumbbell Standing Bent-Over One-Arm Kickback', K1, {**split_(KB), 'uR': (.10, -.72, .72), 'elR': (.8, 0, -.5), 'ebR': 30, 'twR': 120}, **DB1)
kb('0354', 'Dumbbell One-Arm Kickback in a Split Stance', K1, {**SPLIT, 'lean': 52, 'drop': .06, 'uL': (.10, -1, -.10), 'elL': (0, 0, -1), 'twL': 90, 'uR': (.06, -.76, .66), 'elR': (.8, 0, -.5), 'ebR': 34, 'twR': 110}, root='high', **DB1)
kb('1742', 'Dumbbell Kickback on One Leg', K2, {**KB, 'lean': 64, 'hfR': -18, 'kbR': 40, 'haR': 0, 'apR': 40, 'fwL': .012, 'drop': .05}, legR='fk', lf='w', prop='dumbbell', held='LR')
from sets.k_rows import knee_bench
ROWB = {'hip': (0, .895, 0), 'lean': 82, 'fwL': .115, 'foL': 12, 'fzL': -.02, 'knL': (.2, 0, 1), 'hfR': -2, 'kbR': 88, 'haR': 0, 'apR': 62, 'hR': (.19, .475, .50), 'thR': (-1, 0, .2), 'elR': (.4, 0, -1), 'nod': -14, 'uL': (.10, -1, -.10), 'elL': (0, 0, -1), 'twL': 90}
kb('0333', 'Dumbbell One-Arm Kickback with a Knee on the Bench', K1, ROWB, armR='ik', hand='w', root='fix', legR='fk', lf='w', gear=knee_bench, **DB1); ALL[-1]['camera'] = (-1, .24, .6)
kb('1734', 'Dumbbell Kickbacks over an Exercise Ball', K2, {**KN, 'lean': 66, 'hf': 40, 'kb': 68, 'nod': -10, **KU}, prop='dumbbell', held='LR', gear=lambda g: (g.mat(-1.0, .9), ball_low(g, ('waist', 'chest'), .30, dz=.06)), **KNEEL)
def two_kick(g):
    for s, k in SIDES_: p = g.tower(1.15, .55, x=s * .16, stack=s > 0, back=1); g.cable(p, g.d_handle(k, p))
kb('1728', 'Cable Two-Arm Tricep Kickback', K2, {**KB, 'lean': 60}, gear=two_kick)
# --- wrists over a bench, on the thighs
def wr(app, like, *a, **kw): wrist(*a, **kw); return tag(app, J, like)
UPK, DNK = [dict(wr=-42), dict(wr=44)], [dict(wr=42), dict(wr=-40)]; NTK = [dict(hd=-24), dict(hd=22)]
OVB = {**KN, 'lean': 42, 'bend': 10, 'hf': 30, 'kb': 78, 'u': (.0, -.80, .62), 'el': (.05, -.5, -.8), 'eb': 52, 'nod': 10}
def forearm_bench(g): y = min(g.skin(('fore0L', 'fore0R'))[:, 1]) - .001; e = (g.at('elbowL') + g.at('wristL')) / 2; bench_at(g, -.60, .60, y, e[2] - .02, wide=.26); g.mat(-1.0, .15)
def ob(app, like, name, keys, tw, prop, held, base={}, gear=None): ex(name, 'fa', keys, 2.6, REP, {**OVB, 'tw': tw, **base}, rig='grip', prop=prop, held=held, gear=gear or forearm_bench, camera=(1, .28, .7), **KNEEL); return tag(app, J, like)
WC, WE, BW = 'dumbbell-wrist-curl', 'dumbbell-wrist-extension', 'barbell-wrist-curl'
ob('1412 0126', BW, 'Barbell Wrist Curl over a Bench', UPK, 2, 'bar-empty', None); ob('1411 0082', WE, 'Barbell Reverse Wrist Curl over a Bench', DNK, 176, 'bar-empty', None); ob('0369', WC, 'Dumbbell Wrist Curl over a Bench', UPK, 2, 'dumbbell', 'LR'); ob('0368', WE, 'Dumbbell Reverse Wrist Curl over a Bench', DNK, 176, 'dumbbell', 'LR')
ob('0365', WC, 'Dumbbell Neutral Wrist Curl over a Bench', NTK, 90, 'dumbbell', 'LR')
OV1 = {k: v for k, v in OVB.items() if k not in ('u', 'el', 'eb')}; OV1.update(uL=(.0, -.80, .62), elL=(.05, -.5, -.8), ebL=52, uR=(.10, -.80, .62), elR=(.9, -.4, -.6), ebR=96, twR=150)
def ob1(app, like, name, keys, tw): ob(app, like, name, [{k + 'L': v for k, v in q.items()} for q in keys], None, 'dumbbell', 'L', dict(twL=tw)); b = ALL[-1]['spec']['base']; [b.pop(k) for k in ('u', 'el', 'eb', 'tw')]; b.update(OV1); b['twL'] = tw; ALL[-1]['camera'] = (-1, .28, .7)
ob1('0367', WC, 'Dumbbell One-Arm Wrist Curl over a Bench', UPK, 2); ob1('1441', WE, 'Dumbbell One-Arm Reverse Wrist Curl over a Bench', DNK, 176); ob1('0366', WC, 'Dumbbell One-Arm Neutral Wrist Curl over a Bench', NTK, 90)
wr('1426', BW, 'Smith Machine Seated Wrist Curl', 'fa', 2, 'bar-heavy', None, gear=both(bench_seat, smith)); wr('0079', WE, 'Barbell Reverse Wrist Curl', 'fa', 176, 'bar-empty', None, keys=DNK); wr('0397', WC, 'Dumbbell Seated Neutral Wrist Curl', 'fa', 90, 'dumbbell', 'LR', keys=NTK)
W1 = {'uL': (.0, -1, .16), 'elL': (0, 0, -1), 'ebL': 80, 'uR': (.06, -1, .30), 'elR': (.8, 0, -.8), 'ebR': 62, 'twR': 160}
def w1(app, like, name, keys, tw, gear=bench_seat, prop='dumbbell', held='L'):
    wrist(name, 'fa', tw, prop, held, keys=[{k + 'L': v for k, v in q.items()} for q in keys], gear=gear); based(u=None, el=None, eb=None, tw=None, twL=tw, **W1); ALL[-1]['camera'] = (-1, .24, .7); return tag(app, J, like)
w1('0364', WC, 'Dumbbell One-Arm Wrist Curl', UPK, 2); w1('0358', WE, 'Dumbbell One-Arm Reverse Wrist Curl', DNK, 176); w1('1415', WC, 'Dumbbell One-Arm Seated Neutral Wrist Curl', NTK, 90)
def box_band(g): box_seat(g); g.wrap(g.underfoot('L'), lambda i: g.grip('L', i), V(-.2, 0, 1)); g.handle('L')
w1('1016', WC, 'Band Wrist Curl', UPK, 2, box_band, None, None); w1('0994', WE, 'Band Reverse Wrist Curl', DNK, 176, box_band, None, None)
wr('0210', WE, 'Cable Reverse Wrist Curl', 'fa', 176, None, None, keys=DNK, gear=lambda g: (bench_seat(g), (lambda p: (g.bar(), g.cable(p, lambda i: g.mid(i))))(g.tower(1.05, .20, back=1))))
wrist('Dumbbell Seated One-Arm Rotation', 'fa', 90, 'dumbbell', 'L', keys=[dict(twL=20), dict(twL=165)], sec=3.4); based(u=None, el=None, eb=None, tw=None, uL=(.04, -1, .30), elL=(0, 0, -1), ebL=12, uR=(.06, -1, .30), elR=(.8, 0, -.8), ebR=62, twR=160); tag('0399', J, 'controlled-forearm-pronation-supination')
# --- the fingers alone: the weight rolls to the fingertips and back into the fist (fi 0 to 1), on the body with fingers that move
def fingers_(app, name, prop, held, **kw):
    ex(name, 'fa', [dict(wr=-44, fi=0), dict(wr=-14, fi=1)], 3.4, REP, {**WR, 'tw': 2}, prop=prop, held=held, root='fix', gear=bench_seat, rig='palm-fingers', camera=(1, .30, .8), roll=.0145, **kw); return tag(app, J, 'barbell-wrist-curl' if held is None else 'dumbbell-wrist-curl')
fingers_('0455', 'Barbell Finger Curls', 'bar-light', None); fingers_('1437', 'Dumbbell Finger Curls', 'dumbbell', 'LR')
