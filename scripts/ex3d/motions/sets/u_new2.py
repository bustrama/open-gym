"""openGym: movements that the library has nothing close to. Part two: curls with more to them, calves, shoulders, forearms, hips."""
from sets.h_press import PB as PB_
from sets.u_new1 import *
from lib import BRIDGE, SITTING
from sets.b_lunge import stepup, M as LUNGEM
from sets.i_raise import LMS, landmine
from sets.r_cardio import FIGHT
from sets.j_arms import wrist
from sets.q_mobility import LYB, LYW, HKM, CROOK
from sets.u_shoulders import PRF
BY_ = dict(u=(.16, -1, .04), el=(.3, 0, -1), eb=12, tw=86); HIPR = {'uR': HIPS['u'], 'elR': HIPS['el'], 'ebR': 121, 'twR': 40}
def post_(g, x, z, h=1.9): g.beam([x, 0, z], [x, h, z], .07); g.box([x, .02, z], [.42, .04, .42])
def bandto(ks, x, y, z, w=.024, h=1.9):
    """An elastic band from the hands to a post."""
    def f(g):
        post_(g, x, z, max(h, y + .1)); P = V(x, y, z)
        for k in ks: g.stretch(P, lambda i, k=k: g.grip(k, i), w); g.handle(k, .045, BAND)
    return f
def curlpart(name, app, like='dumbbell-standing-single-arm-curl', set_=JA): tag(app, set_, like, name=name)
# --- a curl and something more
stepup('Dumbbell Step-Up with Balance and Curl', LUNGEM + ' bi.9', K_[0], h=.42, knee=True, prop='dumbbell', held='LR'); tag('1684', 'b_lunge', 'dumbbell-step-up-low'); ALL[-1]['spec']['keys'][4].update(K_[1]); ALL[-1]['spec']['keys'][3].update(dict(K_[0], eb=50))
ne('1769', MC, 'elbow-side-plank', 'Side-Lying Biceps Curl with the Own Leg', 'bi ob.8 co.6', [dict(side=0), dict(side=-26, pside=86)], 3.6, REP, {'shL': (-.045, 0, 0), 'pside': 90, 'hip': (0, .21, 0), 'hf': 84, 'kb': 88, 'ha': 0, 'haR': 1, 'ap': 20, 'hL': (.10, .155, .44), 'thL': (1, 0, 0), 'elL': (0, -1, -.4), 'hR': (-.06, .44, .30), 'thR': (0, 0, 1), 'elR': (0, 1, -.6)}, root='fix', leg='fk', arm='ik', hand='w', soft=True, rig='grip', gear=lambda g: g.mat(-.45, .75, 1.7), camera=(.12, .30, 1))
ne('1770', JA, 'dumbbell-concentration-curl', 'Leg Concentration Curl', 'bi fa.4', [dict(hfL=97, kbL=97, hL=(.145, .475, .13)), dict(hfL=119, kbL=105, hL=(.145, .63, .08))], 3.4, REP, {**LEANB, 'haL': 9, 'apL': 14, 'thL': (-1, 0, 0), 'elL': (1, -.4, -.5), 'uR': (.30, -1, .30), 'elR': (1, 0, -.4), 'ebR': 40, 'twR': 120}, root='fix', legL='fk', lf='w', armL='ik', hand='w', soft=True, rig='grip', gear=bench_seat, camera=(-.6, .22, 1))
PRESSED = dict(u=(.12, 1, .02), el=(1, -.2, .3), eb=10, tw=2); CPT = [(0, 0), (.04, 0), (.24, 1), (.29, 1), (.50, 2), (.55, 2), (.74, 1), (.78, 1), (.97, 0), (1, 0)]
RKP = dict(u=(.20, -.90, .30), el=(.5, -1, -.2), eb=138, tw=4)
ne('3547', JA, 'dumbbell-seated-single-arm-curl' if any(e['id'] == 'dumbbell-seated-single-arm-curl' for e in ALL) else 'dumbbell-standing-single-arm-curl', 'Dumbbell Seated Curl to Shoulder Press', 'bi fd.9 tr.6 sd.6 fa.4', [c((.14, -1, -.02), (.14, -1, .1))[0], RKP, PRESSED], 4.8, CPT, dict(hip=(0, .55, -.25), lean=-5, fw=.12, fo=14, fz=.12, kn=(.3, .4, 1)), prop='dumbbell', held='LR', root='fix', rig='grip', gear=PB_, camera=(.8, .2, 1))
RKH = dict(u=(.16, -.90, .30), el=(.5, -1, -.4), eb=138, tw=88); PRH = dict(u=(.10, 1, .02), el=(1, -.2, .3), eb=9, tw=88)
def sideof(k, s): return {n + s: v for n, v in k.items()}
rest_ = dict(sideof(K_[0], 'L'), **sideof(K_[0], 'R')); twl = 88
RS0 = dict(u=(.14, -1, .0), el=(.1, 0, -1), eb=9, tw=88)
ne('3560', JA, 'dumbbell-standing-single-arm-curl', 'Dumbbell Alternating Hammer Curl and Press', 'bi fd.9 tr.6 sd.6 fa.6', [RS0, sideof(RKH, 'L'), sideof(PRH, 'L'), sideof(RKH, 'R'), sideof(PRH, 'R')], 7.0, [(0, 0), (.03, 0), (.12, 1), (.15, 1), (.24, 2), (.28, 2), (.36, 1), (.39, 1), (.48, 0), (.53, 0), (.62, 3), (.65, 3), (.74, 4), (.78, 4), (.86, 3), (.89, 3), (.98, 0), (1, 0)], {**SW, **{a + s: v for a, v in RS0.items() for s in 'LR'}}, prop='dumbbell', held='LR', rig='grip')
ne('5201', JA, 'dumbbell-standing-single-arm-curl', 'Dumbbell Waiter Curl', 'bi fa.5', [dict(h=(-.130, -.50, .20)), dict(h=(-.130, -.16, .30))], 3.2, REP, {**SW, 'th': (.1, 1, .15), 'el': (.35, -1, -.5)}, prop='goblet-dumbbell', arm='ik', af='c', rig='grip')
# --- calves
KC = lambda x, z, d: dict(hip=(x, 0, z), drop=d, knL=(-x * 6 + .05, 0, 1), knR=(x * 6 + .05, 0, 1))
ne('0257', QM, 'bodyweight-squat', 'Knee Circles', 'q.6 ca.5 g.3 h.3', [KC(.0, -.05, .10), KC(.075, -.03, .085), KC(.0, .03, .05), KC(-.075, -.03, .085)], 3.2, [0, .25, .5, .75], {'fw': .045, 'fo': 4, 'lean': 10, **HIPS}, flow=True, root='high', rig='palm', camera=(.4, .18, 1))
WALLH = lambda z, y=1.36: dict(h=(.17, y, z), th=(0, 1, 0), el=(.6, -.8, -.4)); WLL = dict(root='fix', arm='ik', hand='w', soft=True, rig='palm', camera=(1, .18, -.55))
def wall_h(g): wall_at(g, max(float(g.grip(k, 0)[2]) for k in 'LR') + .045)
ne('1377', QM, 'knee-to-wall-ankle-dorsiflexion-test', 'Calf Stretch with Hands Against a Wall', 'ca h.3', [dict(hip=(0, .925, .10), lean=8), dict(hip=(0, .900, .205), lean=15)], 6.0, SLOW_ if 'SLOW_' in globals() else (.10, .35, .75, .95), {**WALLH(.62), 'fw': .06, 'fo': 2, 'fz': 0, 'kn': (.05, 0, 1), 'fzR': .07}, gear=wall_h, **WLL)
SLOW = (.08, .36, .74, .96)
ne('1397', QM, 'knee-to-wall-ankle-dorsiflexion-test', 'Standing Calf Stretch in a Step Stance', 'ca h.3', [dict(hip=(0, .905, .05), lean=6), dict(hip=(0, .855, .17), lean=14)], 6.0, SLOW, {**WALLH(.62), 'fw': .06, 'fo': 2, 'fzR': .26, 'fzL': -.26, 'kn': (.05, 0, 1)}, gear=wall_h, **WLL)
def wall_toe(g): wall_at(g, float(g.skin(('footR',))[:, 2].max()) - .004)
ne('1407', QM, 'knee-to-wall-ankle-dorsiflexion-test', 'Calf Stretch with the Toes Up the Wall', 'ca h.3', [dict(hip=(0, .895, -.10), lean=2, h=(.15, 1.28, .455)), dict(hip=(0, .885, .04), lean=5, h=(.15, 1.28, .455))], 6.0, SLOW, {'th': (0, 1, 0), 'el': (.6, -.8, -.4), 'fw': .06, 'fo': 2, 'fzR': .34, 'fpR': -38, 'fyR': .012, 'fzL': -.30, 'fpL': 14, 'kn': (.05, 0, 1)}, gear=wall_toe, **WLL)
def foot_strap(ks='LR', hands='LR'):
    def f(g):
        for k, h in zip(ks if len(ks) == 2 else ks * 2, hands): g.stretch(lambda i, k=k: g.sole(k, i, .012, .06), lambda i, h=h: g.grip(h, i), .028, STRAP); g.handle(h, .04, STRAP)
    return f
def matp(z0, z1, x=.62, *more): return lambda g: (g.mat(z0, z1, x), [m(g) for m in more])
ne('1378', QM, 'supine-overhead-shoulder-flexion-test', 'Lying Calf Stretch with a Strap', 'ca h.5', [dict(hf=97, kb=4, ap=2, hd=None), dict(hf=140, kb=96, ap=-18)], 5.6, SLOW, {**{k: v for k, v in LYB.items() if k not in ('hf', 'kb', 'ap')}, 'ha': 1, 'u': (.34, -.95, .12), 'el': (1, 0, -.4), 'eb': 78, 'tw': 90}, **{**LYW, 'rig': 'grip', 'gear': matp(-1.0, 1.0, .62, foot_strap())}); ALL[-1]['spec']['keys'][0].pop('hd')
CRS = {'hfR': 88, 'haR': 46, 'hrR': 92, 'kbR': 118, 'apR': 20}; SITF = dict(root='fix', leg='fk', lf='w', camera=(-.8, .24, .8))
def strap_on(k, side):
    """A strap round one foot, its end in the hand of the side that the foot is pulled to."""
    def f(g):
        g.mat(-.5, 1.1)
        for h in 'LR': g.stretch(lambda i: g.sole(k, i, .012, .06), lambda i, h=h: g.grip(h, i), .028, STRAP); g.handle(h, .04, STRAP)
    return f
def pullfoot(app, name, m, ar): ne(app, QM, 'seated-ankle-circles', name, m, [dict(hfL=132, kbL=84, arL=0, lean=6, hL=(.20, .42, .30), hR=(-.02, .42, .30)), dict(hfL=93, kbL=5, arL=ar, lean=-4, hL=(.20, .42, .42), hR=(-.02, .42, .42))], 5.6, SLOW, {'hip': (0, .105, 0), 'haL': 5, 'apL': -8, **CRS, 'th': (0, 1, 0), 'el': (.8, -.6, -.6)}, arm='ik', hand='w', soft=True, rig='grip', gear=strap_on('L', 1), **SITF)
pullfoot('1388', 'Peroneal Stretch with a Strap', 'ca ti.4', 24); pullfoot('1389', 'Posterior Tibialis Stretch with a Strap', 'ca ti.5', -24)
ne('1390', QM, 'seated-ankle-circles', 'Seated Calf Stretch', 'ca h.7 lb.3', [dict(lean=4, hL=(.26, .10, -.16), hR=(.02, .34, .34)), dict(lean=36, bend=26, nod=6, hL=(.13, .27, .84), hR=(-.04, .27, .80))], 6.0, SLOW, {'hip': (0, .105, 0), 'hfL': 91, 'kbL': 4, 'haL': 8, 'apL': -12, **CRS, 'kbR': 126, 'th': (0, 0, 1), 'el': (.8, -.2, -.6)}, arm='ik', hand='w', soft=True, rig='palm', gear=matp(-.5, 1.1), **SITF)
def bench_toe(g): s = g.skin(('footL',)); y = s[:, 1].min(); z = float(g.at('ankleL')[2]); bench_at(g, z - .16, z + 1.0, y, 0, along='z')
ne('1398', QM, 'seated-ankle-circles', 'Standing Calf Stretch with the Heel on a Bench', 'ca h.8 lb.3', [dict(lean=62, bend=16, h=(.02, .62, .66)), dict(lean=72, bend=26, h=(.02, .68, .74))], 6.0, SLOW, dict(hip=(0, .905, -.10), fwL=.04, fwR=.09, fo=3, fzL=.74, fyL=.45, fpL=-24, fzR=-.04, kn=(.05, .3, 1), th=(-1, 0, 0), el=(.8, -.4, -.4), nod=8), root='fix', arm='ik', hand='w', soft=True, rig='palm', gear=bench_toe, camera=(-1, .2, .5))
# --- jumps
JP = dict(flow=True, root='fix', rig='palm', fast=True); JB = dict(fw=.07, fo=6, kn=(.12, 0, 1), el=(.2, -.2, -1), eb=14, tw=88)
def mk_(*ks): return [k for k in ks] + [mirror(k) for k in ks]
ne('3219', NP, 'jump-squats', 'Scissor Jumps', 'q g.8 ca.9 h.6 ab.3 fd.3', mk_(dict(hip=(0, .84, .02), fzR=.38, fzL=-.42, fpL=46, uL=(.45, -.35, 1), uR=(.45, -.45, -1), lean=6), dict(hip=(0, 1.02, .02), fzR=.10, fzL=-.10, fy=.12, fp=34, u=(.6, -1, 0), lean=3)), 1.8, [0, .25, .5, .75], JB, camera=(1, .16, .6), **JP)
STJ = [dict(hip=(0, .945, -.01), u=(.16, -1, .05)), dict(hip=(0, .74, -.14), lean=26, u=(.20, -1, -.35), eb=20), dict(hip=(0, 1.22, .0), fy=.36, fw=.30, fp=48, u=(1, .55, .05), eb=6, tw=90), dict(hip=(0, .82, -.08), lean=16, u=(.5, -1, .1))]
ne('3223', NP, 'jumping-jack', 'Star Jump', 'q g.8 ca.8 sd.7 ab.6 co.3', STJ, 2.4, [0, .26, .54, .80], JB, camera=(.4, .16, 1), **JP)
ne('3224', NP, 'jumping-jack', 'Straddle Toe-Touch Jump', 'q g.9 ca.7 hf.8 co.8 h.5 ab.5', [dict(hip=(0, .945, -.01), u=(.16, -1, .05)), dict(hip=(0, .42, -.20), lean=48, fp=26, u=(.05, -1, .35), eb=12), dict(hip=(0, 1.38, -.04), lean=36, bend=12, fw=.36, fy=1.30, fz=.42, fp=40, fo=16, kn=(.2, 1, .3), u=(.55, -.35, 1), eb=6), dict(hip=(0, .60, -.16), lean=34, fp=16, u=(.3, -1, .4), eb=20)], 2.8, [0, .28, .56, .82], JB, camera=(.7, .16, 1), **JP)
def giant(q, **k): r = np.radians(q); return dict(lean=q, bar=(.60 * np.cos(r), .60 * np.sin(r)), **k)
hb('3318', 'toes-to-bar', 'Bar Swing Full Circle', 'la co.9 fd.8 hf.6 tr.5 ub.5 fa.6 g.4', [giant(0, hf=-8), giant(-50, hf=16), giant(-100, hf=22), giant(-150, hf=8), giant(-190, hf=0), giant(-240, hf=-4), giant(-300, hf=-10), giant(-335, hf=-14)], 3.6, [0, .14, .30, .46, .60, .74, .86, .94], dict(hf=None, kb=6, ha=1.5, ap=36, nod=0, el=(1, 0, -.1), gw=.13), set_=LP, flow=True, camera=(1, .06, .3)); based()
ski = lambda s: {'fzR': s * .24, 'fzL': -s * .24, 'fp' + ('L' if s > 0 else 'R'): 30, 'drop': .045, 'pturn': -4 * s}
ne('3671', NP, 'jumping-jack', 'Ski Step', 'q g.7 ca.8 h.5', mk_(ski(1), dict(fz=0, fy=.03, fp=16, drop=.012)), 1.5, [0, .25, .5, .75], {**JB, **HIPS, 'lean': 4}, camera=(1, .16, .6), **{**JP, 'root': 'high'})
BFS = dict(hip=(.0, .60, -.02), lean=58, twist=16, nod=-14, fzR=.16, fwR=.05, fzL=-.42, fwL=-.02, fpL=50, uL=(.10, -1, .22), uR=(.75, -.1, -1), eb=12)
ne('3672', NP, 'skater-bound', 'Back and Forth Step', 'q g.9 ob.5 co.6 h.5 ad.5 ab.4', mk_(BFS, dict(hip=(0, .97, .0), lean=6, fzR=-.04, fzL=.02, fwR=.03, fyL=.10, fp=22, u=(.75, -.8, -.1), eb=14)), 2.2, [0, .25, .5, .75], JB, camera=(.35, .2, 1), **JP)
# --- shoulders
BHD = dict(prop='bar-light', arm='ik', rig='grip', af='c'); BHB = {**SW, 'fw': .09, 'th': (1, 0, 0), 'el': (.55, .1, -1)}
ne('0075', 'i_raise', 'barbell-upright-row', 'Barbell Behind-the-Back Rear Delt Raise', 'rd tp.7 ub.6 sd.5 bi.3', [dict(h=(.06, -.575, -.155)), dict(h=(.09, -.36, -.20))], 3.2, REP, {**BHB, 'lean': 4}, camera=(.7, .2, -1), **BHD)
ne('0100', 'i_raise', 'barbell-upright-row', 'Barbell Skier', 'rd tr.7 la.6 ub.5 tp.4', [dict(u=(.10, -1, -.22)), dict(u=(.10, -.62, -.90))], 3.2, REP, dict(fw=.07, fo=6, kn=(.15, 0, 1), drop=.05, lean=46, nod=-16, el=(.6, 0, -1), eb=5, tw=176), prop='bar-light', rig='grip', root='bal', af='c', camera=(1, .22, .5))
ne('0332', 'i_raise', 'dumbbell-lateral-raise', 'Dumbbell Iron Cross', 'sd q.9 g.8 fd.8 rd.6 h.4', [dict(drop=.235, lean=34, u=(.04, .30, 1)), dict(drop=.004, lean=0, u=(1, -.02, .06))], 3.8, REP, dict(fw=.10, fo=16, kn=(.4, 0, 1), el=(.5, -.6, -.6), eb=7, tw=92), prop='dumbbell', held='LR', rig='grip', camera=(.6, .2, 1))
ne('0543', NP, 'kettlebell-swing', 'Kettlebell Diagonal Raise', 'fd ob.9 sd.7 co.6 tp.5', [dict(uL=(-.42, -1, .20), twist=-22, pturn=-6, drop=.02, lean=8, look=8), dict(uL=(.10, 1, .30), twist=16, pturn=4, lean=-2, look=-4)], 3.4, REP, dict(fw=.12, fo=14, kn=(.2, 0, 1), elL=(.9, 0, -.6), ebL=10, twL=176, uR=(.26, -1, -.02), elR=(.4, 0, -1), ebR=16, twR=80), prop='kettlebell', held='L', rig='grip', camera=(-.4, .2, 1))
ne('0669 0817', QM, 'standing-wall-shoulder-opening-stretch', 'Rear Deltoid Stretch', 'rd ub.4', [dict(uL=(.02, -.35, 1), hR=(-.02, 1.22, .30)), dict(uL=(-.80, -.04, .62), hR=(-.04, 1.30, .31))], 5.6, SLOW, {**SW, 'elL': (.2, -1, .2), 'ebL': 12, 'twL': 120, 'thR': (0, 1, 0), 'elR': (.6, -1, 0), 'fw': .09}, armL='fk', armR='ik', hand='w', soft=True, rig='palm', camera=(.4, .18, 1))
ne('0844', 'i_raise', 'plate-front-raise' if any(e['id'] == 'plate-front-raise' for e in ALL) else 'dumbbell-front-raise', 'Weight Plate Round the Body', 'fd ob.8 sd.6 co.6 ch.3', [dict(twist=36, pturn=6), dict(twist=-36, pturn=-6)], 3.4, TWT, {**SW, 'fw': .10, 'h': (.0, -.10, .52), 'th': (0, .85, .2), 'el': (.6, -1, -.2)}, arm='ik', af='c', rig='grip', gear=steer, camera=(.6, .2, 1))
ne('0864', 'i_raise', 'band-external-rotation-endurance-test' if any(e['id'] == 'band-external-rotation-endurance-test' for e in ALL) else 'band-internal-rotation-endurance-test', 'Dumbbell Upright External Rotation', 'rd sd.6 ub.4', [dict(elL=(0, .55, -1)), dict(elL=(0, -1, -.05))], 3.2, REP, {**SW, **HIPR, 'uL': (1, -.02, .10), 'ebL': 90, 'twL': 176}, prop='dumbbell', held='L', rig='grip', camera=(.35, .2, 1))
ne('1012', 'h_press', 'single-arm-landmine-press', 'Band Twisting Overhead Press', 'fd ob.8 tr.7 q.7 g.7 sd.6 h.3', [dict(drop=.13, twist=-26, pturn=-14, lean=8, uL=(.16, -.80, .10), elL=(.4, -1, -.3), ebL=134), dict(drop=.01, twist=16, pturn=12, lean=2, uL=(.12, 1, .24), elL=(1, -.2, .2), ebL=8)], 3.4, REP, dict(fw=.075, fzR=.24, fzL=-.24, fpL=26, fo=8, kn=(.12, 0, 1), twL=40, uR=(.30, -1, .0), elR=(.4, 0, -1), ebR=24, twR=80), root='high', rig='grip', gear=bandto('L', -.35, .30, -1.1, h=1.2), camera=(-.8, .2, .9))
ne('2143', 'i_raise', 'dumbbell-lateral-raise', 'Dumbbell Standing Around the World', 'sd fd.9 tp.6 co.3', [dict(u=(.0, -1, .20), eb=10, tw=30), dict(u=(1, -.05, .14), eb=9, tw=40), dict(u=(.06, 1, .10), eb=10, tw=30), dict(u=(1, -.05, .14), eb=9, tw=40)], 4.2, [0, .27, .5, .76], {**SW, 'fw': .09, 'el': (.7, -.5, -.6)}, flow=True, prop='dumbbell', held='LR', rig='grip', camera=(.35, .2, 1))
HOOK = dict(hL=(-.10, -.02, .36), thL=(0, 1, 0), elL=(1, .05, -.1)); GL_ = dict(h=(-.055, .11, .17), th=(-.35, .1, -1), el=(.12, -1, .1))
ne('2271', 'r_cardio', 'shadow-boxing', 'Boxing Left Hook', 'ob ch.7 fd.8 sd.6 ca.4 co.7 bi.3', [dict(), dict(twist=-22, pturn=-6, drop=.05, hL=(.16, .02, .16), elL=(1, -.4, -.3)), dict(HOOK, twist=30, pturn=20, fpL=34, foL=-6), dict()], 2.2, [0, .24, .44, .72], {**FIGHT, 'fzL': .17, 'fzR': -.17, 'foL': -4, 'foR': 34, 'fpR': 16, 'fpL': 0, 'twist': -6, 'lean': 5}, flow=True, root='high', arm='ik', af='c', rig='grip', fast=True, camera=(-.7, .14, 1))
ne('2397', 'h_press', 'arnold-press', 'Dumbbell Scott Press', 'fd sd.8 tr.6 tp.3', [dict(u=(.02, -.30, 1), eb=128, el=(.1, -1, .4), tw=92), dict(u=(.06, .62, .80), eb=100, el=(.4, -.5, 1), tw=92), dict(u=(.06, .62, .80), eb=100, el=(.4, -.5, 1), tw=92)], 3.2, [(0, 0), (.05, 0), (.44, 1), (.52, 2), (.94, 0), (1, 0)], {**STAND, 'lean': -2}, prop='dumbbell', held='LR', rig='overhead', load=.15, camera=(1, .18, .8))
ne('3237', 'i_raise', 'dumbbell-lateral-raise', 'Landmine Lateral Raise', 'sd fd.6 tp.6 ob.4', [dict(uL=(.10, -1, .16)), dict(uL=(1, .42, .22))], 3.2, REP, {**SW, 'fw': .10, 'elL': (.5, -.4, -1), 'ebL': 14, 'twL': 100, 'uR': (.26, -1, .02), 'elR': (.4, 0, -1), 'ebR': 16, 'twR': 80}, rig='grip', gear=tbar((-1.75, .06, .30), .16, 'L', d=.26), camera=(.5, .2, 1))
KNB = dict(hip=(0, .515, -.02), lean=2, fw=.075, fz=-.47, fp=74, fo=0, kn=(.05, -.6, 1)); up1 = lambda s: {'hip': (0, .535, .02), 'lean': -1, 'fz' + s: .44, 'fp' + s: 0, 'kn' + s: (.12, .3, 1), 'h': (-.13, .60, .06), 'th': (.1, .25, 1)}
ne('3641', NP, 'weighted-lunge-with-swing', 'Weighted Kneeling Step with Swing', 'g q.8 fd.8 sd.5 co.6 hf.4 h.4', [dict(h=(-.13, -.50, .24), th=(.1, 1, .15)), up1('R'), up1('L')], 5.6, ALT, {**KNB, 'el': (.6, -.6, -.3)}, root='fix', prop='goblet-dumbbell', arm='ik', rig='grip', lift=.05, gear=HKM, camera=(1, .2, .6))
# --- forearms
BKW = dict(u=(.10, -1, -.27), el=(.5, 0, -1), eb=6, tw=176); BKK_ = [dict(wr=-24), dict(wr=50)]; WCL = 'barbell-wrist-curl'
def bw(app, name, prop, gear, **kw): return ne(app, JA, WCL, name, 'fa', BKK_, 2.8, REP, {**SW, 'fw': .085, 'lean': 1, **BKW}, prop=prop, gear=gear, **{'rig': 'grip', 'camera': (-1, .2, -.5), **kw})
bw('0104', 'Barbell Standing Wrist Curl Behind the Back', 'bar-light', None); bw('0771', 'Smith Machine Standing Wrist Curl Behind the Back', 'bar-heavy', smith, camera=(-.35, .14, -1))
bw('0224', 'Cable Standing Wrist Curl Behind the Back', None, lambda g: (lambda p: (g.bar(), g.cable(p, lambda i: g.mid(i))))(g.tower(-.95, .20, turn=0) if False else g.tower(-.95, .20)))
def sidebench(g): g.flat_bench(1.35, 0, ('pelvis', 'chest'), .30)
def side_b2(g):
    c_ = g.skin(('pelvis', 'chest')); y = c_[:, 1].min() + .012; bench_at(g, -.78, .62, y, float(g.at('hips')[2]) - .03)
LYS = {'pside': 90, 'hip': (0, .70, 0), 'hfL': 34, 'hfR': 40, 'kb': 48, 'ha': 0, 'haR': 1, 'ap': 24, 'tilt': 10, 'uL': (.02, -.10, 1), 'elL': (-1, 0, 0), 'ebL': 84, 'uR': (.10, -.55, .9), 'elR': (1, -.4, 0), 'ebR': 80, 'twR': 150}
def lyrot(app, name, a, b): return ne(app, JA, 'forearm-supination-pronation' if any(e['id'] == 'forearm-supination-pronation' for e in ALL) else 'dumbbell-wrist-curl', name, 'fa', [dict(twL=a), dict(twL=b)], 3.0, REP, LYS, root='fix', leg='fk', af='c', prop='dumbbell', held='L', rig='grip', gear=side_b2, camera=(.15, .24, 1))
lyrot('0347', 'Dumbbell Lying Forearm Pronation', 20, 160); lyrot('0349', 'Dumbbell Lying Forearm Supination', 160, 20)
def flrot(app, name, a, b): return vary(app, 'dumbbell-lying-external-shoulder-rotation', name, 'fa', [dict(uR=(.06, -1, .10), elR=(.2, 0, -1), ebR=84, twR=a), dict(uR=(.06, -1, .10), elR=(.2, 0, -1), ebR=84, twR=b)], like='dumbbell-wrist-curl', seconds=3.0)
flrot('2705', 'Dumbbell Lying Forearm Pronation on the Floor', 20, 165); flrot('2706', 'Dumbbell Lying Forearm Supination on the Floor', 165, 20)
ne('0721', QM, 'seated-wrist-extensor-stretch', 'Side Wrist Pull Stretch', 'fa rd.5 sd.3', [dict(hL=(-.02, 1.02, .30), hR=(.02, 1.06, .33)), dict(hL=(-.10, 1.36, .40), hR=(.0, 1.38, .43))], 5.0, SLOW, {**SW, 'fw': .09, 'thL': (0, .3, -1), 'thR': (0, 1, 0), 'el': (.9, -.6, 0)}, arm='ik', hand='w', soft=True, rig='grip', camera=(.5, .18, 1))
FPS = dict(root='pin', at='knees', leg='fk', arm='mix', palm=True, rig='palm-flat', camera=(1, .22, .5)); FPB = dict(pin=(0, .056, 0), hf=88, kb=88, ha=2, ap=62, nod=-16, fl=1, hw=(.13, 0, .80), th=(0, .2, 1))
ne('1421', GP_, 'push-up', 'Modified Push-Up to the Forearms', 'fa tr.9 ch.5 fd.5 co.4', [dict(lean=112, hf=94, el=(.3, .1, -1)), dict(lean=99, hf=92, el=(.4, .3, -1))], 3.2, REP, FPB, gear=matf(-.55, 1.0), **FPS)
WCB = {**SW, 'u': (.12, -1, .06), 'el': (.3, 0, -1), 'eb': 86}
ne('1428', QM, 'seated-ankle-circles', 'Wrist Circles', 'fa', [dict(wr=34, tw=80), dict(wr=0, tw=130), dict(wr=-34, tw=80), dict(wr=0, tw=30)], 2.4, [0, .25, .5, .75], WCB, flow=True, rig='grip', camera=(.7, .2, 1))
# --- hips and legs
JEF = dict(hL=(0, .755, .24), hR=(0, .755, -.22), th=(0, 0, 1)); JEB = dict(hL=(0, .40, .26), hR=(0, .40, -.20), th=(0, 0, 1))
ne('0051', 'a_squat', 'bodyweight-squat', 'Barbell Jefferson Squat', 'q g.9 ad.7 h.6 lb.4 tp.3', [dict(JEF, hip=(0, .935, -.02), lean=8), dict(JEB, hip=(0, .60, -.10), lean=26)], 3.8, LOWER, dict(fw=.20, fo=28, kn=(.55, 0, 1), pturn=20, nod=-6, el=(.5, 0, -.4)), prop='bar', arm='ik', hand='w', root='fix', rig='grip', camera=(.7, .24, 1))
def hip_bench(g): c_ = g.pad(('pelvis', 'waist', 'chest'), UP_, (.30, .95, .08)); g.feet(c_, c_[2] - .36, c_[2] + .36)
FLK = dict(lean=90, hip=(0, .70, -.10), kb=4, ap=40, ha=3, nod=-8, u=(.35, -1, .25), el=(.7, .1, -1), eb=70, tw=90)
ne('0459', 'e_glutes', 'supermans' if any(e['id'] == 'supermans' for e in ALL) else 'hand-plank', 'Flutter Kicks on a Bench', 'g h.7 lb.6', [dict(hfL=-14, hfR=8), dict(hfL=8, hfR=-14)], 1.4, [(0, 0), (.5, 1), (1, 0)], FLK, root='fix', leg='fk', rig='grip', gear=hip_bench, camera=(1, .22, .5))
PT_, PB_l = (0, .556, -.132), (0, .263, -.098)
KPU = dict(root='pin', at='shoulders', leg='fk', arm='mix', palm=True, rig='palm-flat', af='c'); KPB = dict(hf=0, kb=3, ha=2, nod=-6, el=(.7, .1, -.75), th=(0, .2, 1), hw=(.20, 0, 0), fl=1)
LOWP_ = dict(pin=PB_l, lean=90 - a2, ap=a2 - 24); TOPP_ = dict(pin=PT_, lean=90 - a_, ap=a_ - 24)
ne('0642', GP_, 'push-up', 'Outside Leg Kick Push-Up', 'ch tr.8 fd.7 g.6 ob.7 co.7 h.3', [LOWP_, TOPP_, dict(TOPP_, pturn=22, hfR=30, kbR=100, haR=30), dict(TOPP_, pin=(-.02, .62, -.10), pturn=56, lean=74, hfR=98, kbR=104, haR=22, haL=2, hfL=-2, flR=0, hR=(-.10, -.16, .24), elR=(1, -.6, -.2), look=-10)], 4.4, [(0, 0), (.05, 0), (.26, 1), (.38, 2), (.50, 3), (.58, 3), (.70, 2), (.80, 1), (.95, 0), (1, 0)], KPB, camera=(.9, .22, .8), **KPU)
ne('0661', GP_, 'push-up', 'Inside Leg Kick Push-Up', 'ch tr.8 fd.7 g.5 ob.7 co.7 hf.6', [TOPP_, dict(pin=(0, .33, -.09), lean=84, ap=20, pturn=-10, hfR=-14, kbR=20, haR=-22, hfL=0)], 3.6, REP, KPB, camera=(.9, .22, .8), **KPU)
ne('0760', 'c_legs', 'horizontal-leg-press' if any(e['id'] == 'horizontal-leg-press' for e in ALL) else 'reverse-crunch', 'Smith Machine Leg Press', 'q g.8 h.4 ca.3', [dict(hf=184, kb=10), dict(hf=226, kb=92)], 3.4, LOWER, {**SDA, 'ha': 6, 'ap': 0, 'nod': 6, 'lean': -91, 'pin': (0, .042, -.55)}, gear=toe_bar, **RV)
def two_benches(g):
    for k, s in (('L', -1), ('R', 1)): q = g.skin(('foot' + k,)); bench_at(g, -.62, .62, q[:, 1].min(), q[:, 0].mean(), .28, along='z')
    m = lambda i: g.at('hips', i) - V(0, .30, -.02); g.stretch(lambda i: g.at('hips', i) + V(0, .02, .06), m, .02, 0x4A4F57); disc_on(g, lambda i: m(i) - V(0, .16, 0), lambda i: X, .34, .035)
bh = .45; ne('0852', 'a_squat', 'bodyweight-squat', 'Belt Squat Between Two Benches', 'q g.9 ad.6 h.5 co.3', [dict(drop=.004 - bh / 1.82, lean=4), dict(drop=.235 - bh / 1.82, lean=30)], 3.6, LOWER, dict(fw=.17, fy=bh, fo=20, kn=(.5, 0, 1), u=(.04, .0, 1), el=(.8, -.6, 0), eb=8, tw=170), rig='palm', gear=two_benches, camera=(.7, .2, 1))
PRL = {**PRF, 'floor': .019, 'hf': 0, 'kb': 6, 'ha': 3, 'ap': 60}; PRL = {k: v for k, v in PRL.items() if v is not None}
def ankleband(k, x, y, z):
    def f(g): post_(g, x, z, y + .5); g.stretch(V(x, y, z), lambda i: g.at('ankle' + k, i), .024); g.cuff(k)
    return f
ne('0984', QM, 'seated-hip-rotation-range-test', 'Band Lying Hip Internal Rotation', 'g.8 ab', [dict(hrR=26), dict(hrR=-30)], 3.2, REP, {**{k: v for k, v in PRL.items()}, 'kbR': 90, 'u': (.55, .2, 1), 'el': (1, .2, -.2), 'eb': 78, 'tw': 176, 'look': 0}, root='rest', on=('pelvis', 'thigh', 'chest'), leg='fk', rig='palm', gear=both(ankleband('R', -1.1, .42, -.45), matf(-1.15, .75)), camera=(.7, .3, -.9))
def box_seat(g): c_ = g.at('hips'); y = g.skin(('pelvis', 'thigh'))[:, 1].min() + .008; g.box([0, y / 2, c_[2] - .10], [.56, y, .52], WOOD, .012)
ne('0996', QM, 'seated-hip-rotation-range-test', 'Band Seated Hip Internal Rotation', 'ab g.7', [dict(hrR=-14), dict(hrR=32)], 3.2, REP, {'hip': (0, .60, -.20), 'hf': 90, 'kb': 90, 'ha': 5, 'lean': 0, 'u': (.16, -1, .30), 'el': (.5, -.1, -1), 'eb': 48, 'tw': 170}, root='fix', leg='fk', lf='w', rig='palm', gear=both(box_seat, ankleband('R', -1.2, .22, .22)), camera=(.4, .2, 1))
ne('1003', 'k_rows', 'seated-cable-row' if any(e['id'] == 'seated-cable-row' for e in ALL) else 'landmine-press', 'Band Squat Row', 'ub q.9 g.9 la.8 rd.6 bi.5 h.4', [dict(drop=.225, lean=32, h=(-.08, -.02, .58), el=(.7, -.8, -.2)), dict(drop=.006, lean=0, h=(-.03, -.30, .10), el=(.4, -.3, -1))], 3.6, REP, dict(fw=.09, fo=12, kn=(.3, 0, 1), th=(0, 1, 0)), arm='ik', root='bal', rig='grip', gear=bandto('LR', 0, 1.05, 1.55), camera=(1, .2, .6))
def shin_ball(g): ball_low(g, ('shinL',), .27, press=.045)
ne('1416', MC, 'stability-ball-knee-tuck' if any(e['id'] == 'stability-ball-knee-tuck' for e in ALL) else 'hand-plank', 'Exercise Ball One-Leg Lower Body Rotation', 'ob co.9 g.6 ch.4 fd.4 tr.3', [dict(pturn=20, twist=-20), dict(pturn=-20, twist=20)], 3.6, TWT, dict(pin=(0, .60, 0), lean=84, hfL=-92, kbL=6, hfR=22, kbR=128, haL=0, haR=0, ap=50, nod=-8, hw=(.20, 0, .03), fl=1, th=(0, .2, 1), el=(.7, .1, -.75)), root='pin', at='shoulders', leg='fk', lf='w', arm='mix', palm=True, rig='palm-flat', gear=shin_ball, camera=(.9, .24, .7))
ne('1418', QM, 'thoracic-extension-over-foam-roller', 'Lying Knee Hug', 'g lb.8', [dict(hf=136, kb=107, ap=30, h=(.13, .42, .10)), dict(hf=226, kb=134, h=(.09, .47, .04), nod=22)], 6.0, SLOW, {'lean': -90, 'nod': 8, 'ha': 3, 'ap': 20, 'th': (-.6, .6, 0), 'el': (1, 0, -.3)}, root='rest', on=('pelvis', 'chest'), leg='fk', lf='w', arm='ik', hand='w', soft=True, rig='palm', gear=matf(-1.0, .7), camera=(1, .22, .5))
