#!/usr/bin/env python3
"""Test of Lemma 13: recursion Y^(q), F^(q), Z^(q), formula (8.2), orders of T', T'' and signs.

Functions of (theta,y), theta in T^2, y in R^2: dictionaries {(l1,l2,m1,m2): complex}.  P_* = eps * (random real trigonometric
polynomial, |l|<=2, degree <=3 in y).  Exact polynomial algebra (mpmath, 40 digits), true flow of F by a Taylor/RK scheme.
Expected: (N_0+P_*) o phi_F^1 - N_0 - Z = O(eps^{K_2+1}).
"""
import itertools, random
from mpmath import mp, mpf, mpc, matrix, lu_solve, factorial
mp.dps = 40
random.seed(2)
I = [mpf('1.3'), mpf('0.6')]
om = [mpf(1), mpf('0.6180339887498948482045868343656381177203')]

def add(p, k, c):
    p[k] = p.get(k, 0)+c

def clean(p):
    return {k: v for k, v in p.items() if abs(v) > mpf(10)**(-38)}

def lin(*t):
    r = {}
    for c, p in t:
        for k, v in p.items():
            add(r, k, c*v)
    return clean(r)

def br(F, G):
    """{F,G}_I = sum_j I_j^{-1}(F_theta_j G_y_j - F_y_j G_theta_j)"""
    r = {}
    for a, f in F.items():
        for b, g in G.items():
            for j in range(2):
                c = a[j]*b[2+j]-a[2+j]*b[j]
                if c:
                    k = [x+y for x, y in zip(a, b)]
                    k[2+j] -= 1
                    add(r, tuple(k), mpc(0, 1)*c*f*g/I[j])
    return clean(r)

ad = lambda F, G: br(G, F)

def ev(F, th, y):
    s = mpc(0)
    for k, v in F.items():
        s += v*mp.expj(k[0]*th[0]+k[1]*th[1])*y[0]**k[2]*y[1]**k[3]
    return s

def dth(F, j):
    return {k: mpc(0, 1)*k[j]*v for k, v in F.items() if k[j]}

def dy(F, j):
    r = {}
    for k, v in F.items():
        if k[2+j]:
            q = list(k); q[2+j] -= 1
            add(r, tuple(q), v*k[2+j])
    return r

def flow(F, th, y):
    f = [dy(F, 0), dy(F, 1), dth(F, 0), dth(F, 1)]
    def rhs(w):
        return [ev(f[0], w[:2], w[2:]).real/I[0], ev(f[1], w[:2], w[2:]).real/I[1], -ev(f[2], w[:2], w[2:]).real/I[0], -ev(f[3], w[:2], w[2:]).real/I[1]]
    def rk(N):
        w = list(th)+list(y); dt = mpf(1)/N
        for _ in range(N):
            k1 = rhs(w); k2 = rhs([a+dt/2*b for a, b in zip(w, k1)]); k3 = rhs([a+dt/2*b for a, b in zip(w, k2)]); k4 = rhs([a+dt*b for a, b in zip(w, k3)])
            w = [a+dt/6*(p+2*q+2*r+s) for a, p, q, r, s in zip(w, k1, k2, k3, k4)]
        return w
    Ns = [2, 3, 4, 6, 8, 10, 12]
    T = [rk(N) for N in Ns]
    M = matrix(len(Ns), len(Ns))
    for i, N in enumerate(Ns):
        M[i, 0] = 1
        for c in range(1, len(Ns)):
            M[i, c] = (mpf(1)/N)**(c+3)
    return [lu_solve(M, matrix([t[i] for t in T]))[0] for i in range(4)]

base = {}
for l in itertools.product(range(-2, 3), repeat=2):
    if abs(l[0])+abs(l[1]) > 2:
        continue
    for m in itertools.product(range(4), repeat=2):
        if m[0]+m[1] > 3 or (l == (0, 0) and m[0]+m[1] < 2):
            continue
        c = mpc(random.uniform(-1, 1), random.uniform(-1, 1))*mpf(2)**(-m[0]-m[1])
        add(base, l+m, c); add(base, (-l[0], -l[1])+m, c.conjugate())
N0 = {(0, 0, 1, 0): om[0]*I[0], (0, 0, 0, 1): om[1]*I[1]}

def compositions(q, n):
    if n == 0:
        return [()] if q == 0 else []
    if n == 1:
        return [(q,)] if q >= 1 else []
    return [(i,)+c for i in range(1, q-n+2) for c in compositions(q-i, n-1)]

def normal_form(P, K2):
    F, Z = {}, {}
    for q in range(1, K2+1):
        terms = []
        for n in range(2, q+1):
            for c in compositions(q, n):
                X = N0
                for i in reversed(c):
                    X = ad(F[i], X)
                terms.append((1/factorial(n), X))
        for n in range(0, q):
            for c in compositions(q-1, n):
                X = P
                for i in reversed(c):
                    X = ad(F[i], X)
                terms.append((1/factorial(n), X))
        Y = lin(*terms)
        Z[q] = {k: v for k, v in Y.items() if k[0] == k[1] == 0}
        F[q] = {k: v/(mpc(0, 1)*(k[0]*om[0]+k[1]*om[1])) for k, v in Y.items() if (k[0], k[1]) != (0, 0)}
        d = lin((1, ad(F[q], N0)), (-1, Z[q]), (1, Y))
        assert all(abs(v) < mpf(10)**-30 for v in d.values()), "ad_F N_0 = Z - Y violated"
        for k, v in F[q].items():
            assert abs(F[q][(-k[0], -k[1], k[2], k[3])]-mpc(v).conjugate()) < mpf(10)**-30
    return lin(*[(1, f) for f in F.values()]), lin(*[(1, z) for z in Z.values()])

th, y = [mpf('0.4'), mpf('-1.1')], [mpf('0.3'), mpf('-0.5')]
for K2 in (1, 2, 3):
    prev = None
    for eps in ('1e-3', '1e-4'):
        P = {k: mpf(eps)*v for k, v in base.items()}
        F, Z = normal_form(P, K2)
        w = flow(F, th, y)
        H = lin((1, N0), (1, P))
        err = abs(ev(H, w[:2], w[2:])-ev(lin((1, N0), (1, Z)), th, y))
        o = "" if prev is None else "   order %.3f (expected %d)" % (float(mp.log10(prev/err)), K2+1)
        print(f"K_2={K2}, eps={eps}: |(N_0+P_*) o phi_F - N_0 - Z| = {mp.nstr(err,4)}{o}")
        prev = err
