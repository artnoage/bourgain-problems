"""Check of the reduction (30.12): vector field of  Lambda + Z4 + Z6 + M*P  on C^E, computed directly from  i dw/dt = dH/d(bar w)
(H as a function of w, bar w; derivatives by exact formulas for monomials), against  x' = d_p H, p' = -d_x H  with H from (30.12).
E = C_0 u C_1 without the switch modes of C_0 (m = 1), J^0 as in (15.8), some of the active harmonics of Part 3, 50 digits (mpmath).
No time integration."""
import random
from mpmath import mp, mpf, mpc, matrix, sqrt, exp, cos, sin
mp.dps = 50
random.seed(5)
rnd = lambda a, b: mpf(random.randint(0, 10**12)) / 10**12 * (b - a) + a
weak, switch = {9, 11, 19, 21, 23}, {33, 39}
E = [n for n in range(88) if not (n in switch)]
idx = {n: i for i, n in enumerate(E)}


def kv(**kw):
    return {int(a[1:]): b for a, b in kw.items()}


base = {
    'L1': (kv(n2=-1, n8=1, n14=1, n24=-1, n38=-1, n42=1), -1),
    'L2': (kv(n35=1, n37=-1, n68=-1, n76=1, n81=1, n87=-1), -1),
    'L3': (kv(n0=1, n14=-1, n15=-1, n36=1, n59=1, n66=-1), -1),
    'kA': (kv(n20=1, n21=-2, n23=2, n24=-1), -1),
    'kB': (kv(n8=1, n9=-2, n11=2, n12=-1), -1),
    'kP': (kv(n4=-1, n9=1, n11=1, n21=-1, n23=-1, n28=1), mpf(1) / 2),
    'kM': (kv(n4=1, n9=-2, n19=2, n24=-1), mpf(1) / 2),
    'S1': (kv(n68=1, n71=-1, n72=-1, n77=1, n81=1, n83=-1), -1),      # S^1 translated by 44
}
harm = [v for v in base.values()] + [({n + 44: c for n, c in base[a][0].items()}, base[a][1]) for a in ('kA', 'kB', 'kP', 'kM', 'L1')]
for k, g in harm:
    assert sum(k.values()) == 0 == sum(n * c for n, c in k.items()) == sum(n * n * c for n, c in k.items()) and sum(map(abs, k.values())) == 6
    assert all(n in idx for n in k)


def dZ6(I, lam):       # dZ6/dI_n for (30.10)
    out = []
    for a in E:
        s = mpf(0)
        for b in E:
            if a != b:
                s += (2 * I[idx[a]] * I[idx[b]] + I[idx[b]] ** 2) / mpf((a - b) ** 2)
        out.append(-lam ** 2 / 2 * s)
    return out


def field(w, lam):     # dw/dt = -i dH/d bar w
    n = len(E)
    I = [abs(z) ** 2 for z in w]
    M = sum(I)
    # P = lam * sum g Re z_k,  z_k = prod_{k>0} bar w^k prod_{k<0} w^{-k}
    P = mpf(0)
    dP = [mpc(0)] * n
    for k, g in harm:
        z = mpc(1)
        for m, c in k.items():
            z *= (w[idx[m]].conjugate() if c > 0 else w[idx[m]]) ** abs(c)
        P += lam * g * z.real
        for m, c in k.items():                      # Re z = (z + bar z)/2; d/d bar w of z (c>0) or of bar z (c<0)
            zz = z if c > 0 else z.conjugate()
            dP[idx[m]] += lam * g * abs(c) * zz / (2 * w[idx[m]].conjugate())
    d6 = dZ6(I, lam)
    out = []
    for i, a in enumerate(E):
        dH = (a * a + 2 * lam * M - lam * I[i] + d6[i]) * w[i] + M * dP[i] + P * w[i]
        out.append(mpc(0, -1) * dH)
    return out, I, M


def rank_basis(vs):    # orthonormal basis (Gram-Schmidt) of span(vs)
    B = []
    for v in vs:
        v = [mpf(x) for x in v]
        for _ in range(2):
            for b in B:
                s = sum(x * y for x, y in zip(v, b))
                v = [x - s * y for x, y in zip(v, b)]
        nn = sqrt(sum(x * x for x in v))
        if nn > mpf(10) ** (-20):
            B.append([x / nn for x in v])
    return B


ind = lambda f: [1 if f(n) else 0 for n in E]
cell = lambda n: n // 44
cls = lambda n: 'w' if n % 44 in weak else 's' if n % 44 in switch else 'r'
E += [33 + 44, 39 + 44] if (33 + 44) not in E else []
idx = {n: i for i, n in enumerate(E)}
N = rank_basis([ind(lambda n, j=j, c=c: cell(n) == j and cls(n) == c) for j in (0, 1) for c in 'rw'] + [ind(lambda n: cell(n) == 1 and cls(n) == 's'),
               ind(lambda n: n % 2), list(E), [n * n for n in E]])
projH = lambda v: [x - sum(s * b[i] for s, b in zip([sum(p * q for p, q in zip(v, b)) for b in N], N)) for i, x in enumerate(v)]
rho, gg = mpf(1) / 7, mpf(1) / 20
J0 = [max(mpf(2) ** (-cell(n)), rho) * (gg if cls(n) == 'w' else 1) for n in E]
assert max(map(abs, projH(J0))) < mpf(10) ** (-40)          # J^0 in N
mu0 = sum(J0)
for lam in (mpf('0.7'), mpf('-1.3')):
    eps = mpf('0.2')
    eh = mu0 ** (-mpf(1) / 4) * eps
    eps1 = eps ** 2
    p = projH([rnd(-1, 1) * j / 5 for j in J0])
    J = [a + b for a, b in zip(J0, p)]
    th = [rnd(0, 6) for _ in E]
    w = [eh * sqrt(j) * exp(mpc(0, -t)) for j, t in zip(J, th)]
    dw, I, M = field(w, lam)
    dI = [2 * (z.conjugate() * d).real for z, d in zip(w, dw)]
    dth = [-(d / z).imag for z, d in zip(w, dw)]
    s = -lam * eh ** 2                                      # sigma = s t
    dJ = [x / eh ** 2 / s for x in dI]
    dx = projH([(t - (n * n + 2 * lam * M)) / s for n, t in zip(E, dth)])
    # right sides from (30.12)
    kd = lambda k, v: sum(c * v[idx[n]] for n, c in k.items())
    dpH = list(p)
    k6 = [-x / lam for x in dZ6(J, lam)]                    # dk/dJ, since k(J) = -Z6(J)/lam
    dpH = [a + eh ** 2 * b for a, b in zip(dpH, k6)]
    dxH = [mpf(0)] * len(E)
    for k, g in harm:
        A = mpf(1)
        for n, c in k.items():
            A *= J[idx[n]] ** (mpf(abs(c)) / 2)
        for n, c in k.items():
            dpH[idx[n]] += -eps1 ** 2 * g * A * mpf(abs(c)) / 2 / J[idx[n]] * cos(kd(k, th))
            dxH[idx[n]] += eps1 ** 2 * g * A * c * sin(kd(k, th))
    e1 = max(abs(a - b) for a, b in zip(dx, projH(dpH)))
    e2 = max(abs(a + b) for a, b in zip(dJ, dxH))
    e3 = max(map(abs, [a - b for a, b in zip(dJ, projH(dJ))]))
    print('lambda =', mp.nstr(lam, 3), ' mu_0 =', mp.nstr(mu0, 6), ' |x\' - d_pH| =', mp.nstr(e1, 3), ' |p\' + d_xH| =', mp.nstr(e2, 3),
          ' part of J\' in N:', mp.nstr(e3, 3), ' size of p\':', mp.nstr(max(map(abs, dxH)), 3))
