"""openGym: push-ups, dips, chest machines and cables."""
from opengym import *
from shapes import kettlebell
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP
from sets.a_squat import smith, UP_, SIDES_
from sets.g_push import pushup, plank, gripped, feet_bench, bench_x, box, low_bar, DIP, DK, bars, PU, swiss, plyo
from sets.h_press import mpress, two, SPLIT, one, CK, MK, seat_back, SIT, CH, IN, sit_machine, behind
S = 'g_push'
def pu(app, like, *a, **kw): pushup(*a, **kw); return tag(app, S, like)
a_, b_, L_ = plank(0, 0, .512); a2, _, _ = plank(0, 0, .20, share=.3); Z0 = -b_ - L_
def spider(s): k = dict(lean=90 - a2, ap=a2 - 24, hfR=106, kbR=128, haR=82, hrR=-40, apR=72, twist=0, pin=(0, .263, -.098)); return k if s > 0 else mirror(k)
ex('Spider Crawl Push-Up', 'ch tr.8 fd.7 co.6 ob.5 hf.4', [dict(lean=90 - a_, ap=a_ - 24, pin=(0, .556, -.132)), spider(1), spider(-1)], 5.6, ALT, {'h': (.27, 0, 0), 'el': (.75, .1, -.75), 'hf': 0, 'kb': 3, 'ha': 2.5, 'nod': -10}, root='pin', at='shoulders', leg='fk', arm='flat', camera=(1, .25, .35)); tag('0778', S, 'push-up')
pu('0725', 'push-up', 'Single-Arm Push-Up', 'ch tr.9 fd.8 co.7 ob.5', wide=.10, el=(.45, .1, -.9), low=.24, base=dict(ha=13, uR=(.50, .22, -1), elR=(1, .30, -.35), ebR=96, twR=90), armL='flat', camera=(-1, .25, .35)); ALL[-1]['spec']['modes'].pop('arm', 0)
def bosu_low(g): z = g.mid(0)[2] * 0; bosu(g, 0, z, .20, .33)
pu('1307', 'push-up', 'Push-Up on Bosu Ball', PU, wide=.21, hy=.185, el=(.7, .1, -.8), gear=bosu_low)
def bosu_flat(g): bosu(g, 0, 0, .19, .33, up=False)
pu('0653', 'push-up', 'Push-Up on Bosu Ball Flat Side Up', PU, wide=.25, hy=.215, el=(.75, .1, -.75), gear=bosu_flat)
def medballs(x, r=.115): return lambda g: shapes.ball(g.mesh, [x, r, 0], r, 0x4A5560)
pu('0663', 'push-up', 'Medicine Ball Push-Up', PU + ' ob.4', wide=.27, base=dict(hR=(.27, 0, 0), hL=(.27, .225, 0), h=(.27, 0, 0)), low=.24, top=dict(twist=6, pside=0, side=0), lowk=dict(twist=8), gear=medballs(-.27))
pu('2398', 'diamond-push-ups', 'Close-Grip Push-Up on Knees', 'tr ch.8 fd.6 co.3', knees=True, arm=.54, low=.325, wide=.15, el=(.4, .1, -1), gear=lambda g: g.mat(-1.5, .2))
pu('0259', 'diamond-push-ups', 'Close-Grip Push-Up', 'tr ch.8 fd.6 co.4', wide=.15, el=(.35, .1, -1), low=.24)
def back_band(g): c = g.lay(lambda i: g.at('waist', i) + g.M[i][1][:, :3] @ V(0, .30, -.12) * g.S, lambda i: g.M[i][1][:, :3] @ -Z, ('chest',), .16, .02, press=.004); [g.wrap(lambda i, s=s: c(i) + V(s * .15, 0, 0), lambda i, k=k: g.grip(k, i) + V(0, -.01, 0), V(s, .3, 0), .035) for s, k in SIDES_]; g.stretch(lambda i: c(i) - X * .15, lambda i: c(i) + X * .15, .035)
pu('0975', 'diamond-push-ups', 'Band Close-Grip Push-Up', 'tr ch.8 fd.6 co.4', wide=.15, el=(.35, .1, -1), low=.24, gear=back_band)
def db_stand(g): h = .27; [g.tube([0, y, 0], [0, y + .06, 0], .085, RUBBER) for y in (0, h - .06)]; g.tube([0, .05, 0], [0, h - .05, 0], .02, STEEL)
pu('0660', 'diamond-push-ups', 'Close-Grip Push-Up off a Dumbbell', 'tr ch.8 fd.6 co.5', wide=.055, hy=.27, el=(.55, .1, -.9), low=.34, hand=dict(hy=40), gear=db_stand)
pu('1701', 'diamond-push-ups', 'Medicine Ball Close-Grip Push-Up', 'tr ch.8 fd.6 co.5', wide=.085, hy=.225, el=(.5, .1, -.9), low=.32, hand=dict(hy=30), gear=lambda g: shapes.ball(g.mesh, [0, .125, 0], .125, 0x4A5560))
# --- against a wall: the feet stay, the body leans in
def wallpush(app, name, m, wide, el): ex(name, m, [dict(lean=12, ap=-8), dict(lean=23.5, ap=-14)], 3.0, (.05, .46, .52, .93), {'pin': (0, 0, 0), 'hf': 0, 'kb': 3, 'ha': 3, 'h': (wide, 1.36, .74), 'th': (-1, .5, 0), 'el': el, 'wr': -72, 'nod': -6}, root='pin', at='tips', leg='fk', arm='ik', hand='w', rig='palm', camera=(1, .22, -.25), gear=lambda g: wall_at(g, .78)); tag(app, S, 'incline-push-up')
wallpush('0658', 'Wall Push-Up', PU, .25, (.7, -.6, -.4)); wallpush('0659', 'Close-Grip Wall Push-Up', 'tr ch.8 fd.6', .13, (.3, -1, -.3))
# --- on other things
def scap(app, name, hy, gear, wide=.24): a, back, L = plank(hy, 0, .505); a3, _, _ = plank(hy, 0, .555); ex(name, 'fd.7 ch.6 co.4 ub.5', [dict(lean=90 - a, ap=a - 24, sh=(0, 0, -.018)), dict(lean=90 - a3, ap=a3 - 24, sh=(-.012, 0, .040), bend=4)], 3.0, REP, {'h': (wide, hy, 0), 'el': (.6, .1, -.8), 'pin': (0, 0, -back - L), 'kb': 3, 'ha': 2.5, 'nod': -10}, root='pin', at='tips', leg='fk', arm='flat', camera=(1, .25, .35), gear=gear); tag(app, S, 'push-up-plus')
scap('3011', 'Incline Scapula Push-Up', .44, bench_x(.44)); scap('3021', 'Scapula Push-Up', 0, None)
a, back, L = plank(0, 0, .505); a3, _, _ = plank(0, 0, .555); aL, _, _ = plank(0, 0, .20, share=.3)
ex('Full Push-Up Plus', 'ch tr.8 fd.8 co.4 ub.4', [dict(lean=90 - a3, ap=a3 - 24, sh=(-.012, 0, .040), bend=4), dict(lean=90 - a, ap=a - 24, sh=(0, 0, 0)), dict(lean=90 - aL, ap=aL - 24, sh=(0, 0, -.01)), dict(lean=90 - a, ap=a - 24, sh=(0, 0, 0))], 3.8, [0, .22, .52, .80], {'h': (.25, 0, 0), 'el': (.7, .1, -.8), 'pin': (0, 0, -back - L), 'kb': 3, 'ha': 2.5, 'nod': -10}, root='pin', at='tips', leg='fk', arm='flat', flow=True, camera=(1, .25, .35)); tag('3145', S, 'push-up-plus')
def hand_ball(g): shapes.ball(g.mesh, [0, .275 * g.S, .02], .275 * g.S, BALLC, 28)
pu('0655', 'push-up', 'Push-Up on Stability Ball', PU + ' ob.3', wide=.155, hy=.47, el=(.6, .1, -.9), low=.24, gear=hand_ball)
gripped('Smith Machine Incline Close-Grip Push-Up', 'tr ch.8 fd.6', .15, .88, (-1, 0, 0), (.35, -.4, -1), low=.22, prop=None, held=None, gear=lambda g: None); tag('0490', S, 'close-grip-incline-push-up')
def smith_still(g):
    from gym import Piece
    low, high = V(0, .294, .320), V(0, 2.033, .106); P = Piece('smith-machine', turn=180); c = V(0, *g.mid(0)[1:]); y = c[1]; at_ = P.R @ (low + (high - low) * (y - low[1]) / (high[1] - low[1])); g.place(P.put((c - at_) * V(1, 0, 1)), height=lambda i: (y - low[1]) / (high[1] - low[1])); g.tube([-.66, *c[1:]], [.66, *c[1:]], .0145)
ALL[-1]['gear'] = smith_still
pu('2328', 'diamond-push-ups', 'Narrow Push-Up with Feet on Exercise Ball', 'tr ch.9 fd.8 co.8', fy=.59, arm=.485, wide=.15, el=(.35, .1, -1), low=.24, gear=swiss)
gripped('Dumbbell Deep Push-Up', 'ch fd.7 tr.7 co.4', .31, .062, (0, 0, 1), (.85, .1, -.6), low=.115); tag('1274', S, 'wide-push-up')
ar = get('archer-push-up')['spec']; ex('Isometric Wipers', 'ch tr.8 fd.7 co.6', [ar['keys'][1], ar['keys'][2]], 4.0, HOLD, ar['base'], camera=(.8, .3, .8), **ar['modes']); tag('0500', S, 'archer-push-up')
# clap: the hands meet in the air
a, back, L = plank(0, arm=.50); a2_, _, _ = plank(0, 0, .20, share=.3); af, _, _ = plank(.17, 0, .462); air = dict(lean=90 - af, ap=af - 24); up1 = dict(lean=90 - a - .5, ap=a - 24)
ex('Clap Push-Up', 'ch tr.9 fd.8 co.5', [dict(lean=90 - a2_, ap=a2_ - 24), up1, {**air, 'h': (.05, .33, .06), 'hy': 70, 'hw': (0, 0, 0)}, {**up1}, dict(lean=90 - a, ap=a - 24)], 2.4, [0, .22, .36, .52, .66], {'h': (.27, 0, 0), 'el': (.75, .1, -.75), 'pin': (0, 0, -back - L), 'kb': 3, 'ha': 2.5, 'nod': -10}, root='pin', at='tips', leg='fk', arm='flat', flow=True, camera=(1, .25, .35)); tag('1273', S, 'plyometric-push-up-test')
def steps_two(g): feet_bench(.42)(g); [g.box([s * .42, .10, 0], [.34, .20, .50], 0x3A4048, .015) for s in (-1, 1)]
def depth():
    hy, fy, J = .20, .42, .10; a, back, L = plank(hy, fy, arm=.49); pin = (0, fy, -back - L); lo, _, _ = plank(0, fy, .20, share=.3); mid, _, _ = plank(0, fy, .49); P = lambda q, **k: dict(lean=90 - q, ap=66 - (90 - q), **k); inn, out = (.23, 0, 0), (.42, hy, 0)
    ex('Incline Push-Up Depth Jump with Feet on a Bench', 'ch tr.9 fd.9 co.6', [P(a, h=out), P((a + mid) / 2, h=(.30, hy * .8, .0)), P(mid, h=inn), P(lo, h=inn), P(mid, h=inn), P((a + mid) / 2 + .5, h=(.32, hy + .06, 0))], 3.4, [0, .14, .24, .42, .62, .80], {'el': (.75, .1, -.75), 'pin': pin, 'kb': 3, 'ha': 2.5, 'nod': -10}, root='pin', at='tips', leg='fk', arm='flat', flow=True, camera=(1, .25, .35), gear=steps_two); tag('0492', S, 'incline-push-up-depth-jump')
depth()
def hs_wall(g): q = np.concatenate([g.skin('footL'), g.skin('footR')]); wall_at(g, q[:, 2].min() - .0)
ex('Handstand Push-Up', 'fd sd.7 tr.9 tp.5 ub.4 co.4', [dict(lean=176, hip=(0, 1.02 + .02, 0)), dict(lean=172, hip=(0, .868, .02), nod=-26)], 3.6, LOWER, {'h': (.24, 0, .02), 'el': (.75, .3, -.75), 'hf': 2, 'kb': 2, 'ha': 1, 'ap': 40, 'nod': -18}, root='fix', leg='fk', arm='flat', camera=(1, .2, .5), gear=hs_wall); tag('0471', S, 'pike-push-up')
# --- dips
WD = {**DIP, 'h': (.36, 1.20, 0), 'el': (.8, .1, -.9)}
def dip(app, name, like='parallel-bar-dips', m='ch tr.9 fd.6', lean=(4, 30), hips=((1.295, -.005), (1.02, -.17)), base=DIP, gear=bars, extra=None, **kw): ex(name, m, [dict(hip=(0, *hips[0]), lean=lean[0]), dict(hip=(0, *hips[1]), lean=lean[1], hf=2, nod=-6)], 3.2, LOWER, base, **{**DK, 'gear': (lambda g: (gear(g), extra(g))) if extra else gear, **kw}); tag(app, S, like)
UPR = dict(lean=(1, 7), hips=((1.295, 0), (1.045, -.03)), m='tr ch.7 fd.6', like='parallel-bar-dips')
dip('2363', 'Wide-Grip Chest Dip on High Parallel Bars', m='ch tr.7 fd.6', base=WD, hips=((1.255, -.005), (1.03, -.17)))
def assist_knees(g):
    bars(g); sh = lambda i: (g.limb('L', .3, .055, i) + g.limb('R', .3, .055, i)) / 2; q = lambda i: min(g.at('kneeL', i)[1], g.at('kneeR', i)[1]) - .075; z = g.at('kneeR')[2] - .14
    g.move(1, .44, .06, PAD, lambda i: V(0, q(i), g.at('kneeR', i)[2] - .34), lambda i: V(0, q(i), g.at('kneeR', i)[2] + .10)); zt = g.at('kneeR')[2] + .62; g.move(1, .06, .06, FRAME, lambda i: V(0, q(i) - .05, g.at('kneeR', i)[2] - .1), lambda i: V(0, q(i) - .05, zt - .05)); g.beam([0, 0, zt - .05], [0, 1.6, zt - .05], .07); g.tower(zt + .10, .5, back=1, height=1.9)
AK = {'hf': 0, 'kb': 88, 'ap': 40}
dip('0009', 'Assisted Chest Dip (Kneeling)', base={**DIP, **AK}, gear=assist_knees); dip('2364', 'Assisted Wide-Grip Chest Dip (Kneeling)', m='ch tr.7 fd.6', base={**WD, **AK}, hips=((1.255, -.005), (1.03, -.17)), gear=assist_knees); dip('0019', 'Assisted Triceps Dip (Kneeling)', base={**DIP, **AK, 'el': (.15, .1, -1)}, gear=assist_knees, **UPR)
for e in ALL[-3:]: e['spec']['keys'][1].pop('hf', 0)
def rings(g):
    for s, k in SIDES_: x = g.grip(k, 0)[0]; top = V(x * 1.02, 2.75, 0); g.stretch(top, lambda i, k=k: g.grip(k, i) + V(0, .20, 0), .03, STRAP); shapes_ring(g, k)
    g.beam([-.5, 2.78, 0], [.5, 2.78, 0], .06, color=GREY)
def shapes_ring(g, k, r=.10, n=12):
    P = lambda i, t: g.grip(k, i) + V(0, r, 0) + (g.across(k, i) * np.sin(t) - Y * np.cos(t)) * r
    for j in range(n): g.move(0, .028, .028, WOOD, lambda i, j=j: P(i, 2 * np.pi * j / n), lambda i, j=j: P(i, 2 * np.pi * (j + 1) / n))
dip('0677', 'Ring Dips', m='ch tr.9 fd.6 co.5', gear=rings, base={**DIP, 'kb': 12, 'ap': 40})
def hang_plate(g): c = lambda i: g.at('hips', i) + V(0, -.50, .16); g.stretch(lambda i: g.at('hips', i) + V(-.10, .02, .12), lambda i: c(i) + V(0, .10, 0), .02, STRAP); g.stretch(lambda i: g.at('hips', i) + V(.10, .02, .12), lambda i: c(i) + V(0, .10, 0), .02, STRAP); disc_on(g, c, Z, .36)
dip('1755 1767', 'Weighted Triceps Dip', base={**DIP, 'el': (.15, .1, -1), 'kb': 62, 'hf': -14}, extra=hang_plate, **UPR); ALL[-1]['spec']['keys'][1].pop('hf', 0)
# --- dips on a bench. The hands are at the front edge behind the hips
BD = {'h': (.24, .455, 0), 'th': (-1, 0, 0), 'el': (.25, .2, -1), 'fw': .06, 'fo': 4, 'kn': (.05, 1, .2)}; BK = dict(root='fix', arm='ik', hand='w', rig='palm', camera=(1, .22, .5)); BT = [dict(hip=(0, .512, .165), lean=-4), dict(hip=(0, .30, .195), lean=2)]
def b_back(g): bench_x(.46, g.grip('L', 0)[2] - .115)(g)
def bdip(app, name, base={}, keys=BT, m='tr fd.6 ch.4', gear=b_back, **kw): ex(name, m, keys, 3.2, LOWER, {**BD, **base}, gear=gear, **{**BK, **kw}); tag(app, S, 'bench-dips')
bdip('0129', 'Bench Dip with Bent Knees', dict(fz=.52, fp=0, fw=.09, kn=(.15, 1, .6)))
bdip('0639', 'One-Arm Bench Dip', keys=[dict(hip=(0, .512, .20), lean=-4), dict(hip=(0, .32, .245), lean=0)], base=dict(fz=1.02, fp=-18, h=None, uR=(.10, .10, 1), elR=(.9, -.4, 0), ebR=8, twR=150, hL=(.20, .455, 0)), arm=None, armL='ik', camera=(-1, .22, .5), m='tr fd.6 ch.4 co.4'); [ALL[-1]['spec']['base'].pop('h', 0)]; ALL[-1]['spec']['modes'].pop('arm', 0)
def two_b(g): b_back(g); a = (g.skin(('shinL', 'shinR', 'footL', 'footR'))); y = np.sort(a[:, 1])[10]; bench_at(g, -.45, .45, y, g.at('ankleR')[2] - .10, .34)
FE = dict(fz=.98, fy=.44, fp=-30, fw=.05)
FT_ = [dict(hip=(0, .515, .165), lean=2), dict(hip=(0, .29, .195), lean=6)]
bdip('0812 0830', 'Bench Dip with Feet on a Bench', FE, FT_, gear=two_b)
def sides(g): y = .455 * g.S; [bench_at(g, -.45, .55, y, g.grip(k, 0)[0] + s * .06, .26, 'z') for s, k in SIDES_]; a = g.skin(('shinL', 'shinR', 'footL', 'footR')); bench_at(g, -.35, .35, np.sort(a[:, 1])[10], g.at('ankleR')[2] - .06, .30)
def lap_plate(g): c = g.lay(lambda i: g.at('hips', i) + V(0, .06, .42), V(0, 1, 0), ('thighL', 'thighR'), .16, .03); disc_on(g, lambda i: c(i) + V(0, .005, 0), Y, .34)
SD = {**FE, 'h': (.29, .455, .165), 'th': (0, 0, 1), 'el': (.4, .2, -1), 'fz': 1.02}
bdip('1753 0813', 'Three-Bench Dip', SD, FT_, gear=sides); bdip('1754', 'Weighted Three-Bench Dip', SD, FT_, gear=lambda g: (sides(g), lap_plate(g)))
ALL_812 = next(e for e in ALL if e['id'] == 'bench-dip-with-feet-on-a-bench'); ALL_812['app'] = ['0812']
bdip('0830', 'Weighted Bench Dip', FE, FT_, gear=lambda g: (two_b(g), lap_plate(g)))
bdip('0815', 'Floor Triceps Dip', dict(h=(.24, 0, 0), hy=160, fz=.70, fp=0, fw=.09, kn=(.15, 1, .4)), [dict(hip=(0, .285, .34), lean=-34), dict(hip=(0, .16, .30), lean=-28)], gear=lambda g: g.mat(-.4, 1.1), arm='flat', rig=None); 
def ball_hands(g): shapes.ball(g.mesh, [0, .262 * g.S, -.10], .262 * g.S, BALLC, 28)
bdip('1744', 'Exercise Ball Dip', dict(h=(.17, .515, -.05), th=(-.4, 0, 1), fz=.96, fp=-18), [dict(hip=(0, .55, .20), lean=-6), dict(hip=(0, .33, .24), lean=0)], gear=ball_hands, m='tr fd.6 ch.4 co.4')
# --- machines
vary('0591', 'machine-dips', 'Lever Overhand Triceps Dip', 'tr ch.8 fd.5', [dict(h=(.13, -.30, .06), el=(.6, .1, -1)), dict(h=(.12, -.55, .10), el=(.6, 0, -1))], base=dict(lean=20, bend=12, th=(-1, 0, 0)))
mpress('Lever Chest Press', CH, (.17, -.12, .15), (.02, -.10, .60)); tag('0577', 'h_press', 'machine-chest-press'); mpress('Lever Inner Chest Press', 'ch tr.7 fd.5', (.10, -.14, .15), (-.03, -.12, .60), th=(0, 1, 0), el=(.4, -1, -.3)); tag('1301', 'h_press', 'machine-chest-press')
from sets.h_press import reverse_pec
# --- cables
SO = dict(fw=.07, fo=8, drop=.006, fzR=None, fzL=None, fpL=None)
vary('1269', 'cable-high-to-low-fly', 'Cable Standing-Up-Straight Crossovers', base={**SO, 'lean': 4}); vary('1270', 'cable-low-to-high-fly', 'Cable Upper Chest Crossovers', keys=[dict(u=(1, -.10, .06), el=(.2, -.6, -.9), eb=26, tw=12), dict(u=(.0, .85, .75), el=(1, .1, .2), eb=22, tw=30)], base={**SO, 'lean': 0}, gear=two(.95), rig='overhead')
vary('0191', 'single-arm-cable-fly', 'Cable One-Arm Lateral Bent-Over', keys=[dict(uL=(1, .20, .02), elL=(0, -.8, -.9), ebL=24, twL=20), dict(uL=(-.52, -.80, .62), elL=(1, -.1, -.4), ebL=18, twL=20)], base={**SO, 'fw': .12, 'drop': .065, 'lean': 44, 'uR': (.30, -1, .30), 'elR': (.9, -.2, -.5), 'ebR': 40, 'twR': 120})
def cab_seat(g): seat_back(g); behind(1.12)(g)
ex('Cable Seated Chest Press', CH, [dict(h=(.17, -.12, .13)), dict(h=(-.02, -.08, .60))], 3.2, REP, {**SIT, 'th': IN, 'el': (.9, -.5, -.4)}, gear=cab_seat, **MK); tag('2144', 'h_press', 'cable-chest-press')
def band_seat(g):
    y = np.sort(g.skin(('pelvis', 'thigh'))[:, 1])[12]; h = g.at('hips'); g.slab([0, y, h[2] + .06], UPW, (.36, .38, .08)); g.beam([0, .03, h[2] + .02], [0, y - .07, h[2] + .02], .07); g.box([0, .02, h[2] + .02], [.5, .04, .5])
    c = g.lay(lambda i: g.at('waist', i) + g.M[i][1][:, :3] @ V(0, .27, -.12) * g.S, lambda i: g.M[i][1][:, :3] @ -Z, ('chest',), .16, .02, press=.004); g.stretch(lambda i: c(i) - X * .15, lambda i: c(i) + X * .15, .035)
    for s, k in SIDES_: g.wrap(lambda i, s=s: c(i) + V(s * .15, 0, 0), lambda i, k=k: g.grip(k, i), V(s, 0, 0), .03); g.handle(k)
ex('Resistance Band Seated Chest Press', CH, [dict(h=(.17, -.12, .13)), dict(h=(-.02, -.08, .60))], 3.2, REP, {**SIT, 'lean': 2, 'th': IN, 'el': (.9, -.5, -.4)}, gear=band_seat, **MK); tag('3124', 'h_press', 'cable-chest-press')
ex('Weighted Svend Press', 'ch fd.7 tr.5', [dict(h=(-.135, -.12, .20)), dict(h=(-.135, -.06, .56))], 3.2, REP, {'fw': .085, 'fo': 10, 'drop': .004, 'lean': 0, 'th': (0, 1, 0), 'el': (1, -.35, -.1)}, prop='plate-side', arm='ik', rig='palm', camera=(.9, .24, .9)); tag('0856', 'h_press', 'cable-chest-press')
