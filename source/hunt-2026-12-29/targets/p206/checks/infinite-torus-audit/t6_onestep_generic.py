"""Test C2: one complete step (static problem + waves + partners + gluing) on an orbit with generic phases.
Phases as in the construction: sites a=(i,s), i in F_2^m0, s in F_2^m, Psi_a = omega(Phi(G0(i))+t) + A tanh(G(s)); |f|^2 = 1+delta*zeta_i.
Near-resonant clusters are found by brute force, the weights by an LP (instead of the explicit weights + random selection of Prop 5.1).
Then a second orbit (phases moved by O(1e-5)) with its own list, and barycentric gluing in between."""
import numpy as np, ctypes, sys, time
from math import pi, erf
from scipy.optimize import linprog
from scipy.sparse import csc_matrix, hstack, identity
from steplib import *
lib = ctypes.CDLL('./libquad.so'); lib.quads.restype = ctypes.c_long
m0, m = 7, 5; q = m0 + m; N = 1 << q; Aamp = .35; t = .3
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = np.random.default_rng(seed)
def wh(v): return walsh(v).real
def gadget(q):
    n = 1 << (q - 1); g = wh(rng.standard_normal(n)) / np.sqrt(n); G = np.empty(2 * n); G[0::2] = g; G[1::2] = -g; return G
grid = np.linspace(0, 2 * pi, 200001); cdf = (grid + np.sin(3 * grid) / 6) / (2 * pi)
omega = lambda u: np.interp(np.mod(u, 1), cdf, grid)
Phi = np.vectorize(lambda x: .5 * (1 + erf(x / 2 ** .5)))
G0, G1 = gadget(m0), gadget(m)
psi_i = omega(Phi(G0) + t); phi_s = np.tanh(G1)
Psi0 = np.mod((psi_i[:, None] + Aamp * phi_s[None, :]).reshape(-1), 2 * pi)
zeta = rng.uniform(-1, 1, 1 << m0)
print(f"N={N} sites, m0={m0}, m={m}, A={Aamp}, t={t}, seed={seed}")
print("moments: <sin 2Psi> = %.3f, <sin Psi sin 2Psi> = %.3f (law mu: 0, -0.125)" % (np.sin(2 * Psi0).mean(), (np.sin(Psi0) * np.sin(2 * Psi0)).mean()))

def find_items(Psi, tol):
    items = []; costs = []
    for typ, x in (('C', 1 / np.tan(Psi)), ('T', np.tan(Psi))):
        cap = 6000000; out = np.zeros(4 * cap + 4, np.int32); x = np.ascontiguousarray(x)
        n = lib.quads(x.ctypes.data_as(ctypes.c_void_p), N, ctypes.c_double(5.), ctypes.c_double(tol), out.ctypes.data_as(ctypes.c_void_p), ctypes.c_long(cap))
        Q = out[:4 * min(n, cap)].reshape(-1, 4)
        for S in Q: items.append((tuple(int(v) for v in S), typ))
        costs += list(np.abs(x[Q].sum(1)) / 2)
    ps = np.mod(Psi, pi); o = np.argsort(ps); sp = ps[o]
    for a in range(N):
        lo = np.searchsorted(sp, pi - ps[a] - tol / 2); hi = np.searchsorted(sp, pi - ps[a] + tol / 2)
        for b in o[lo:hi]:
            if b > a: items.append(((a, int(b)), 'P')); costs.append(2 * abs(np.sin(Psi[a] + Psi[b])))
    return items, np.array(costs)

def solve(Psi, g, items, costs, tol):
    r, c, v = [], [], []
    cot2, tan2 = 1 + 1 / np.tan(Psi) ** 2, 1 + np.tan(Psi) ** 2
    for j, (S, ty) in enumerate(items):
        for a in S: r.append(a); c.append(j); v.append(1. if ty == 'P' else cot2[a] if ty == 'C' else tan2[a])
    M = csc_matrix((v, (r, c)), shape=(N, len(items)))
    big = 1e3
    A_eq = hstack([M, identity(N), -identity(N)]).tocsc()
    cost = np.concatenate([costs / tol, big * np.ones(2 * N)])
    res = linprog(cost, A_eq=A_eq, b_eq=g, bounds=(0, None), method='highs-ds')
    x = res.x[:len(items)]; slack = np.abs(M @ x - g).max()
    keep = np.nonzero(x > 1e-9)[0]
    return keep, x[keep], slack, res.status

def state(Psi, delta, C1):
    rho = (1 - C1 * delta) * np.sqrt(1 + delta * np.repeat(zeta, 1 << m)); f2 = rho * np.exp(1j * Psi)
    b = ((1 - rho ** 2) * np.sin(2 * Psi)).mean() / (2 * (rho * np.sin(Psi) * np.sin(2 * Psi)).mean())
    f3 = f2 + 1j * b; g = (1 - np.abs(f3) ** 2) / (2 * C1 * delta)
    return f3, g, b
C1 = 2.
tol = 1.0e-4
t0 = time.time(); items, costs = find_items(Psi0, tol)
print(f"near-resonant clusters with |sum cot| (|sum tan|) <= {tol:g}: {sum(i[1]=='C' for i in items)} cot, {sum(i[1]=='T' for i in items)} tan; pairs {sum(i[1]=='P' for i in items)};  {time.time()-t0:.0f} s")
sols = {}
for delta in (1e-5, 1e-6, 1e-7):
    f3, g, b = state(Psi0, delta, C1)
    t0 = time.time(); keep, w, slack, status = solve(Psi0, g, items, costs, tol)
    it = [items[k] for k in keep]; pr = [best_partner(Psi0, S)[0] for S, _ in it]
    st = Step(Psi0, f3, [(S, ty, ww) for (S, ty), ww in zip(it, w)], C1 * delta, pr)
    res, en, Q, n = st.summary(); ph = random_theta(300, st.J, rng); fp, B, E = st.eval(ph, True)
    d0 = delta; d1 = np.abs(np.abs(fp) ** 2 - 1).max()
    print(f"delta={delta:.0e}: b/delta={b/delta:.3f}, g in [{g.min():.3f},{g.max():.3f}], LP status {status} ({time.time()-t0:.0f} s), max|energy-g|={slack:.1e}, items used {st.J}, max clusters/site {n.max()}, min partner sin {st.minsin:.2f}")
    print(f"      sum 2|res| <= {2*res.max():.2e}   Q={Q.max():.2e}   |f+ - f1| <= {np.abs(fp-np.exp(1j*Psi0)*np.repeat(np.sqrt(1+delta*zeta),1<<m)).max():.2e} (delta^(1/4)={delta**.25:.2e})")
    print(f"      defect before: sup||f|^2-1| = {delta*np.abs(zeta).max():.3e}   after (300 random theta x {N} sites): {d1:.3e}   ratio {d1/delta:.3f}")
    sols[delta] = (it, w, pr)
# ---- V' for all waves of the last step (Walsh transform on H)
worst = 0; signs0 = set()
for j in range(st.J):
    Fp = np.zeros(N, complex); Fm = np.zeros(N, complex)
    for a in set(st.sites[j]):
        for jj, x, y in st.act[a]:
            if jj == j: Fp[a] = x; Fm[a] = y
    P, M_ = walsh(Fp), np.conj(walsh(Fm)); sc = np.abs(P).max(); worst = max(worst, (np.minimum(np.abs(P - M_), np.abs(P + M_)) / sc).max())
    if abs(P[0]) > 1e-9 * sc: signs0.add(-1 if abs(P[0] + M_[0]) < 1e-9 * sc else 1)
print("pattern condition for the waves +-k_j: largest relative violation %.1e, signs at chi=0: %s" % (worst, signs0))
# ---- gluing
delta = 1e-6
eps = 4e-6
dG0, dG1 = gadget(m0), gadget(m)
def PsiAt(v): return np.mod((omega(Phi(G0 + v * eps * dG0) + t)[:, None] + Aamp * np.tanh(G1 + v * eps * dG1)[None, :]).reshape(-1), 2 * pi)
P1 = PsiAt(1.); print("gluing: two orbits with phases at distance", np.abs(np.angle(np.exp(1j * (P1 - Psi0)))).max())
it0, w0, pr0 = sols[delta]
f3b, gb, b = state(P1, delta, C1); items1, costs1 = find_items(P1, tol); costs1 = costs1 * rng.uniform(.5, 1.5, len(costs1))
keep, w1, slack, status = solve(P1, gb, items1, costs1, tol); it1 = [items1[k] for k in keep]; pr1 = [best_partner(P1, S)[0] for S, _ in it1]
print("      second list: items", len(it1), "of which in the first list too:", len(set(it1) & set(it0)), " LP status", status)
for v in (0., .25, .5, .75, 1.):
    Pv = PsiAt(v); f3v, gv, b = state(Pv, delta, C1)
    lst = [(S, ty, (1 - v) * ww) for (S, ty), ww in zip(it0, w0)] + [(S, ty, v * ww) for (S, ty), ww in zip(it1, w1)]
    st = Step(Pv, f3v, lst, C1 * delta, pr0 + pr1); ph = random_theta(100, st.J, rng); fp = st.eval(ph)
    res, en, Q, n = st.summary()
    print(f"      v={v:.2f}: waves {st.J}, sum 2|res| <= {2*res.max():.2e}, Q={Q.max():.2e}, min partner sin {st.minsin:.2f}, defect after {np.abs(np.abs(fp)**2-1).max():.3e} (before {delta*np.abs(zeta).max():.1e})")
