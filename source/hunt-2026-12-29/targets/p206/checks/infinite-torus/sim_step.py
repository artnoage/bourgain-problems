"""One full iteration step on a single orbit (group = F_2^m, XOR), scheme v3.
Checks: algebra of the waves, resonance formulas, slow correction, harmonics, decrease of the defect.
The carriers e(N_b theta) with dissociate N_b are replaced by independent phases t_b (random samples).
"""
import numpy as np, sys
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
m = 11
N = 2**m
c3 = 0.3
delta = 1e-3
C1 = 4.0
kappa_goal = 0.5

# --- phases with law M = (1+2 c3 cos 3psi)/(2pi), antisymmetric under s0 = 1
grid = np.linspace(-np.pi, np.pi, 200001)
cdf = (grid + np.pi) / (2 * np.pi) + 2 * c3 * np.sin(3 * grid) / 3 / (2 * np.pi) - 2 * c3 * np.sin(-3 * np.pi) / 3 / (2 * np.pi)
half = rng.random(N // 2)
v = np.interp(half, cdf, grid)
psi = np.empty(N)
psi[0::2] = v
psi[1::2] = -v
# flow (rotation inside the winding region): psi -> F^{-1}(F(psi)+t)
t0 = 0.37
Fp = np.interp(psi, grid, cdf)
psi = np.interp((Fp + t0) % 1.0, cdf, grid)

tau = rng.uniform(-1, 1, N)
f1 = np.sqrt(1 - delta * tau) * np.exp(1j * psi)
f2 = (1 - C1 * delta) * f1
# slow correction i b'
target2 = 1 - np.abs(f2)**2
num = np.mean(target2 * np.sin(2 * psi))
den = 2 * np.mean(np.abs(f2) * np.sin(psi) * np.sin(2 * psi))
b = num / den
f3 = f2 + 1j * b
print("capacity <sin psi sin 2psi> =", np.mean(np.sin(psi) * np.sin(2 * psi)), " expected", -c3 / 2, " b'/delta =", b / delta)
Psi = np.angle(f3)
target = 1 - np.abs(f3)**2
print("target/(2 C1 delta): min,max", target.min() / (2 * C1 * delta), target.max() / (2 * C1 * delta))
print("natural constraint", np.mean(target * np.sin(2 * Psi)) / delta)

# --- candidate clusters
w = 0.25 * np.sqrt(delta)
cl = []  # (sites, type, energies)
# pairs
P = np.mod(Psi, np.pi)
order = np.argsort(P)
Ps = P[order]
for a in range(N):
    goal = np.mod(-P[a], np.pi)
    lo = np.searchsorted(Ps, goal - w)
    hi = np.searchsorted(Ps, goal + w)
    for k in range(lo, hi):
        bb = order[k]
        if bb > a:
            if abs(np.sin(Psi[a])) > np.sqrt(0.5):
                cl.append(((a, bb), 'cot'))
            else:
                cl.append(((a, bb), 'tan'))
npairs = len(cl)
# 4-clusters
cot = 1 / np.tan(Psi)
tan = np.tan(Psi)
want = 6 * N
cnt = 0
while cnt < want:
    a1 = rng.integers(0, N, 400000)
    a2 = rng.integers(0, N, 400000)
    a3 = rng.integers(0, N, 400000)
    a4 = a1 ^ a2 ^ a3
    ok = (a1 != a2) & (a1 != a3) & (a2 != a3)
    for typ, T in (('cot', cot), ('tan', tan)):
        s = T[a1] + T[a2] + T[a3] + T[a4]
        mx = np.max(np.abs(np.stack([T[a1], T[a2], T[a3], T[a4]])), axis=0)
        sel = np.where(ok & (np.abs(s) < w) & (mx < 3))[0]
        for k in sel:
            cl.append(((int(a1[k]), int(a2[k]), int(a3[k]), int(a4[k])), typ))
            cnt += 1
print("candidates: pairs", npairs, "4-clusters", len(cl) - npairs)
rows, cols, vals = [], [], []
for j, (S, typ) in enumerate(cl):
    for a in S:
        E = 1 / np.sin(Psi[a])**2 if typ == 'cot' else 1 / np.cos(Psi[a])**2
        rows.append(a); cols.append(j); vals.append(E)
A = coo_matrix((vals, (rows, cols)), shape=(N, len(cl))).tocsr()
rhs = target / (2 * C1 * delta)
# minimise the sup error
nv = len(cl)
from scipy.sparse import hstack, vstack, csr_matrix
one = csr_matrix(np.ones((N, 1)))
G = vstack([hstack([A, -one]), hstack([-A, -one])]).tocsr()
h = np.concatenate([rhs, -rhs])
c = np.zeros(nv + 1); c[-1] = 1
res = linprog(c, A_ub=G, b_ub=h, bounds=[(0, None)] * (nv + 1), method='highs')
print("LP status", res.status, "relative sup error of energies", res.x[-1])
lam = res.x[:-1]
use = np.where(lam > 1e-9)[0]
cntsite = np.zeros(N, int)
for j in use:
    for a in cl[j][0]:
        cntsite[a] += 1
print("active clusters", len(use), " with 4-clusters:", sum(1 for j in use if len(cl[j][0]) == 4), " max per site", cntsite.max(), "mean", cntsite.mean())

# --- waves: A_a  (energy |A|^2+|A#|^2 = 2|rho0|^2 E  must be lam*2C1 delta*E)
u = np.exp(1j * Psi)
waves = []
for j in use:
    S, typ = cl[j]
    r0 = np.sqrt(lam[j] * 2 * C1 * delta / 2)
    k = len(S)
    if k == 2:
        chi = np.array([1, -1.0])
    else:
        chi = np.array([1, 1, -1, -1.0])   # character on {a1,a2,a3,a4}: a1^a2=a3^a4; chi(a1)=chi(a2)
    if typ == 'tan':
        chi = np.ones(k)
    S = np.array(S)
    if typ == 'cot':
        Aa = 1j * u[S] * chi / np.sin(Psi[S]) * r0
        SA = -Aa + 2 * chi * np.mean(chi * Aa)
    else:
        Aa = u[S] / np.cos(Psi[S]) * r0
        SA = Aa - 2 * np.mean(Aa)
    # sign pattern check: exact involution
    waves.append((S, Aa, np.conj(SA)))
# sanity of energy
en = np.zeros(N)
lin = np.zeros(N)
for S, Aa, As in waves:
    en[S] += np.abs(Aa)**2 + np.abs(As)**2
    lin[S] += np.abs(np.conj(f3[S]) * Aa + f3[S] * np.conj(As))
print("max |energy-target|/delta", np.max(np.abs(en - target)) / delta, " sum of |detuning errors|/delta", 2 * lin.max() / delta)

# partners for harmonics
partner = []
for S, Aa, As in waves:
    best = None
    for tr in range(200):
        s = rng.integers(1, N)
        val = np.min(np.abs(np.sin(Psi[S] + Psi[S ^ s])))
        if best is None or val > best[0]:
            best = (val, s)
        if val > 0.35:
            break
    partner.append(best[1])

# evaluate at random phases
def evaluate(tb):
    B = np.zeros(N, complex)
    for (S, Aa, As), t in zip(waves, tb):
        e = np.exp(2j * np.pi * t)
        B[S] += Aa * e + As * np.conj(e)
    return B

# harmonics coefficients: for all pairs (b,b') sharing sites
site_w = [[] for _ in range(N)]
for j, (S, Aa, As) in enumerate(waves):
    for q, a in enumerate(S):
        site_w[a].append((j, Aa[q], As[q]))
harm = {}
for a in range(N):
    L = site_w[a]
    for x in range(len(L)):
        j, A1, B1 = L[x]
        # 2 Re(R e(2 t_j)), R = A1*conj(B1)
        harm.setdefault((j, j, 1), {}).setdefault(a, 0)
        harm[(j, j, 1)][a] += A1 * np.conj(B1)
        for y in range(x):
            k, A2, B2 = L[y]
            # B_j conj(B_k)+cc:  2Re[(A1 e_j + B1 ē_j)(conj A2 ē_k + conj B2 e_k)]
            # e_j ē_k : A1 conj A2 ; and from cc of ē_j e_k: conj(B1 conj B2)
            jj, kk = (j, k) if j > k else (k, j)
            if j > k:
                Rm = A1 * np.conj(A2) + np.conj(B1) * B2
                Rp = A1 * np.conj(B2) + np.conj(B1) * A2
            else:
                Rm = A2 * np.conj(A1) + np.conj(B2) * B1
                Rp = A2 * np.conj(B1) + np.conj(B2) * A1
            harm.setdefault((jj, kk, -1), {}).setdefault(a, 0)
            harm[(jj, kk, -1)][a] += Rm
            harm.setdefault((jj, kk, 1), {}).setdefault(a, 0)
            harm[(jj, kk, 1)][a] += Rp
corr = []
for (j, k, sg), R in harm.items():
    s = partner[j]
    D = {}
    for a, Ra in R.items():
        ap = a ^ s
        # solve  conj(u_a) D_a - u_a D_ap = -R_a ,  conj(u_ap) D_ap - u_ap D_a = -R_ap
        Rap = R.get(ap, 0)
        M2 = np.array([[np.conj(f3[a]), -f3[a]], [-f3[ap], np.conj(f3[ap])]])
        sol = np.linalg.solve(M2, -np.array([Ra, Rap]))
        D[a] = sol[0]; D[ap] = sol[1]
    corr.append((j, k, sg, D, s))
def evalC(tb):
    C = np.zeros(N, complex)
    for j, k, sg, D, s in corr:
        e = np.exp(2j * np.pi * (tb[j] + sg * tb[k]))
        for a, d in D.items():
            C[a] += d * e + np.conj(-D[a ^ s]) * np.conj(e)
    return C

worst0 = worst1 = worst2 = 0
mxB = 0
for trial in range(60):
    tb = rng.random(len(waves))
    B = evaluate(tb)
    C = evalC(tb)
    worst0 = max(worst0, np.max(np.abs(np.abs(f1)**2 - 1)))
    worst1 = max(worst1, np.max(np.abs(np.abs(f3 + B)**2 - 1)))
    worst2 = max(worst2, np.max(np.abs(np.abs(f3 + B + C)**2 - 1)))
    mxB = max(mxB, np.max(np.abs(B)))
print("defect before", worst0 / delta, " after waves without harmonics correction", worst1 / delta, " after full step", worst2 / delta, " (units of delta)")
print("sup |B| / sqrt(delta)", mxB / np.sqrt(delta))
print("P_0 f real part before/after:", np.mean(f3).real, np.mean(f3 + B + C).real)
