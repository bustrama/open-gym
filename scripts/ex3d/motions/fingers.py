"""Hands with fingers that move: python3 motions/fingers.py
Makes the bodies body-palm-fingers-male and -female from the open hand. Every finger has three joints and the thumb two.
curl(rig, r) gives, for a bar of radius r that rolls from the fingertips (0) into the fist (1), where the bar and the joints are."""
import numpy as np
from rig import Rig, ROOT

# Right hand, in the axes of the hand: thumb towards +x, fingers along +y, palm towards -z. Metres.
# For every finger the knuckle (x, y), the other two joints and the tip (y), and x at the tip.
FINGERS = dict(
    male=dict(I=(.030, .047, .085, .107, .135, .027), M=(.007, .052, .094, .1255, .152, -.008), R=(-.019, .048, .088, .1135, .138, -.036), P=(-.041, .040, .071, .0925, .111, -.057)),
    female=dict(I=(.028, .041, .075, .098, .116, .030), M=(.009, .045, .083, .110, .131, .007), R=(-.012, .042, .077, .103, .123, -.0175), P=(-.031, .035, .060, .078, .093, -.037)))
THUMB = dict(male=((.036, .008, -.030), (.066, .046, -.050)), female=((.029, .006, -.026), (.055, .040, -.043)))
ORDER = 'IMRP'; NAMES = [f + str(i) for f in ORDER for i in (1, 2, 3)] + ['T1', 'T2']
def joint(name, k): return f'gripFingers{name}{k}'
def smooth(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
def turn(a, t):
    a = np.asarray(a, float); a = a / np.linalg.norm(a); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K

def hand(r, k):
    """The skin of one hand in its own axes, the left one mirrored: which vertices, where."""
    j = r.joints.index('grip' + k); m = (r.bones == j) & (r.bind[:, 3] > .5); q = r.bind[m, :3] / r.bind[m, 3:]
    if k == 'L': q[:, 0] *= -1
    return r.owner[m], q

def column(f, y): return f[0] + (f[5] - f[0]) * (y - f[1]) / (f[4] - f[1])

class Hand:
    """Joints of the open hand and the share every joint has in the skin."""
    def __init__(self, r, k='R'):
        self.r, self.sex = r, r.sex; self.own, self.q = own, q = hand(r, k); x, y, z = q.T; F = FINGERS[r.sex]; s = 1 if r.sex == 'male' else .87
        thumb = (x > np.interp(y, np.array([-.06, .0, .03, .05, .09]) * s, np.array([.052, .034, .044, .050, .052]) * s)) & (y < .10 * s)
        nearest = np.argmin([abs(x - column(F[f], y)) for f in ORDER], 0); self.at, W = {}, np.zeros((len(q), len(NAMES) + 1))
        for i, f in enumerate(ORDER):
            mine = (nearest == i) & ~thumb; c = []
            for j, yy in enumerate(F[f][1:4]):
                near = mine & (abs(y - yy) < .006); zz = (z[near].max() + z[near].min()) / 2 if j else z[near].max() - .011 * s
                c.append(np.array([column(F[f], yy), yy, zz]))
            tip = q[mine & (y > F[f][4] - .006)].mean(0); c.append(tip); share = np.ones(mine.sum())
            for j in range(3):
                d = c[j + 1] - c[j]; d /= np.linalg.norm(d); a = (.009, .0055, .0045)[j] * s; w = smooth(((q[mine] - c[j]) @ d + a) / (2 * a)); share = share * w
                W[mine, 3 * i + j] = share; self.at[f + str(j + 1)] = (c[j], np.cross(d, [0, 0, -1]) / np.linalg.norm(np.cross(d, [0, 0, -1])))
            self.at[f + 'tip'] = tip
        a, b = (np.array(v) for v in THUMB[r.sex]); tip = q[thumb][np.argmax(q[thumb] @ np.array([.5, .85, 0]))]; self.at['Ttip'] = tip
        for j, (p, n) in enumerate(((a, b), (b, tip))):
            d = (n - p) / np.linalg.norm(n - p); u = (.012, .007)[j] * s; w = smooth(((q - p) @ d + u) / (2 * u)) * thumb; W[:, 12 + j] = w if not j else np.minimum(w, W[:, 12]); self.at[f'T{j + 1}'] = (p, d)
        # From "this joint or a later one" to the share of each joint alone.
        for j in range(12): W[:, j] -= W[:, j + 1] if j % 3 < 2 else 0
        W[:, 12] -= W[:, 13]; W[:, -1] = 1 - W[:, :-1].sum(1)
        idx = -np.ones(len(r.rest), int); idx[own] = np.arange(len(own)); t = idx[r.tri]; t = t[(t >= 0).all(1)]; self.tri = t if k == 'R' else t[:, ::-1]
        e = np.unique(np.sort(np.concatenate([t[:, :2], t[:, 1:], t[:, [2, 0]]]), 1), axis=0); n = np.maximum(np.bincount(e.ravel(), minlength=len(q)), 1)[:, None]
        for _ in range(6): S = np.zeros_like(W); np.add.at(S, e[:, 0], W[e[:, 1]]); np.add.at(S, e[:, 1], W[e[:, 0]]); W = .5 * W + .5 * S / n
        W[W < .004] = 0; self.W = W / W.sum(1, keepdims=True)
        self.part = np.where(W.max(1) > .8, W.argmax(1), -1)

    def matrices(self, angles, thumb=(0, 0, 0), close=0.):
        """angles[f]: bend of the three joints in degrees, on top of the open hand. Gives (14, 3, 4) in the axes of the hand."""
        out = np.zeros((len(NAMES), 3, 4))
        for i, f in enumerate(ORDER):
            R, t = np.eye(3), np.zeros(3)
            for j in range(3):
                c, axis = self.at[f + str(j + 1)]; Q = turn(axis, np.radians(angles[f][j]))
                if not j: d = self.at[f + '2'][0] - c; Q = Q @ turn([0, 0, 1], close * np.arctan2(d[0], d[1]))      # the fingers close next to each other
                t = R @ (c - Q @ c) + t; R = R @ Q; out[3 * i + j, :, :3], out[3 * i + j, :, 3] = R, t
        (a, d), (b, e) = self.at['T1'], self.at['T2']; across, bend, tip = np.radians(thumb)
        n = np.cross(d, [0, 0, -1]); n /= np.linalg.norm(n); Q = turn([0, 1, 0], across) @ turn(n, bend); out[12, :, :3], out[12, :, 3] = Q, a - Q @ a
        m = np.cross(e, [-.6, 0, -.8]); m /= np.linalg.norm(m); T = turn(m, tip); t = b - T @ b; out[13, :, :3], out[13, :, 3] = Q @ T, Q @ t + out[12, :, 3]
        return out

    def skin(self, M, pick=None):
        q, W = (self.q, self.W) if pick is None else (self.q[pick], self.W[pick]); out = q * W[:, -1:]
        for j in range(len(M)): out = out + W[:, j:j + 1] * (q @ M[j, :, :3].T + M[j, :, 3])
        return out

class Curl:
    """A bar of radius r that rolls from the fingertips (0) into the fist (1), and the bend of the fingers around it."""
    STEPS = np.linspace(0, 1, 13)
    def __init__(self, h, r=.0145):
        self.h, self.r = h, r; s = 1 if h.sex == 'male' else .87; q = h.q; rest = h.part == -1
        palm = np.nonzero(((h.part == 14) | rest) & (q[:, 1] > .0) & (q[:, 1] < .070 * s) & (abs(q[:, 0]) < .030 * s) & (h.W[:, 12:14].sum(1) < .05))[0]; flat = q[palm]
        def lift(y, z):      # as deep in the palm as the skin lets it
            v = flat[(abs(flat[:, 1] - y) < r)]; return min(z, (v[:, 2] - np.sqrt(np.maximum(0, (r - .002) ** 2 - (v[:, 1] - y) ** 2))).min())
        a, b = np.array([.104, -.046]) * s, np.array([.034, -.020]) * s; b[1] = lift(b[0], b[1]); m = np.array([.078, -.062]) * s; t = self.STEPS[:, None]
        self.bar = (1 - t) ** 2 * a + 2 * t * (1 - t) * m + t ** 2 * b; self.angles = np.zeros((len(t), 4, 3))
        x = np.tile([45., 60., 40.], (4, 1)); fat = np.array([.0100, .0090, .0078]) * s
        for n, (c, B) in reversed(list(enumerate(zip(self.STEPS, self.bar)))):
            goal = np.array([6 + 74 * c, 12 + 82 * c, 12 + 38 * c])
            for i, f in enumerate(ORDER):
                pts = [h.at[f + str(j)][0] for j in (1, 2, 3)] + [h.at[f + 'tip']]
                def miss(v):      # how far every bone is from lying against the bar, and the hand from its natural bend
                    M = h.matrices({g: v if g == f else (0, 0, 0) for g in ORDER}, close=c)[3 * i:3 * i + 3]; p = [pts[0]] + [M[j, :, :3] @ pts[j + 1] + M[j, :, 3] for j in range(3)]; out = []
                    for j in range(3):
                        a, d = p[j][1:], p[j + 1][1:] - p[j][1:]; L = np.linalg.norm(d); d = d / L; w = B - a; k = w @ d; side = np.array([d[1], -d[0]]); e = np.hypot(w @ side, k - np.clip(k, 0, L)) * (1 if w @ side > 0 else -1) - r - fat[j]
                        out.append(1000 * e if e < 0 else (0. if not j else 330.) * min(e, .02))
                    return np.array(out + list((np.asarray(v) - goal) / 14))
                v = x[i].copy()
                for _ in range(30):
                    e = miss(v); A = np.stack([(miss(v + .5 * np.eye(3)[q]) - e) / .5 for q in range(3)], 1); step = np.linalg.solve(A.T @ A + .02 * np.eye(3), -A.T @ e); v = np.clip(v + np.clip(step, -6, 6), [-20, -5, -8], [95, 112, 75])
                x[i] = v; self.angles[n, i] = v
    def __call__(self, c):
        """Place of the bar (y, z) and the matrices of the joints at c."""
        c = float(np.clip(c, 0, 1)); f = lambda a: np.array([np.interp(c, self.STEPS, v) for v in a.reshape(len(self.STEPS), -1).T]).reshape(a.shape[1:]); a = f(self.angles)
        return f(self.bar), self.h.matrices({n: a[i] for i, n in enumerate(ORDER)}, self.thumb(c), c)
    def thumb(self, c): return (-30 * c + 6, 26 * c, 6 + 44 * c)

def curl(body, k, r):
    """The Curl of one hand of a body, made once."""
    c = body.__dict__.setdefault('curls', {})
    if (k, r) not in c: c[k, r] = Curl(Hand(Rig(f'body-palm-{body.sex}'), k), r)
    return c[k, r]

def place(body, k, G, c, r):
    """World matrices of the fingers of hand k and of the bar in it, for the matrix G of the hand."""
    (y, z), M = curl(body, k, r)(c); s = np.array([-1., 1, 1]) if k == 'L' else np.ones(3)
    out = [np.concatenate([G[:, :3] @ (m[:, :3] * s[:, None] * s), (G[:, :3] @ (m[:, 3] * s) + G[:, 3])[:, None]], 1) for m in M]
    return dict(zip([joint(n, k) for n in NAMES] + [joint('Bar', k)], out + [np.concatenate([G[:, :3], (G[:, :3] @ np.array([0, y, z]) + G[:, 3])[:, None]], 1)]))

def make(sex):
    """Writes the body with fingers next to the one with the open hand."""
    import json
    r = Rig(f'body-palm-{sex}'); joints = r.joints + [joint(n, k) for k in 'LR' for n in NAMES + ['Bar']]; share = {}
    for k in 'LR':
        h = Hand(r, k)
        for v, w in zip(h.own, h.W): share[k, v] = [('grip' + k if j == 14 else joint(NAMES[j], k), x) for j, x in enumerate(w) if x > 0]
    start = np.concatenate([[0], np.cumsum(r.spans)]); spans, bones, bind = [], [], []; hands = {r.joints.index('grip' + k): k for k in 'LR'}
    for v in range(len(r.spans)):
        rows = []
        for c in range(start[v], start[v + 1]):
            k = hands.get(r.bones[c]); rows += [(joints.index(n), r.bind[c] * x) for n, x in share[k, v]] if k and (k, v) in share else [(r.bones[c], r.bind[c])]
        spans.append(len(rows)); bones += [b for b, _ in rows]; bind += [x for _, x in rows]
    n = lambda key: r.raw[(o := r.header['layout'][key])[0]:o[0] + o[1]]
    parts = dict(weld=n('weld'), uv=n('uv'), indices=n('indices'), spans=np.array(spans, np.uint8).tobytes(), bones=np.array(bones, np.uint8).tobytes(), bind=np.array(bind, '<f4').tobytes()); layout, out = {}, b''
    for key, v in parts.items(): layout[key] = [len(out), len(v)]; out += v + b'\0' * (-len(v) % 4)
    (ROOT / f'data/rigs/body-palm-fingers-{sex}.bin').write_bytes(out)
    (ROOT / f'data/rigs/body-palm-fingers-{sex}.json').write_text(json.dumps({**r.header, 'joints': joints, 'layout': layout}, separators=(',', ':')))

if __name__ == '__main__':
    for sex in ('male', 'female'): make(sex)
