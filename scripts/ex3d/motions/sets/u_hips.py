"""openGym: leg machines, back of the body, hips and calves."""
from opengym import *
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP
from sets.a_squat import smith, UP_, SIDES_
from sets.c_legs import press, legpress, hack, lie, hk, reverse_hack, hr_, R as HACK, prone_bench, PRONE, CURL, anchor, NOR, nordic, SEAT
from sets.d_hinge import rdl, dumb, single, HM, TOP, FT, D, gm, MUSCLE, SUMO, bridge, GM, HB, on_hips, stride, carry, th, bench_across, FLOORB
from sets.e_glutes import calf, block, SIDELIE, sidemat, STANDR, FK1, EDGE, UPD, HANG, POLE, ONE1, rail, SIT, chair, wk, loop, ST_, backext, donkey
BC = back_bar(); BP = dict(prop='bar', arm='bar', barf='back')
# --- machines
legpress('Machine Leg Press Wide Stance', 'q ad.8 g.8 h.35', x=.23); tag('0740', 'c_legs', 'machine-leg-press'); ALL[-1]['spec']['base'].update(fo=24, kn=(.75, 1, -.2))
n6 = V(0, np.sin(np.radians(6)), np.cos(np.radians(6)))
legpress('Lever Seated Calf Press', 'ca', a=6, recline=-28, lie_=62, hip=(0, .52, -.45), plates=False, keys=[dict(ft=(.10, *(n6 * .795)[1:]), fp=-112), dict(ft=(.10, *(n6 * .84)[1:]), fp=-62)], sec=3.0); tag('1385 2335', 'c_legs', 'calf-press')
legpress('Sled One-Leg Calf Press', 'ca', single=True, keys=[dict(ft=(.10, *(V(0, .7071, .7071) * .80)[1:])), dict(ft=(.10, *(V(0, .7071, .7071) * .845)[1:]))], sec=3.0); tag('1392', 'c_legs', 'calf-press'); ALL[-1]['spec']['keys'][0]['fpR'] = -150; ALL[-1]['spec']['keys'][1]['fpR'] = -100
vary('0741', 'machine-hack-squat', 'Sled Close-Stance Hack Squat', 'q g.75 ad.25', base=dict(fw=.035, fo=4, kn=(.08, .3, 1)))
HC = dict(times=(.05, .40, .52, .93), seconds=2.8, ball=True)
vary('1383', 'machine-hack-squat', 'Hack Calf Raise', 'ca', [{**hk(-.005), 'fp': -30}, {**hk(-.075), 'fp': 14}], base=dict(fz=.42, fw=.05, fo=4, kn=(.05, .1, 1)), like='standing-calf-raise-machine', **HC)
vary('1384', 'machine-hack-squat', 'Hack One-Leg Calf Raise', 'ca', [{**hk(-.005), 'fpR': -30}, {**hk(-.075), 'fpR': 14}], base=dict(fzR=.42, fwR=.03, fo=4, knR=(.05, .1, 1), hfL=52, kbL=74, haL=4, apL=10), legL='fk', lf='w', like='standing-calf-raise-machine', **HC)
vary('0742', 'reverse-hack-squat', 'Sled Forward Angled Calf Raise', 'ca', [{**hr_(.01), 'fp': -16}, {**hr_(-.075), 'fp': 34}], base=dict(fw=.055, fo=4, kn=(.05, 0, 1)), like='standing-calf-raise-machine', **HC)
def post_front(g): x, y, z = g.grip('R', 0); g.tube([x, 0, z], [x, y + .25, z], .02, GREY); g.box([x, .02, z], [.36, .04, .36], 0x3A4048)
SISL = [dict(hip=(0, .965, -.02), lean=-2, fp=8, hR=(.20, 1.10, .46)), dict(hip=(0, .60, .06), lean=-46, fp=52, nod=14, hR=(.20, 1.10, .46))]
SISB = dict(armR='ik', hand='w', rig='grip', af=None)
vary('1489', 'sissy-squat', 'Supported Sissy Squat', keys=SISL, base=dict(u=None, el=None, eb=None, tw=None, uL=LOOSE['u'], elL=LOOSE['el'], ebL=14, twL=72, thR=(0, 1, 0), elR=(.6, -1, -.2)), gear=post_front, **SISB)
def sissy_plate(g): post_front(g); disc_on(g, on_chest(g, .28, .19), chest_way(g), .34)
vary('0851', 'sissy-squat', 'Weighted Sissy Squat', keys=SISL, base=dict(u=None, el=None, eb=None, tw=None, uL=(.20, -1, .30), elL=(.9, -.5, .1), ebL=112, twL=60, thR=(0, 1, 0), elR=(.6, -1, -.2)), gear=sissy_plate, **SISB)
# --- on a plain bench
SB = dict(hip=(0, .565, -.2), lean=2, ha=9, u=(.30, -1, -.18), el=(.4, 0, -1), eb=10, tw=150)
def seat_bench(g): y = np.sort(g.skin(('pelvis', 'thigh'))[:, 1])[12]; c = g.at('hips'); bench_at(g, c[2] - .95, c[2] + .22, y, 0, .30, 'z')
def ext_band(g): seat_bench(g); g.stretch(lambda i: g.limb('L', .90, .045, i), lambda i: g.limb('R', .90, .05, i), .035); [g.move(1, .10, .04, BAND, lambda i, k=k: g.limb(k, .885, .0, i) - X * .05, lambda i, k=k: g.limb(k, .885, .0, i) + X * .05) for k in 'LR']
vary('3007', 'machine-plate-loaded-leg-extension', 'Resistance Band Leg Extension', keys=[dict(kbR=88, apR=-5), dict(kbR=14, apR=-12)], base={**SB, 'hf': 88, 'kbL': 88, 'ha': 5}, rig='palm', gear=ext_band)
def abd_band(g): seat_bench(g); g.loop('thigh', .80, .05)
vary('3006', 'machine-hip-abduction', 'Resistance Band Seated Hip Abduction', keys=[dict(ha=6), dict(ha=32)], base={**SB, 'hf': 88, 'kb': 88, 'ap': 0}, rig='palm', gear=abd_band)
vary('3195', 'lying-leg-curl', 'Lever Lying Two-One Leg Curl', keys=[dict(kb=6), dict(kb=116), dict(kbL=116, kbR=6)], times=[(0, 0), (.05, 0), (.34, 1), (.42, 1), (.76, 2), (.82, 2), (.96, 0), (1, 0)], seconds=5.0, gear=lambda g: lying_one(g))
def lying_one(g):
    prone_bench(g); r = g.roller(.88, -.085, 'R'); ax = g.at('kneeR') * V(0, 1, 1); g.lever(ax, r, .30); g.handles()
vary('0795', 'hamstring-curl', 'Standing Single-Leg Curl', keys=[dict(kbR=6), dict(kbR=108, hfR=-4)], base=dict(h=None, th=None, fyL=None, lean=2, hfR=2, **LOOSE), arm=None, rig='palm', gear=None, stand='L')
def nordic_cable(g): anchor(g); p = g.tower(-.62, 2.05, back=-1); g.bar(.10); g.cable(p, lambda i: g.mid(i))
NB = dict(u=(.34, -.55, .62), el=(.6, -1, .1), eb=128, tw=150)
vary('3235', 'eccentric-nordic-assisted', 'Cable Assisted Inverse Leg Curl', keys=[{**nordic(2), **NB}, {**nordic(74), 'u': (.30, .55, .62), 'el': (.8, -1, .1), 'eb': 70, 'tw': 150}], rig='grip', gear=nordic_cable)
# --- back extensions
def bench_legs(g): y = np.sort(g.skin(('thigh', 'pelvis'))[:, 1])[20]; h = g.at('hips'); bench_at(g, h[2] - 1.02, h[2] + .06, y, 0, .32, 'z'); r = g.roller(.86, -.085)(0); [g.beam([s * .20, y - .06, r[2]], [s * .20, r[1], r[2]], .035) for s in (-1, 1)]
backext('Bench Hyperextension', 'lb g.9 h.8', 2, 90, 128, y=.80, gear=bench_legs); tag('0488', 'e_glutes', 'back-extension')
def on_ball(g): h = g.at('hips'); ball_low(g, ('pelvis', 'chest', 'thigh'), .30, z=h[2] + .10)
BX = dict(hf=-61, kb=4, ap=42, ha=5); SIDES = dict(hd=None, u=(.16, -1, -.12), el=(.6, 0, -1), eb=10, tw=100)
def ballext(name, app, base={}, hi=52, lo=96, y=.64, m='lb g.9 h.7', keys=None, **kw):
    backext(name, m, 45, hi, lo, {**BX, **base}, y=y, gear=kw.pop('gear', on_ball), **kw); e = tag(app, 'e_glutes', 'machine-45-degree-back-extension')
    if keys: e['spec']['keys'] = keys
    for k in e['spec']['keys']: k['bend'] = k.get('bend', 0) * (1.3 if k['bend'] > 0 else 2.5)
ballext('Exercise Ball Back Extension', '1314 1334'); KN_ = dict(hf=-40, kb=52, ap=60)
ballext('Exercise Ball Back Extension Arms at the Sides', '1333 1335', SIDES)
ballext('Exercise Ball Back Extension with Rotation', '1336', {**{k: v for k, v in SIDES.items()}, 'ha': 13}, m='lb ob.8 g.8 h.6', keys=[dict(lean=92, bend=16, nod=2), dict(lean=58, bend=-3, twist=42, uL=(.8, -.35, -.55), nod=-4), dict(lean=58, bend=-3, twist=-42, uR=(.8, -.35, -.55), nod=-4)]); ALL[-1]['spec']['times'] = ALT; ALL[-1]['seconds'] = 5.6
def ball_plate(g): on_ball(g); disc_on(g, lambda i: g.mid(i) + g.M[i][1][:, :3] @ V(0, 0, .02), chest_way(g), .32)
ballext('Weighted Exercise Ball Hyperextension', '0835', dict(hd=None, h=(-.055, -.05, .26), th=(0, 1, 0), el=(.7, -1, 0)), arm='ik', rig='grip', gear=ball_plate)
def pull_seat(g):
    y = np.sort(g.skin(('pelvis', 'thigh'))[:, 1])[12]; h = g.at('hips'); g.slab([0, y, h[2] + .05], UPW, (.36, .40, .08)); g.beam([0, .05, h[2]], [0, y - .07, h[2]], .07); f = (g.sole('L', 0) + g.sole('R', 0)) / 2; n = V(0, .45, -.9); g.slab(f, n, (.62, .30, .04), FRAME, .008); g.box([0, .03, (h[2] + f[2]) / 2 + .1], [.10, .06, abs(f[2] - h[2]) + .5]); p = g.tower(f[2] + .42, .32, back=1); g.bar(.05); g.cable(p, lambda i: g.mid(i))
vary('3759', 'machine-back-extension', 'Lever Seated Good Morning', 'lb g.8 h.6', keys=[dict(lean=48, bend=26, h=(-.05, -.30, .50)), dict(lean=-14, bend=-4, h=(-.05, -.44, .40))], base=dict(u=None, eb=None, tw=None, th=(-1, 0, 0), el=(.7, -.7, 0), hip=(0, .52, -.25), hf=62, kb=62, ap=0, ha=6), arm='ik', af=None, rig='grip', gear=pull_seat)
def hyper_ball(g): h = g.at('hips'); ball_low(g, ('pelvis', 'chest'), .27, z=h[2] + .16)
vary('0675', 'reverse-hyperextension', 'Reverse Hyper Extension on Stability Ball', keys=[dict(hf=-62, lean=100, bend=8), dict(hf=-102, lean=106, bend=-2)], base=dict(hip=(0, .62, 0), h=(.20, 0, .86), hy=0, el=(.8, 0, -.6), u=None, eb=None, tw=None), rig='palm-flat', arm='flat', gear=hyper_ball)
def hyper_bench(g): y = np.sort(g.skin(('chest', 'pelvis'))[:, 1])[20]; h = g.at('hips'); bench_at(g, h[2] + .0, h[2] + 1.05, y, 0, .30, 'z')
vary('1423', 'reverse-hyperextension', 'Reverse Hyper on Flat Bench', keys=[dict(hf=-46), dict(hf=-90)], base=dict(hip=(0, .60, 0), u=(.80, -.30, .75), el=(1, -.4, 0), eb=118, tw=90), gear=hyper_bench)
vary('1343', 'reverse-hyperextension', 'Exercise Ball Prone Leg Raise', keys=[dict(hf=-86), dict(hfL=-88, hfR=-138, kbR=14)], base=dict(hip=(0, .66, 0), lean=92, h=(.19, 0, .52), hy=0, el=(.7, 0, -.6), u=None, eb=None, tw=None), rig='palm-flat', arm='flat', gear=lambda g: ball_low(g, ('pelvis', 'thigh', 'chest'), .30, z=g.at('hips')[2] - .02))
def side_ball(g): shapes.ball(g.mesh, *(lambda h, r: ([h[0] - .24 * .70 - .08, r, h[2]], r))(g.at('hips'), .30 * g.S), BALLC, 28)
def side_ball_(g):
    h = g.at('hips'); q = g.skin(('pelvis', 'chest', 'thighL')); r = .30 * g.S
    for d in np.arange(0, .5, .005):
        c = V(h[0] - .16 - d, r, h[2]); 
        if np.linalg.norm(q - c, axis=1).min() > r - .03: break
    shapes.ball(g.mesh, c, r, BALLC, 28); a = g.grip('R', 0); disc_on(g, lambda i: g.grip('R', i), Z, .30)
vary('0850', 'roman-chair-45-degree-side-bend', 'Weighted Side Bend on Stability Ball', keys=[dict(side=22), dict(side=-14)], times=REP, base=dict(pside=56, hip=(0, .62, 0), ha=4), rig='grip', gear=side_ball_)
vary('1352', 'supermans', 'Lower Back Curl', 'lb ub.4 g.4', [dict(u=(.20, -1, -.02), nod=-4), dict(u=(.20, -1, -.10), bend=-26, nod=-10)], base=dict(hf=0, eb=8))
vary('3667', 'bodyweight-hip-abduction', 'Side Lying Hip Adduction', 'ad g.3', [dict(haL=0), dict(haL=-26)], base=dict(hfL=8, kbL=5, hfR=74, kbR=96, haR=-4, apR=10), like='slider-adductor-slide')
vary('1427', 'band-hip-abduction', 'Straight Leg Outer Hip Abduction', gear=None, base=dict(u=LOOSE['u'], el=LOOSE['el'], eb=14, tw=72))
def add_cable(g): p = g.side_tower(-1.15, .16); g.cable(p, g.cuff('L')); x, y, z = g.grip('R', 0); g.tube([x, 0, z], [x, y + .2, z], .02, GREY); g.box([x, .02, z], [.36, .04, .36], 0x3A4048)
vary('0168', 'cable-hip-abduction', 'Cable Hip Adduction', 'ad g.3', [dict(haL=34, side=-4, pside=-3), dict(haL=-14, side=0)], base=dict(hfL=16, h=(.36, 1.12, .14), th=(0, 1, 0), elR=(.4, -1, -.4)), armR='ik', hand='w', rig='grip', gear=add_cable, like='slider-adductor-slide')
def kick_band(g): q = V(0, .12, 1.25); g.box([0, .12, 1.30], [.5, .24, .06], FRAME); g.stretch(q, g.cuff('L'), .025)
vary('0980', 'cable-kickback', 'Band Bent-Over Hip Extension', keys=[dict(hfL=40, kbL=4, lean=20), dict(hfL=-66, kbL=6, lean=34, bend=-4)], base=dict(fyR=None, drop=.014, h=None, th=None, u=(.10, .10, 1), el=(.9, -.4, 0), eb=16, tw=170), arm='fk', hand=None, rig='palm', gear=kick_band)
def kick_bench(g): c = g.pad(('shinR',), UP_, (.34, 1.25, .08), centre=V(0, 0, .22)); g.feet(c, c[2] - .42, c[2] + .42)
vary('0130', 'cable-bench-straight-leg-kickback', 'Bench Hip Extension', keys=[dict(hfL=72, kbL=64), dict(hfL=-6, kbL=8)], gear=kick_bench)
vary('0628', 'banded-monster-walk', 'Monster Walk', gear=None, base=dict(fw=.14))
# --- calves
vary('0417', 'kettlebell-calf-raise', 'Dumbbell Standing Calf Raise', prop='dumbbell')
def wall_ball(g):
    wall_at(g, .80); q = g.skin(('chest',)); r = .27; c = V(0, g.at('waist')[1] + .24 * g.S, .80 - r); [setattr(g, '_', 0)]
    for r in np.arange(.31, .12, -.005):
        c = V(0, g.at('waist')[1] + .20 * g.S, .80 - r)
        if np.linalg.norm(q - c, axis=1).min() > r - .02: break
    g.move(2, 2 * r, 2 * r, BALLC, lambda i: c + V(0, g.at('waist', i)[1] - g.at('waist')[1], 0) - Y * r, lambda i: c + V(0, g.at('waist', i)[1] - g.at('waist')[1], 0) + Y * r)
def calf_f(app, name, base={}, gear=None, like=None, **kw):
    kw.setdefault('camera', (1, .2, -.35) if 'Wall' in name else (1, .2, .55)); k = dict(keys=[dict(fp=0), dict(fp=34)]); k.update(kw); ex(name, 'ca', [{**ST_, **q} for q in k.pop('keys')], k.pop('sec', 2.8), k.pop('times', (.05, .40, .52, .93)), {**EDGE, 'fy': .032, 'hip': (0, 0, .03), **HIPS, **base}, gear=gear, ball=True, root=k.pop('root', 'bal'), **k); tag(app, 'e_glutes', like or 'kettlebell-calf-raise')
WB = dict(base={**HANG, 'lean': 7, 'fz': -.02}, prop='dumbbell', held='LR')
calf_f('1382', 'Exercise Ball on the Wall Calf Raise', gear=wall_ball, **WB)
def tennis(bone):
    def g_(g): wall_ball(g); p = lambda i: (g.limb('L', *bone[1:], 0, i, bone[0]) + g.limb('R', *bone[1:], 0, i, bone[0])) / 2; r = .045; g.move(2, 2 * r, 2 * r, 0xC9D94A, lambda i: p(i) - Y * r, lambda i: p(i) + Y * r)
    return g_
calf_f('3241', 'Wall Ball Calf Raise with a Ball Between the Ankles', gear=tennis(('shin', .92)), **WB)
calf_f('3240', 'Wall Ball Calf Raise with a Ball Between the Knees', gear=tennis(('thigh', .97)), **WB)
HB_ = {**ONE1, 'uL': (.20, -.2, 1), 'elL': (.5, -1, 0), 'ebL': 60, 'twL': 120, 'uR': (.16, -1, .02), 'elR': (.3, 0, -1), 'ebR': 12, 'twR': 90}
def foot_band(dz): return lambda g: (block(.06, .36)(g) if dz else 0, g.box([.05, .02, g.b.ball[2] + .30], [.10, .04, .06], BLACK), g.stretch(V(.10, .05, g.b.ball[2] + .28), lambda i: g.grip('R', i), .025), g.handle('R'))
calf_f('0999', 'Band Single-Leg Calf Raise', {**HB_, 'fy': .06}, foot_band(1), 'single-leg-standing-calf-raise', legL='fk', lf='w', rig='grip', stand='R', root='high', keys=[dict(fp=-10), dict(fp=34)])
calf_f('1387', 'One-Leg Floor Calf Raise', {**ONE1, 'uR': LOOSE['u'], 'elR': LOOSE['el'], 'ebR': 14, 'twR': 72}, None, 'single-leg-standing-calf-raise', legL='fk', lf='w', stand='R', root='high')
def db_step(g):
    z = g.b.ball[2] + .02; x = g.at('ankleR')[0]; g.tube([x - .06, .055, z], [x + .06, .055, z], .02, STEEL); [g.tube([x + s * .055, .055, z], [x + s * .135, .055, z], .052, RUBBER) for s in (-1, 1)]; y, q = g.mid(0)[1:]; [g.beam([s * .55, 0, q], [s * .55, y + .3, q], .05) for s in (-1, 1)]; g.tube([-.62, y, q], [.62, y, q], .015)
calf_f('0727', 'Single-Leg Calf Raise on a Dumbbell', {**ONE1, 'uL': None, 'elL': None, 'fy': .075, 'h': (.24, 1.02, .30), 'th': (-1, 0, 0), 'el': (.7, -1, 0)}, db_step, 'single-leg-standing-calf-raise', legL='fk', lf='w', stand='R', root='high', arm='ik', hand='w', rig='grip', keys=[dict(fp=-10), dict(fp=34)])
for q in (ALL[-1]['spec']['base'],): q.pop('uL', 0), q.pop('elL', 0), q.pop('ebL', 0), q.pop('twL', 0)
calf_f('0409', 'Dumbbell Single-Leg Floor Calf Raise', {**ONE1, 'uL': HIPS['u'], 'elL': HIPS['el'], 'ebL': 121, 'twL': 40, 'uR': HANG['u'], 'elR': HANG['el'], 'ebR': 9, 'twR': 88}, None, 'dumbbell-single-leg-calf-raise', legL='fk', lf='w', stand='R', root='high', prop='dumbbell', held='R')
def two_band(g):
    for s, k in SIDES_: g.stretch(lambda i, k=k: g.sole(k, i, -.004, .02) + V(s * .05, 0, 0), lambda i, k=k: g.grip(k, i), .025); g.handle(k)
calf_f('1369', 'Band Two-Leg Calf Raise', HANG, two_band, rig='grip')
calf_f('1370', 'Barbell Floor Calf Raise', BC, root='high', **BP)
calf('Barbell Standing Calf Raise', base=BC, root='high', **BP); tag('1372 0108', 'e_glutes', 'kettlebell-calf-raise')
calf_f('0111', 'Barbell Rocking Calf Raise', BC, None, root='high', keys=[dict(fp=-24, hip=(0, 0, -.02)), dict(fp=34)], sec=3.2, times=(.05, .45, .52, .95), **BP); ALL[-1]['spec']['modes']['ball'] = None
calf_f('1373', 'Bodyweight Standing Calf Raise', LOOSE)
def stairs(g): z = g.b.ball[2] - .06; [g.box([0, h / 2, z + .14 + j * .27], [.8, h, .27], 0xC9CDD2, .008) for j, h in enumerate((.16 * g.S, .32, .48))]
calf_f('1490', 'Standing Calf Raise on a Staircase', {**LOOSE, 'fy': .16, 'hip': (0, 0, .055)}, stairs, keys=[dict(fp=-20), dict(fp=36)])
def cable_calf(g): block(.10)(g); p = g.tower(.62, .16, back=1); hip = lambda i: g.at('hips', i) + V(0, .02, .14); g.cable(p, hip); g.move(1, .34, .05, STRAP, lambda i: hip(i) - Y * .03, lambda i: hip(i) + Y * .03); y, z = g.mid(0)[1:]; g.tube([-.26, y, z], [.26, y, z], .015); [g.beam([s * .25, y, z], [s * .16, y, .62], .03) for s in (-1, 1)]
CH = dict(h=(.17, 1.26, .42), th=(-1, 0, 0), el=(.7, -1, 0)); CHM = dict(arm='ik', hand='w', rig='grip', gear=cable_calf)
calf_f('1375', 'Cable Standing Calf Raise', {**CH, 'fy': .10}, like='standing-calf-raise-machine', keys=[dict(fp=-17), dict(fp=34)], root='high', **CHM); ALL[-1]['spec']['base'].pop('u', 0)
calf_f('1376', 'Cable Standing One-Leg Calf Raise', {**ONE1, **CH, 'fy': .10}, like='standing-calf-raise-machine', keys=[dict(fp=-17), dict(fp=34)], root='high', legL='fk', lf='w', stand='R', **CHM)
S1 = dict(legL='fk', lf='w', stand='R', root='high')
calf_f('1393', 'Smith Machine One-Leg Floor Calf Raise', {**{k: v for k, v in ONE1.items() if k[-1] != 'L' or k[:2] in ('hf', 'kb', 'ap')}, **BC}, smith, 'smith-machine-calf-raise', **S1, **{**BP, 'prop': 'bar-heavy'})
TOE = [dict(fp=6, drop=.004), dict(fp=-24, drop=.004)]
def heel_block(g): z = g.at('ankleR')[2] - .03; g.box([0, .05 * g.S, z], [.46, .10 * g.S, .16], DARK, .01)
def rev(app, name, base, **kw): ex(name, 'ti', [dict(fp=4), dict(fp=-26)], 2.8, REP, {'fw': .055, 'fo': 4, 'kn': (.05, 0, 1), 'lean': 1, 'drop': .006, 'hip': (0, 0, .02), **base}, camera=(1, .2, .55), root='high', **kw); tag(app, 'e_glutes', 'tibialis-raise')
rev('0763', 'Smith Machine Reverse Calf Raise', {**BC, 'fy': .10, 'drop': .006 - .10 / 1.82}, gear=lambda g: (heel_block(g), smith(g)), **{**BP, 'prop': 'bar-heavy'})
HANGB = dict(gw=.15); 
rev('1394', 'Smith Machine Reverse Calf Raise with the Bar in the Hands', HANGB, gear=smith, prop='bar-heavy', arm='hang')
calf_f('0773', 'Smith Machine Standing Calf Raise with the Bar in the Hands', HANGB, smith, 'smith-machine-calf-raise', root='high', prop='bar-heavy', arm='hang'); [ALL[-1]['spec']['base'].pop(k, 0) for k in ('u', 'el', 'eb', 'tw')]
vary('1386', 'bodyweight-donkey-calf-raise', 'One-Leg Donkey Calf Raise', base=dict(fw=.03, hfL=24, kbL=46, apL=16), legL='fk', lf='w', stand='R')
# seated
def seat_calf(up=True, blk=True):
    def g_(g): y = np.sort(g.skin(('pelvis', 'thigh'))[:, 1])[12]; h = g.at('hips'); bench_at(g, h[2] - .62, h[2] + .12, y, 0, .30, 'z') if up else bench_at(g, -.55, .55, y, h[2] - .02); blk and g.box([0, .03 * g.S, g.b.ball[2] + .14], [.5, .06 * g.S, .26], DARK)
    return g_
SC = dict(root='fix', ball=True, camera=(1, .22, .6)); ST2 = (.05, .40, .52, .93)
def scalf(app, name, keys, base, gear, m='ca', like='seated-calf-raise', **kw): ex(name, m, keys, 2.8, ST2, {**SIT, **base}, gear=gear, **{**SC, **kw}); tag(app, 'e_glutes', like)
K1 = lambda lo, hi, **m: [dict(fp=-16, h=lo, **m), dict(fp=32, h=hi, **m)]
KB_ = dict(th=(-1, 0, 0), el=(.8, -.6, 0))
scalf('0088 1371', 'Barbell Seated Calf Raise', K1((.17, .125, .33), (.17, .245, .33)), {**KB_, 'lean': 12}, seat_calf(), arm='ik', hand='hip', prop='bar')
scalf('1379', 'Dumbbells Upright Seated Calf Raise', K1((.115, .20, .33), (.115, .32, .33)), {'th': (0, 1, 0), 'el': (.8, -.6, -.2), 'lean': 6}, seat_calf(), arm='ik', hand='hip', prop='dumbbell', held='LR')
ONE_S = dict(fyL=0, fzL=.045, fpL=0)
def one(lo, hi, th, **m): return [dict(fpR=-16, fpL=0, hR=lo, **m), dict(fpR=32, fpL=0, hR=hi, **m)]
OS = dict(armR='ik', hand='hip', prop='dumbbell', held='R'); REST = dict(uL=(.30, -1, .15), elL=(.6, -.2, -1), ebL=50, twL=130, lean=8)
one_block = lambda g: (seat_calf(blk=False)(g), g.box([g.at('ankleR')[0], .03 * g.S, g.b.ball[2] + .14], [.26, .06 * g.S, .26], DARK))
scalf('0400', 'Dumbbell Seated One-Leg Calf Raise', one((.145, .11, .31), (.145, .235, .31), 0), {**REST, 'thR': (-.75, 0, .66), 'elR': (.6, -.4, -.6), 'fyL': 0}, one_block, **OS)
scalf('1380', 'Dumbbell Seated One-Leg Calf Raise Hammer Grip', one((.115, .19, .32), (.115, .315, .32), 0), {**REST, 'thR': (0, 1, 0), 'elR': (.8, -.6, -.2), 'fyL': 0}, one_block, **OS)
scalf('1381', 'Dumbbell Seated One-Leg Calf Raise Palm Up', one((.145, .13, .31), (.145, .255, .31), 0), {**REST, 'thR': (.75, 0, .66), 'elR': (.5, -1, -.2), 'fyL': 0}, one_block, **OS)
scalf('1395', 'Smith Machine Seated One-Leg Calf Raise', [dict(fpR=-16, fpL=0, h=(.17, .125, .33)), dict(fpR=32, fpL=0, h=(.17, .245, .33))], {**KB_, 'lean': 12, 'fyL': 0}, lambda g: (one_block(g), smith(g)), arm='ik', hand='hip', prop='bar-heavy', like='machine-seated-calf-raise')
ex('Smith Machine Seated Toe Raise', 'ti', [dict(fp=0), dict(fp=-28)], 2.8, REP, {**SIT, 'fy': 0, 'fz': .10, 'h': (.17, .125, .31), **KB_, 'lean': 12}, gear=lambda g: (seat_calf(blk=False)(g), smith(g)), root='fix', camera=(1, .22, .6), arm='ik', hand='hip', prop='bar-heavy'); tag('1396', 'e_glutes', 'tibialis-raise')
def toe_band(g): g.box([.05, .03, .02], [.36, .06, .40], DARK, .01); t = lambda i: g.sole('R', i, -.07, .07); g.stretch(t, lambda i: g.grip('R', i), .025); g.handle('R'); g.move(1, .10, .012, BAND, lambda i: t(i) - X * .05, lambda i: t(i) + X * .05)
ex('Band Single-Leg Reverse Calf Raise', 'ti', [dict(fpR=2), dict(fpR=-26)], 2.8, REP, {**{k: v for k, v in HB_.items()}, 'fy': .06, 'fw': .03, 'fo': 4, 'kn': (.05, 0, 1), 'drop': .008 - .06 / 1.82, 'hip': (0, 0, .0), 'lean': 2}, legL='fk', lf='w', rig='grip', stand='R', root='high', gear=toe_band, camera=(1, .2, .55)); tag('1000', 'e_glutes', 'tibialis-raise')
