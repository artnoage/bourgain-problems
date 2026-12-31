"""Check of Lemma L1 (with measured defects), (3.2), (3.3), (3.4) on concrete maps.

Idealisation: E = E^(l) = [0,1) for all l (no removed intervals), finitely many levels l = 1..L.
Two kinds of fair bits:
  'per' : a_l(y) = 1[{q_l y} < 1/2],  rbar_l(w) = 1 - 4 |q_l w|_T
  'rnd' : independent random bits on M_l cells, rbar_l(w) = (1 - M_l |w|)_+
The defect delta_l(w) of (1.7) is computed exactly as the l^1 distance of the two laws; the text has 2^{-l} in its place.
"""
import itertools
import numpy as np

rng = np.random.default_rng(7)


def dist_T(x):
    return abs(x - np.round(x))


class Map:
    def __init__(self, kind, M, omega):
        self.kind = kind
        self.M = M                    # numbers of cells, M[l] | M[l+1]
        self.L = len(M)
        self.omega = omega
        self.N = M[-1]
        self.bits = np.zeros((self.L, self.N), dtype=np.int64)
        for l in range(self.L):
            if kind == 'per':
                b = (np.arange(M[l]) + 1) % 2
            else:
                b = rng.integers(0, 2, M[l])
            self.bits[l] = np.repeat(b, self.N // M[l])
        self.beta = sum(omega[l] * self.bits[l] for l in range(self.L))
        # integer code of (a_1..a_l)
        self.code = [np.zeros(self.N, dtype=np.int64)]
        for l in range(self.L):
            self.code.append(self.code[-1] * 2 + self.bits[l])

    def rbar(self, l, w):
        if self.kind == 'per':
            q = self.M[l] / 2
            return 1 - 4 * dist_T(q * w)
        return max(0.0, 1 - self.M[l] * abs(w))

    def pairlaw(self, cA, nA, cB, nB, w):
        """law of (cA(y), cB(y-w)) on [0,1) cap ([0,1)+w), as an nA x nB array"""
        N = self.N
        if w < 0:
            return self.pairlaw(cB, nB, cA, nA, -w).T
        x = w * N
        q = int(np.floor(x))
        th = x - q
        out = np.zeros(nA * nB)
        for shift, weight in ((q, 1 - th), (q + 1, th)):
            if shift < N and weight > 0:
                a = cA[shift:]
                b = cB[:N - shift]
                out += weight * np.bincount(a * nB + b, minlength=nA * nB)
        return out.reshape(nA, nB) / N

    def defect(self, l, w):
        """l^1 distance in (1.7) for level l (0-based), exact"""
        big = self.pairlaw(self.code[l + 1], 2 ** (l + 1), self.code[l + 1], 2 ** (l + 1), w)
        small = self.pairlaw(self.code[l], 2 ** l, self.code[l], 2 ** l, w)
        r = self.rbar(l, w)
        pi = np.array([[1 + r, 1 - r], [1 - r, 1 + r]]) / 4
        prod = np.einsum('ij,kl->ikjl', small, pi).reshape(2 ** (l + 1), 2 ** (l + 1))
        return np.abs(big - prod).sum()


class SetS:
    def __init__(self, ends):
        self.ends = np.array(sorted(ends))
        assert len(self.ends) % 2 == 0

    def ind(self, t):
        return (np.searchsorted(self.ends, t, side='right') % 2).astype(np.int64)

    def measure(self):
        return (self.ends[1::2] - self.ends[0::2]).sum()


def values(mp, l0):
    """sum of omega over all choices of the bits l0..L-1, shape (2,)*(L-l0)"""
    L = mp.L
    v = np.zeros((2,) * (L - l0))
    for i, l in enumerate(range(l0, L)):
        sh = [1] * (L - l0)
        sh[i] = 2
        v = v + (np.array([0, mp.omega[l]])).reshape(sh)
    return v


def Pl(mp, S, z, k):
    """P_l(z), l = k..L-1 (0-based k = number of frozen bits)"""
    L = mp.L
    allv = values(mp, 0)
    f = S.ind(z + allv).astype(float)      # shape (2,)*L
    # law of the first k bits: exact frequencies
    freq = np.bincount(mp.code[k], minlength=2 ** k) / mp.N
    f = f.reshape((2 ** k,) + (2,) * (L - k))
    res = []
    prev = f
    # conditional expectations: average over later coordinates
    ce = [f]
    for ax in range(L - k, 0, -1):
        ce.append(ce[-1].mean(axis=-1))
    ce = ce[::-1]   # ce[j] depends on frozen code and first j free bits
    for j in range(1, L - k + 1):
        d = ce[j] - ce[j - 1][..., None]
        nrm = (d ** 2).reshape(2 ** k, -1).mean(axis=1)
        res.append((freq * nrm).sum())
    tot = (freq * (f ** 2).reshape(2 ** k, -1).mean(axis=1)).sum()
    return np.array(res), tot


def mS(mp, S, z, s):
    A = S.ind(z + mp.beta)
    B = S.ind(mp.beta)
    return mp.pairlaw(A, 2, B, 2, z - s)[1, 1]


def run(mp, trials, k_choices):
    worst = -1e9
    used = 0
    for _ in range(trials):
        kindS = rng.integers(4)
        if kindS == 0:
            n = int(rng.integers(1, 6))
            S = SetS(rng.random(2 * n) * 1.5 - 0.25)
        elif kindS == 1:   # comb adapted to one scale
            l = int(rng.integers(mp.L))
            per = 2 * mp.omega[l]
            m = min(int(2.0 / per), 400)
            left = np.arange(m) * per
            S = SetS(np.concatenate([left, left + per * (0.2 + 0.6 * rng.random())]))
        elif kindS == 2:   # comb with period 1/q_l
            l = int(rng.integers(mp.L))
            per = 2 / mp.M[l]
            m = min(int(2.0 / per), 3000)
            left = np.arange(m) * per
            S = SetS(np.concatenate([left, left + per * (0.02 + 0.5 * rng.random())]))
        else:
            left = np.sort(rng.random(40)) * 1.5
            S = SetS(np.concatenate([left, left + 1e-3 * rng.random()]))if False else SetS(rng.random(80) * 1.5)
        l = int(rng.integers(mp.L))
        z = float(rng.choice([rng.random(), rng.random() * 3 / mp.M[l], -rng.random() * 3 / mp.M[l], rng.integers(0, mp.M[l]) * 2 / mp.M[l] + rng.random() * 0.2 / mp.M[l]]))
        s = float(rng.choice([1, -1])) * float(rng.random()) / mp.M[int(rng.integers(mp.L))]
        for k in k_choices:
            nk = 1 if k == 0 else mp.M[k - 1]
            err = sum(mp.defect(l, z) + mp.defect(l, z - s) for l in range(k, mp.L))
            P_z, tot_z = Pl(mp, S, z, k)
            P_0, tot_0 = Pl(mp, S, 0.0, k)
            assert P_z.sum() <= tot_z + 1e-12 and P_0.sum() <= tot_0 + 1e-12 and tot_0 <= 1 + 1e-12
            r = np.array([abs(mp.rbar(l, z)) + abs(mp.rbar(l, z - s)) for l in range(k, mp.L)])
            rhs = err + 2 * nk * abs(s) + (r * np.sqrt(P_z * P_0)).sum()
            lhs = abs(mS(mp, S, z, s) - mS(mp, S, z, 0.0))
            assert lhs <= rhs + 1e-10, (mp.kind, k, z, s, lhs, rhs)
            if lhs > 1e-3:
                used += 1
                worst = max(worst, lhs / rhs)
    print(mp.kind, 'M =', mp.M, ': (3.2) with measured defects ok; nontrivial cases', used, 'largest lhs/rhs', round(worst, 4))


per = Map('per', [2, 32, 1024, 32768], [0.25, 0.0625 * 0.9, 0.011, 0.0023])
rnd = Map('rnd', [4, 64, 2048, 65536], [0.25, 0.06, 0.013, 0.003])
per2 = Map('per', [2, 32, 1024, 32768], [0.5, 1 / 32, 1 / 1024, 1 / 32768])
for mp_ in (per, rnd, per2):
    ws = rng.random(5)
    print(mp_.kind, 'defects delta_l(w) for 5 random w:', [[round(mp_.defect(l, w), 4) for l in range(mp_.L)] for w in ws])
    run(mp_, 400, [0, 1, 2, 3])

# (3.3): int P_l(z) dz, exactly (P_l is a step function of z)
for mp_ in (per, rnd):
    for _ in range(5):
        S = SetS(rng.random(2 * int(rng.integers(1, 6))))
        for k in (0, 1, 2):
            br = np.unique(np.concatenate([S.ends - v for v in values(mp_, 0).ravel()]))
            mid = (br[1:] + br[:-1]) / 2
            ln = br[1:] - br[:-1]
            I = 0
            for m_, L_ in zip(mid, ln):
                I += L_ * Pl(mp_, S, m_, k)[0].sum()
            assert I <= S.measure() + 1e-10
            print('(3.3)', mp_.kind, 'k', k, ' sum_l int P_l dz =', round(I, 5), '<= |S| =', round(S.measure(), 5))
