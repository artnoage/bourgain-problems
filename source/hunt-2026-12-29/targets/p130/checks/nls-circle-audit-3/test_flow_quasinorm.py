#!/usr/bin/env python3
"""Toy test of (4.2), Lemma 4.3(a),(b) and of my bracket estimate (second derivation of (6.12)).

System: close mode 1 (theta,y), far modes 2,3 (z,zb), spectators i in {5,7,11}.  Coefficients are 2-jets in the
spectator actions at s=0 (limit p_i -> 0 of the algebra A), i.e. for iota=(i,j) an element of C[eps1,eps2]/(eps^2).
G o phi_F^t = sum_r t^r/r! ad_F^r G exactly (all objects are Laurent polynomials).
"""
import itertools, math, random, sys
from collections import defaultdict

s = 0.1
CLOSE = [1]
FAR = [2, 3]
MODES = CLOSE+FAR
SPEC = [5, 7, 11]


def br(i):
    return max(1, abs(i))


def dij(i, j):
    return 1 if i == j else max(br(i), br(j))


# a monomial: tuple of (k,a) for close, (alpha,beta) for far, in the order of MODES
# a coefficient: dict: () -> value, (i,) -> d/ds_i, (i,j) with i<=j -> d^2/ds_i ds_j

def cmul(c1, c2):
    out = {(): c1[()]*c2[()]}
    for i in SPEC:
        out[(i,)] = c1[(i,)]*c2[()]+c1[()]*c2[(i,)]
    for i in SPEC:
        for j in SPEC:
            if i <= j:
                out[(i, j)] = c1[(i, j)]*c2[()]+c1[()]*c2[(i, j)]+c1[(i,)]*c2[(j,)]+c1[(j,)]*c2[(i,)]
    return out


def cadd(c1, c2, f=1.0):
    return {k: c1[k]+f*c2[k] for k in c1}


def cscale(c, f):
    return {k: v*f for k, v in c.items()}


def zero():
    out = {(): 0j}
    for i in SPEC:
        out[(i,)] = 0j
    for i in SPEC:
        for j in SPEC:
            if i <= j:
                out[(i, j)] = 0j
    return out


def bracket(G, F, u):
    """{G,F} = sum_h ( d_theta G d_I F - d_I G d_theta F )  for close modes, and -i( d_u G d_ub F - d_ub G d_u F ) for far."""
    res = {}
    for m1, c1 in G.items():
        for m2, c2 in F.items():
            prod = None
            for idx, h in enumerate(MODES):
                if h in CLOSE:
                    k1, a1 = m1[idx]
                    k2, a2 = m2[idx]
                    # d_theta G * d_y F/u - d_y G/u * d_theta F
                    fac = 1j*(k1*a2-a1*k2)/u[h]
                    if fac == 0:
                        continue
                    new = (k1+k2, a1+a2-1)
                else:
                    al1, be1 = m1[idx]
                    al2, be2 = m2[idx]
                    # u = sqrt(u_h) z:  -i/u_h ( d_z G d_zb F - d_zb G d_z F)
                    fac = -1j*(al1*be2-be1*al2)/u[h]
                    if fac == 0:
                        continue
                    new = (al1+al2-1, be1+be2-1)
                mm = []
                for idx2, h2 in enumerate(MODES):
                    if idx2 == idx:
                        mm.append(new)
                    else:
                        mm.append((m1[idx2][0]+m2[idx2][0], m1[idx2][1]+m2[idx2][1]))
                mm = tuple(mm)
                if prod is None:
                    prod = cmul(c1, c2)
                if mm not in res:
                    res[mm] = zero()
                res[mm] = cadd(res[mm], prod, fac)
    return {m: c for m, c in res.items() if any(abs(v) > 0 for v in c.values())}


def deg(m):
    d = 0
    for idx, h in enumerate(MODES):
        d += abs(m[idx][0])+m[idx][1]
    return d


def supp(m):
    return [h for idx, h in enumerate(MODES) if m[idx] != (0, 0)]


def index(m):
    out = []
    for idx, h in enumerate(MODES):
        out.append(m[idx][0] if h in CLOSE else m[idx][1]-m[idx][0])
    return tuple(out)


def qnorm(G, sigma, u, um, up, flat=False):
    groups = defaultdict(list)
    for m, c in G.items():
        groups[index(m)].append((m, c))
    tot = 0.0
    for kap, lst in groups.items():
        best = 0.0
        for i in SPEC:
            for j in SPEC:
                val = 0.0
                for m, c in lst:
                    A = supp(m)
                    if flat:
                        w0 = um
                    else:
                        w0 = min([u[h] for h in A]) if A else up
                    e = math.exp(s*sigma*deg(m))
                    ij = (min(i, j), max(i, j))
                    val += ((abs(c[()])/w0)**s+(abs(c[(i,)])*br(i))**s+(abs(c[(j,)])*br(j))**s
                            + (abs(c[ij])*um*dij(i, j))**s)*e
                best = max(best, val)
        tot += best
    return tot


def fflat(F, sigma, u, um):
    """<F>^flat"""
    groups = defaultdict(list)
    for m, c in F.items():
        groups[index(m)].append((m, c))
    tot = 0.0
    for kap, lst in groups.items():
        best = 0.0
        for i in SPEC:
            for j in SPEC:
                for h in MODES:
                    val = 0.0
                    for m, c in lst:
                        if h not in supp(m):
                            continue
                        e = math.exp(s*sigma*deg(m))
                        ij = (min(i, j), max(i, j))
                        val += ((abs(c[()])/u[h])**s+(abs(c[(i,)])*br(i)*um/u[h])**s+(abs(c[(j,)])*br(j)*um/u[h])**s
                                + (abs(c[ij])*um*um*dij(i, j)/u[h])**s)*e
                    best = max(best, val)
        tot += best
    return tot


def rand_series(rng, nmon, maxdeg, u, um, up, size):
    """random series whose coefficients saturate the weights: |G_m,e| ~ size * omega(A,e) * random"""
    G = {}
    for _ in range(nmon):
        while True:
            m = []
            for h in MODES:
                if h in CLOSE:
                    m.append((rng.randint(-2, 2), rng.randint(0, 1)))
                else:
                    m.append((rng.randint(0, 2), rng.randint(0, 2)))
            m = tuple(m)
            if 1 <= deg(m) <= maxdeg:
                break
        A = supp(m)
        w = min(u[h] for h in A)
        rnd = lambda: complex(rng.gauss(0, 1), rng.gauss(0, 1))*10**rng.uniform(-3, 0)
        c = zero()
        c[()] = size*w*rnd()
        for i in SPEC:
            c[(i,)] = size/br(i)*rnd()
        for i in SPEC:
            for j in SPEC:
                if i <= j:
                    c[(i, j)] = size/(um*dij(i, j))*rnd()
        G[m] = c
    return G


def main():
    rng = random.Random(7)
    worst = defaultdict(float)
    for trial in range(60):
        base = 10**rng.uniform(-12, -3)
        u = {1: base*10**rng.uniform(-3, 0), 2: base*10**rng.uniform(-6, 0), 3: base*10**rng.uniform(-6, 0)}
        up = max(u.values())*10**rng.uniform(0, 1)
        um = min(u.values())*10**rng.uniform(-1, 0)
        delta = rng.choice([0.05, 0.1, 0.15])
        sigma = rng.uniform(0, 0.5)
        size = 10**(-rng.uniform(26, 40))   # normalised size; its 1/10-th power is what enters
        F = rand_series(rng, 4, 5, u, um, up, size)
        G = rand_series(rng, 5, 5, u, um, up, 1.0)
        fn = qnorm(F, sigma+3*delta, u, um, up)
        gn = qnorm(G, sigma+3*delta, u, um, up)
        # single bracket (my estimate): [[{G,F}]]_sigma <= (4/delta)^2 [[F]]_{sigma+delta} [[G]]_{sigma+delta}
        B = bracket(G, F, u)
        b1 = qnorm(B, sigma, u, um, up)
        rb = b1/((4/delta)**2*qnorm(F, sigma+delta, u, um, up)*qnorm(G, sigma+delta, u, um, up))
        worst['bracket / (4/delta)^2 f g'] = max(worst['bracket / (4/delta)^2 f g'], rb)
        # full flow
        tot = 0.0
        cur = G
        fact = 1.0
        terms = []
        for r in range(1, 5):
            cur = bracket(cur, F, u)
            fact *= r
            t = qnorm({m: cscale(c, 1/fact) for m, c in cur.items()}, sigma, u, um, up)
            terms.append(t)
            tot += t
            if len(cur) > 6000:
                break
        ratio = tot/(delta**-2*fn*gn)
        worst['flow / delta^-2 f g'] = max(worst['flow / delta^-2 f g'], ratio)
        # flat version
        ff = fflat(F, sigma+3*delta, u, um)
        gf = qnorm(G, sigma+3*delta, u, um, up, flat=True)
        bf = qnorm(B, sigma, u, um, up, flat=True)
        worst['flat bracket / delta^-2 <F> g'] = max(worst['flat bracket / delta^-2 <F> g'], bf/(delta**-2*ff*gf))
        if trial < 5:
            print("trial", trial, "f=%.3e g=%.3e delta=%.2f terms" % (fn, gn, delta), ["%.2e" % t for t in terms])
    for k, v in worst.items():
        print("max ratio  %-35s %.4f" % (k, v))


if __name__ == "__main__":
    main()
