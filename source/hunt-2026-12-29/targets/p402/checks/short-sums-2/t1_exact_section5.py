"""Exact tests (rational arithmetic) of the statements of Section 5 on words, intervals, poles and factorisations.
Tested for three Schottky groups: Lemma 5(a) (place), (5.1), (5.3), places of gamma_g(y0), gamma_g(o), gamma_v^{-1}(o),
unique factorisation a=vg from the right with the stopping rule of 5.2 and of 5.4, and from the left (second derivation)."""
import random
from fractions import Fraction as F
from schottky import *

random.seed(5)
fails = 0
cnt = dict(place=0, f51=0, f53=0, fact52=0, fact54=0, factleft=0, distinct=0)


def check(c, msg):
    global fails
    if not c:
        fails += 1
        print("FAIL", msg)


def coshd(z, w):
    return ((z[0]-w[0])**2+z[1]**2+w[1]**2)/(2*z[1]*w[1])


for which in range(3):
    G = example(which)
    L = 5 if G.n == 4 else 4
    W = list(G.words(L))
    M = {w: G.mat(w) for w in W}
    Iv = {w: G.interval(w) for w in W}
    # base point outside of the open discs, one of them on the boundary circle of a disc
    c0, R0 = G.discs[0]
    os_ = [(F(1, 3), F(9)), (c0+R0*F(3, 5), R0*F(4, 5))]
    for o in os_:
        for (c, R) in G.discs:
            assert (o[0]-c)**2+o[1]**2 >= R*R
    poles = {}
    for w in W:
        A = M[w]
        x = pole(A)
        rv = G.rev(w)
        lo, hi = Iv[rv]
        check(lo <= x <= hi, ("x_v in I_rev", which, w))
        check(x not in poles, ("poles different", w))
        poles[x] = w
        cnt["place"] += 1
        for o in os_:
            z = act_c(A, o)
            lo, hi = Iv[w]
            m, rad = (lo+hi)/2, (hi-lo)/2
            check((z[0]-m)**2+z[1]**2 <= rad**2, ("half-disc", w))
            zz = act_c(inv(A), o)
            lo, hi = Iv[rv]
            m, rad = (lo+hi)/2, (hi-lo)/2
            check((zz[0]-m)**2+zz[1]**2 <= rad**2, ("half-disc rev", w))
    for o in os_:
        pts = [act_c(inv(M[w]), o) for w in W]
        check(len(set(pts)) == len(pts), "orbit points different")
        cnt["distinct"] += 1
    # (5.1), (5.3) on random pairs
    short = [w for w in W if len(w) <= L-2]
    for _ in range(3000):
        v, g = random.choice(short), random.choice(short)
        if g[0] == G.bar(v[-1]):
            continue
        b = random.choice([b for b in range(G.n) if b != G.bar(g[-1])])
        lo, hi = G.I[b]
        y0 = lo+(hi-lo)*F(random.randint(0, 97), 97)
        A = mul(M[v], M[g])
        zg = act(M[g], y0)
        lo, hi = Iv[g]
        check(lo <= zg <= hi, "z_g in I_g")
        check(der(A, y0) == lam(M[v])*der(M[g], y0)/(zg-pole(M[v]))**2, "(5.1)")
        cnt["f51"] += 1
        for o in os_:
            p = act_c(M[g], o)
            wv = act_c(inv(M[v]), o)
            q = act_c(A, o)
            check(coshd(o, q) == ((p[0]-wv[0])**2+wv[1]**2+p[1]**2)/(2*p[1]*wv[1]), "(5.3)")
            lo, hi = Iv[g]
            check(lo <= p[0] <= hi, "Re gamma_g(o) in I_g")
            cnt["f53"] += 1

    # unique factorisation: all words a -> b of length <= L; right stopping rule at level tau1
    for tau1 in (F(1, 7), F(1, 50)):
        b = 1
        y0 = G.I[b][0]+F(1, 3)*(G.I[b][1]-G.I[b][0])
        adm = [w for w in W if w[-1] != G.bar(b)]
        d = {w: der(M[w], y0) for w in adm}

        def suffixes(w):
            return [w[i:] for i in range(len(w)-1, -1, -1)]

        def inQ(g, val):
            s = suffixes(g)
            return val[g] <= tau1 and all(val[h] > tau1 for h in s[:-1])
        Q = {w for w in adm if inQ(w, d)}
        mn = min(d[g]/tau1 for g in Q)
        for w in adm:
            n = sum(1 for g in suffixes(w) if g in Q)
            check(n <= 1, "at most one suffix in Q")
            if d[w] <= tau1:
                check(n == 1, "exactly one suffix in Q")
                if d[w] < mn*tau1:
                    g = [g for g in suffixes(w) if g in Q][0]
                    check(len(g) < len(w), "v not empty")
                    v = w[:len(w)-len(g)]
                    check(g[0] != G.bar(v[-1]), "v->g")
            cnt["fact52"] += 1
        # 5.4: heights
        for o in os_:
            h = {w: act_c(M[w], o)[1] for w in W}

            def inQh(g):
                s = suffixes(g)
                return h[g] <= tau1 and all(h[k] > tau1 for k in s[:-1])
            Qh = {w for w in W if inQh(w)}
            for w in W:
                n = sum(1 for g in suffixes(w) if g in Qh)
                check(n == (1 if any(h[g] <= tau1 for g in suffixes(w)) else 0), "5.4 factorisation")
                cnt["fact54"] += 1
        # left factorisation with Z(tau1): exactly one prefix in Z(tau1) if |I_w| <= tau1
        ln = {w: Iv[w][1]-Iv[w][0] for w in W}
        Z = {w for w in W if ln[w] <= tau1 and (len(w) == 1 or ln[w[:-1]] > tau1)}
        for w in W:
            n = sum(1 for i in range(1, len(w)+1) if w[:i] in Z)
            check(n == (1 if ln[w] <= tau1 else 0), "left factorisation")
            cnt["factleft"] += 1
print("tests:", cnt)
print("failures:", fails)
