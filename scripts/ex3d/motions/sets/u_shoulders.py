"""openGym: overhead presses, raises, upright rows, shrugs and rotations."""
from opengym import *
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP
from sets.a_squat import smith, UP_, SIDES_
from sets.h_press import *
from sets.h_press import SITP, PB, DBO, NEO, KBO, REST, STAND, SP, IN, NEU, NECK, one, two, under, onearm
from sets.i_raise import raise_, SW, SEATB, bench_seat, LA, LB, FA, FB, PRONEI, PIK, prone_incline, UA, UB, UM, S0, S1, SM as SHM, HANG, RO, landmine, LMS, REAR, RM, PASS, side_bench, SB, SBK, R1
from sets.f_bench import lying, LIE
H, I = 'h_press', 'i_raise'
both_ = lambda l, r: {**{n + 'L': v for n, v in l.items()}, **{n + 'R': v for n, v in r.items()}}
# --- bars overhead
vary('1456', 'barbell-overhead-press', 'Barbell Standing Close-Grip Military Press', 'fd tr.8 sd.6 tp.3', base=dict(gw=.105)); vary('1457', 'barbell-overhead-press', 'Barbell Standing Wide Military Press', 'fd sd.8 tr.5 tp.3', base=dict(gw=.235))
vary('0086', 'behind-the-neck-press', 'Barbell Seated Behind-the-Neck Press', base=dict(SITP, fw=.12, fo=14, fz=.12), root='fix', gear=PB)
SMN = [dict(bar=(.02, -.005), el=(.6, -1, -.1)), dict(bar=(.62, -.005), el=(1, -.4, .1), sh=(-.004, .03, 0))]
vary('0747', 'smith-machine-seated-overhead-press', 'Smith Machine Behind-the-Neck Press', keys=SMN, base=dict(gw=.215), barf='back2', like='behind-the-neck-press')
vary('0772', 'smith-machine-seated-overhead-press', 'Smith Machine Standing Behind-the-Neck Press', keys=SMN, base={**{k: None for k in SITP}, **STAND, 'gw': .215}, barf='back2', root=None, gear=smith, like='behind-the-neck-press')
vary('0774', 'smith-machine-seated-overhead-press', 'Smith Machine Standing Military Press', base={**{k: None for k in SITP}, **STAND, 'lean': -5}, root=None, gear=smith)
vary('0087', 'bradford-press', 'Barbell Seated Bradford Press', base=dict(SITP), root='fix', gear=PB)
# --- dumbbells and kettlebells overhead
vary('0438', 'standing-dumbbell-overhead-press', 'Dumbbell W-Press', 'sd fd.9 tr.6 tp.4 ub.3', [dict(h=(.17, .06, .02), el=(.7, -1, -.1)), dict(h=(.20, .59, -.01), el=(1, -.6, .1), sh=(-.004, .03, 0))])
vary('0404', 'dumbbell-seated-overhead-press', 'Dumbbell Seated Neutral-Grip Shoulder Press', keys=NEO, base=dict(th=NEU))
lo, hi = DBO; lo = {**lo, 'sh': (0, 0, 0)}; klo, khi = KBO; klo = {**klo, 'sh': (0, 0, 0)}
vary('0361', 'single-arm-dumbbell-overhead-press', 'Dumbbell One-Arm Press with a Dumbbell at the Shoulder', keys=[both_(lo, lo), both_(hi, lo)], base={k: None for k in REST}, held='LR', arm='ik', armL=None)
def bench_side(g): x, y, z = g.grip('R', 0); g.slab([x, y - .035, z + .03], V(0, 1, -.0), (.26, .16, .07)); g.beam([x, 0, z + .05], [x, y - .08, z + .05], .06); g.box([x, .02, z + .05], [.30, .04, .55]); 
vary('0424', 'dumbbell-single-arm-neutral-overhead-press', 'Dumbbell One-Arm Palm-In Press with Support', base={**{k: None for k in REST}, 'hR': (.36, 1.06, .20), 'thR': (0, 0, 1), 'elR': (.6, -.6, -.4)}, armR='ik', hand=None, gear=bench_side)
ALL[-1]['spec']['modes'].update(armR='mix'); ALL[-1]['spec']['base'].update(hwR=(.36, 1.06, .20), flR=1); ALL[-1]['spec']['base'].pop('hR')
vary('0286', 'standing-alternating-dumbbell-overhead-press', 'Dumbbell Alternating Side Press', 'fd sd.8 tr.7 ob.5 tp.3', [both_(NEO[0], NEO[0]), {**both_(NEO[1], NEO[0]), 'side': 13}, {**both_(NEO[0], NEO[1]), 'side': -13}], base=dict(th=NEU))
vary('0388 3546', 'standing-alternating-dumbbell-overhead-press', 'Dumbbell Seated Alternating Shoulder Press', base=SITP, root='fix', gear=PB)
vary('0520', 'two-arm-kettlebell-military-press', 'Kettlebell Alternating Press', keys=[both_(klo, klo), both_(khi, klo), both_(klo, khi)], times=ALT, seconds=5.4)
vary('0547', 'two-arm-kettlebell-military-press', 'Kettlebell Seesaw Press', SP + ' ob.4', [{**both_(khi, klo), 'side': 7}, {**both_(klo, khi), 'side': -7}], times=HOLD, seconds=3.6)
FLOORSIT = dict(hip=(0, .105, 0), lean=0, hf=90, kb=5, ha=30, ap=-8)
vary('0546', 'kettlebell-seated-overhead-press', 'Kettlebell One-Arm Press Sitting on the Floor', SP + ' co.6', [{k + 'L': v for k, v in q.items() if k != 'lean'} for q in KBO], base={**{k: None for k in SITP}, 'floor': None, **FLOORSIT, 'uR': (.75, -.45, .5), 'elR': (.3, -.6, -.7), 'ebR': 20, 'twR': 120}, held='L', arm='fk', armL='ik', leg='fk', lf='w', root='fix', sit=None, own=None, piece=None, gear=lambda g: g.mat(-.4, 1.1))
AK = [dict(h=(-.03, .02, .20), th=(1, .1, .1), el=(.25, -1, .2)), dict(h=(.13, .20, .10), th=(.1, .1, -1), el=(.8, -1, .4)), dict(h=(-.01, .64, -.01), th=(-1, 0, -.15), el=(1, -.4, .3), sh=(-.004, .03, 0))]
vary('0523', 'arnold-press', 'Kettlebell Arnold Press', keys=onearm(AK + [AK[1]]), base={**{k: v for k, v in REST.items()}}, prop='kettlebell-rack', held='L', arm='fk', armL='ik')
vary('0540', 'kettlebell-push-press', 'Kettlebell One-Arm Push Press', keys=[onearm([KBO[0]])[0], {**onearm([KBO[0]])[0], 'drop': .075, 'lean': 4}, onearm([KBO[1]])[0]], base={**REST, 'th': None}, held='L', arm='fk', armL='ik')
ALL[-1]['spec']['keys'][2].pop('leanL', 0)
vary('0148', 'cable-overhead-press', 'Cable Alternating Shoulder Press', keys=[both_(lo, lo), both_(hi, lo), both_(lo, hi)], times=ALT, seconds=5.4)
def under_front(g):
    for s, k in SIDES_: g.wrap(lambda i, s=s: g.sole('R', i, .004, .01) + V(s * .03, 0, 0), lambda i, k=k: g.grip(k, i), V(s * .5, 0, .5)); g.handle(k)
vary('0997', 'band-overhead-press', 'Band Shoulder Press', base=dict(fw=.05, fzR=.22, fzL=-.26, fpL=30, drop=.03), gear=under_front, root='high')
def seat_band(g):
    y = np.sort(g.skin(('pelvis', 'thigh'))[:, 1])[12]; h = g.at('hips'); g.slab([0, y, h[2] + .06], UPW, (.36, .38, .08)); g.beam([0, .03, h[2] + .02], [0, y - .07, h[2] + .02], .07); g.box([0, .02, h[2] + .02], [.5, .04, .5])
    for s, k in SIDES_: g.wrap(V(s * .19, y - .02, h[2] + .05), lambda i, k=k: g.grip(k, i), V(s, 0, .1), .03); g.handle(k)
    g.stretch(V(-.19, y - .09, h[2] + .05), V(.19, y - .09, h[2] + .05), .03); [g.stretch(V(s * .19, y - .09, h[2] + .05), V(s * .19, y - .02, h[2] + .05), .03) for s, _ in SIDES_]
vary('3122', 'band-overhead-press', 'Resistance Band Seated Shoulder Press', base={**{k: None for k in STAND}, **SITTING, 'lean': 0}, root='fix', gear=seat_band)
# --- raises to the side
vary('0311', 'dumbbell-lateral-raise', 'Dumbbell Full Can Lateral Raise', 'sd fd.7 tp.4', [dict(LA, tw=60), dict(u=(.88, .02, .52), el=(.3, -.6, -.8), eb=8, tw=30)])
one_b = {**SW, 'uR': (.24, -1, .05), 'elR': (.3, 0, -1), 'ebR': 14, 'twR': 72}
vary('0355', 'dumbbell-lateral-raise', 'Dumbbell One-Arm Lateral Raise', 'sd fd.4 tp.4 ob.3', [R1(LA), R1(LB)], base=dict(uR=HIPS['u'], elR=HIPS['el'], ebR=121, twR=40), held='L')
vary('0356', 'dumbbell-lateral-raise', 'Dumbbell One-Arm Lateral Raise with Support', keys=[R1(LA), R1(LB)], base=dict(hwR=(.52, .92, .12), flR=1, thR=(0, 0, 1), elR=(.5, -.3, -.8)), held='L', armR='mix', gear=bench_side)
BENTA = dict(eb=88, tw=92)
vary('2317', 'dumbbell-seated-lateral-raises', 'Dumbbell Seated Bent-Arm Lateral Raise', keys=[dict(u=(.10, -1, .20), el=(.1, 0, -1), eb=62, tw=92), dict(u=(1, -.05, .20), el=(0, -.25, -1), eb=62, tw=92)])
vary('0977', 'band-single-arm-lateral-raise', 'Band Front Lateral Raise', 'fd sd.9 tp.4', [R1(LA), R1(dict(u=(.62, .0, .80), el=(.5, -.4, -.6), eb=10, tw=94))])
def crossed_low(g):
    z = g.at('shoulderR')[2] + .16
    for s, k in ((-1, 'R'), (1, 'L')): p = g.side_tower(s * 1.12, .18, z); g.cable(p, g.d_handle(k, p))
vary('0178', 'cable-low-single-arm-lateral-raise', 'Cable Crossed Lateral Raise', keys=[dict(uL=(-.12, -1, .32), uR=(-.12, -1, .46), el=(.7, 0, -1), eb=14, tw=100), dict(u=(1, -.07, .22), el=(0, -.25, -1), eb=14, tw=94)], base={k: None for k in ('uR', 'elR', 'ebR', 'twR')}, gear=crossed_low)
# --- lying, for the back of the shoulder
def floor_side(g): g.mat(-.35, .35, 1.9)
vary('2470', 'dumbbell-lying-single-arm-rear-lateral-raise', 'Dumbbell Lying-on-Floor Rear Delt Raise', base=dict(floor=.019), gear=floor_side)
def flat_prone(g, n=1.25): c = g.pad(('chest', 'pelvis'), UP_, (.28, n, .08), centre=g.at('hips') * .45 + g.at('neck') * .55); g.feet(c, c[2] - n * .34, c[2] + n * .34, .5)
PF = dict(lean=90, hip=(0, .60, 0), hf=0, nod=-4)
PRF = {**{k: None for k in PRONEI}, 'lean': 90, 'floor': .55, 'hf': -30 + 30, 'kb': 6, 'ha': 8, 'ap': 40, 'nod': -6}; PRK = dict(root='rest', on=('pelvis', 'chest'), leg='fk', gear=flat_prone)
PL = {**PRF, 'hf': 24, 'kb': 40, 'ha': 16}
vary('0348', 'dumbbell-laying-reverse-fly', 'Dumbbell Lying Rear Lateral Raise', keys=[dict(u=(.06, -.04, 1), el=(1, -.2, 0), eb=16, tw=6), REAR[1]], base=PRF, **PRK)
vary('0345 0341', 'dumbbell-laying-reverse-fly', 'Dumbbell Lying One-Arm Rear Lateral Raise', keys=[R1(dict(u=(.06, -.04, 1), el=(1, -.2, 0), eb=16, tw=6)), R1(REAR[1])], base={**PRF, 'uR': (.18, .25, 1), 'elR': (.8, 0, -.2), 'ebR': 20, 'twR': 90}, held='L', **PRK)
# --- to the front
vary('0978', 'dumbbell-front-raise', 'Band Front Raise', keys=[FA, dict(u=(.02, .30, 1), el=(1, -.25, 0), eb=9, tw=92)], prop=None, held=None, gear=under)
vary('0309', 'dumbbell-front-raise', 'Dumbbell Alternating Front Raise', keys=alternating([FA, FB]), times=ALT, seconds=5.2)
INCB = dict(hip=(0, .53, -.40), lean=-42, fw=.135, fo=18, fz=.0, kn=(.35, .8, .8), nod=10, bend=-3)
vary('0325', 'dumbbell-front-raise', 'Dumbbell Incline Bench Front Raise', keys=[dict(u=(.14, -1, -.30), el=(1, 0, -.4), eb=8, tw=92), dict(u=(.05, .12, 1), el=(1, -.25, 0), eb=8, tw=92)], base={**{k: None for k in SW}, **INCB}, root='fix', gear=lambda g: g.bench(False), camera=(1, .3, .7), af=None)
vary('0387', 'dumbbell-front-raise', 'Dumbbell Seated Alternating Front Raise', keys=alternating([dict(FA, u=(.20, -1, .10)), FB]), times=ALT, seconds=5.2, base={**{k: None for k in SW}, **SEATB}, root='fix', gear=bench_seat)
vary('0392', 'dumbbell-front-raise', 'Dumbbell Seated Front Raise', keys=[dict(FA, u=(.20, -1, .06)), FB], base=dict(SITP), root='fix', gear=PB)
HIGH = dict(u=(.03, 1, .06), el=(1, -.1, .3), eb=8, tw=92)
vary('0419', 'dumbbell-front-raise', 'Dumbbell Front Raise Above the Head', 'fd sd.6 tp.5 ch.3', [FA, FB, HIGH, FB], times=[0, .26, .5, .74], flow=True, seconds=4.4, rig='overhead')
vary('0107', 'barbell-front-raise', 'Barbell Front Raise Overhead', 'fd sd.6 tp.5 ch.3', [{**FA, 'u': (-.02, -1, .22)}, {**FB, 'u': (-.02, .02, 1)}, {**HIGH, 'u': (-.02, 1, .06)}, {**FB, 'u': (-.02, .02, 1)}], times=[0, .26, .5, .74], flow=True, seconds=4.4, rig='overhead')
def r2(a, b): return {**{k + 'L': v for k, v in a.items()}, **{k + 'R': v for k, v in b.items()}}
vary('0415', 'lateral-raise-to-front-raise', 'Dumbbell Standing Alternate Raise', keys=[r2(LA, FA), r2(LB, FB), r2(FA, LA), r2(FB, LB)], times=[(0, 0), (.04, 0), (.22, 1), (.27, 1), (.46, 2), (.54, 2), (.72, 3), (.77, 3), (.96, 0), (1, 0)], flow=False, seconds=5.4)
vary('0161', 'cable-front-raise', 'Cable One-Arm Front Raise', keys=[R1({**FA, 'u': (.10, -1, .06)}), R1(FB)], base=dict(uR=HIPS['u'], elR=HIPS['el'], ebR=121, twR=40), gear=lambda g: (lambda p: g.cable(p, g.d_handle('L', p)))(g.tower(-.55, .16, x=-.12)))
vary('0164', 'cable-front-raise', 'Cable Crossed Front Shoulder Raise', keys=[dict(u=(.30, -1, .10), el=(1, 0, -.4), eb=10, tw=92), dict(u=(-.04, .02, 1), el=(1, -.25, 0), eb=9, tw=92)], base=dict(fw=.11), gear=lambda g: [(lambda p: g.cable(p, g.d_handle(k, p)))(g.side_tower(s * 1.15, .18, g.at('hips')[2] - .05)) for s, k in SIDES_], camera=(.6, .24, 1))
# --- the back of the shoulder
vary('0386', 'dumbbell-laying-reverse-fly', 'Dumbbell Rotation Reverse Fly', keys=[dict(u=(.02, -.10, 1), el=(1, -.2, 0), eb=14, tw=96), REAR[1]])
vary('3542', 'dumbbell-laying-reverse-fly', 'Dumbbell Incline T-Raise', 'rd ub.9 tp.7', [dict(u=(.02, -.10, 1), el=(1, -.2, 0), eb=10, tw=60), dict(u=(1, .02, -.05), el=(0, -.6, -.8), eb=8, tw=-40)])
vary('3541', 'prone-y-t-raises', 'Dumbbell Incline Y-Raise', 'tp rd.8 ub.8 sd.5', [dict(u=(.04, .05, 1), el=(1, 0, -.1), eb=8, tw=60), dict(u=(.42, .92, -.06), el=(1, .3, -.3), eb=8, tw=88)], times=REP, seconds=3.4, prop='dumbbell-small', held='LR')
vary('0993', 'dumbbell-rear-delt-fly', 'Band Reverse Fly', keys=[dict(u=(.03, .0, 1), el=(.8, -.6, 0), eb=8, tw=95), dict(u=(1, .0, -.10), el=(0, -.5, -1), eb=10, tw=95)], base=dict(SW), prop=None, held=None, rig='grip', af=None, camera=(.7, .26, 1), gear=lambda g: band_post(g))
def band_post(g): q = V(0, g.mid(0)[1], 1.55); g.beam([0, 0, 1.59], [0, 1.9, 1.59], .07); g.box([0, .02, 1.59], [.5, .04, .5]); [(g.stretch(q, lambda i, k=k: g.grip(k, i), .024), g.handle(k, .05, BAND)) for _, k in SIDES_]
def low_cross(z=None, x=1.12):
    def g_(g):
        m = (g.at('shoulderL') + g.at('shoulderR')) / 2
        for s, k in ((-1, 'R'), (1, 'L')): p = g.side_tower(s * x, .16, m[2] + (.08 if s > 0 else 0)); g.cable(p, g.d_handle(k, p))
    return g_
CR = [dict(uL=(-.12, -.10, 1), uR=(-.12, -.10, .90), el=(1, -.2, 0), eb=14, tw=60), REAR[1]]
vary('0154', 'dumbbell-rear-delt-fly', 'Cable Cross-Over Reverse Fly', keys=CR, prop=None, held=None, rig='grip', gear=low_cross()); vary('0215', 'dumbbell-seated-rear-delt-fly', 'Cable Seated Rear Lateral Raise', keys=[dict(u=(.02, -.10, 1), el=(1, -.2, 0), eb=20, tw=60), REAR[1]], prop=None, held=None, rig='grip', gear=lambda g: (bench_seat(g), low_side(g)))
def low_side(g): [(lambda p: g.cable(p, g.d_handle(k, p)))(g.side_tower(s * 1.12, .16, g.at('shoulderR')[2])) for s, k in ((-1, 'R'), (1, 'L'))]
def bench_hand(g):
    x, y, z = g.grip('R', 0); n = V(0, .8, -.5); g.slab([x - .10, y - .035, z + .06], V(0, 1, -.35), (.30, .60, .07)); g.beam([x - .1, 0, z + .12], [x - .1, y - .10, z + .10], .06); g.box([x - .1, .02, z + .12], [.40, .04, .5])
vary('0359', 'dumbbell-rear-delt-fly', 'Dumbbell One-Arm Reverse Fly with Support', keys=[R1(REAR[0]), R1(REAR[1])], base=dict(lean=62, hwR=(.20, .84, .60), flR=1, thR=(-1, 0, 0), elR=(.7, -.5, -.4)), held='L', armR='mix', gear=bench_hand)
def head_bench(g): q = g.skin(('head',)); y = q[:, 1].min(); z = q[:, 2].max(); t = unit(V(0, .55, -.84)); c = V(0, y + .04, z - .02); g.slab(c + V(0, -.30, .36), V(0, .77, .64), (.30, .86, .08), x=X); g.beam([0, .03, z + .20], [0, y - .30, z + .22], .06); g.box([0, .02, z + .30], [.5, .04, .6])
vary('0379', 'dumbbell-rear-delt-fly', 'Dumbbell Rear Lateral Raise with the Head Supported', base=dict(lean=84, nod=6), gear=head_bench)
def high_cross(g):
    g.bench(False); z = g.at('shoulderR')[2]
    for s, k in ((-1, 'R'), (1, 'L')): p = g.side_tower(s * 1.05, 2.0, z + (.05 if s > 0 else -.05)); g.cable(p, lambda i, k=k: g.grip(k, i)); g.handle(k)
ex('Cable Supine Reverse Fly', RM, [dict(uL=(-.16, -.02, 1), uR=(-.16, .10, 1), el=(1, -.3, 0), eb=8, tw=60), dict(u=(1, -.02, .04), el=(0, -.6, -.8), eb=12, tw=60)], 3.4, REP, lying(0), rig='grip', gear=high_cross, **LIE()); tag('0240', I, 'cable-crossover-rear-delt-fly')
def y_band(g):
    q = V(0, .12, 1.0); g.box([0, .06, 1.0], [.4, .12, .10], BLACK)
    for s, k in SIDES_: g.stretch(q + V(s * .05, 0, 0), lambda i, k=k: g.grip(k, i), .024); g.handle(k, .05, BAND)
vary('1017', 'cable-crossover-rear-delt-fly', 'Band Y-Raise', 'sd rd.8 tp.8 ub.6', [dict(u=(-.02, -1, .30), el=(1, 0, -.3), eb=8, tw=92), dict(u=(.42, 1, .08), el=(1, 0, .1), eb=8, tw=92)], gear=y_band, rig='overhead')
vary('0445', 'anti-gravity-press', 'EZ Bar Anti-Gravity Press', prop='ez')
# --- upright rows and shrugs
vary('0119', 'barbell-upright-row', 'Barbell Shoulder-Width Upright Row', keys=[dict(UA, u=(.12, -1, .14)), dict(UB, u=(1, .10, .22), eb=112)]); vary('0121', 'barbell-upright-row', 'Barbell Low Upright Row', 'sd tp.8 fd.4 bi.3', [UA, dict(u=(.80, -.42, .10), el=(.25, .9, -.35), eb=104, tw=92)])
vary('0123', 'barbell-upright-row', 'Barbell Wide-Grip Upright Row', 'sd tp.7 rd.5 fd.4', [dict(UA, u=(.28, -1, .14)), dict(u=(1, .04, .16), el=(.05, 1, -.1), eb=88, tw=92)])
vary('0775', 'barbell-upright-row', 'Smith Machine Upright Row', keys=[dict(UA, u=(.05, -1, .20)), dict(UB, u=(.96, .10, .24), eb=120)], prop='bar-heavy', gear=smith, base=dict(pin=(0, 0, .26)), root='high', zpin='hands')
vary('0376', 'dumbbell-upright-row', 'Dumbbell Raise', keys=[dict(UA, u=(.14, -1, .10)), dict(u=(1, -.18, .10), el=(.2, .8, -.4), eb=104, tw=92)]); vary('2292', 'dumbbell-upright-row', 'Dumbbell Rear Delt Raise', 'rd tp.8 sd.8 bi.3', [dict(HANG, tw=130), dict(u=(.75, -.40, -.62), el=(.5, .3, -.8), eb=84, tw=110)])
vary('0299 2136', 'cuban-press', 'Dumbbell Cuban Press', prop='dumbbell-small', held='LR')
SHG = dict(sh=(0, -.014, .004)); 
vary('0305 0304', 'dumbbell-shrug', 'Dumbbell Incline Prone Shrug', 'tp ub.9 rd.4 fa.3', [dict(sh=(0, -.010, .030)), dict(sh=(-.004, .040, -.040))], base={**{k: None for k in SW}, **PRONEI, 'u': (.12, -.30, 1), 'el': (.6, 0, -1), 'eb': 6, 'tw': 92}, **PIK)
def lever_shrug(g):
    p = V(0, .50, -1.0)
    for s, k in SIDES_: x = .34; f = lambda i, k=k, s=s: V(s * x, *g.grip(k, i)[1:]); g.handle(k); g.rod(f, lambda i, k=k: g.grip(k, i), .013); g.move(1, .05, .05, FRAME, lambda i, s=s: V(s * x, p[1], p[2]), lambda i, f=f: f(i) + V(0, 0, .12)); g.beam([s * x, 0, p[2]], [s * x, p[1] + .05, p[2]], .06); q = lambda i, f=f, s=s: f(i) * .55 + V(s * x, p[1], p[2]) * .45; g.move(0, .44, .44, RUBBER, lambda i, q=q, s=s: q(i) + V(s * .05, 0, 0), lambda i, q=q, s=s: q(i) + V(s * .11, 0, 0)); g.box([s * x, .03, -.55], [.07, .06, 1.1])
    g.box([0, .03, p[2]], [.75, .06, .08])
vary('0604', 'trap-bar-shrug', 'Lever Shrug', base={'gw': None, 'th': None, 'bz': None, **HANG}, prop=None, arm=None, free=None, real=None, gear=lever_shrug)
vary('0746', 'smith-machine-standing-shrugs', 'Smith Machine Behind-the-Back Shrug', 'tp ub.7 rd.4 fa.3', base=dict(gw=None, lean=2, u=(.12, -1, -.24), el=(.4, 0, -1), eb=6, tw=178, pin=(0, 0, -.19)), arm=None, zpin='hands')
vary('0329', 'dumbbell-seated-shrug', 'Dumbbell Incline Shrug', base={**{k: None for k in SEATB}, **INCB, 'lean': -48, **HANG, 'u': (.22, -1, -.02)}, gear=lambda g: g.bench(False), camera=(1, .3, .7), af=None)
vary('0220', 'cable-30-degree-shrug', 'Cable Shrug', SHM, base=dict(lean=2, drop=.004, u=(.05, -1, .16), eb=6, tw=172), gear=lambda g: (lambda p: (g.bar(), g.cable(p, lambda i: g.mid(i))))(g.tower(.55, .16, back=1)))
# --- rotations and the rest
SIDE_ER = {**SB, 'floor': .019, 'hf': 12, 'kb': 10}
vary('0863', 'dumbbell-lying-single-arm-rear-lateral-raise', 'Dumbbell Lying External Shoulder Rotation', 'rd ub.5', [dict(uR=(.10, -1, .04), elR=(-.75, 0, -.8), ebR=90, twR=92), dict(uR=(.10, -1, .04), elR=(.95, 0, -.6), ebR=90, twR=92)], base=dict(floor=.019, hf=12, kb=14), gear=floor_side, like='cable-external-rotation')
vary('0216', 'band-internal-rotation-endurance-test', 'Cable Seated Shoulder Internal Rotation', base={**{k: None for k in SW}, 'hip': (0, .105, 0), 'lean': -2, 'hf': 90, 'kb': 6, 'ha': 8, 'ap': -8, 'uR': (.30, -1, .30), 'elR': (.6, 0, -1), 'ebR': 42, 'twR': 120}, root='fix', leg='fk', lf='w', gear=lambda g: (g.mat(-.4, 1.1), (lambda p: g.cable(p, g.d_handle('L', p)))(g.side_tower(-1.0, .32 * g.S, .20))), seconds=3.0)
vary('0603', 'landmine-press', 'Lever Shoulder Press with Squat', 'q fd.9 g.7 tr.7 ch.5', [dict(drop=.225, lean=20, h=(-.14, -.10, .28), el=(.6, -1, -.2)), dict(drop=.004, lean=12, h=(-.14, .26, .50), el=(.9, -.6, .1))], base=dict(drop=None, fw=.115, fo=14, kn=(.3, 0, 1)), seconds=3.6)
vary('0590', 'single-arm-landmine-press', 'Lever One-Arm Shoulder Press')
vary('1271', 'broomstick-pass-throughs', 'Chest and Front of Shoulder Stretch', 'ch fd.8', [dict(u=(.34, -1, .16), el=(1, 0, -.3), eb=6, tw=92), dict(u=(.55, .25, 1), el=(1, -.3, 0), eb=6, tw=92), dict(u=(.85, .75, -.22), el=(.6, -.3, -.6), eb=58, tw=92)], base=dict(eb=None), times=[(0, 0), (.04, 0), (.24, 1), (.44, 2), (.60, 2), (.78, 1), (.97, 0), (1, 0)], seconds=5.0)
vary('0854', 'plate-pinch', 'Weighted Standing Hand Squeeze', keys=[dict(wr=0), dict(wr=14)], held='R', prop='pinch-plate', times=REP, seconds=2.4)
