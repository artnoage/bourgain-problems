"""Exact (rational) model of the situation of OBS, for the questions (b), (e), (g) in Section 8 of the report.

V = R^{1,d+1} with the form diag(1,-1,...,-1).  P_0, P_1, ... are mutually orthogonal coordinate subspaces of e_0^perp of
dimension p+1, B_k = R e_0 + P_k (dimension p+2).  G_k: products of boosts of B_k with rational entries, acting trivially on
B_k^perp.  A word is a product of blocks g_i in G_{k_i}.  Points before the window lie on the sphere of the first block, points
after the window on the sphere of the last block (this is the situation when the window begins and ends inside long blocks).

  chord form of the window:   kappa( y^ybar , Ad(m)(x^xbar) )
  calV at a time inside the window:  span of the Ad(g^{-1})(y^ybar)  over many g (letters before the time),
  calN at this time:                 span of the Ad(g')(x^xbar)      over many g' (letters after the time).

All ranks and all zeros below are exact.  A model is no proof; it only shows where statements hold or fail."""
from fractions import Fraction as Fr
from itertools import combinations
import random

random.seed(5)


def mat_id(n):
    return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]


def mul(A, B):
    Bt = list(zip(*B))
    return [[sum(a * b for a, b in zip(row, col) if a and b) for col in Bt] for row in A]


def app(A, x):
    return [sum(a * b for a, b in zip(row, x) if a and b) for row in A]


def form(x, y):
    return x[0] * y[0] - sum(a * b for a, b in zip(x[1:], y[1:]))


def rank(rows):
    M = [list(r) for r in rows if any(r)]
    rk, col, n = 0, 0, (len(M[0]) if M else 0)
    while rk < len(M) and col < n:
        piv = next((i for i in range(rk, len(M)) if M[i][col]), None)
        if piv is None:
            col += 1
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][col]
        M[rk] = [a / pv for a in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col]:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
        col += 1
    return rk


def basis(rows):
    """a basis (subset) of the span"""
    out = []
    r = 0
    for v in rows:
        if rank(out + [v]) > r:
            out.append(v)
            r += 1
    return out


class Model:
    def __init__(self, d, p, nsph):
        assert nsph * (p + 1) <= d + 1
        self.d, self.p, self.n = d, p, d + 2
        self.P = [list(range(1 + k * (p + 1), 1 + (k + 1) * (p + 1))) for k in range(nsph)]
        self.pairs = list(combinations(range(self.n), 2))

    def unit(self, k):
        u = [Fr(random.randint(-3, 3), random.randint(1, 3)) for _ in range(self.p)]
        q = sum(a * a for a in u)
        z = [2 * a / (1 + q) for a in u] + [(q - 1) / (1 + q)]
        v = [Fr(0)] * self.n
        for i, a in zip(self.P[k], z):
            v[i] = a
        return v

    def boost(self, k, T):
        z = self.unit(k)
        ch, sh = (T + 1 / T) / 2, (T - 1 / T) / 2
        M = mat_id(self.n)
        for i in range(self.n):
            for j in range(self.n):
                M[i][j] += (ch - 1) * z[i] * z[j]
        M[0][0] = ch
        for i in range(1, self.n):
            M[0][i] = sh * z[i]
            M[i][0] = sh * z[i]
        return M

    def elem(self, k, T=Fr(7), m=2):
        M = mat_id(self.n)
        for _ in range(m):
            M = mul(M, self.boost(k, T))
        return M

    def point(self, k):
        v = self.unit(k)
        v[0] = Fr(1)
        return v

    def wedge(self, x, y):
        return [x[i] * y[j] - x[j] * y[i] for i, j in self.pairs]

    def kap(self, a, b):
        eps = [1 if i == 0 else -1 for i in range(self.n)]
        return sum(eps[i] * eps[j] * s * t for (i, j), s, t in zip(self.pairs, a, b) if s and t)

    def Bspace(self, k):
        out = []
        for i in [0] + self.P[k]:
            v = [Fr(0)] * self.n
            v[i] = Fr(1)
            out.append(v)
        return out

    def lam2(self, B):
        return [self.wedge(a, b) for a, b in combinations(B, 2)]

    def types(self, k, W):
        """(a,e) of (B_k, span W): a=1 iff Lambda^2 B_k is contained; e = dim{f in B_k^perp : B_k ^ f in span}"""
        r = rank(W)
        B = self.Bspace(k)
        L2 = self.lam2(B)
        a = int(rank(W + L2) == r)
        inside = [0] + self.P[k]
        perp = [i for i in range(self.n) if i not in inside]
        E = []
        for i in perp:
            f = [Fr(int(j == i)) for j in range(self.n)]
            E.append(f)
        # coordinate vectors suffice here, because all spaces that occur are spanned by coordinate subspaces
        e = sum(int(rank(W + [self.wedge(b, f) for b in B]) == r) for f in E)
        inv = int(all(rank(W + [self.bracket(X, w)]) == r for X in L2 for w in basis(W)))
        return r, a, e, inv

    def bracket(self, X, W):
        """[X,W] for bivectors, via matrices: (a^b)w = B(b,w)a - B(a,w)b"""
        eps = [1 if i == 0 else -1 for i in range(self.n)]

        def m(Y):
            M = [[Fr(0)] * self.n for _ in range(self.n)]
            for (i, j), t in zip(self.pairs, Y):
                if t:
                    M[i][j] += t * eps[j]
                    M[j][i] -= t * eps[i]
            return M
        A, C = m(X), m(W)
        D1, D2 = mul(A, C), mul(C, A)
        # back to bivectors: M[i][j] = t_ij eps_j
        return [(D1[i][j] - D2[i][j]) * eps[j] for i, j in self.pairs]

    def inverse(self, M):
        eps = [1 if i == 0 else -1 for i in range(self.n)]
        return [[eps[i] * M[j][i] * eps[j] for j in range(self.n)] for i in range(self.n)]

    def window(self, pattern, samples=4, T=Fr(7)):
        """largest |chord form| / (size of Ad(m) and of the bivectors) over samples; exact zero is reported as 0"""
        worst = Fr(0)
        for _ in range(samples):
            m = mat_id(self.n)
            for k in pattern:
                m = mul(m, self.elem(k, T))
            lam = m[0][0]
            for _ in range(3):
                y, yb = self.point(pattern[0]), self.point(pattern[0])
                x, xb = self.point(pattern[-1]), self.point(pattern[-1])
                val = self.kap(self.wedge(y, yb), self.wedge(app(m, x), app(m, xb)))
                worst = max(worst, abs(val) / lam)
        return worst

    def states(self, pattern, pos, samples=14, T=Fr(7)):
        """calV and calN at a time inside the block number pos"""
        k0, k, k1 = pattern[0], pattern[pos], pattern[-1]
        V, N = [], []
        need = 0
        for _ in range(samples):
            g = mat_id(self.n)
            for q in pattern[:pos + 1]:
                g = mul(g, self.elem(q, T))
            gi = self.inverse(g)
            for _ in range(3):
                V.append(self.wedge(app(gi, self.point(k0)), app(gi, self.point(k0))))
            g = mat_id(self.n)
            for q in pattern[pos:]:
                g = mul(g, self.elem(q, T))
            for _ in range(3):
                N.append(self.wedge(app(g, self.point(k1)), app(g, self.point(k1))))
        V, N = basis(V), basis(N)
        orth = all(self.kap(a, b) == 0 for a in V for b in N)
        return self.types(k, V), self.types(k, N), orth

    def linked(self, k, k1, w_blocks, T=Fr(7)):
        """is Lambda^2 B_k orthogonal to Ad(w) Lambda^2 B_{k1}, w = product of random elements of the given blocks?"""
        w = mat_id(self.n)
        for q in w_blocks:
            w = mul(w, self.elem(q, T))
        L = self.lam2(self.Bspace(k))
        R = [self.wedge(app(w, a), app(w, b)) for a, b in combinations(self.Bspace(k1), 2)]
        return all(self.kap(a, b) == 0 for a in L for b in R)


def show(M, pattern):
    q = M.window(pattern)
    print(f'  pattern {pattern}: max |chord form|/lambda^-1 = {"0 (exact)" if q == 0 else f"{float(q):.3f}"}')
    for pos in range(len(pattern)):
        (dv, a, e, i1), (dn, a1, e1, i2), orth = M.states(pattern, pos)
        name = 'A' if (a, a1) == (1, 0) else 'B' if (a, a1) == (0, 1) else 'THIRD STATE a=a\'=0' if (a, a1) == (0, 0) else 'a=a\'=1'
        print(f'     time in block {pos} (sphere {pattern[pos]}): dim V={dv} type (a,e)=({a},{e}) inv={i1};  dim N={dn} type (a\',e\')=({a1},{e1}) inv={i2};'
              f'  V perp N: {orth};  state {name}')


if __name__ == '__main__':
    print('=== two linked p-spheres, d=5, p=2 (2p+1 <= d <= 3p+1)')
    M = Model(5, 2, 2)
    for pat in ([0, 0], [0, 1], [1, 0], [0, 1, 0]):
        show(M, pat)
    print('  linking relation Lambda^2 B_k perp Ad(w)Lambda^2 B_k1:')
    for k, k1, w in ((0, 0, [0]), (0, 1, [0, 1]), (1, 0, [1, 0]), (0, 0, [0, 1, 0]), (0, 1, [0, 1, 0, 1])):
        print(f'     k={k} k1={k1} w in blocks {w}: {M.linked(k, k1, w)}')
    print('=== three linked p-spheres, d=8=3p+2, p=2')
    M = Model(8, 2, 3)
    for pat in ([0, 1], [0, 1, 2], [0, 1, 0]):
        show(M, pat)
    print('  linking relation:')
    for k, k1, w in ((0, 1, [0, 1]), (1, 2, [1, 2]), (0, 2, [0, 1, 2]), (0, 0, [0, 1, 0])):
        print(f'     k={k} k1={k1} w in blocks {w}: {M.linked(k, k1, w)}')
