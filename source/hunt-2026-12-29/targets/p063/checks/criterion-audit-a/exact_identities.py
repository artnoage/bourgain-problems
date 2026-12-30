#!/usr/bin/env python3
"""Exact (Gaussian integer) test of every identity in the proof of Theorem A in the model Z with counting measure.

Dictionary: R -> Z, dy, dz, dx -> counting measure, E finite subset of Z, beta : E -> Z arbitrary,
K_N -> an even probability weight K = k/Zk with k = a * a~ (so K^ >= 0 and 0 <= Q <= 1), Q = 1 - K*.
Everything is multiplied by Zk, so that all numbers are integers (no rounding).
Checked for random data:
  (2.1)  Lambda as double sum
  (2.2') identity of Section 2.2:  sum g (m(.,0;F1,F2) - m(.,s;F1,F2)) = Lambda(F1,g,h)
  (2.4)  two expressions of D_N
  (S4a)  <Q T*, T*> = sum conj(g*(z')) J(z')
  (S4b)  (2.9): J(z') = sum_z g*(z'+z) D_N(z; S*-z')   for EVERY z'
  (A)    second derivation: <Q T(1_S,g), T(1_S,g)> = sum sum g(z1) conj(g(z2)) D_N(z1-z2; S-z2)
"""
import random, sys
from collections import defaultdict

class G:                       # Gaussian integers
    __slots__ = ("a", "b")
    def __init__(s, a=0, b=0): s.a, s.b = a, b
    def __add__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a+o.a, s.b+o.b)
    __radd__ = __add__
    def __sub__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a-o.a, s.b-o.b)
    def __mul__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    __rmul__ = __mul__
    def conj(s): return G(s.a, -s.b)
    def __eq__(s, o): o = o if isinstance(o, G) else G(o); return s.a == o.a and s.b == o.b
    def __repr__(s): return f"({s.a}+{s.b}i)"

def dd(): return defaultdict(G)

def T(E, beta, f, g):          # T(f,g)(x) = sum_{y in E} f(x+y+beta(y)) g(x+y)
    out = dd()
    for u, gu in g.items():    # u = x+y
        for y in E:
            v = f.get(u+beta[y])
            if v is not None: out[u-y] = out[u-y] + v*gu
    return out

def Lam(E, beta, f, g, h):     # sum_z sum_{y in E} f(z+beta(y)) g(z) h(z-y)
    s = G()
    for z, gz in g.items():
        for y in E:
            a = f.get(z+beta[y]); b = h.get(z-y)
            if a is not None and b is not None: s = s + a*gz*b
    return s

def Qop(k, Zk, u):             # Zk * (u - K*u)
    out = dd()
    for x, ux in u.items():
        out[x] = out[x] + Zk*ux
        for t, kt in k.items(): out[x+t] = out[x+t] - kt*ux
    return out

def ES(E, beta, S): return {y for y in E if beta[y] in S}
def m(E, beta, S, z, s): return sum(1 for y in E if (y-z+s) in E and beta[y]+z in S and beta[y-z+s] in S)
def mF(E, beta, F1, F2, z, s): # sum_E F1(beta(y)+z) conj(u(y-z+s)), u = 1_E F2(beta)
    r = G()
    for y in E:
        w = y-z+s
        if w in E:
            a = F1.get(beta[y]+z); b = F2.get(beta[w])
            if a is not None and b is not None: r = r + a*b.conj()
    return r

def D1(E, beta, S, k, Zk, z):  # Zk * sum_s K(s)(m_S(z,0)-m_S(z,s))
    m0 = m(E, beta, S, z, 0)
    return sum(kt*(m0-m(E, beta, S, z, t)) for t, kt in k.items())
def D2(E, beta, S, Qu, z):     # sum_E 1_S(beta(y)+z) (Zk Q 1_{E(S)})(y-z)
    r = G()
    for y in E:
        if beta[y]+z in S: r = r + Qu.get(y-z, G())
    return r

def main(trials, seed):
    rnd = random.Random(seed); n = defaultdict(int)
    for tr in range(trials):
        L = rnd.randint(4, 14)
        E = set(rnd.sample(range(-3, L), rnd.randint(2, L)))
        b = rnd.choice([1, 3, 8, 25])
        beta = {y: rnd.randint(-b, b) for y in E}
        a = [rnd.randint(0, 3) for _ in range(rnd.randint(1, 6))] + [1]
        k = defaultdict(int)
        for i, x in enumerate(a):
            for j, w in enumerate(a): k[j-i] += x*w
        Zk = sum(k.values()); assert all(k[t] == k[-t] for t in list(k))
        R = 30
        Sst = set(x for x in range(-R, R) if rnd.random() < rnd.choice([.2, .5, .8]))
        g = dd()
        for x in rnd.sample(range(-R, R), rnd.randint(1, 12)): g[x] = G(rnd.randint(-5, 5), rnd.randint(-5, 5))
        f = dd(); h = dd()
        for x in range(-R, R):
            f[x] = G(rnd.randint(-3, 3), rnd.randint(-3, 3)); h[x] = G(rnd.randint(-3, 3), rnd.randint(-3, 3))
        # (2.1)
        t = T(E, beta, f, g); s = G()
        for x, v in t.items(): s = s + v*h.get(x, G())
        assert s == Lam(E, beta, f, g, h); n["2.1"] += 1
        # Section 2.2
        F1 = {x: G(rnd.randint(-2, 2), rnd.randint(-2, 2)) for x in range(-R, R)}
        F2 = {x: G(rnd.randint(-2, 2), rnd.randint(-2, 2)) for x in range(-R, R)}
        u = {y: F2[beta[y]] for y in E}
        for sh in (rnd.randint(-6, 6), rnd.randint(-6, 6)):
            lhs = G()
            for z, gz in g.items(): lhs = lhs + gz*(mF(E, beta, F1, F2, z, 0)-mF(E, beta, F1, F2, z, sh))
            hh = {x: (u.get(-x, G())-u.get(sh-x, G())).conj() for x in range(-60, 61)}
            assert lhs == Lam(E, beta, F1, g, hh); n["2.2"] += 1
        # Step 4
        one = {x: G(1) for x in Sst}
        Ts = T(E, beta, one, g); QT = Qop(k, Zk, Ts)
        form = G()
        for x, v in QT.items(): form = form + v*Ts.get(x, G()).conj()
        def J(zp):
            r = G()
            for y in E:
                if zp+beta[y] in Sst: r = r + QT.get(zp-y, G())
            return r
        s = G()
        for zp, gz in g.items(): s = s + gz.conj()*J(zp)
        assert s == form and form.b == 0 and form.a >= 0; n["S4a"] += 1
        for zp in [rnd.randint(-R-8, R+8) for _ in range(6)]:
            S = {x-zp for x in Sst}
            Qu = Qop(k, Zk, {y: G(1) for y in ES(E, beta, S)})
            r = G()
            for w, gw in g.items():
                d2 = D2(E, beta, S, Qu, w-zp); assert d2 == D1(E, beta, S, k, Zk, w-zp); n["2.4"] += 1
                r = r + gw*d2
            assert r == J(zp); n["2.9"] += 1
        # second derivation (A)
        r = G()
        for z2, g2 in g.items():
            S = {x-z2 for x in Sst}
            Qu = Qop(k, Zk, {y: G(1) for y in ES(E, beta, S)})
            for z1, g1 in g.items(): r = r + g1*g2.conj()*D2(E, beta, S, Qu, z1-z2)
        assert r == form; n["A"] += 1
    print("all exact identities hold; numbers of tests:", dict(n))

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 300, int(sys.argv[2]) if len(sys.argv) > 2 else 1)
