r"""Second, independent implementation, D=1, O(N) arithmetic with mpfr numbers.
Lemma 5 with ALL hypotheses verified on the sample: (E1) for Lambda and Lambda\{z}; (E2), (E3), (E5) for the z of the lemma; (E4) for all modes and all sites;
(4.7) with C_1 = 1000.  Conclusions are then tested for ALL modes with centre in the inner half at once
(i_1 = mode with the largest centre there, S = any subset containing i_1), and (b) for all pairs.
Usage: python3 t11b_full_D1_lowmem.py R d B seed m KIND
Same as t11_full_D1.py, but eigenvectors are not stored (memory)."""
import sys, time, math, random
import numpy as np
from scipy.linalg import eigh_tridiagonal
import gmpy2
from gmpy2 import mpfr

R, d, B, seed, m, kind = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
DIG = 240
gmpy2.get_context().precision = int(DIG * 3.33)
rng = random.Random(seed)
N = 2 * R + 1
t0 = time.time()
sites = list(range(-R, R + 1))
if kind == 'random':
    V = {x: rng.uniform(-B, B) for x in sites}
elif kind == 'sym':
    V = {}
    for x in sites:
        V[x] = V[-x] + 1e-2 * rng.uniform(-1, 1) if -x in V else rng.uniform(-B + .01, B - .01)
elif kind == 'plateau':
    V = {x: (rng.uniform(-B, B) if x % 5 >= 3 else 0.02 * rng.uniform(-1, 1)) for x in sites}
elif kind == 'twolevel':
    V = {x: rng.choice([-1, 1]) * B / 2 + 0.3 * rng.uniform(-1, 1) for x in sites}
elif kind == 'blocks':
    pat = [rng.uniform(-B + .05, B - .05) for _ in range(7)]
    V = {x: pat[x % 7] + 5e-2 * rng.uniform(-1, 1) for x in sites}
assert R >= 8 * d + 6

def solve(diag, b):
    """(T) x = b, T tridiagonal with off-diagonals 1, elimination without pivoting"""
    n = len(diag)
    c = [None] * n; y = [None] * n
    piv = diag[0]
    c[0] = 1 / piv; y[0] = b[0] * c[0]
    for i in range(1, n):
        piv = diag[i] - c[i - 1]
        c[i] = 1 / piv
        y[i] = (b[i] - y[i - 1]) * c[i]
    for i in range(n - 2, -1, -1):
        y[i] -= c[i] * y[i + 1]
    return y

def modes(ss, keep=lambda k, E, x: (E, x), only=None):
    """all eigenpairs of H on the interval ss, refined by Rayleigh quotient iteration; keep() says what is stored"""
    n = len(ss)
    dv = [mpfr(V[x]) for x in ss]
    if n == 1:
        return [keep(0, dv[0], [mpfr(1)])]
    w, U = eigh_tridiagonal(np.array([V[x] for x in ss]), np.ones(n - 1))
    out = []
    for k in (range(n) if only is None else only):
        E = mpfr(float(w[k])); x = [mpfr(float(t)) for t in U[:, k]]
        for it in range(8):
            y = solve([q - E for q in dv], x)
            nn = gmpy2.sqrt(sum(t * t for t in y))
            yx = sum(a * b for a, b in zip(y, x)) / (nn * nn)
            x = [t / nn for t in y]
            E = E + yx if it == 0 else sum(dv[i] * x[i] * x[i] for i in range(n)) + 2 * sum(x[i] * x[i + 1] for i in range(n - 1))
            r = max(abs((dv[i] - E) * x[i] + (x[i - 1] if i else 0) + (x[i + 1] if i < n - 1 else 0)) for i in range(n))
            if r < mpfr(10) ** (-(DIG - 25)): break
        assert abs(float(E) - w[k]) < 1e-9 and r < mpfr(10) ** (-(DIG - 30)), (k, float(E), w[k], float(r))
        out.append(keep(k, E, x))
    return out

def keepL(k, E, x):
    ax = [abs(t) for t in x]
    c = max(range(N), key=lambda i: ax[i])
    return E, sites[c], max(ax[i] for i in range(N) if abs(i - c) >= d)
ML = modes(sites, keepL)
centre = [t[1] for t in ML]
eta4 = max(t[2] for t in ML)
gL = min(float(ML[i + 1][0] - ML[i][0]) for i in range(N - 1))
inner = [i for i in range(N) if abs(centre[i]) <= R / 2]
i1 = max(inner, key=lambda i: centre[i]); a = centre[i1]
D0 = 2 * B + 4
vec1 = modes(sites, only=[i1])[0][1]
phi = {x: vec1[k] for k, x in enumerate(sites)}
y = a; steps = 0
while y < a + 3 * d:
    best = max([y + 1, y + 2], key=lambda w: abs(phi[w]))
    assert abs(phi[best]) >= abs(phi[y]) / mpfr(D0)
    y = best; steps += 1
z = y
assert steps <= 3 * d and z + d + 1 <= R and z <= a + 3 * d + 1
left, right = list(range(-R, z)), list(range(z + 1, R + 1))
dbl = lambda ss: eigh_tridiagonal(np.array([V[x] for x in ss]), np.ones(len(ss) - 1))
wl, Ul = dbl(left)
wr, _ = dbl(right)
ev1 = sorted(list(wl) + list(wr))
g1 = min(float(ev1[i + 1] - ev1[i]) for i in range(len(ev1) - 1))
Lo, Ro = list(range(-R, z - d)), list(range(z + d + 1, R + 1))
onlyE = lambda k, E, x: E
MLo, MRo = modes(Lo, onlyE), modes(Ro, onlyE)
out = MLo + MRo
bl, br = list(range(z - 1, z - d - 1, -1)), list(range(z + 1, z + d + 1))      # ordered away from z
Mbl, Mbr = modes(bl), modes(br)
ins = [e for e, _ in Mbl] + [e for e, _ in Mbr] + [e for e, _ in modes(bl[1:])] + [e for e, _ in modes(br[1:])]
fo, fi = np.array([float(e) for e in out]), np.array([float(e) for e in ins])
g2 = float(np.min(np.abs(fo[:, None] - fi[None, :])))
gamma = min(gL, g1, g2, 1.0) * (1 - 1e-9)
def cf(E, ss):
    r = mpfr(0)
    for s in reversed(ss):
        r = 1 / (E - mpfr(V[s]) - r)
    return r
Phi = lambda E: E - cf(E, bl) - cf(E, br)
Ph = [Phi(e) for e in out]
order = sorted(range(len(out)), key=lambda k: Ph[k])
s2 = None
for u in range(len(order)):
    for w in range(u + 1, len(order)):
        dphi = Ph[order[w]] - Ph[order[u]]
        if s2 is not None and dphi >= s2: break
        if abs(out[order[w]] - out[order[u]]) >= gamma / 2:
            s2 = dphi; break
sigma = min(float(s2) / 2, gamma / 4)
s1 = sigma / (2 * math.sqrt(m))
eta5 = max(sum(abs(x[0] * x[-1]) for _, x in Mbl), sum(abs(x[0] * x[-1]) for _, x in Mbr))
eta = max(eta4, eta5)
hyp = 1000 * math.sqrt(N) * eta <= mpfr(s1) ** 2 * mpfr(gamma) ** 4
# conclusions for all modes in the inner half
th2 = (12 * eta / mpfr(gamma)) ** 2
dvl = [mpfr(V[x]) for x in left]
nl = len(left)
fl = wl; flo = np.array([float(e) for e in MLo])
def left_mode(k):
    E = mpfr(float(wl[k])); x = [mpfr(float(t)) for t in Ul[:, k]]
    for it in range(8):
        y = solve([q - E for q in dvl], x)
        nn = gmpy2.sqrt(sum(t * t for t in y)); yx = sum(a * b for a, b in zip(y, x)) / (nn * nn)
        x = [t / nn for t in y]
        E = E + yx if it == 0 else sum(dvl[i] * x[i] * x[i] for i in range(nl)) + 2 * sum(x[i] * x[i + 1] for i in range(nl - 1))
        r = max(abs((dvl[i] - E) * x[i] + (x[i - 1] if i else 0) + (x[i + 1] if i < nl - 1 else 0)) for i in range(nl))
        if r < mpfr(10) ** (-(DIG - 25)): break
    assert abs(float(E) - wl[k]) < 1e-9 and r < mpfr(10) ** (-(DIG - 30))
    return E, x
res = dict(lam=mpfr(0), c=mpfr(0), lamt=mpfr(0), vphi=mpfr(0), nearVz=None)
vj, jj, cends = [], [], {}
for i in inner:
    E = ML[i][0]
    j = int(np.argmin(np.abs(fl - float(E)))); lj, psi = left_mode(j); jj.append(j); cends[j] = psi[-1] ** 2
    res['lam'] = max(res['lam'], abs(E - lj) / (2 * eta))
    cj = psi[-1] ** 2
    res['c'] = max(res['c'], cj / th2)
    # reduced resolvent at the last site of the left chain: fix h(p)=0, then project
    p = max(range(nl), key=lambda k: abs(psi[k]))
    rhs = [-psi[-1] * t for t in psi]; rhs[-1] += 1
    h = [mpfr(0)] * nl
    if p > 0:
        h[:p] = [-t for t in solve([q - lj for q in dvl[:p]], rhs[:p])]
    if p < nl - 1:
        h[p + 1:] = [-t for t in solve([q - lj for q in dvl[p + 1:]], rhs[p + 1:])]
    al = sum(s * t for s, t in zip(psi, h))
    hend = h[-1] - al * psi[-1]
    v = lj - hend - cf(lj, right)
    vj.append(v)
    dvz = abs(mpfr(V[z]) - v)
    res['nearVz'] = dvz if res['nearVz'] is None else min(res['nearVz'], dvz)
    lt = MLo[int(np.argmin(np.abs(flo - float(lj))))]
    res['lamt'] = max(res['lamt'], abs(lj - lt) / (4 * math.sqrt(N) * eta))
    res['vphi'] = max(res['vphi'], abs(v - Phi(lt)) * mpfr(gamma) ** 2 / (76 * math.sqrt(N) * eta))
inj = len(set(jj)) == len(jj)
sv = sorted(vj); sep = min(sv[k + 1] - sv[k] for k in range(len(sv) - 1))
j1 = jj[inner.index(i1)]; c1 = cends[j1]
xi = mpfr(s1) ** 2 * mpfr(D0) ** (-6 * d) / (2 * N)
f = lambda t: gmpy2.digits(t, 10, 3)[0][:3] + 'e%d' % (gmpy2.digits(t, 10, 3)[1] - 3) if t != 0 else '0'
ok = inj and res['lam'] <= 1 and res['c'] <= 1 and res['lamt'] <= 1 and res['vphi'] <= 1 and res['nearVz'] >= s1 and sep >= sigma and c1 >= xi
print(f"{kind} seed={seed} N={N} d={d} m={m}: gamma={gamma:.2e} sigma={sigma:.2e} eta4={f(eta4)} eta5={f(eta5)}; (4.7), C1=1000: {bool(hyp)}\n"
      f"   modes in the inner half: {len(inner)}, i_1 centre {a}, z={z}; injective {inj}; max |E-lam|/(2 eta)={f(res['lam'])}; max c/theta^2={f(res['c'])}; min|V_z-v_j|/sigma1={float(res['nearVz']/mpfr(s1)):.2e}\n"
      f"   max |lam-lam~|/(4 sqrt N eta)={f(res['lamt'])}; max |v-Phi(lam~)|/(76 sqrt N eta/gamma^2)={f(res['vphi'])}; min_(i<i')|v-v'|/sigma={float(sep/mpfr(sigma)):.3f}; c_(i1)={f(c1)} >= xi={f(xi)}\n"
      f"   {'ALL CONCLUSIONS HOLD' if ok else 'VIOLATION'}   ({time.time()-t0:.0f}s)", flush=True)
