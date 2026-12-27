"""openGym: straps, roll-outs, stretches and runs."""
from opengym import *
import shapes
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP
from sets.a_squat import UP_, SIDES_
from sets.i_raise import SW
from sets.g_push import plank, gripped
from sets.k_rows import KN, KNEEL, ropeh, ptower
from sets.p_straps import straps, front, hands_floor, YEL, frame, IN2, SY, OV
from sets.t_opengym import wheel
from sets.r_cardio import gait, cycle, GB, run, both as sides
def spec(**kw): ALL[-1]['spec'].update(kw)
ex('Cable Squat Row with Rope', 'q g.9 ub.8 la.7 bi.5', [dict(drop=.265, lean=16, h=(-.10, -.02, .60)), dict(drop=.004, lean=-2, h=(.0, -.26, .17))], 3.4, REP, {'fw': .10, 'fo': 14, 'kn': (.35, 0, 1), 'th': (0, 1, 0), 'el': (.4, -.6, -1)}, arm='ik', af='c', root='high', rig='grip', gear=ptower(1.0, ropeh, 1.35), camera=(1, .20, .7)); tag('1717', 'p_straps', 'suspension-squat-row')
gripped('Suspended Push-Up', 'ch tr.8 fd.7 co.7', .29, .17, (0, 0, 1), (.85, .1, -.6), low=.18); e = tag('0806', 'p_straps', 'push-up'); e.update(gear=straps(0.0, y=2.4), prop=None, held=None)
# --- roll-outs: the hands go forward along the floor
AW = 'ab-wheel-rollout'; RM = 'co la.6 tr.4 fd.4 ob.4'
def bar_roll(y=.225, d=.45, extra=None):
    def g_(g): m = g.mid; g.rod(lambda i: m(i) - X * .95, lambda i: m(i) + X * .95, .0145); [(g.move(0, d, d, RUBBER, lambda i, s=s: m(i) + X * s * .60, lambda i, s=s: m(i) + X * s * .66), g.rod(lambda i, s=s: m(i) + X * s * .55, lambda i, s=s: m(i) + X * s * .95, .025)) for s in (-1, 1)]; extra and extra(g)
    return g_
RK = dict(arm='ik', hand='w', lf='w', rig='grip', camera=(1, .22, .5)); RB = {'th': (-1, 0, 0), 'el': (.5, 0, -1), 'nod': -6}
def band_w(g): wheel(g); z = -1.35; g.box([0, .06, z], [.4, .12, .10], BLACK); [g.stretch(V(s * .10, .10, z), lambda i, s=s: g.mid(i) + X * s * .05, .022) for s in (-1, 1)]
vary('0971', AW, 'Band-Assisted Wheel Rollout', gear=band_w)
ex('Barbell Rollout', RM, [dict(lean=58, hf=0, kb=92, h=(.20, .225, .60)), dict(lean=74, hf=-56, kb=36, h=(.20, .225, 1.30))], 3.8, REP, {**KN, **RB, 'pin': (0, .056, 0)}, root='pin', at='knees', leg='fk', gear=bar_roll(extra=lambda g: g.mat(-.75, .25)), **RK); tag('0084', 'm_core', AW)
def bench_kn(g): y = min(g.skin(('shinL', 'shinR'))[:, 1]); bench_at(g, -.62, .20, y, 0, .34, 'z')
ex('Barbell Rollout from a Bench', RM, [dict(lean=104, hf=8, kb=98, h=(.20, .225, .56)), dict(lean=104, hf=-52, kb=38, h=(.20, .225, 1.14))], 3.8, REP, {**KN, **RB, 'pin': (0, .50, 0)}, root='pin', at='knees', leg='fk', gear=bar_roll(extra=bench_kn), **RK); tag('0083', 'm_core', AW)
def stand_roll(app, name, y, z1, end, gear): ex(name, RM + ' h.3 ub.3', [dict(hip=(0, .845, -.16), lean=116, fp=4, h=(.13, y, .42), nod=6), dict(hip=(0, .845 * .4 + end[0] * .6, end[1] * .42), lean=100, fp=30, h=(.13, y, z1 * .62)), dict(hip=(0, *end[:2]), lean=end[2], fp=58, h=(.13, y, z1), nod=-10)], 4.6, [(0, 0), (.05, 0), (.26, 1), (.47, 2), (.53, 2), (.74, 1), (.95, 0), (1, 0)], {**RB, 'fw': .07, 'fo': 4, 'kn': (.05, .1, 1)}, root='fix', gear=gear, **RK); tag(app, 'm_core', AW)
stand_roll('0103', 'Barbell Standing Ab Rollout', .225, 1.66, (.50, .70, 80), bar_roll()); stand_roll('0796', 'Standing Wheel Rollout', .10, 1.80, (.33, .80, 86), wheel)
front('Suspended Abdominal Fallout', 'co la.6 tr.4 fd.4', (-.02, .52, .28), IN2, ((1, -.4, 0),) * 2, h0=(-.02, -.30, .52), sec=3.8); tag('0805', 'p_straps', 'suspension-kneeling-rollout')
def shin_ball(g):
    m = lambda i: (g.at('ankleL', i) + g.at('ankleR', i)) / 2; r = .27 * g.S; low = min(g.at('ankleL', i)[1] for i in range(g.n)) - .045; R = low / 2; z = lambda i: m(0)[2] + .10 + (m(i)[2] - m(0)[2]) * .5; g.move(2, 2 * R, 2 * R, BALLC, lambda i: V(0, 0, z(i)), lambda i: V(0, 2 * R, z(i)))
hands_floor('Pull-In on Stability Ball', 'co hf.7 fd.4', [dict(lean=94, pin=(0, SY, 0), hf=-2, kb=4, ap=44), dict(lean=114, pin=(0, SY, .02), hf=112, kb=112, ap=44, bend=8)], feet=''); e = tag('0650', 'p_straps', 'suspension-knee-tuck'); e['gear'] = shin_ball
# --- stretches
a_ = plank(0)[0]
ex('Upward-Facing Dog', 'co hf.6 ch.4', [dict(lean=88, bend=0, hf=-2, pin=(0, .30, 0), nod=0), dict(lean=56, bend=-30, hf=-34, pin=(0, .53, 0), nod=-14)], 5.0, HOLD, dict(kb=2, ap=62, ha=3, el=(.5, .2, -1), h=(.20, 0, -.02)), root='pin', at='shoulders', leg='fk', arm='flat', gear=lambda g: g.mat(-1.5, .3), camera=(1, .2, .5)); spec(times=rep(REP)); tag('1366', 'q_mobility', 'abdominals-stretch-variation-one')
wk = get('walking-knee-hugs')['spec']
def kl(s, z): o = 'R' if s == 'L' else 'L'; return {'fw' + s: .06, 'fz' + s: .34, 'fy' + s: .46, 'fp' + s: 6, 'fw' + o: .03, 'kn' + s: (.1, .8, 1), 'drop': -.004, 'lean': 2, 'hip': (.03 if s == 'L' else -.03, 0, 0), 'u' + o: (.14, -.7, .8), 'eb' + o: 88, 'u' + s: (.2, -.95, -.5), 'eb' + s: 60}
def lg(s): o = 'R' if s == 'L' else 'L'; return {'fz' + s: .36, 'fz' + o: -.42, 'fp' + o: 52, 'kn' + o: (.05, -.4, 1), 'drop': .19, 'lean': 4, 'hip': (0, 0, -.02), 'u' + o: (.14, -.75, .75), 'eb' + o: 80, 'u' + s: (.2, -.95, -.4), 'eb' + s: 50}
ex('Walking High Knees Lunge', 'g q.9 hf.7 h.5 ca.4', [kl('L', 0), lg('L'), {'fz': 0, 'fw': .05, 'fpL': 0, 'fpR': 10, 'drop': .01, 'u': (.18, -1, .1), 'eb': 40}, kl('R', 0), lg('R'), {'fz': 0, 'fw': .05, 'fpR': 0, 'fpL': 10, 'drop': .01, 'u': (.18, -1, .1), 'eb': 40}], 5.4, None, dict(fw=.05, fo=5, el=(.35, 0, -1), tw=80), flow=True, root='high', camera=(1, .16, .7)); tag('3655', 'q_mobility', 'walking-knee-hugs')
WG = dict(fw=.06, fo=4, fzR=.44, fzL=-.55, fpL=56, knL=(.05, -.3, 1), knR=(.1, .3, 1), th=(0, .2, 1), el=(.6, .1, -.8), nod=-6)
ex("World's Greatest Stretch, Hamstring Reach", 'hf h.9 ad.6 g.6 ub.4', [dict(hip=(0, .56, .0), lean=8, u=(.16, -1, .1), eb=8, tw=88), dict(hip=(0, .50, .06), lean=74, u=(.16, -1, .0), eb=6, tw=88), dict(hip=(0, .50, .06), lean=76, u=(.16, -1, .02), eb=6, tw=88), dict(hip=(0, .70, -.12), lean=100, fpR=-10, fpL=34, u=(.14, -1, .05), eb=8, tw=88), dict(hip=(0, .70, -.12), lean=103, fpR=-10, fpL=34, u=(.14, -1, .05), eb=8, tw=88)], 7.4, [0, .22, .40, .60, .80], {k: v for k, v in WG.items() if k not in ('th', 'el')}, flow=True, root='fix', camera=(1, .2, .6)); tag('1604', 'q_mobility', 'worlds-greatest-stretch')
ex('Standing Ankle Circles', 'ti ca.9', [dict(apL=-14), dict(arL=16), dict(apL=34), dict(arL=-16)], 2.6, [0, .25, .5, .75], {**HIPS, 'hfL': 38, 'kbL': 76, 'haL': 8, 'fwR': .03, 'foR': 6, 'drop': .008}, flow=True, root='bal', legL='fk', lf='w', stand='R', camera=(.7, .14, 1)); tag('1368', 'q_mobility', 'seated-ankle-circles')
def tilt(app, name, base, keys, **kw): ex(name, 'ne tp.8', keys, 5.6, HOLD, {**SW, 'lean': 0, **base}, camera=(.3, .12, 1), **kw); tag(app, 'q_mobility', 'seated-lateral-neck-flexion-hold')
tilt('1403', 'Standing Neck Side Stretch', LOOSE, [dict(tilt=0), dict(tilt=28, side=2)]); 
HANDH = dict(uR=(1, .10, .10), elR=(1, .25, .1), ebR=136, twR=100); PSH = {'uR': HIPS['u'], 'elR': HIPS['el'], 'ebR': 121, 'twR': 40, **{k + 'L': v for k, v in HEAD.items()}}
tilt('0716', 'Side Push Neck Stretch', PSH, [dict(tilt=0), dict(tilt=22)])
ex('Standing Pelvic Tilt', 'lb co.8 g.4', [dict(lean=10, bend=-16, nod=2), dict(lean=-9, bend=14, nod=2)], 4.4, [0, .5], {**SW, **HIPS, 'drop': .022}, flow=True, camera=(1, .16, .7)); tag('1364', 'q_mobility', 'seated-pelvic-tilt-anterior-posterior')
ex('Lying Pelvic Tilt', 'co lb.7 g.6', [dict(lean=-85, bend=-7, hip=(0, .118, -.60)), dict(lean=-91, bend=9, hip=(0, .175, -.60))], 4.4, REP, {'fw': .07, 'fo': 6, 'kn': (.06, 1, 0), 'nod': 4, 'u': (.30, -1, -.06), 'el': (1, 0, -.2), 'eb': 8, 'tw': 176}, root='fix', af='c', gear=lambda g: g.mat(-1.5, .25), camera=(1, .22, .5)); tag('3147', 'q_mobility', 'seated-pelvic-tilt-anterior-posterior')
# --- runs
R = 'r_cardio'; HF = 'hf q.9 ca.8 g.5 co.4'
run('Short Stride Run', .60, 'q h.8 ca.9 g.7', L=.09, B=.17, duty=.40, lift=.15, heel=40, lean=6, arms=22, bounce=.012); tag('3656', R, 'long-run')
def marchk(sec, lift, name, app, arms=None, m=HF, base={}, lean=0, **kw):
    f0 = gait(L=.04, B=.03, duty=.56, lift=lift, kick=-.26, heel=18, toe=8, lean=lean, bounce=.006, low=.010, arms=36, eb=92); f = (lambda p: {**f0(p), **arms(p)}) if arms else f0; cycle(name, m, f, sec, base={**GB, **base}, rig='palm', **kw); tag(app, R, 'high-knees-running')
marchk(1.7, .30, 'Half Knee Bends', '3221')
def w_(g): wall_at(g, max(g.grip('L', 0)[2], g.at('wristL')[2]) + .035)
WH = dict(u=(.10, -.03, 1), el=(.8, -1, 0), eb=16, tw=176); drop_arm = lambda p: {**{k + s: v for k, v in WH.items() for s in 'LR'}, 'twist': 0, 'pturn': 0}
marchk(1.2, .50, 'High Knee Against Wall', '3636', drop_arm, HF, dict(wr=-72), 12, gear=w_)
ex('Push to Run', 'hf q.9 g.8 ca.8', [dict(fzL=-.34, fyL=.02, fpL=50, knL=(.05, -.1, 1), drop=.05, lean=16, uL=(.16, -.8, .75), ebL=88, uR=(.18, -.9, -.55), ebR=80, fpR=0), dict(fzL=.24, fyL=.52, fpL=10, knL=(.1, .7, 1), drop=-.022, fpR=24, lean=6, uR=(.16, -.7, .85), ebR=92, uL=(.18, -.9, -.6), ebL=80)], 1.5, REP, dict(fwL=.05, fwR=.035, fo=4, el=(.35, 0, -1), tw=80), root='high', fast=True, camera=(1, .16, .7)); tag('3638', R, 'high-knees-running')
circ = lambda p: {f'{k}{s}': v for s, q in (('L', p + .5), ('R', p)) for k, v in dict(u=(.24, -.75 + .45 * float(np.sin(2 * np.pi * q)), .10 + .75 * float(np.cos(2 * np.pi * q))), eb=74 - 16 * float(np.sin(2 * np.pi * q))).items()}
f1 = gait(L=.10, B=.05, duty=.38, lift=.50, kick=-.36, heel=34, toe=24, lean=10, arms=44, bounce=.016, low=.012); cycle('Wheel Run', 'hf fd.6 q.9 ca.8 g.6', lambda p: {**f1(p), **circ(p)}, .72, base=GB, rig='palm'); tag('3637', R, 'high-knees-running')
