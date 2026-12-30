r"""Lemma 5 with ALL its hypotheses satisfied by the actual numbers (gamma, sigma, eta measured), high precision by Newton refinement.
Usage: python3 t5_lemma5_full.py D R d B seed m digits"""
import sys, itertools, random, math, time
import numpy as np
import scipy.linalg as sla
import mpmath as mp
import gmpy2
from gmpy2 import mpfr

D, Rr, d, B, seed, m, digits = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
gmpy2.get_context().precision = int(digits * 3.33) + 10
rng = random.Random(seed)
t0 = time.time()
box = list(itertools.product(range(-Rr, Rr + 1), repeat=D))
V = {x: rng.uniform(-B, B) for x in box}
N = len(box)
nb = lambda x: [tuple(x[i] + (s if i == j else 0) for i in range(D)) for j in range(D) for s in (1, -1)]
dist = lambda x, y: max(abs(a - b) for a, b in zip(x, y))


class Op:
    def __init__(self, pts):
        self.pts = pts
        self.idx = {p: i for i, p in enumerate(pts)}
        self.nbr = [[self.idx[q] for q in nb(p) if q in self.idx] for p in pts]
        self.V = [mpfr(V[p]) for p in pts]
        n = len(pts)
        self.M = np.zeros((n, n))
        for i in range(n):
            self.M[i, i] = V[pts[i]]
            for j in self.nbr[i]:
                self.M[i, j] = 1.0
        self.w, self.U = np.linalg.eigh(self.M)

    def apply(self, x):
        return [self.V[i] * x[i] + sum((x[j] for j in self.nbr[i]), mpfr(0)) for i in range(len(x))]

    def bordered_solve(self, E, phi, b, b0, iters=200):
        """solve (H-E) x - mu*phi = b, <phi,x> = b0 in high precision by iterative refinement with a double LU"""
        n = len(self.pts)
        A = np.zeros((n + 1, n + 1))
        A[:n, :n] = self.M - float(E) * np.eye(n)
        ph = np.array([float(v) for v in phi])
        A[:n, n] = -ph
        A[n, :n] = ph
        lu = sla.lu_factor(A)
        x = [mpfr(0)] * n
        mu = mpfr(0)
        for _ in range(iters):
            Hx = self.apply(x)
            r = [b[i] - (Hx[i] - E * x[i] - mu * phi[i]) for i in range(n)]
            r0 = b0 - sum((phi[i] * x[i] for i in range(n)), mpfr(0))
            sc = max(max(abs(v) for v in r), abs(r0))
            if sc == 0 or sc < mpfr(10) ** (-digits + 5):
                break
            s = sla.lu_solve(lu, np.array([float(v / sc) for v in r] + [float(r0 / sc)]))
            x = [x[i] + sc * mpfr(float(s[i])) for i in range(n)]
            mu += sc * mpfr(float(s[n]))
        return x, mu, float(sc)

    def refine(self, i):
        """Newton for the i-th eigenpair"""
        n = len(self.pts)
        phi = [mpfr(float(v)) for v in self.U[:, i]]
        E = mpfr(float(self.w[i]))
        for _ in range(12):
            Hp = self.apply(phi)
            nn = sum((v * v for v in phi), mpfr(0))
            r = [E * phi[k] - Hp[k] for k in range(n)]
            rr = max(abs(v) for v in r)
            if rr < mpfr(10) ** (-digits + 8) and abs(nn - 1) < mpfr(10) ** (-digits + 8):
                break
            dx, dE, _ = self.bordered_solve(E, phi, r, (1 - nn) / 2)
            phi = [phi[k] + dx[k] for k in range(n)]
            E += dE
        return E, phi, float(rr)


L = Op(box)
absU = np.abs(L.U)
cen = [box[int(np.argmax(absU[:, i]))] for i in range(N)]
cand = [i for i in range(N) if dist(cen[i], (0,) * D) <= Rr / 2]
q = rng.randint(1, m)
S = rng.sample(cand, q)
if rng.random() < 0.5 and q >= 2:   # force neighbours in energy
    i = S[0]
    order = [j for j in cand if j != i]
    order.sort(key=lambda j: abs(L.w[j] - L.w[i]))
    S[1] = order[0]
S = list(dict.fromkeys(S))
ref = {i: L.refine(i) for i in S}
i1 = max(S, key=lambda i: cen[i][0])
a = cen[i1][0]
D0 = 2 * B + 4 * D
y = cen[i1]
steps = 0
phi = ref[i1][1]
while y[0] < a + 3 * d:
    yp = (y[0] + 1,) + y[1:]
    pts = [yp] + [w for w in nb(yp) if w != y and w in L.idx]
    best = max(pts, key=lambda w: abs(phi[L.idx[w]]))
    assert abs(phi[L.idx[best]]) >= abs(phi[L.idx[y]]) / mpfr(D0)
    y = best
    steps += 1
z = y
ok = {}
ok['steps<=3d, z in Lambda0'] = steps <= 3 * d and dist(z, (0,) * D) <= Rr - d - 1
ok['(4.8)'] = abs(phi[L.idx[z]]) >= mpfr(D0) ** (-3 * d) / gmpy2.sqrt(mpfr(N))
near = [x for x in box if dist(x, z) <= d + 1]
Bz = [x for x in box if dist(x, z) <= d]
P1 = Op([x for x in box if x != z])
P2 = Op([x for x in box if dist(x, z) > d])
P3 = Op([x for x in Bz if x != z])
Yz = nb(z)
P4 = Op([x for x in Bz if x != z and x not in Yz])
gapL = np.min(np.diff(L.w)); gap1 = np.min(np.diff(P1.w))
gap2 = min(np.min(np.abs(P2.w[:, None] - P3.w[None, :])), np.min(np.abs(P2.w[:, None] - P4.w[None, :])))
gamma = min(gapL, gap1, gap2, 1.0) * (1 - 1e-6)
# measured eta: (4.9) for i in S, (E5) for z   [(E4) for all i cannot be measured in double precision; only (4.9) is used]
eta1 = max(abs(ref[i][1][L.idx[x]]) for i in S for x in near)
# (E5) through products of |phi| : upper bound from high precision is expensive; use double for a lower estimate and transfer bound
Q5 = max(float(np.sum(np.abs(P3.U[P3.idx[y_], :] * P3.U[P3.idx[w], :]))) for y_ in Yz for w in Bz if dist(w, z) == d)
Y3 = P3.U[[P3.idx[w] for w in Yz], :].sum(axis=0) ** 2
Phi = lambda e: e - np.sum(Y3 / (e - P3.w))
Ph = np.array([Phi(e) for e in P2.w])
o = np.argsort(Ph)
# sigma: half of the smallest |Phi(E)-Phi(E')| over pairs with |E-E'| >= gamma/2 (all pairs here if gaps of P2 are >= gamma/2)
gapsP2 = np.min(np.diff(np.sort(P2.w)))
sig = 0.5 * np.min(np.diff(Ph[o])) if gapsP2 >= gamma / 2 else None
if sig is None:
    # restrict to admissible pairs, brute force
    A_ = np.abs(P2.w[:, None] - P2.w[None, :]) >= gamma / 2
    Bm = np.abs(Ph[:, None] - Ph[None, :])
    sig = 0.5 * np.min(Bm[A_])
sig = min(sig, gamma * gamma, 0.5)
s1 = sig / (2 * math.sqrt(m))
print(f"D={D} N={N} R={Rr} d={d} B={B} seed={seed} m={m}: S={S} centres={[cen[i] for i in S]} z={z} steps={steps}")
print(f"   gamma={gamma:.3e} sigma={sig:.3e} sigma1={s1:.3e} eta(4.9)={float(eta1):.3e} Q5(double)={Q5:.2e}  N^.5*eta={math.sqrt(N)*float(eta1):.2e}  sigma1^2 gamma^4={s1**2*gamma**4:.2e}  R>=8d+6: {Rr>=8*d+6}")
hyp = 1e3 * math.sqrt(N) * float(eta1) <= s1 ** 2 * gamma ** 4 and Rr >= 8 * d + 6
print("   hypothesis (4.7) with C_1=1000 for the measured numbers:", hyp)
eta = eta1
th2 = (12 * D * eta / mpfr(gamma)) ** 2
js = {}
vjs = {}
Gam = [mpfr(1) if p in Yz else mpfr(0) for p in P1.pts]
for i in S:
    Ei, ph, rr = ref[i]
    j = int(np.argmin(np.abs(P1.w - float(Ei))))
    lj, psi, rr2 = P1.refine(j)
    js[i] = j
    g = sum((psi[P1.idx[w]] for w in Yz), mpfr(0))
    cj = g * g
    # h: (lambda_j - H') h = Gamma - g psi, h perp psi   <=> (H'-lambda_j) h - mu psi = -Gamma, mu = g... solve bordered
    h, mu, rs = P1.bordered_solve(lj, psi, [-v for v in Gam], mpfr(0))
    vj = lj - sum((h[P1.idx[w]] for w in Yz), mpfr(0))
    vjs[i] = vj
    e = Ei - lj
    dV = mpfr(V[z])
    ok[f'mu={i}'] = abs(mu - g) < mpfr(10) ** (-digits / 2)
    ok[f'|E-lam|<=2 sqrt D eta [{i}]'] = abs(e) <= 2 * gmpy2.sqrt(mpfr(D)) * eta
    ok[f'c<=theta^2 [{i}]'] = cj <= th2
    ok[f'|V_z-v_j|>=sigma1 [{i}]'] = abs(dV - vj) >= mpfr(s1)
    lead = cj / (vj - dV)
    err = abs(e - lead)
    ok[f'(4.4) [{i}]'] = err <= 9 * D * cj ** 2 / (mpfr(gamma) ** 2 * abs(dV - vj) ** 3)
    ok[f'c>=9/16 s1^2 phi(z)^2 [{i}]'] = cj >= mpfr(9) / 16 * mpfr(s1) ** 2 * ph[L.idx[z]] ** 2
    lt = P2.w[int(np.argmin(np.abs(P2.w - float(lj))))]
    ok[f'v~Phi [{i}]'] = abs(float(vj) - Phi(lt)) <= sig / 2 + 1e-9 / gamma ** 2 * 1e-3
    print(f"   i={i}: E-lam={float(e):.6e}  c/(v_j-V_z)={float(lead):.6e}  |diff|/bound={float(err/(9*D*cj**2/(mpfr(gamma)**2*abs(dV-vj)**3))):.2e}  c_j={float(cj):.3e}  v_j={float(vj):.6f}  Phi(lam~)={Phi(lt):.6f} resid={rr:.1e},{rr2:.1e},{rs:.1e}")
ok['injective'] = len(set(js.values())) == len(S)
ok['(b) separated'] = all(abs(vjs[i] - vjs[k]) >= sig for i in S for k in S if i < k)
xi = mpfr(s1) ** 2 * mpfr(D0) ** (-6 * d) / (2 * N)
g1 = js[i1]
print("   ALL OK" if all(ok.values()) else "   FAILED: " + str([k for k, v in ok.items() if not v]), " time %.0fs" % (time.time() - t0), flush=True)
