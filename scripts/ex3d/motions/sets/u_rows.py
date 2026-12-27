"""openGym: rows, pull-ups, pulldowns and pullovers."""
from opengym import *
import shapes
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP
from sets.a_squat import smith, UP_, SIDES_
from sets.h_press import under, seat_back, STAND, SPLIT, REST, SITP, PB
from sets.i_raise import SW, SEATB, bench_seat, R1, prone_incline, PRONEI, PIK
from sets.k_rows import *
from sets.k_rows import RM, OV, UN, NE, BO, NT, down, cam, tbar, TB, PI, tmachine, tbar_machine, under_bar, hang_under, straight, vhandle, dhandle, dtwo, ropeh, SR, row_bench, ptower, ST, STA, SIDE1, FWD, IN_, mrow, row_machine, KN, KNEEL, FA, FP, band_post, crow, onerow, srow, sone, face, prow, brow, drow, stagrow, benchrow, ALTR
from sets.l_pulls import pullup, rack, neutral_rack, weight, assisted, LEGSP, LOW, UPP, CHIN, NEUT, PM, PD, pd, pd_seat, vtop, bands_down, BDK, pd_machine, mpd, LAT, ARC, sweep, H
from sets.q_mobility import HK, HKM
K, P = 'k_rows', 'l_pulls'
def T(app, like, set_=K): return tag(app, set_, like)
def spec(**kw): ALL[-1]['spec'].update(kw)
def based(**kw): b = ALL[-1]['spec']['base']; b.update(kw); [b.pop(k) for k in [k for k, v in b.items() if v is None]]
def moded(**kw): m = ALL[-1]['spec']['modes']; m.update(kw); [m.pop(k) for k in [k for k, v in m.items() if v is None]]
def L1(d): return {k + ('L' if k in PAIR else ''): v for k, v in d.items()}
RESTK = {'uR': (.16, -.62, .72), 'elR': (.8, 0, -.5), 'ebR': 30, 'twR': 110}       # the free hand on the thigh, bent over
# --- bar and smith machine
brow('EZ Bar Reverse-Grip Bent-Over Row', 'la ub.9 bi.8 rd.5 lb.4', gw=.10, th=UN, el=(.12, -.2, -1), top=(-.31, .170), prop='ez'); T('1344', 'underhand-barbell-row')
SMR = dict(gear=smith, zpin='hands', root='high', prop='bar-heavy'); SBR = 'smith-machine-bent-over-row'
brow('Smith Machine Rear Delt Row', 'rd ub.9 tp.5 bi.4 lb.4', lean=62, gw=.235, top=(-.12, .175), el=(1, .02, -.8), **SMR); T('0762', 'barbell-rear-delt-row'); brow('Smith Machine Narrow Row', 'la ub.9 bi.7 rd.4 lb.4', gw=.10, top=(-.32, .165), el=(.3, -.2, -1), **SMR); T('0761', SBR)
brow('Smith Machine Reverse-Grip Bent-Over Row', 'la ub.9 bi.8 rd.5 lb.4', gw=.145, th=UN, el=(.12, -.2, -1), top=(-.31, .170), **SMR); T('1361', SBR)
_, y0, z0 = down(52, .64)
ex('Smith Machine One-Arm Row', RM, [dict(hL=(.02, y0, z0), twist=3), dict(hL=(.05, -.30, .165), twist=-4)], 3.2, REP, {**BO, 'lean': 52, 'thL': OV, 'elL': (.45, -.1, -1), **RESTK}, prop=None, armL='ik', af='c', load=.35, gear=lambda g: one_smith(g), zpin='gripL', root='high', rig='grip', camera=cam); T('1360', SBR)
def one_smith(g):
    x, y, z = g.grip('L', 0); [(g.beam([s * .62, 0, z], [s * .62, 2.15, z], .05), g.box([s * .62, .03, z], [.09, .06, 1.1])) for s in (-1, 1)]; g.beam([-.64, 2.13, z], [.64, 2.13, z], .06); c = lambda i: V(0, g.grip('L', i)[1], z); g.rod(lambda i: c(i) - X * .86, lambda i: c(i) + X * .86, .0145)
    for s in (-1, 1): g.move(0, .42, .42, RUBBER, lambda i, s=s: c(i) + X * s * .70, lambda i, s=s: c(i) + X * s * .75); g.move(1, .08, .08, DARK, lambda i, s=s: c(i) + V(s * .62, .06, 0), lambda i, s=s: c(i) + V(s * .62, -.06, 0))
# --- dumbbells, kettlebells, band
drow('Dumbbell Palm-Rotational Bent-Over Row'); spec(keys=[dict(h=down(56), th=OV, el=(.6, -.1, -1)), dict(h=(.05, -.30, .06), th=NT(56), el=(.22, -.1, -1))]); T('1329', 'dumbbell-row-bilateral')
drow('Dumbbell Reverse-Grip Row', 'la ub.9 bi.8 rd.5', th=UN, el=(.10, -.2, -1), top=(.04, -.31, .10)); T('2327', 'dumbbell-row-bilateral')
drow('Kettlebell Alternating Row', prop='kettlebell'); spec(keys=ALTR(down(56), (.13, -.20, .12)), times=ALT); ALL[-1]['seconds'] = 5.0; T('0522', 'kettlebell-row')
def feet_band(g): PB(g); [(g.stretch(lambda i, s=s, k=k: g.sole(k, i, .01, .02), lambda i, k=k: g.grip(k, i), .024), g.handle(k, .045, BAND)) for s, k in SIDES_]
ex('Resistance Band Seated Straight-Back Row', RM, [dict(h=(-.02, -.30, .56)), dict(h=(.06, -.36, .06))], 3.2, REP, {**SITP, 'fz': .52, 'fp': -30, 'fw': .10, 'th': (0, 1, 0), 'el': (.3, -.4, -1)}, root='fix', arm='ik', af='c', rig='grip', gear=feet_band, camera=(1, .24, .6)); T('3144', 'band-row')
benchrow('Dumbbell Rear Delt Row', 'dumbbell', 'rd ub.8 tp.6 bi.4'); spec(keys=[dict(hL=(.205, .378, .50), twist=2), dict(hL=(.43, .74, .47), twist=-4)]); based(thL=(-1, 0, 0), elL=(1, .7, -.2)); T('0377', 'dumbbell-single-arm-row')
stagrow('Barbell One-Arm Bent-Over Row', None, lo=(.05, -.60, .10), hi=(.07, -.24, -.10), base=dict(fzR=0, fzL=0, fpL=0, fw=.085, fo=10, drop=.09, fy=0), gear=tbar((-.42, .06, -1.35), .34, 'L')); T('0064', 'single-arm-landmine-row')
# --- chest on an incline bench
prow('Barbell Incline Row', prop='bar-light', held=None, low=(.04, *down(56, .60)[1:]), top=(.04, -.24, .17), th=OV, el=(.7, -.1, -1)); T('0049', 'chest-supported-dumbbell-row'); prow('Barbell Reverse-Grip Incline Bench Row', 'la ub.9 bi.8 rd.4', prop='bar-light', held=None, low=(-.03, *down(56, .60)[1:]), top=(-.03, -.29, .17), th=UN, el=(.12, -.1, -1)); T('1317', 'chest-supported-dumbbell-row')
prow('Dumbbell Lying One-Arm Rear Delt Row', 'rd ub.8 tp.5 bi.4', held='L', arm='fk', armL='ik'); spec(keys=[dict(hL=down(56, .61)), dict(hL=(.24, -.04, .10))]); based(th=None, el=None, thL=OV, elL=(1, .05, -.6), uR=(.12, -.45, 1), elR=(.8, 0, -.4), ebR=20, twR=90); T('1328', 'chest-supported-dumbbell-row')
prow('Dumbbell Reverse-Grip Incline One-Arm Row', 'la ub.9 bi.8 rd.4', held='L', arm='fk', armL='ik'); spec(keys=[dict(hL=down(56, .61)), dict(hL=(.03, -.30, .0))]); based(th=None, el=None, thL=UN, elL=(.12, -.1, -1), uR=(.12, -.45, 1), elR=(.8, 0, -.4), ebR=20, twR=90); T('1330', 'dumbbell-incline-row-elbows-in')
def incline_cable(at, y=.75): return lambda g: (prone_incline()(g), at(g, g.tower(1.15, y, back=1)))
CLO, CHI = (-.10, .02, .60), (-.08, -.28, .16)
prow('Cable Rope Incline Bench Row', 'ub la.8 rd.8 bi.5 tp.5', prop=None, held=None, low=CLO, top=(.03, -.10, .16), th=(0, 1, .1), el=(1, -.3, -.8), gear=incline_cable(ropeh)); T('1322', 'chest-supported-t-bar-row'); prow('Cable Incline Bench Row', prop=None, held=None, low=(-.115, .02, .60), top=(-.115, -.27, .19), th=(0, 1, .1), el=(.35, -.6, -1), gear=incline_cable(vhandle)); T('1318', 'chest-supported-t-bar-row')
def tm_neutral(g): tmachine(g); [g.handle(k, .06) for k in 'LR']
prow('Lever Reverse T-Bar Row', 'la ub.9 bi.6 rd.5 tp.5', low=(.02, *down(56, .60)[1:]), top=(.02, -.27, .17), th=NT(56), el=(.25, -.2, -1), prop=None, held=None, gear=tm_neutral); T('1349', 'chest-supported-t-bar-row')
vary('1351', 'machine-plate-loaded-t-bar-row', 'Lever T-Bar Reverse-Grip Row', 'la ub.9 bi.8 rd.5 lb.4', [dict(h=(-.04, *down(50, .60)[1:])), dict(h=(-.04, -.31, .19))], base=dict(th=UN, el=(.12, -.2, -1)))
# --- hanging under a bar, at the wall bars
under_bar('Reverse-Grip Inverted Row', 'la ub.9 bi.8 rd.4 co.4', gw=.15, th=UN, el=(.12, -.2, -1)); T('0499', 'inverted-row')
def ub_rack(g): y = g.bars[0][1]; g.tube([-.72, y, 0], [.72, y, 0], .0155); [(g.beam([s * .70, 0, 0], [s * .70, y + .5, 0], .06), g.box([s * .70, .025, 0], [.07, .05, .9])) for s in (-1, 1)]; g.beam([-.70, y + .46, 0], [.70, y + .46, 0], .05)
IRK = dict(gw=.18, th=OV, el=(.6, -.1, -1)); IRM = 'ub la.8 rd.7 bi.6 co.4'; IRG = dict(root='pin', at='hands', arm='bar', barf='press', af='c', rig='grip', camera=(1, .22, .5))
ex('Inverted Row with Bent Knees', IRM, [dict(bar=(-.10, .60), lean=-86, nod=6), dict(bar=(-.17, .175), lean=-74, nod=12)], 3.2, REP, {**IRK, 'pin': (0, .84, 0), 'fw': .11, 'fo': 10, 'fz': .86, 'kn': (.2, 1, .2)}, gear=ub_rack, leg='plant', **IRG); T('2300', 'inverted-row')
def ub_bench(g): ub_rack(g); y = min(g.at('heelL')[1], g.at('heelR')[1]) if 'heelL' in g.J else g.at('ankleL')[1] - .075; bench_at(g, -.40, .40, y, g.at('ankleL')[2] - .02)
ex('Inverted Row with Feet on a Bench', IRM.replace('co.4', 'co.6'), [dict(bar=(-.10, .60), lean=-90, hf=0, nod=6), dict(bar=(-.17, .175), lean=-88, hf=-2, nod=10)], 3.2, REP, {**IRK, 'pin': (0, 1.16, 0), 'kb': 3, 'ha': 3, 'ap': -8, 'bend': -2}, gear=lambda g: rest_bench(g), leg='fk', **IRG); T('2298', 'inverted-row')
def rest_bench(g): ub_rack(g); q = g.skin(('foot', 'shin')); m = q[q[:, 2] > g.at('ankleL')[2] - .06]; bench_at(g, -.40, .40, m[:, 1].min() - .002, g.at('ankleL')[2] + .02)
def shins():
    """Kneeling: the shins stay flat on the floor whatever the trunk does."""
    q = ALL[-1]['spec']
    for k in q['keys']: k['kb'] = 91 - k.get('lean', q['base'].get('lean', 0))
def ladder(g):
    y, z = g.grip('L', 0)[1:]; [g.beam([s * .46, 0, z], [s * .46, 2.35, z], .05, .09, WOOD) for s in (-1, 1)]
    for q in np.arange(y % .16 + .16, 2.34, .16): g.tube([-.46, q, z], [.46, q, z], .016, WOOD)
def ladder_towel(g): ladder(g)
def wall(app, name, one=False, w=.16, squat=False, th=OV, gear=ladder, m='ub la.8 rd.7 bi.6 co.3', el=(.5, -.5, -1), towel=False):
    y, z = 1.24, -.17; hold = (w, y, z)
    K_ = [dict(lean=-27), dict(lean=-13)]; b = {'pin': (0, .075, -.205), 'hf': 0, 'kb': 6, 'ha': 3, 'ap': 0}; mode = dict(root='pin', at='feet', leg='fk')
    if squat: hold = (w, .98, -.02); K_ = [dict(hip=(0, .40, -.62), lean=16), dict(hip=(0, .47, -.42), lean=0)]; b = dict(fw=.11, fo=14, fz=-.13, kn=(.35, .3, 1)); mode = dict(root='fix')
    if one: b.update({'hL': hold, 'thL': th, 'elL': el, **SIDE1, 'uR': (.24, -1, .10)}); a = dict(armL='ik')
    else: b.update(h=hold, th=th, el=el); a = dict(arm='ik')
    ex(name, m, K_, 3.2, REP, b, hand='w', rig='grip', gear=gear, camera=(1, .22, .5), **mode, **a); T(app, 'towel-doorframe-row')
NR = (0, 1, 0)
wall('3158', 'Bodyweight Standing Close-Grip Row', w=.07); wall('3166', 'Bodyweight Standing Row', w=.19); wall('3156', 'Bodyweight Standing Close-Grip One-Arm Row', True, .06); wall('3162', 'Bodyweight Standing One-Arm Row', True, .17)
def towel_on(g):
    y, z = g.grip('L', 0)[1:]; z += .16; [g.beam([s * .46, 0, z], [s * .46, 2.35, z], .05, .09, WOOD) for s in (-1, 1)]; [g.tube([-.46, q, z], [.46, q, z], .016, WOOD) for q in np.arange(y % .16 + .16, 2.34, .16)]
    for k in ('L', 'R') if abs(g.grip('R', 0)[2] - g.grip('L', 0)[2]) < .02 else ('L',): p = g.grip(k, 0); q = V(p[0], y, z); g.stretch(q, p, .05, 0xC9CED1); g.stretch(p, p - V(0, .20, .0), .05, 0xC9CED1)
wall('3161', 'Bodyweight Standing One-Arm Row with Towel', True, .05, th=NR, gear=towel_on, el=(.3, -.6, -1)); wall('3168', 'Bodyweight Squatting Row', squat=True); wall('3167', 'Bodyweight Squatting Row with Towel', squat=True, w=.06, th=NR, gear=towel_on, el=(.35, -.6, -1))
def post_towel(g): p = g.grip('L', 0); g.beam([p[0], 0, p[2] + .26], [p[0], 2.2, p[2] + .26], .09, .12, WOOD); g.stretch(V(p[0], p[1], p[2] + .22), p, .05, 0xC9CED1); g.stretch(p, p - V(0, .20, .0), .05, 0xC9CED1)
wall('1773', 'One-Arm Towel Row', True, .05, squat=True, th=NR, gear=post_towel, el=(.3, -.6, -1)); spec(keys=[dict(hip=(0, .56, -.58), lean=20, twist=8), dict(hip=(0, .60, -.34), lean=2, twist=-4)])
# --- cables, sitting
def rope_cross(g, p):
    for s, k in ((1, 'R'), (-1, 'L')): q = p + X * s * .30; g.cable(q, lambda i, k=k: g.grip(k, i) + unit(q - g.grip(k, i)) * .10); g.rod(lambda i, k=k: g.grip(k, i) + unit(q - g.grip(k, i)) * .10, lambda i, k=k: g.grip(k, i) - unit(q - g.grip(k, i)) * .06, .0135, 0x4A4F57)
SCR = 'machine-seated-cable-row'
crow('Cable Rope Crossover Seated Row', RM, (-.12, -.12, .60), (.05, -.26, .14), (0, 1, 0), (.55, -.6, -1), rope_cross); T('1320', SCR); crow('Cable Rope Elevated Seated Row', 'ub rd.8 la.8 bi.5 tp.6', (-.11, -.02, .60), (.05, -.05, .18), (0, 1, -.2), (1, -.15, -.6), ropeh, y=1.05); T('1321', SCR)
crow('Cable Rope Seated Row', RM, (-.11, -.12, .60), (.0, -.27, .17), (0, 1, 0), (.4, -.6, -1), ropeh); T('1323', SCR)
WG = (.13, -.02, .58), (.17, -.12, .20)
prow('Cable Decline Seated Wide-Grip Row', 'ub rd.8 la.8 bi.5 tp.5', prop=None, held=None, low=WG[0], top=WG[1], th=OV, el=(1, -.2, -.8), gear=incline_cable(lambda g, p: straight(g, p, .12), .95)); T('0159', 'wide-grip-seated-cable-row')
FLR = dict(hip=(0, .105, 0), hf=92, kb=5, ha=6, ap=-6); FLM = dict(leg='fk', lf='w')
def floor_cable(at, y=.45, z=1.35): return lambda g: (g.mat(-.4, 1.05), at(g, g.tower(z, y, back=1)))
crow('Cable Floor Seated Wide-Grip Row', 'ub rd.8 la.8 bi.5 tp.5', (.13, -.10, .59), (.16, -.20, .20), OV, (1, -.3, -.8), gear=floor_cable(lambda g, p: straight(g, p, .12)), **FLM); based(**{**{k: None for k in SR}, **FLR}); T('0160', 'wide-grip-seated-cable-row')
def band_far(y=.42, z=1.45, k='L'): return lambda g: (g.mat(-.4, 1.05), g.beam([0, 0, z + .04], [0, 1.2, z + .04], .08), g.box([0, .02, z], [.5, .04, .4]), g.stretch(V(0, y, z), lambda i: g.grip(k, i), .024), g.handle(k, .045, BAND))
onerow('Band One-Arm Twisting Seated Row', (-.14, -.10, .60), (.03, -.27, .10), ((-1, .2, 0), (0, 1, 0)), (.3, -.6, -1), 'ub la.9 ob.5 rd.6 bi.6', gear=band_far(), **FLM); based(**{**{k: None for k in SR}, **FLR}); [k.update(twist=t) for k, t in zip(ALL[-1]['spec']['keys'], (20, -20))]; T('0990', 'cable-seated-single-arm-row')
def two_high(y, z=.95): return lambda g: (bench_seat(g), [g.cable(q, g.d_handle(k, q)) for s, k in SIDES_ for q in [g.tower(z, y, x=s * .16, stack=s > 0, back=1)]])
A1, A2 = (-.06, .02, .60), (.03, -.25, .10)
ex('Cable Seated Alternating Row', RM, ALTR(A1, A2), 5.0, ALT, {**SEATB, 'lean': 0, 'th': (0, 1, 0), 'el': (.3, -.7, -1)}, root='fix', arm='ik', rig='grip', gear=two_high(1.25), camera=(1, .22, .55)); T('0214', 'cable-seated-single-arm-row')
# --- cables, standing
srow('Cable Standing V-Bar Row', RM, FWD, (-.115, -.27, .185), (0, 1, 0), (.35, -.6, -1), ptower(1.20, vhandle), base=dict(lean=2, drop=.03)); T('0234', 'cable-row-bar-standing-row')
srow('Cable Standing V-Bar Twist Row', RM + ' ob.6', None, None, (0, 1, 0), (.35, -.6, -1), ptower(1.20, vhandle), base=dict(lean=2, drop=.03), sec=4.8, keys=[dict(h=(-.115, -.05, .60)), dict(h=(-.115, -.24, .195), twist=24), dict(h=(-.115, -.24, .195), twist=-24)], times=ALT) if False else None
ex('Cable Standing V-Bar Twist Row', RM + ' ob.6', [dict(h=(-.115, -.05, .60)), dict(h=(-.115, -.24, .195), twist=24), dict(h=(-.115, -.24, .195), twist=-24)], 5.0, ALT, {**ST, 'lean': 2, 'th': (0, 1, 0), 'el': (.35, -.6, -1)}, arm='ik', af='c', rig='grip', gear=ptower(1.20, vhandle), camera=(1, .22, .6)); T('0236', 'cable-row-bar-standing-row')
def low_band(g): z = 1.05; g.box([-.1, .06, z], [.30, .12, .12], BLACK); g.stretch(V(-.1, .12, z), lambda i: g.grip('L', i), .024); g.handle('L', .045, BAND)
WALLH = {'uR': (.05, .05, 1), 'elR': (.6, -1, 0), 'ebR': 30, 'twR': 178}
stagrow('Band One-Arm Standing Low Row', None, lo=(.0, -.50, .34), hi=(.045, -.25, -.12), base=dict(lean=24, drop=.07), gear=low_band); T('0988', 'cable-single-arm-neutral-grip-row')
stagrow('Cable One-Arm Bent-Over Row', None, lo=(-.02, -.42, .45), hi=(.045, -.21, -.16), base=dict(lean=50), gear=lambda g: dhandle(g, g.tower(1.15, .20, x=-.12, back=1))); T('0189', 'cable-single-arm-neutral-grip-row')
sone('Cable Palm-Rotational Row', RM, (-.06, -.20, .57), (.03, -.27, .08), OV, (.3, -.6, -1), y=.55); based(lean=36, drop=.07, nod=-10, thL=None); [k.update(thL=t) for k, t in zip(ALL[-1]['spec']['keys'], ((-1, 0, 0), (0, 1, 0)))]; T('1319', 'cable-single-arm-neutral-grip-row')
# --- machines
def LRK(e): spec(keys=ALTR(*[k['h'] for k in e['spec']['keys']]), times=ALT); e['seconds'] = 5.0
mrow('Lever Alternating Narrow-Grip Seated Row', RM, (.0, -.08, .60), (.05, -.22, .08), (0, 1, 0), (.3, -.5, -1), (-.72, .55)); LRK(ALL[-1]); T('0571', 'hammer-strength-iso-lateral-row')
mrow('Lever Seated Row', RM, (.06, -.10, .59), (.10, -.22, .10), OV, (.8, -.4, -1), (.62, .42), dict(plates=False)); T('1350', 'machine-neutral-row')
def cab(g): row_machine((.62, .42), plates=False)(g)
mrow('Lever Reverse-Grip Vertical Row', 'la ub.9 bi.8 rd.5', (-.02, -.14, .59), (.03, -.29, .10), UN, (.05, -.6, -1), (-.60, .42), dict(plates=False)); T('1348', 'machine-underhand-row')
# --- face pulls and rear delt rows
face('Cable Kneeling Rear Delt Row with Rope', lambda g: (HKM(g), ptower(1.95, ropeh)(g)), {**{k: None for k in ST}, **HK}, root='fix'); based(); T('3697', 'cable-rope-kneeling-face-pull')
RDK = [dict(h=(-.02, -.04, .60), th=OV, el=(1, -.4, 0)), dict(h=(.20, .0, .14), th=OV, el=(1, .05, -.4))]; SFP = 'cable-seated-rope-face-pull'
face('Cable Rear Delt Row with Handles', row_bench(.80, at=dtwo), {**SR, 'lean': 0}, keys=RDK, root='fix'); T('0202', SFP); face('Cable Upper Row', row_bench(.80, at=lambda g, p: straight(g, p, .10)), {**SR, 'lean': 0}, keys=[dict(h=(.03, -.04, .60), th=OV, el=(1, -.4, 0)), dict(h=(.09, -.05, .20), th=OV, el=(1, -.05, -.4))], root='fix'); T('1324', SFP)
face('Band Standing Rear Delt Row', band_post(1.62), keys=[dict(h=(-.02, .06, .60), th=OV, el=(1, -.4, 0)), dict(h=(.22, .05, .14), th=OV, el=(1, .05, -.4))]); T('1022', 'band-high-face-pull')
# --- pull-ups
def pu(app, like, *a, **kw): pullup(*a, **kw); return tag(app, P, like)
PU, WPU = 'pull-ups', 'wide-grip-pull-up'
pu('0627', PU, 'Mixed-Grip Chin-Up', 'la bi.8 ub.8 fa.5', gw=.13, th=None, el=None, base=dict(thL=OV, thR=UN, elL=(.8, -1, .1), elR=(.12, -1, .7))); based()
NBK = dict(bar=(.005, -.075), lean=16, sh=(0, -.030, .0), nod=22); BNK = dict(gw=.235, el=(1, -.6, -.1), low=dict(lean=4))
pu('0678', WPU, 'Rocky Pull-Up', 'la ub.9 bi.6 rd.5 fa.5 tp.4', keys=[{**LOW}, dict(bar=(.05, .17), lean=-10, sh=(0, -.03, -.01)), {**LOW}, NBK], sec=6.4, times=[(0, 0), (.02, 0), (.22, 1), (.25, 1), (.47, 2), (.52, 2), (.72, 3), (.75, 3), (.98, 0), (1, 0)], gw=.235, el=(1, -.6, -.1))
pu('0670 1367', WPU, 'Behind-the-Neck Pull-Up', 'la ub.9 bi.5 rd.6 fa.5 tp.5', top=NBK, base=dict(kb=70, hf=0, ap=40), **BNK)
SD = lambda s: dict(bar=(.06, .175), lean=-12, sh=(0, -.03, -.01), nod=-10, side=-s * 10)
def shift(name, app, m, dx, side):
    pullup(name, m, gw=.27, el=(1, -.6, -.1), base={}, keys=[dict(LOW)] * 3, sec=6.0, times=ALT); K_ = ALL[-1]['spec']
    # The bar stays where it is: the body moves sideways under it.
    K_['keys'] = [dict(LOW), dict(bar=(.06, .175), lean=-10, sh=(0, -.03, -.01), nod=-8, pin=(dx, H, 0), side=side), dict(bar=(.06, .175), lean=-10, sh=(0, -.03, -.01), nod=-8, pin=(-dx, H, 0), side=-side)]; tag(app, P, WPU)
shift('Side-to-Side Chin', '0720', 'la ub.9 bi.7 rd.5 fa.5', .10, 0); shift('Archer Pull-Up', '3293', 'la ub.9 bi.7 rd.5 fa.6 co.4', .20, 0)
pu('0466', 'chin-ups', 'Gironda Sternum Chin-Up', 'la ub.9 bi.7 rd.6 tp.5', gw=.105, th=UN, el=(.2, -1, .3), top=dict(bar=(.015, .225), lean=-50, bend=-12, nod=-6, hf=12), low=dict(lean=-6)); pu('2987', 'neutral-grip-pull-up', 'Weighted Close-Grip Chin-Up', 'la bi.8 ub.8 fa.6', gear=both(neutral_rack, lambda g: weight_only(g)), **{**{k: v for k, v in NEUT.items() if k != 'gear'}, 'gw': .075})
def weight_only(g):
    r_ = g.bars; b = lambda i: g.at('hips', i) + g.M[i][0][:, :3] @ V(0, .02, .13); r = lambda s: (lambda i: g.at('hips', i) + g.M[i][0][:, :3] @ V(s * .125, .03, .135)); d = lambda i: b(i) + V(0, -.42, .11)
    for s in (-1, 1): g.move(0, .014, .014, STEEL, r(s), d)
    g.move(0, .34, .34, RUBBER, lambda i: d(i) + V(0, -.12, -.02), lambda i: d(i) + V(0, -.12, .025))
def bench_front(g): rack(g); z = g.at('ankleL')[2]; y = min(g.sole('L', 0)[1], g.sole('R', 0)[1]) - .004; bench_at(g, -.45, .45, y, z + .02)
ex('Bench Pull-Up', PM, [{**LOW, 'bar': (.70, .10), 'lean': 4}, {**UPP, 'lean': -14}], 3.6, (.05, .44, .50, .93), {'pin': (0, 1.80, 0), 'gw': .165, 'th': OV, 'el': (1, -.7, -.1), 'fw': .08, 'fo': 6, 'fy': .44, 'fz': .52, 'fp': 0, 'kn': (.15, 1, .6)}, arm='bar', barf='sh', root='pin', at='hands', rig='grip', gear=bench_front, camera=(.8, .10, 1)); tag('3019', P, 'foot-assisted-pull-up')
pu('0572', 'machine-assisted-pull-up', 'Lever Assisted Chin-Up', 'la bi.9 ub.7 fa.5', gear=assisted, base=dict(hf=0, kb=88, ha=1, ap=50), **CHIN)
def assist_neutral(g): assisted_n(g, neutral_rack)
def assisted_n(g, r_): r_(g); k = lambda i: (g.at('kneeL', i) + g.at('kneeR', i)) / 2 + V(0, -.075, -.10); g.move(1, .40, .30, PAD, lambda i: k(i) + V(0, -.07, 0), k); g.move(1, .06, .06, FRAME, lambda i: k(i) + V(0, -.10, 0), lambda i: V(0, k(i)[1] - .10, -.62)); g.beam([0, 0, -.64], [0, 2.2, -.64], .08); g.box([0, .03, -.4], [.62, .06, .9]); g.tower(-.72, .5, height=2.1)
pu('0015', 'machine-assisted-pull-up', 'Assisted Parallel Close-Grip Pull-Up', 'la bi.8 ub.8 fa.6', gear=assist_neutral, base=dict(hf=0, kb=88, ha=1, ap=50), **{**{k: v for k, v in NEUT.items() if k != 'gear'}, 'gw': .075})
def platform(g):
    rack(g); f = lambda i: (g.sole('L', i, .0, .02) + g.sole('R', i, .0, .02)) / 2; g.move(1, .40, .34, DARK, lambda i: f(i) - Y * .045, lambda i: f(i) - Y * .003); g.move(1, .06, .06, FRAME, lambda i: f(i) - Y * .05, lambda i: V(0, f(i)[1] - .05, -.62)); g.beam([0, 0, -.64], [0, 2.2, -.64], .08); g.box([0, .03, -.4], [.62, .06, .9]); g.tower(-.72, .5, height=2.1)
FOOTS = dict(hf=2, kb=4, ha=3, ap=2)
pu('1432', 'machine-assisted-pull-up', 'Assisted Standing Pull-Up', gear=platform, base=FOOTS, top=dict(lean=-6, hf=-4)); pu('1431', 'machine-assisted-pull-up', 'Assisted Standing Chin-Up', 'la bi.9 ub.7 fa.5', gear=platform, base=FOOTS, top=dict(lean=-6, hf=-4), **CHIN)
def rings(w=False):
    def g_(g):
        for k in 'LR':
            p = g.grip(k, 0); shapes.torus(g.mesh, p + Y * .10, np.cross(Y, unit(g.across(k, 0) * V(1, 0, 1))), .10, .014, WOOD); g.box([p[0], p[1] + .21 + .5, p[2]], [.028, 1.0, .006], 0xE0B23C)
        if w: weight_only(g)
    return g_
MU = next(e for e in ALL if e['id'] == 'muscle-up')
def mup(app, name, gear, base={}, keys=None): vary(app, 'muscle-up', name, gear=gear, base=base, keys=keys)
mup('0631', 'Ring Muscle Up', rings()); mup('3286', 'Weighted Ring Muscle Up', rings(True)); mup('3312', 'Weighted Muscle Up', both(rack, lambda g: weight_only(g)))
mup('0558', 'Kipping Ring Muscle Up', rings(), keys=lambda K_: [{**K_[0], 'hf': -24, 'kb': 40, 'lean': 10}, {**K_[1], 'hf': 78, 'kb': 34, 'lean': -30}, {**K_[2], 'hf': 60, 'kb': 40}, *K_[3:]])
# --- pulldowns
def pl(app, like, *a, **kw): pd(*a, **kw); return tag(app, P, like)
BNP = dict(b=(.02, -.080), gear=pd_seat(lambda g, p: straight(g, p, .12), dz=-.12)); pl('0205', 'lat-pulldown', 'Cable Behind-the-Neck Pulldown', 'la ub.9 rd.6 bi.5 tp.5', gw=.215, el=(1, -.7, -.05), **BNP); spec(keys=[dict(bar=(.62, -.03), lean=6, sh=(0, .012, 0)), dict(bar=(.035, -.095), lean=22, sh=(0, -.022, .0), nod=26)])
pl('1325', 'wide-grip-lat-pulldown', 'Cable Wide-Grip Behind-the-Neck Pulldown', 'la ub.9 rd.6 bi.5 tp.5', gw=.245, el=(1, -.55, -.1), gear=pd_seat(lambda g, p: straight(g, p, .19), dz=-.12)); spec(keys=[dict(bar=(.60, -.03), lean=6, sh=(0, .012, 0)), dict(bar=(.04, -.095), lean=22, sh=(0, -.022, .0), nod=26)])
def bench_pull(at, y=2.10, z=.62, x=0): return lambda g: (bench_seat(g), at(g, g.tower(z, y, x=x, back=1, height=2.3)))
BP = {**SEATB, 'fz': .16}
pl('0208', 'narrow-pulldown', 'Cable Reverse-Grip Seated High Row', 'la bi.8 ub.8 rd.4 fa.4', gw=.105, th=UN, el=(.12, -1, .1), gear=bench_pull(lambda g, p: straight(g, p, .22)), base=BP); spec(keys=[dict(bar=(.52, .34), lean=6), dict(bar=(-.12, .17), lean=-18)])
pl('0213', 'neutral-grip-lat-pulldown', 'Cable Seated High Row with V-Bar', 'la bi.7 ub.9 rd.5 fa.4', gw=.045, th=(0, .3, -1), el=(.5, -1, -.1), gear=bench_pull(vhandle), base=BP); spec(keys=[dict(bar=(.52, .34), lean=6), dict(bar=(-.12, .185), lean=-24)])
def rp(app, name, a, b, gear, th, el, m=LAT, base=BP, like='neutral-grip-lat-pulldown', **kw): ex(name, m, [dict(h=a, lean=4, sh=(0, .012, 0)), dict(h=b, lean=-10, sh=(0, -.02, -.006))], 3.3, REP, {**base, 'th': th, 'el': el}, **{'arm': 'ik', 'root': 'fix', 'rig': 'grip', 'gear': gear, 'camera': (1, .20, .8), **kw}); return tag(app, P, like)
rp('0177', 'Cable Rope Lateral Pulldown', (-.11, .52, .34), (.0, -.08, .16), bench_pull(ropeh), (0, .5, -1), (.8, -1, -.1), 'la ub.8 bi.6 rd.4 fa.4')
def two_top(g): bench_seat(g); [g.cable(q, g.d_handle(k, q)) for s, k in SIDES_ for q in [g.tower(.60, 2.12, x=s * .20, stack=s > 0, back=1, height=2.3)]]
rp('0818', 'Twin-Handle Parallel-Grip Lat Pulldown', (-.02, .54, .30), (.03, -.10, .14), two_top, (0, .3, -1), (.4, -1, .0), 'la bi.7 ub.8 fa.4')
spec_one = lambda a, b: [dict(hL=a, lean=4, twist=4), dict(hL=b, lean=-6, twist=-6)]
ex('Cable One-Arm Kneeling High Row', 'la ub.7 bi.6 co.3', spec_one((-.08, .46, .42), (.03, -.16, .10)), 3.2, REP, {**KN, 'thL': (0, .5, -1), 'elL': (.35, -1, -.2), **SIDE1, 'uR': (.24, -1, .10)}, armL='ik', rig='grip', gear=lambda g: (g.mat(-.65, .3), dhandle(g, g.tower(.95, 2.0, x=-.12, back=1))), camera=(-1, .20, .7), **KNEEL); tag('0193', P, 'single-arm-lat-pulldown'); shins()
ex('Alternating Lateral Pulldown', 'la ub.7 bi.6 co.3', ALTR((-.02, .54, .28), (.05, -.08, .13)), 5.0, ALT, {**BP, 'th': (0, .3, -1), 'el': (.5, -1, .0)}, arm='ik', root='fix', rig='grip', gear=two_top, camera=(1, .20, .8)); tag('0007', P, 'single-arm-lat-pulldown')
def box_bands(y, dz, w=.05):
    def g_(g):
        z = g.at('shoulderL')[2] + dz; p = V(0, y * g.S, z); g.tube(p - X * .7, p + X * .7, .018, FRAME); [(g.beam([s * .7, 0, z], [s * .7, p[1] + .05, z], .06), g.box([s * .7, .025, z], [.07, .05, .7])) for s in (-1, 1)]; [(g.stretch(p + X * s * w, lambda i, k=k: g.grip(k, i), .022), g.handle(k, .045, BAND)) for s, k in SIDES_]
        y1, z1 = sat_on(g); g.box([0, y1 / 2, z1 - .06], [.50, y1, .42], 0x8A6B4A, .015)
    return g_
SBP = 'band-seated-pulldown'; PDS = {**PD, 'lean': 0}
rp('0974 3117', 'Band Close-Grip Pulldown', (-.13, .55, .22), (-.09, -.10, .17), box_bands(2.12, .32), (0, .3, -1), (.45, -1, .0), 'la bi.7 ub.8 fa.4', PDS, SBP); rp('3116 1013', 'Band Underhand Pulldown', (-.05, .55, .22), (-.02, -.12, .15), box_bands(2.12, .32, .14), UN, (.15, -1, .2), 'la bi.8 ub.7 fa.4', PDS, SBP)
ex('Cable Rope Kneeling High Row', 'la ub.9 rd.6 bi.6 tp.4', [dict(h=(-.11, .40, .46), lean=14), dict(h=(.04, -.02, .16), lean=-6)], 3.3, REP, {**KN, 'th': (0, .5, -1), 'el': (.8, -1, -.4)}, arm='ik', rig='grip', gear=lambda g: (g.mat(-.65, .3), ptower(2.0, ropeh)(g)), camera=(1, .20, .8), **KNEEL); tag('0167', P, 'band-kneeling-pulldown'); shins()
def band_high1(g): HKM(g); z = 1.25; g.beam([0, 0, z + .04], [0, 2.1, z + .04], .08); g.box([0, .02, z], [.6, .04, .4]); g.stretch(V(-.1, 1.9 * g.S, z), lambda i: g.grip('L', i), .024); g.handle('L', .045, BAND)
ex('Band Kneeling One-Arm Pulldown', 'la ub.7 bi.6 co.3', [dict(hL=(-.06, .30, .52), twist=8), dict(hL=(.03, -.22, .06), twist=-8)], 3.2, REP, {**HK, 'lean': 30, 'nod': -10, 'thL': (0, 1, -.3), 'elL': (.35, -.8, -.7), **SIDE1, 'uR': (.10, -.8, .5), 'ebR': 40}, armL='ik', root='fix', rig='grip', gear=band_high1, camera=(-1, .20, .7)); tag('0983', P, 'band-kneeling-pulldown')
def mp(app, like, *a, **kw): mpd(*a, **kw); return tag(app, P, like)
REVL = 'la bi.8 ub.7 rd.4 fa.4'
mp('2736', 'machine-pulldown', 'Lever Reverse-Grip Lateral Pulldown', REVL, (.0, .58, .12), (.04, -.10, .16), (1, .1, -.2), (.15, -1, .3), axle=(.42, .70), plates=True); mp('0673', 'machine-pulldown', 'Reverse-Grip Machine Lat Pulldown', REVL, (-.03, .58, .14), (.0, -.10, .17), (1, .1, -.2), (.12, -1, .3), axle=(.42, .70))
def one_lever(g): pd_machine((.42, .70), x=.50, plates=True)(g)
ex('Lever One-Arm Lateral Wide Pulldown', 'la ub.9 rd.5 bi.5 co.3', [dict(hL=(.16, .56, .10), lean=-4), dict(hL=(.24, .0, .12), lean=-9)], 3.3, REP, {**PD, 'thL': OV, 'elL': (1, -.6, -.2), 'uR': (.24, -1, .30), 'elR': (.5, 0, -1), 'ebR': 50, 'twR': 100}, armL='ik', root='fix', rig='grip', gear=lambda g: one_side(g), camera=(-1, .20, .8)); tag('1347', P, 'lever-lateral-wide-pulldown')
def one_side(g):
    c = g.pad(('pelvis', 'thigh'), UP_, (.36, .40, .08), centre=g.at('hips') * V(0, 1, 1) + V(0, 0, .04)); k = g.roller(.62, .118, 'LR', .052, 'thigh', .08)(0); m = (g.at('shoulderL') + g.at('shoulderR')) / 2; ax = V(0, *(m[1:] + np.array((.42, .70)) * g.S)); zt = max(ax[2], g.at('kneeL')[2] + .24)
    g.beam([0, .03, c[2]], [0, c[1] - .07, c[2]], .07); g.beam([0, .05, c[2] - .1], [0, .05, zt], .07); g.box([0, .03, c[2]], [.5, .06, .07]); g.beam([0, .03, k[2] + .10], [0, k[1], k[2] + .02], .05); g.beam([0, .03, zt], [0, ax[1], zt], .08); g.beam([0, ax[1], zt], [0, ax[1], ax[2]], .07); g.beam([-.50, ax[1], ax[2]], [.50, ax[1], ax[2]], .06); g.box([0, .03, zt], [.8, .06, .08])
    f = lambda i: V(-.50, *g.grip('L', i)[1:]); f = (lambda i: V(np.sign(g.grip('L', 0)[0]) * .50, *g.grip('L', i)[1:])); a = V(np.sign(g.grip('L', 0)[0]) * .50, *ax[1:]); s = np.sign(a[0]); g.handle('L'); g.move(1, .045, .045, FRAME, lambda i: a, f); g.rod(f, lambda i: g.grip('L', i), .013); r = lambda i: a * .45 + f(i) * .55; g.move(0, .38, .38, RUBBER, lambda i: r(i) + V(s * .05, 0, 0), lambda i: r(i) + V(s * .10, 0, 0)); b = a * V(-1, 1, 1); g.beam(b, V(b[0], f(0)[1], f(0)[2]), .045)
vary('2285', 'machine-lat-pullover', 'Lever Pullover')
# --- straight arms
ex('Cable Incline Pushdown', 'la tr.4 ch.3 rd.3', [dict(u=(.03, .62, .78), el=(1, -.4, 0)), dict(u=(.07, -.80, .64), el=(.5, 0, -1))], 3.2, REP, {'hip': (0, .53, -.40), 'lean': -42, 'fw': .135, 'fo': 18, 'fz': .0, 'kn': (.35, .8, .8), 'nod': 10, 'bend': -3, 'eb': 12, 'tw': 92}, root='fix', rig='grip', gear=lambda g: (g.bench(False), straight(g, g.tower(g.at('neck')[2] - .62, 2.4), .10)), camera=(1, .26, .5)); tag('0172', P, 'straight-arm-lat-pulldown')
ex('Cable One-Arm Straight Pulldown', 'la tr.4 rd.3 co.3', [L1(k) if 'sh' not in k else L1({q: v for q, v in k.items() if q != 'sh'}) for k in ARC], 3.2, REP, {**ST, 'lean': 16, 'drop': .04, 'ebL': 12, 'twL': 92, **SIDE1, 'uR': (.26, -1, .10)}, rig='grip', gear=ptower(2.0, dhandle, 1.05, -.12), camera=(-1, .22, .6)); tag('3563', P, 'straight-arm-lat-pulldown')
