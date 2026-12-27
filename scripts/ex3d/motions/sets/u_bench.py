"""openGym: everything on a bench, a ball or the floor: presses, flies, pullovers and extensions."""
from opengym import *
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP
from sets.a_squat import smith, UP_, SIDES_
from sets.f_bench import bar_press, smith_press, db_press, fly, FLY, cables, skull, on_floor, FM, IN, NEU, PRESS, CH, INC, PO, SM
from sets.f_bench import lying, LIE
REV = (1, 0, 0); S = 'f_bench'; DEC = 'ch tr.6 fd.4'
# --- the ball stands under the shoulders, the hips are held up
def BALLB(a=0): return {**(dict(lean=-79, hip=(0, .47, -.38), nod=16) if a == 0 else dict(lean=-52, hip=(0, .40, -.36), nod=14)), 'fz': .06 if a == 0 else .10, 'fw': .115, 'fo': 14}
def ball_back(g): c = g.skin(('chest',)); ball_low(g, ('chest', 'pelvis'), .30, z=c[:, 2].mean() + .02, press=.035)
# --- bar
def bp(app, like, *a, **kw): bar_press(*a, **kw); tag(app, S, like)
bp('0045', 'barbell-bench-press', 'Barbell Guillotine Bench Press', 'ch fd.7 tr.5', gw=.25, low=.035, top=(.02, .62), el=(1, .05, -.45))
def pins(g): g.bench(True); b = g.bars[0]; [g.beam([s * .54, b[1] - .02, b[2] - .32], [s * .54, b[1] - .02, b[2] + .30], .035) for s in (-1, 1)]
bp('1751', 'barbell-close-grip-bench-press', 'Barbell Close-Grip Pin Press', 'tr ch.8 fd.5', gw=.135, keys=[dict(bar=(-.17, .10), el=(.45, -1, -.4)), dict(bar=(-.03, .62), el=(1, -.6, -.2))], gear=pins); ALL[-1]['spec']['times'] = rep(REP)
bp('2432', 'barbell-close-grip-bench-press', 'EZ Bar Close-Grip Bench Press', 'tr ch.7 fd.5', gw=.085, low=-.19, el=(.45, -1, -.4), prop='ez')
bp('1258', 'reverse-grip-barbell-bench-press', 'Wide Reverse-Grip Barbell Bench Press', 'ch.9 tr.6 fd.7', gw=.235, low=-.19, el=(.45, -1, -.25), th=REV)
def shoulder(y0): return [dict(bar=(y0, .600), sh=(0, 0, -.022), el=(1, -.6, -.2)), dict(bar=(y0, .665), sh=(-.010, 0, .046), el=(1, -.6, -.2))]
bp('0050', 'push-up-plus', 'Barbell Incline Shoulder Raise', 'fd.8 ch.7 ub.4', 30, keys=shoulder(-.03)); ALL[-1]['spec']['times'] = rep(REP)
bp('1256', 'reverse-grip-barbell-bench-press', 'Reverse-Grip Decline Barbell Bench Press', 'ch.9 tr.7 fd.5', -18, gw=.150, low=-.21, el=(.08, -1, -.25), th=REV)
bp('0036', 'wide-grip-barbell-bench-press', 'Wide-Grip Decline Barbell Bench Press', 'ch fd.4 tr.4', -18, gw=.272, low=-.15, el=(1, -.3, -.5))
def sp(app, like, *a, **kw): keys = kw.pop('keys', None); smith_press(*a, **kw); e = tag(app, S, like); keys and e['spec'].update(keys=keys)
def srev(a, y, gw=.150): return dict(y=y, gw=gw, keys=[dict(bar=(y, .60), el=(.3, -1, -.2), th=REV), dict(bar=(y, .0), el=(.08, -1, -.25), th=REV)])
sp('1308', 'wide-grip-barbell-bench-press', 'Smith Machine Wide-Grip Bench Press', 'ch fd.6 tr.4', gw=.272, y=-.11); sp('0764', 'reverse-grip-barbell-bench-press', 'Smith Machine Reverse-Grip Bench Press', 'ch.9 tr.7 fd.7', **srev(0, -.18))
sp('0758', 'reverse-grip-barbell-bench-press', 'Smith Machine Incline Reverse-Grip Press', 'ch.9 fd.8 tr.7', 30, **srev(30, -.13))
sp('0759', 'push-up-plus', 'Smith Machine Incline Shoulder Raise', 'fd.8 ch.7 ub.4', 30, y=-.04, keys=shoulder(-.04)); ALL[-1]['spec']['times'] = rep(REP)
sp('1626', 'reverse-grip-barbell-bench-press', 'Smith Machine Reverse Decline Close-Grip Bench Press', 'tr ch.8 fd.5', -18, **srev(-18, -.19, .105)); sp('0754', 'reverse-grip-barbell-bench-press', 'Smith Machine Decline Reverse-Grip Press', 'ch tr.7 fd.4', -18, **srev(-18, -.19))
sp('1309', 'wide-grip-barbell-bench-press', 'Smith Machine Wide-Grip Decline Bench Press', 'ch fd.4 tr.4', -18, gw=.272, y=-.13); sp('1625', 'smith-machine-close-grip-bench-press', 'Smith Machine Decline Close-Grip Bench Press', 'tr ch.8 fd.4', -18, gw=.115, y=-.17)
bp('0450', 'jm-press', 'EZ Bar JM Bench Press', 'tr ch.5 fd.4', gw=.085, prop='ez', keys=[dict(bar=(-.06, .62), el=(.3, -1, .2)), dict(bar=(.03, .17), el=(.35, -1, .5))])
# --- dumbbells: grip, slope, one arm, ball
G3 = {IN: ((.235, -.12, .11), (.8, -.6, -.6)), NEU: ((.10, -.20, .10), (.35, -1, -.6)), REV: ((.12, -.21, .10), (.10, -1, -.35))}
RESTR = {'uR': (.55, -1, .25), 'elR': (1, 0, -.4), 'ebR': 100, 'twR': 100}
def one(keys): return [{k + ('L' if k in PAIR else ''): v for k, v in q.items()} for q in keys]
def dbp(app, name, m, a=0, th=IN, arm='two', ball=False, low=None, top=(.02, -.02, .64), el=None, like=None, prop='dumbbell', floor=None, gear=None, **kw):
    lo, e_ = G3[th]; lo = low or (lo[0], lo[1] + (.03 if a > 0 else 0), lo[2]); e_ = el or e_; K = [dict(h=top, el=(1, -.6, -.2)), dict(h=lo, el=e_)]; base = {'th': th, **(BALLB(a) if ball else {}), **(floor or {})}; mode = {}; held = 'LR'; sec = 3.4
    if arm == 'one': K = one(K); held = 'L'; base.update(RESTR, thL=th); base.pop('th'); mode = dict(armR='fk')
    db_press(name, m + (' co.4' if ball or arm == 'one' else ''), a, th, keys=K, held=held if prop else None, prop=prop, floor=base, gear=gear or (ball_back if ball else None), sec=sec, **{**mode, **kw}); e = tag(app, S, like or ('dumbbell-incline-bench-press' if a > 0 else 'dumbbell-decline-bench-press' if a < 0 else 'neutral-grip-dumbbell-bench-press' if th == NEU else 'dumbbell-bench-press'))
    if arm == 'one': e['spec']['base'].pop('th', 0)
    if arm == 'alt': k0, k1 = K; e['spec'].update(keys=alternating([k0, k1]), times=ALT); e['seconds'] = 5.2
    return e
CHN = 'ch tr.8 fd.6'
dbp('1624', 'Reverse-Grip Dumbbell Bench Press', 'ch.9 tr.7 fd.7', th=REV, like='reverse-grip-barbell-bench-press'); dbp('1293', 'Dumbbell Press on Exercise Ball', CH, ball=True)
dbp('1743', 'Dumbbell Twisting Bench Press', CH); ALL[-1]['spec']['keys'] = [dict(h=(.02, -.02, .64), el=(1, -.6, -.2), th=IN), dict(h=(.13, -.18, .10), el=(.4, -1, -.6), th=NEU)]
dbp('3545', 'Dumbbell Incline Alternating Press', INC, 30, arm='alt'); dbp('1281 1289', 'Dumbbell Incline One-Arm Press', INC, 30, arm='one'); dbp('1282', 'Dumbbell Incline One-Arm Press on Exercise Ball', INC, 30, arm='one', ball=True); dbp('1283', 'Dumbbell Incline Press on Exercise Ball', INC, 30, ball=True)
dbp('0328', 'Dumbbell Incline Shoulder Raise', 'fd.8 ch.7 ub.4', 30, like='push-up-plus'); ALL[-1]['spec'].update(keys=[dict(h=(.03, -.02, .60), sh=(0, 0, -.022), el=(1, -.6, -.2)), dict(h=(.03, -.02, .62), sh=(-.010, 0, .046), el=(1, -.6, -.2))], times=rep(REP))
dbp('1618', 'Dumbbell Incline Hammer Press on Exercise Ball', INC, 30, NEU, ball=True); dbp('1619', 'Dumbbell Incline One-Arm Hammer Press', INC, 30, NEU, 'one'); dbp('1620', 'Dumbbell Incline One-Arm Hammer Press on Exercise Ball', INC, 30, NEU, 'one', True)
dbp('0303', 'Dumbbell Decline Hammer Press', DEC, -18, NEU); dbp('1287', 'Dumbbell One-Arm Decline Chest Press', DEC, -18, arm='one'); dbp('1617', 'Dumbbell Decline One-Arm Hammer Press', DEC, -18, NEU, 'one')
dbp('1731', 'Dumbbell Elbows-In Press', 'tr ch.8 fd.5', th=NEU, low=(.035, -.24, .11), top=(.0, -.04, .64), el=(.05, -1, -.5)); dbp('0296', 'Dumbbell Close-Grip Press', 'ch tr.8 fd.5', th=NEU, low=(-.09, -.15, .22), top=(-.09, -.04, .62), el=(.6, -1, -.4))
dbp('0342', 'Dumbbell One-Arm Neutral-Grip Press', CHN, th=NEU, arm='one'); dbp('1290', 'Dumbbell One-Arm Press on Exercise Ball', CH, arm='one', ball=True); dbp('1622', 'Dumbbell One-Arm Reverse-Grip Press', 'ch.9 tr.7 fd.7', th=REV, arm='one', like='reverse-grip-barbell-bench-press'); dbp('1621', 'Dumbbell One-Arm Hammer Press on Exercise Ball', CHN, th=NEU, arm='one', ball=True)
FLAT_L = {**on_floor(), 'hip': (0, .172, -.30), 'fz': .60, 'fw': .10, 'fp': -78, 'kn': (.1, 1, 0)}; KF = dict(prop='kettlebell-rack', low=(.20, -.12, .245), el=(.75, -.65, -.3), like='kettlebell-floor-press')
dbp('0519', 'Kettlebell Alternating Floor Press', 'tr ch.9 fd.5', arm='alt', floor={**FLAT_L, 'th': (-.8, .6, 0)}, gear=lambda g: g.mat(-1.15, .75), **KF)
dbp('1298', 'Kettlebell One-Arm Floor Press', 'tr ch.9 fd.5', arm='one', floor={**on_floor(), 'thL': (-.8, .6, 0), 'uR': (.85, -.55, -.12), 'elR': (0, -1, 0), 'ebR': 8, 'twR': 160}, gear=FM, **KF)
dbp('0531', 'Kettlebell Extended-Range One-Arm Floor Press', 'ch tr.8 fd.6 ob.5', arm='one', floor={**on_floor(), 'thL': (-.8, .6, 0), 'uR': (.85, -.55, -.12), 'elR': (0, -1, 0), 'ebR': 8, 'twR': 160, 'fpL': 20, 'hip': (0, .200, -.40)}, gear=FM, **KF); ALL[-1]['spec']['keys'][0].update(twist=-24, pturn=-10, sh=(0, 0, .02))
# --- flies
def fl(app, name, a=0, ball=False, arm='two', keys=FLY, cab=False, **kw):
    b = BALLB(a) if ball else {}; m = 'ch fd.5 bi.25' + (' co.4' if ball or arm == 'one' else ''); K = [dict(k) for k in keys]; y = kw.pop('y', .22)
    if arm == 'one': K = one(K); b = {**b, **RESTR}
    side = 'L' if arm == 'one' else 'LR'
    def cg(g):
        ball_back(g) if ball else g.bench(False)
        for s, k in SIDES_:
            if k in side: p = g.side_tower(s * 1.10, y, g.at('shoulderR')[2]); g.cable(p, g.d_handle(k, p))
    d = dict(prop=None, held=None, rig='grip', gear=cg) if cab else dict(held='L') if arm == 'one' else {}
    if ball and not cab: d['gear'] = ball_back
    fly(name, m, a, K, **{**d, **kw}); e = tag(app, S, 'dumbbell-chest-fly' if not cab else 'cable-bench-chest-fly'); e['spec']['base'].update(b)
fl('1277', 'Dumbbell Fly on Exercise Ball', ball=True); fl('1285', 'Dumbbell One-Arm Fly', arm='one'); fl('1286 1288', 'Dumbbell One-Arm Fly on Exercise Ball', arm='one', ball=True)
fl('1292', 'Dumbbell One-Leg Fly on Exercise Ball', ball=True); ALL[-1]['spec']['base'].update(hfL=92, kbL=6, haL=4, fwR=.06); ALL[-1]['spec']['modes'].update(legL='fk', lf='w')
fl('1278', 'Dumbbell Incline Fly on Exercise Ball', 30, ball=True); fl('1279', 'Dumbbell Incline One-Arm Fly', 30, arm='one'); fl('1280', 'Dumbbell Incline One-Arm Fly on Exercise Ball', 30, arm='one', ball=True)
fl('3234', 'Dumbbell Lyght Fly', 30, keys=[dict(u=(.62, -1, .05), el=(.2, 0, -1), eb=22, tw=4), dict(u=(-.02, .10, 1), el=(1, -.3, 0), eb=22, tw=4)]); ALL[-1]['spec']['times'] = rep(REP)
fl('1276', 'Dumbbell One-Arm Decline Fly', -18, arm='one'); fl('0307', 'Dumbbell Decline Twist Fly', -18, keys=[dict(u=(.03, -.05, 1), el=(1, -.15, 0), eb=16, tw=170), FLY[1]])
fl('0158', 'Cable Decline Fly', -18, cab=True); fl('0171', 'Cable Incline Fly', 30, cab=True); fl('0170', 'Cable Incline Fly on Stability Ball', 30, True, cab=True); fl('1262', 'Cable One-Arm Decline Chest Fly', -18, arm='one', cab=True); fl('1263', 'Cable One-Arm Fly on Exercise Ball', 0, True, 'one', cab=True); fl('1264', 'Cable One-Arm Incline Fly on Exercise Ball', 30, True, 'one', cab=True)
# --- cable and band presses
def band_under(g):
    c = g.bench(False); z = g.at('shoulderR')[2] + .02
    for s, k in SIDES_: g.handle(k); g.stretch(V(s * .16, c[1] - .09, z), lambda i, k=k: g.grip(k, i), .03)
    g.stretch(V(-.16, c[1] - .09, z), V(.16, c[1] - .09, z), .03)
dbp('1254', 'Band Bench Press', CH, prop=None, gear=band_under, rig='grip')
def cab_press(side='LR', ball=False, y=.22):
    def g_(g):
        ball_back(g) if ball else g.bench(False)
        for s, k in SIDES_:
            if k in side: p = g.side_tower(s * 1.10, y, g.at('shoulderR')[2]); g.cable(p, g.d_handle(k, p))
    return g_
CP = dict(prop=None, rig='grip')
dbp('1268', 'Cable Press on Exercise Ball', CH, ball=True, gear=cab_press(ball=True), **CP); dbp('1267', 'Cable One-Arm Press on Exercise Ball', CH, ball=True, arm='one', gear=cab_press('L', True), **CP); dbp('1265', 'Cable One-Arm Incline Press', INC, 30, arm='one', gear=cab_press('L'), **CP)
dbp('1266', 'Cable One-Arm Incline Press on Exercise Ball', INC, 30, arm='one', ball=True, gear=cab_press('L', True), **CP); dbp('1260', 'Cable Decline One-Arm Press', DEC, -18, arm='one', gear=cab_press('L'), **CP)
# --- pullovers
def po(app, name, keys, a=0, prop='bar-light', like='barbell-pullover', m='ch la.6 tr.4', times=PRESS, sec=3.8, base={}, gear=None, held=None, **kw): ex(name, m, keys, sec, times, {**lying(a), 'th': (-1, 0, 0), 'el': (1, .2, -.2), **base}, prop=prop, held=held, gear=gear or (lambda g: g.bench(False)), **{**LIE(a), 'arm': 'ik', **kw}); tag(app, S, like)
def pk(x, bent=False): return [dict(h=(x, .02, .62)), dict(h=(x, .62, -.02))] if not bent else [dict(h=(x, -.14, .16), el=(.45, -1, .1)), dict(h=(x, .20, .36), el=(.35, -.1, 1)), dict(h=(x, .44, -.16), el=(.35, .5, 1))]
B3 = [(0, 0), (.05, 0), (.27, 1), (.48, 2), (.53, 2), (.74, 1), (.94, 0), (1, 0)]
po('1255 0073', 'Barbell Decline Pullover', pk(-.10), -18); po('0022', 'Barbell Pullover to Press', [dict(h=(-.06, .02, .62)), dict(h=(-.06, -.17, .11), el=(.5, -1, -.4)), dict(h=(-.06, .20, .34), el=(.4, -.1, 1)), dict(h=(-.06, .46, -.14), el=(.4, .5, 1))], m='ch la.6 tr.8 fd.5', times=[(0, 0), (.04, 0), (.22, 1), (.37, 2), (.50, 3), (.54, 3), (.67, 2), (.80, 1), (.97, 0), (1, 0)], sec=6.0)
po('1316', 'Barbell Bent-Arm Pullover', pk(-.09, True), times=B3); po('0034', 'Barbell Decline Bent-Arm Pullover', pk(-.09, True), -18, times=B3); po('0037', 'Barbell Decline Wide-Grip Pullover', pk(.05), -18); po('3010', 'EZ Bar Bent-Arm Pullover', pk(-.12, True), prop='ez', times=B3)
def rope_po(g): g.bench(False); p = g.tower(g.mid(int(len(g.W) * .49))[2] - .75, .55, back=-1); g.cable(p, g.rope(p))
po('0184', 'Cable Rope Lying Pullover', [dict(h=(-.13, .60, .02)), dict(h=(-.13, .0, .62))], prop=None, rig='grip', gear=rope_po, times=REP, m='la ch.7 tr.5', base=dict(th=(0, .1, 1)))
PD = dict(prop='cup-dumbbell', held='R', like='dumbbell-pullover')
po('1284 1295', 'Dumbbell Pullover on Exercise Ball', pk(-.118), base=BALLB(), gear=ball_back, m='ch la.6 tr.4 co.4', **PD)
po('1294', 'Dumbbell Pullover Hip Extension on Exercise Ball', [dict(h=(-.118, .02, .62)), dict(h=(-.118, .60, -.04), hip=(0, .36, -.36), lean=-68)], base=BALLB(), gear=ball_back, m='ch la.6 g.7 h.4 tr.4', **PD)
ex('Dumbbell One-Arm Pullover on Exercise Ball', 'ch la.6 tr.4 co.4', one([dict(h=(-.02, .02, .62)), dict(h=(-.02, .60, -.04))]), 3.8, PRESS, {**lying(0), **BALLB(), 'thL': (-1, 0, 0), 'elL': (1, .2, -.2), **RESTR}, prop='dumbbell', held='L', armL='ik', gear=ball_back, **LIE()); tag('1291', S, 'dumbbell-pullover')
ex('Dumbbell Straight-Arm Pullover', 'ch la.6 tr.4', [dict(h=(.02, .02, .62)), dict(h=(.02, .62, -.02))], 3.8, PRESS, {**lying(0), 'th': (-1, 0, 0), 'el': (1, .2, -.2)}, prop='dumbbell', held='LR', arm='ik', gear=lambda g: g.bench(False), **LIE()); tag('0433', S, 'dumbbell-pullover')
# --- extensions
def sk(app, like, *a, base=None, keys=None, times=None, sec=None, gear=None, m='tr', **kw):
    skull(*a, **kw); e = tag(app, S, like); s = e['spec']; s['base'].update(base or {}); e['muscles'] = muscles(m)
    if keys: s['keys'] = keys
    if times: s['times'] = times
    if sec: e['seconds'] = sec
    if gear: e['gear'] = gear
    return e
BS, DS, ES = 'barbell-skullcrusher', 'dumbbell-skullcrusher', 'ez-bar-skullcrusher'; NAR = (-.13, .20, 1); HEADB = (.02, .55, 1)
sk('0035', BS, 'Barbell Decline Close-Grip Skullcrusher', 172, 'bar-light', -18, u=NAR); sk('0056', BS, 'Barbell Lying Close-Grip Triceps Extension', 172, 'bar-light', u=NAR); sk('1720', BS, 'Barbell Lying Back-of-the-Head Triceps Extension', 172, 'bar-light', u=HEADB, eb=112)
sk('1721', BS, 'Barbell Reverse-Grip Skullcrusher', 6, 'bar-light'); sk('1748', ES, 'EZ Bar Lying Close-Grip Triceps Extension Behind the Head', 158, 'ez', u=(-.10, .55, 1), eb=112)
sk('1752', BS, 'Smith Machine Incline Triceps Extension', 172, 'bar-heavy', 30, gear=SM)
FL_ = {**on_floor()}
def floor_cable(rope):
    def g_(g):
        g.mat(-1.15, .30); p = g.tower(g.mid(int(len(g.W) * .49))[2] - .85, .30, back=-1)
        if rope: g.cable(p, g.rope(p))
        else: g.bar(.10); g.cable(p, lambda i: g.mid(i))
    return g_
sk('0186', BS, 'Cable Lying Triceps Extension on the Floor', 172, None, base=FL_, gear=floor_cable(False), rig='grip', u=(-.02, .30, 1)); sk('1726', BS, 'Cable Rope Lying-on-Floor Triceps Extension', 90, None, base=FL_, gear=floor_cable(True), rig='grip', u=(-.10, .30, 1))
for i in (-1, -2): ALL[i]['spec'].update(keys=ALL[i]['spec']['keys'][::-1], times=rep(REP))
sk('0338', DS, 'Dumbbell Lying Elbow Press', 90, 'dumbbell', held='LR', u=(.0, -.30, 1), eb=120); sk('0330', DS, 'Dumbbell Incline Triceps Extension', 90, 'dumbbell', 30, held='LR', eb=112); sk('0373', DS, 'Dumbbell Pronated-Grip Triceps Extension', 172, 'dumbbell', held='LR', eb=108)
sk('1746', DS, 'Exercise Ball Supine Triceps Extension', 90, 'dumbbell', held='LR', eb=110, base=BALLB(), gear=ball_back, m='tr co.4')
sk('1729', DS, 'Dumbbell Lying Alternating Extension', 90, 'dumbbell', held='LR', keys=[dict(eb=8), dict(ebR=112, ebL=8), dict(ebL=112, ebR=8)], times=ALT, sec=5.2)
def sk1(app, name, tw, u=(.0, .20, 1), el=(.10, -1, .1), eb=110, ball=False): sk(app, DS, name, tw, 'dumbbell', held='L', keys=[dict(ebL=8), dict(ebL=eb)], base={**(BALLB() if ball else {}), 'uL': u, 'elL': el, 'twL': tw, **RESTR}, gear=ball_back if ball else None, m='tr co.4' if ball else 'tr'); [ALL[-1]['spec']['base'].pop(k, 0) for k in ('u', 'el', 'tw')]
sk1('1736', 'Dumbbell One-Arm French Press on Exercise Ball', 90, ball=True); sk1('0337', 'Dumbbell Lying One-Arm Extension Across the Face', 90, (-.05, .10, 1), (1, -.45, .1), 116); sk1('0344', 'Dumbbell Lying One-Arm Pronated Triceps Extension', 172); sk1('0346', 'Dumbbell Lying One-Arm Supinated Triceps Extension', 6)
ex('Dumbbell Lying Single Extension', 'tr', [dict(h=(-.135, .10, .60)), dict(h=(-.135, .36, .30)), dict(h=(-.135, .34, .06))], 3.4, B3, {**lying(0), 'th': (-1, 0, 0), 'el': (.35, .1, 1)}, prop='goblet-dumbbell', arm='ik', gear=lambda g: g.bench(False), **LIE()); tag('1735', S, DS)
