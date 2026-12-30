"""openGym: deadlifts, good mornings, carries and bridges."""
from opengym import *
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP
from sets.a_squat import smith, UP_, SIDES_
from sets.d_hinge import *
from sets.d_hinge import MUSCLE, FT, HM, D
ONEARM = dict(uL=(.30, -1, .1), elL=(.3, 0, -1), ebL=16, twL=72, thR=(0, 0, 1), elR=(.6, 0, -1))
vary('0066', 'barbell-deadlift', 'Barbell One-Arm Side Deadlift', 'q g.95 h.6 ob.6 fa.5 tp.4 lb.5', [dict(drop=.215, lean=34, nod=-6, hR=(.10, -.60, .10)), dict(drop=.004, lean=0, hR=(.09, -.60, .02))], base=dict(gw=None, fw=.07, **ONEARM), arm=None, armR='ik', prop='bar-side', held='R', fit=None, load=.3)
def low_cable(g): p = g.tower(-.10, .10, back=-1); g.bar(.10); g.cable(p, lambda i: g.mid(i))
def dl_cable(g): z = g.at('ankleR')[2]; g.box([0, .02, z + .1], [.9, .04, .7], 0x3A4048); p = g.tower(z + .75, .16, back=1); g.bar(.12); g.cable(p, lambda i: g.mid(i))
vary('0157', 'barbell-deadlift', 'Cable Deadlift', prop=None, rig='grip', gear=dl_cable, fit={0: ('hands', .36)}, load=0)
vary('0752', 'smith-machine-sumo-romanian-deadlift', 'Smith Machine Deadlift', MUSCLE, [dict(drop=.21, lean=60, nod=-6), TOP], base=dict(fw=.078, fo=8, kn=(.12, 0, 1), gw=.17), ghost=None, times=REP, fit={0: ('hands', .32)}, like='barbell-deadlift')
vary('1459', 'dumbbell-stiff-leg-deadlift', 'Dumbbell Romanian Deadlift', keys=poses({}, dict(drop=.055, lean=66)))
def step_back(g): x, y, z = g.sole('L', 0, 0, .03); g.box([x, y / 2, z - .02], [.62, y, .34], 0x3A4048, .015)
vary('2805', 'dumbbell-stiff-leg-deadlift', 'Dumbbell Single-Leg Deadlift with Stepbox Support', 'h g.95 lb.6 co.3', keys=[dict(lean=2), dict(drop=.095, lean=60, nod=-8)], base=dict(drop=.03, fw=.06, fo=4, fzR=.10, fzL=-.40, fyL=.24, fpL=26, kn=(.1, 0, 1)), root='high', gear=step_back)
vary('1756', 'single-leg-dumbbell-romanian-deadlift', 'Barbell Single-Leg Deadlift', base=dict(u=None, eb=None, tw=None, gw=.15), prop='bar', held=None, arm='hang')
def seat_x(g): y = np.sort(g.skin(('pelvis', 'thigh'))[:, 1])[12]; h = g.at('hips'); bench_at(g, h[2] - .75, h[2] + .20, y, 0, .32, 'z')
vary('0090', 'good-mornings', 'Barbell Seated Good Morning', 'lb g.7 h.5 ub.3', [dict(lean=2), dict(lean=52, bend=6)], base=dict(hip=(0, .56, -.2), fw=.15, fo=22, fz=.20, kn=(.6, .3, 1)), root='fix', gear=seat_x, load=0)
vary('0115', 'good-mornings', 'Barbell Stiff-Leg Good Morning', keys=[TOP, dict(drop=.012, lean=78)])
vary('0749', 'good-mornings', 'Smith Machine Bent-Knee Good Morning', keys=[dict(drop=.02, lean=8), dict(drop=.085, lean=62)], base=dict(pin=(0, 0, .02)), prop='bar-heavy', root='high', zpin='hands', gear=smith)
def band_feet(g): g.bar(.05, .012, BAND); [g.wrap(g.underfoot(k), lambda i, k=k: g.grip(k, i), V(s, 0, .25)) for s, k in SIDES_]
vary('1009 1023', 'band-romanian-deadlift', 'Band Stiff-Leg Deadlift', keys=[TOP, dict(drop=.014, lean=80)])
vary('1010', 'band-romanian-deadlift', 'Band Straight-Leg Deadlift', keys=[TOP, dict(drop=.006, lean=92, bend=10)])
OV = dict(uR=(.06, 1, .02), elR=(1, 0, .3), ebR=6, twR=110, uL=(.24, -1, .05), elL=(.3, 0, -1), ebL=16, twL=72)
vary('3548', 'dumbbell-farmer-carry', 'Dumbbell Single-Arm Overhead Carry', 'sd co.8 fd.7 tp.6 ob.6 tr.4', [{**{k: v for k, v in q.items() if k.rstrip('LR') not in ('u', 'el', 'eb', 'tw')}, **OV} for q in stride({})], held='R', rig='overhead')
from sets.d_hinge import lever_rdl
vary('0578', 'lever-romanian-deadlift-plate-loaded', 'Lever Deadlift', 'q g.95 h.7 lb.5 fa.4 tp.4', [dict(drop=.19, lean=46, nod=-6), TOP], times=REP, fit={0: ('hands', .36)}, like='barbell-deadlift')
# --- bridges
def march(): a = up_(27); L = up_(25, fyL=.30, fzL=-.22, fpL=14); return [a, L, mirror(L)]
vary('3561', 'glute-bridge', 'Glute Bridge March', 'g h.7 hf.5 co.5', march(), times=ALT, seconds=4.8)
def bench_feet(g): y = g.skin(('footL', 'footR'))[:, 1].min(); a = g.at('ankleR'); g.mat(-1.45, -.35); bench_at(g, -.55, .55, y + .004, a[2] + .02, .34)
FB = dict(fy=.42, fz=-.10, fp=-4, kn=(.12, 1, 0))
vary('3523', 'glute-bridge', 'Glute Bridge Two Legs on Bench', 'g h.95 co.3', [up_(8), dict(up_(33), nod=24)], base=FB, gear=bench_feet)
vary('3562', 'barbell-glute-bridge', 'Barbell Glute Bridge Two Legs on Bench', 'g h.95 co.3', [up_(8), dict(up_(33), nod=24)], base=FB, gear=lambda g: (bench_feet(g), on_hips(g)))
vary('1422', 'glute-bridge', 'Pelvic Tilt into Bridge', 'g h.7 co.6', [{**up_(0), 'bend': -9}, {**up_(1), 'bend': 8}, up_(27)], times=[(0, 0), (.04, 0), (.24, 1), (.32, 1), (.55, 2), (.64, 2), (.84, 1), (.97, 0), (1, 0)], seconds=5.2)
def hip_band(g):
    g.mat(-1.45, .15); c = g.lay(lambda i: g.at('hips', i) + V(0, .10, .02), UP_, ('pelvis', 'thighL', 'thighR', 'chest'), .16, .03, press=.010); z = g.at('hips')[2] + .02
    for s in (-1, 1): e = V(s * .42, .035, z); g.tube([s * .42, 0, z], [s * .42, .035, z], .19, 0x2B2F36); g.stretch(lambda i, s=s: c(i) + V(s * .16, -.01, 0), e, .045)
    g.stretch(lambda i: c(i) - V(.16, .01, 0), lambda i: c(i) + V(.16, -.01, 0), .045)
vary('1408', 'band-glute-bridge', 'Band Hip Lift', 'g h.7 q.3 co.3', gear=hip_band)
vary('0730', 'single-leg-slider-leg-curl', 'Single-Leg Platform Slide', 'h ca.3 g.3', [{**up_(0), 'fzR': .46, 'fpR': -18}, {**up_(0), 'fzR': .02, 'fpR': 0}], base=dict(hfL=90, kbL=4, apL=20, haL=3))
vary('1417', 'stability-ball-leg-curl', 'Exercise Ball One-Legged Hamstring Curl', 'h g.9 co.5 ca.4', [{**up_(20), 'fzR': .21, 'fpR': -52, 'hf': 118, 'kb': 6}, {**up_(35), 'fzR': -.06, 'fpR': -8, 'nod': 33, 'hf': 178, 'kb': 6}], base=dict(fwR=.03, haL=8, apL=20), legL='fk', lf='w', gear=lambda g: swiss_r(g))
def swiss_r(g): B = .28; a = lambda i: g.at('ankleR', i); g.mat(-1.5, -.5); g.move(2, 2 * B, 2 * B, BALLC, lambda i: V(0, 0, a(i)[2] + .01), lambda i: V(0, 2 * B, a(i)[2] + .01))
# --- one that was open: lifts the chest a little from the forearms
vary('1362', 'abdominals-stretch-variation-three', 'Sphinx', 'lb ub.4 co.3', [dict(lean=89, bend=-3, nod=0, u=(.40, -.40, .90), eb=72), dict(bend=-17, nod=-12)], like='supermans')
