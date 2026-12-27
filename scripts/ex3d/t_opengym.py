"""Variations for openGym: a movement of the library with another grip, angle or piece of equipment.
Each line is made with the helpers of the set it comes from and carries that set's name, so it gets the same common mistakes."""
from lib import *
import numpy as np
from sets.a_squat import UP, LOW, FEET
from sets.f_bench import bar_press, db_press, skull, IN, NEU, INC
from sets.h_press import STAND, SITP, PB, SP
from sets.j_arms import curl, c, alternate, INCL, SW, SEATB, bench_seat, two_, HM, SA
from sets.k_rows import prow, UN, KN
from sets.l_pulls import pd, pullup, CHIN, PD
from sets.m_core import floor, FEET as MAT, HEAD, REP, LOWER, LEGF, SIDEARM, FL, captain, UPS, UPT
from sets.g_push import DIP, DK
from sets.e_glutes import SIT
from gear import DARK, PAD, FRAME, RUBBER, STEEL
UP_ = V(0, 1, 0)
def of(set_, n0):
    for e in ALL[n0:]: e['set'] = set_
# Where the name does not lead to the right common mistakes, those of this exercise are taken.
LIKE = {'lying-leg-raise-on-a-bench': 'lying-straight-leg-raise', 'ab-wheel-rollout': 'suspension-kneeling-rollout', 'cross-body-crunch': 'bicycle-crunches'}
def like(find):
    def of_(e):
        o = next((x for x in ALL if x['id'] == LIKE.get(e['id'])), None)
        return find({**e, 'id': o['id'], 'set': o['set']} if o else e)
    return of_
import mistakes
mistakes.of = like(mistakes.of)
def group(set_):
    def run(f): n = len(ALL); f(); of(set_, n); return f
    return run

@group('a_squat')
def _():
    ex('Wide Stance Barbell Squat', 'q ad.9 g.95 h.35 lb.4', [UP, dict(drop=.235, lean=32)], 4.0, LOWER, {**dict(fw=.16, fo=32, kn=(.62, 0, 1)), **back_bar()}, prop='bar-heavy', arm='bar', barf='back', load=.7)
    ex('Narrow Stance Barbell Squat', 'q g.85 ad.6 lb.4 h.3', [UP, dict(drop=.225, lean=40)], 4.0, LOWER, {**dict(fw=.058, fo=8, kn=(.12, 0, 1)), **back_bar()}, prop='bar-heavy', arm='bar', barf='back', load=.7)

@group('f_bench')
def _():
    bar_press('Close-Grip Barbell Incline Bench Press', 'tr ch.8 fd.8', 30, gw=.115, low=-.13, el=(.45, -1, -.4))
    bar_press('Reverse-Grip Barbell Incline Bench Press', 'ch.9 fd.8 tr.7 bi.3', 30, gw=.150, low=-.14, el=(.08, -1, -.45), th=(1, 0, 0))
    db_press('Neutral-Grip Dumbbell Incline Bench Press', 'ch.9 fd.8 tr.7', 30, th=NEU, low=(.12, -.17, .11), el=(.4, -1, -.55))
    skull('EZ Bar Incline Skullcrusher', 158, 'ez', 30); skull('EZ Bar Decline Skullcrusher', 158, 'ez', -18)

@group('j_arms')
def _():
    U = (.03, -1, .06), (.03, -1, .14)
    curl('EZ Bar Curl', keys=c(*U, (0, 0, -1), (0, 0, -1), tw=(14, 14)), prop='ez')
    curl('Dumbbell Reverse Curl', 'fa bi.7', c(tw=(172, 172), eb=(9, 120)), **two_)
    curl('Seated Dumbbell Hammer Curl', HM, c((.16, -1, .0), (.12, -1, .12), tw=(88, 88)), base=SEATB, root='fix', gear=bench_seat, **two_)
    curl('Alternating Dumbbell Incline Curl', keys=alternate(*c((.16, -1, -.06), (.14, -1, .06), tw=(50, 4))), base=INCL, root='fix', gear=lambda g: g.bench(False), camera=(1, .26, .6), sec=5.2, times=ALT, **two_)
    ex('Dumbbell Standing Overhead Tricep Extension', 'tr', [dict(h=(-.135, .22, -.25)), dict(h=(-.135, .46, -.25)), dict(h=(-.135, .62, .0)), dict(h=(-.135, .46, -.25))], 3.2, [0, .24, .5, .76], {**SW, 'lean': -2, 'th': (-1, 0, 0), 'el': (.45, .5, 1)}, flow=True, prop='goblet-dumbbell', arm='ik', rig='overhead', camera=(1, .24, .7))

@group('h_press')
def _():
    old = next(e for e in ALL if e['name'] == 'Arnold Press')['spec']
    ex('Seated Arnold Press', SP, old['keys'], 3.8, old['times'], SITP, prop='dumbbell', held='LR', flow=old['flow'], rig='overhead', gear=PB, **{**old['modes'], 'root': 'fix'})

@group('k_rows')
def _(): prow('Reverse-Grip Dumbbell Incline Row', 'la ub.9 bi.8 rd.4', th=UN, el=(.12, -.1, -1), top=(.03, -.30, .0))

@group('l_pulls')
def _():
    pd('Underhand Lat Pulldown', 'la bi.8 ub.7 fa.4', gw=.165, th=UN, el=(.25, -1, .4), b=(-.05, .17))
    pullup('Close-Grip Chin-Up', 'la bi.9 ub.7 fa.5 ch.2', **{**CHIN, 'gw': .062})

@group('g_push')
def _(): ex('Triceps Dip', 'tr ch.7 fd.6', [dict(hip=(0, 1.295, .0), lean=1), dict(hip=(0, 1.045, -.03), lean=7, hf=2, nod=0)], 3.2, LOWER, {**DIP, 'el': (.15, .1, -1)}, **DK)

def bench_leg(g): g.flat_bench(1.22, .18, ('chest', 'pelvis'), .30)
def wheel(g):
    g.mat(-1.5, .5); a = lambda i: g.mid(i); g.move(0, .20, .20, DARK, lambda i: a(i) - X * .025, lambda i: a(i) + X * .025); g.rod(lambda i: g.grip('L', i) + X * .06, lambda i: g.grip('R', i) - X * .06, .014, RUBBER)
@group('m_core')
def _():
    ex("Captain's Chair Straight Leg Raise", 'co hf.9 q.4', [dict(hf=-1, kb=6), dict(hf=96, kb=6, bend=8, lean=-3)], 3.2, REP, {'hip': (0, 1.12, 0), 'u': (.30, -1, .04), 'el': (.10, 0, -1), 'eb': 90, 'tw': 90, 'ha': 2, 'ap': 24, 'sh': (0, .035, 0)}, root='fix', leg='fk', rig='grip', gear=captain, camera=(.9, .16, .9))
    X_ = dict(lean=-84, bend=36, twist=22, nod=12)
    floor('Cross-Body Crunch', 'ob co.9 hf.4', [dict(hf=137, kb=94, ap=43), dict(hfL=172, kbL=112, apL=12, hfR=137, kbR=94, apR=43, lean=-85, bend=36, twist=24, nod=12), dict(hfR=172, kbR=112, apR=12, hfL=137, kbL=94, apL=43, lean=-85, bend=36, twist=-24, nod=12)], 5.2, ALT, {'ha': 2, **HEAD}, **LEGF)
    floor('Lying Leg Raise on a Bench', 'co hf.8', [dict(hf=96), dict(hf=172)], 3.6, LOWER, dict(kb=6, ha=1, ap=10, hip=(0, .50, -.55), h=(.165, .46, -.42), th=(0, 0, 1), el=(1, .3, -.4)), gear=bench_leg, **{**LEGF, 'arm': 'ik', 'hand': 'w', 'root': 'fix', 'rig': 'grip'})
    ex('Ab Wheel Rollout', 'co la.6 tr.4 fd.4 ob.4', [dict(lean=64, hf=0, kb=92, h=(.085, .10, .60)), dict(lean=76, hf=-58, kb=34, h=(.085, .10, 1.31))], 3.8, REP, {**KN, 'th': (-1, 0, 0), 'el': (.5, 0, -1), 'nod': -6, 'pin': (0, .056, 0)}, root='pin', at='knees', arm='ik', hand='w', leg='fk', lf='w', rig='grip', gear=wheel, camera=(1, .22, .5))
