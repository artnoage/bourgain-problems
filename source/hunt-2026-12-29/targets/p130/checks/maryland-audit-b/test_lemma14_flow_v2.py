"""
Sizes in the second normal form (Lemma 14) in the worst case: a sextic resonance l=(1,2,-3), |l|=6 > p=5,
with l.lambda = 0, and the given point chosen such that l.omega^B is about 2 nu (the smallest value admitted
by (2) of Lemma 11).  3 modes, varsigma=0, beta=0, n_*=3/2, kappa=1/16.  One value of eta.

Prints for q=1,2,3 the l^1 size and the l^s size (s=1/10) of Y^(q)/(nu I), F^(q)/I  and the local exponents
d log / d log A, to be compared with the exponents 2 q kappa of Lemma 14 (they must be >= 2 q kappa).
"""
import sys, math
from math import factorial
import numpy as np
from mpmath import mp, mpf, mpc

mp.dps = 30
n = 3
s_ = 0.1
kap = 1 / 16
nst = 1.5
lam = [1.2345678, -0.7391, None]
lam[2] = (lam[0] + 2 * lam[1]) / 3           # l=(1,2,-3): l.lambda = 0
B = np.array([[1.3, 0.05, -0.04], [0.05, -1.1, 0.03], [-0.04, 0.03, 1.7]])
I1 = 1j


def mon(js, ks):
    a, b = [0] * n, [0] * n
    for j in js:
        a[j] += 1
    for k in ks:
        b[k] += 1
    return (tuple(a), tuple(b))


def padd(A, C, c=1):
    r = dict(A)
    for k, v in C.items():
        r[k] = r.get(k, 0) + c * v
    return r


def conjp(G):
    return {(b, a): complex(v).conjugate() for (a, b), v in G.items()}


def pbr(G, H):
    r = {}
    for (a, b), g in G.items():
        for (a2, b2), h in H.items():
            for j in range(n):
                c = a[j] * b2[j] - b[j] * a2[j]
                if c:
                    k = (tuple(x + y - (i == j) for i, (x, y) in enumerate(zip(a, a2))),
                         tuple(x + y - (i == j) for i, (x, y) in enumerate(zip(b, b2))))
                    r[k] = r.get(k, 0) - 1j * c * g * h
    return r


Nl = {mon([j], [j]): lam[j] for j in range(n)}
P4 = {}
for i in range(n):
    for j in range(n):
        k = mon([i, j], [i, j])
        P4[k] = P4.get(k, 0) + B[i][j] / 2
nd = {mon([0, 0], [1, 2]): 0.31 + 0.12j, mon([0, 1], [1, 2]): -0.21 + 0.4j, mon([0, 1], [2, 2]): 0.17 - 0.3j,
      mon([1, 1], [0, 2]): 0.25 + 0.05j}
P4 = padd(P4, padd(nd, conjp(nd)))
nd6 = {mon([0, 1, 1], [2, 2, 2]): 0.8 + 0.5j, mon([0, 1, 2], [2, 2, 2]): -0.3 + 0.1j}      # first one is resonant
P6 = padd(nd6, conjp(nd6))
div = lambda k: sum((k[0][j] - k[1][j]) * lam[j] for j in range(n))
Z4 = {k: v for k, v in P4.items() if k[0] == k[1]}
F4 = {k: 1j * v / div(k) for k, v in P4.items() if k[0] != k[1]}
print("smallest |l.lambda| among the quartic monomials:", min(abs(div(k)) for k in F4))
K1 = 2
S, term, adJ = {}, padd(padd(Nl, P4), P6), []
for k in range(K1 + 1):
    S = padd(S, term, 1 / factorial(k))
    term = pbr(term, F4)
T1 = {k: v for k, v in S.items() if sum(k[0]) + sum(k[1]) > 5}
for j in range(n):
    t = {mon([j], [j]): 1.0}
    lst = [t]
    for k in range(K1):
        t = pbr(t, F4)
        lst.append(t)
    adJ.append(lst)


def pev(G, u):
    s = 0
    for (a, b), c in G.items():
        t = c
        for j in range(n):
            t *= u[j] ** a[j] * u[j].conjugate() ** b[j]
        s += t
    return s


def add(A, C, c=1.0):
    r = dict(A)
    for k, v in C.items():
        r[k] = r.get(k, 0) + c * v
    return r


def br(F, G, Iu, cut):
    r = {}
    for (l, m), f in F.items():
        for (l2, m2), g in G.items():
            for j in range(n):
                c = l[j] * m2[j] - m[j] * l2[j]
                if c:
                    k = (tuple(a + b for a, b in zip(l, l2)), tuple(a + b - (i == j) for i, (a, b) in enumerate(zip(m, m2))))
                    if sum(k[1]) <= MY:
                        r[k] = r.get(k, 0) + 1j * c * f * g / Iu[j]
    return {k: v for k, v in r.items() if abs(v) > cut}


MY = 5
zero = (0,) * n
cj = np.array([1.0, 0.6, 0.35])
th0 = [0.7, 2.1, -1.3]


def comps(total, parts):
    if parts == 0:
        if total == 0:
            yield ()
        return
    for a in range(1, total - parts + 2):
        for rest in comps(total - a, parts - 1):
            yield (a,) + rest


def run(A, K2=3):
    a = A * cj
    nu, Iu = a ** (nst - 3 * kap), a ** (nst - kap)
    lres = np.array([1, 2, -3])
    target = 2 * nu.max()

    # choose xi_0 such that l.omega^B = 2 nu(l)
    def data(x0):
        xi = np.array([x0 * a[0], 0.8 * a[1], 0.8 * a[2]])
        u = [math.sqrt(xi[j]) * complex(math.cos(th0[j]), -math.sin(th0[j])) for j in range(n)]
        xp = np.array([sum((-1) ** k * pev(adJ[j][k], u).real / factorial(k) for k in range(K1 + 1)) for j in range(n)])
        return xi, xp, B @ xp                      # B xp = omega^B - lambda

    xi2 = [0.8 * a[1], 0.8 * a[2]]
    f = lambda x0: float(lres @ data(x0)[2]) - target
    lo, hi = -5.0, 5.0
    # solve approximately linear equation with the first actions possibly outside the annulus: allow scaling of B row
    xs = np.linspace(0.05, 6, 400)
    fs = [f(x) for x in xs]
    sol = None
    for i in range(len(xs) - 1):
        if fs[i] * fs[i + 1] <= 0:
            lo, hi = xs[i], xs[i + 1]
            for _ in range(200):
                mid = 0.5 * (lo + hi)
                if f(lo) * f(mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            sol = 0.5 * (lo + hi)
            break
    if sol is None:
        raise SystemExit("no resonance found: %r" % ((min(fs), max(fs)),))
    xi, xp, dom = data(sol)
    om = np.array(lam) + dom
    lom = lambda l: float(sum(l[j] * lam[j] for j in range(n)) if tuple(l) != tuple(lres) and tuple(l) != tuple(-lres) else 0.0) + float(np.dot(l, dom))
    # P_* as Fourier-Taylor series in (theta,y)
    Ps = {}
    for (aa, bb), c in T1.items():
        l = tuple(-(x - y) for x, y in zip(aa, bb))
        fac = []
        for j in range(n):
            e = (aa[j] + bb[j]) / 2
            co, cur = [], xp[j] ** e
            for m in range(MY + 1):
                co.append(cur)
                cur = cur * (e - m) / (m + 1) * Iu[j] / xp[j]
            fac.append(co)
        for m0 in range(MY + 1):
            for m1 in range(MY + 1 - m0):
                for m2 in range(MY + 1 - m0 - m1):
                    v = c * fac[0][m0] * fac[1][m1] * fac[2][m2]
                    k = (l, (m0, m1, m2))
                    Ps[k] = Ps.get(k, 0) + v
    for i in range(n):
        for j in range(n):
            m = tuple((k == i) + (k == j) for k in range(n))
            Ps[(zero, m)] = Ps.get((zero, m), 0) + 0.5 * B[i][j] * Iu[i] * Iu[j]
    Ps.pop((zero, zero), None)
    U = float(nu.min() * Iu.min())
    cut = CUT * U
    Ps = {k: v for k, v in Ps.items() if abs(v) > cut}
    F, Z, Y = {}, {}, {}

    def chain(qs, G):
        for q in reversed(qs):
            G = br(G, F[q], Iu, cut * 1e-3)
        return G

    out = []
    mind = 1e9
    for q in range(1, K2 + 1):
        y = {}
        for k in range(2, q + 1):
            for qs in comps(q, k):
                inner = add(Z[qs[-1]], Y[qs[-1]], -1.0)      # ad_{F^(qk)} N_0 = Z - Y
                y = add(y, chain(qs[:-1], inner), 1 / factorial(k))
        for k in range(0, q):
            for qs in comps(q - 1, k):
                y = add(y, chain(qs, Ps), 1 / factorial(k))
        y.pop((zero, zero), None)
        Y[q] = {k: v for k, v in y.items() if abs(v) > cut * 1e-3}
        Z[q] = {k: v for k, v in Y[q].items() if k[0] == zero}
        F[q] = {}
        for (l, m), v in Y[q].items():
            if l != zero:
                d = lom(l)
                mind = min(mind, abs(d))
                F[q][(l, m)] = v / (1j * d)
        l1 = lambda G: sum(abs(v) for v in G.values())
        ls = lambda G: sum(abs(v) ** s_ for v in G.values()) ** (1 / s_)
        out.append((l1(Y[q]) / U, l1(F[q]) / Iu.min(), len(Y[q])))
    return out, mind / nu.max(), sol, dict(lom=lom, F=F, Z=Z, Ps=Ps, Iu=Iu, nu=nu, om=om, U=U, lam=lam, dom=dom)




def ev(G, th, y, grad=False):
    """value (and theta-, y-gradients) of the series G at real points"""
    ks = np.array([k[0] for k in G]); ms = np.array([k[1] for k in G]); cs = np.array(list(G.values()))
    ph = np.exp(1j * (ks @ th))
    pw = np.ones(len(cs))
    for j in range(n):
        pw = pw * y[j] ** ms[:, j]
    t = cs * ph * pw
    if not grad:
        return t.sum().real
    gth = np.array([(1j * ks[:, j] * t).sum().real for j in range(n)])
    gy = np.array([(ms[:, j] * t).sum().real / y[j] for j in range(n)])
    return gth, gy


CUT = 1e-8
rngp = np.random.default_rng(5)
pts = [(rngp.uniform(0, 2 * math.pi, 3)) for _ in range(12)]
y0 = np.array([0.7, -0.45, 0.6])
# mode "old": F truncated at 1e-12 max|F| (this drops nonresonant terms of relative size 1e-12 max|F| |l.omega|/(nu I));
# mode "new": a coefficient F_{l,m} is dropped only if |l.omega F_{l,m}| < 1e-9 nu I.
# In both modes N_0 o phi - N_0 is computed (i) directly and (ii) as the integral of {N_0,F} along the flow,
# which has no cancellation between the numbers omega_j.
for K2 in (1, 2, 3):
    prev = {}
    for A in (1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9, 1e-10):
        out, md, sol, d = run(A, K2)
        F0 = {}
        for q in d["F"]:
            F0 = add(F0, d["F"][q])
        Z = {}
        for q in d["Z"]:
            Z = add(Z, d["Z"][q])
        Iu, lom, U = d["Iu"], d["lom"], d["U"]
        om = np.array(d["lam"]) + d["dom"]
        cF = max(abs(v) for v in F0.values())
        for mode in ("old", "new"):
            if mode == "old":
                F = {k: v for k, v in F0.items() if abs(v) > 1e-12 * cF}
            else:
                F = {k: v for k, v in F0.items() if abs(v * lom(k[0])) > 1e-9 * U}
            NF = {k: -1j * lom(k[0]) * v for k, v in F.items()}        # {N_0,F}_I = -sum omega_j d_theta_j F
            direct, integral = [], []
            for th in pts:
                t, y, w = th.copy(), y0.copy(), 0.0
                nst_ = 40
                h = 1.0 / nst_

                def f(t, y):
                    gt, gy = ev(F, t, y, True)
                    return gy / Iu, -gt / Iu, ev(NF, t, y)
                for _ in range(nst_):
                    k1 = f(t, y); k2 = f(t + h / 2 * k1[0], y + h / 2 * k1[1])
                    k3 = f(t + h / 2 * k2[0], y + h / 2 * k2[1]); k4 = f(t + h * k3[0], y + h * k3[1])
                    t = t + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
                    y = y + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
                    w = w + h / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
                rest = ev(d["Ps"], t, y) - ev(Z, th, y0)
                direct.append((float(np.sum(om * Iu * (y - y0))) + rest) / U)
                integral.append((w + rest) / U)
            Td, Ti = max(abs(np.array(direct))), max(abs(np.array(integral)))
            s = "K2=%d A=%.0e %s terms %5d |T|/(nu I): direct %.3e integral %.3e" % (K2, A, mode, len(F), Td, Ti)
            if mode in prev:
                s += "   exponents %.3f %.3f (claimed >= %.3f)" % (math.log(Td / prev[mode][0]) / math.log(0.1),
                                                                  math.log(Ti / prev[mode][1]) / math.log(0.1), 2 * (K2 + 1) * kap)
            print(s, flush=True)
            prev[mode] = (Td, Ti)
