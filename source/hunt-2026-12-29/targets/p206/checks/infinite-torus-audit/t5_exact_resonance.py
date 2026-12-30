"""Test C1: one step of Prop 6.1 on one orbit H=F_2^7 with exactly resonant clusters (cot-, tan-clusters and pairs).
Expected: | |f^+|^2-1 | = O((C_1 delta)^{3/2}), and all theta-frequencies satisfy the pattern condition of V'."""
import numpy as np
from math import pi
from steplib import *
rng = np.random.default_rng(11)
q = 7; N = 1 << q
Psi = np.full(N, np.nan); items0 = []
def arccot(x): return np.arctan2(1., x)           # in (0,pi)
# blocks of size 8: two cosets of Gamma=<e_1,e_2>, and extra pairs / second family of clusters
G1 = [0, 1, 2, 3]
for base in range(0, N, 4):
    kind = 'C' if (base // 4) % 3 else 'T'
    S = [base + g for g in G1]
    while True:
        x = rng.normal(size=3) * 1.0; x4 = -x.sum()
        if abs(x4) < 4 and min(abs(x)) > .05 and abs(x4) > .05: break
    x = np.append(x, x4)
    psi = arccot(x) if kind == 'C' else np.arctan(x)
    Psi[S] = psi + pi * rng.integers(0, 2, 4)
    items0.append((tuple(S), kind))
# pairs: impose psi_b = -psi_a (mod pi) between two cosets: replace a coset by the reflected one
for base in range(0, N, 16):
    S, S2 = [base + g for g in G1], [base + 8 + g for g in G1]
    Psi[S2] = -Psi[S] + pi * rng.integers(0, 2, 4)
    k = [i for i, it in enumerate(items0) if it[0] == tuple(S)][0]; k2 = [i for i, it in enumerate(items0) if it[0] == tuple(S2)][0]
    items0[k2] = (tuple(S2), items0[k][1])
    for a, b in zip(S, S2): items0.append(((a, b), 'P'))
Psi = np.mod(Psi, 2 * pi)
w = rng.uniform(.1, .5, len(items0))
g = np.zeros(N)
for (S, t), ww in zip(items0, w):
    A, SA = cluster_vectors(Psi, S, t); u = np.exp(1j * Psi[list(S)])
    assert np.abs(np.conj(u) * A + u * SA).max() < 1e-13
    g[list(S)] += ww * np.abs(A) ** 2
print("sites", N, " items", len(items0), " target g between", g.min(), "and", g.max())
partners = []; ms = []
for S, t in items0:
    s, m = best_partner(Psi, S); partners.append(s); ms.append(m)
print("min over the items of min_a |sin(Psi_a+Psi_{a+s})| :", min(ms))
ph = random_theta(400, len(items0), rng)
print("   delta     sup|2Re(conj u B)|   sup||B|^2+2Re(conj u E)-2 sum|A|^2|    sup | |f+|^2-1 |     ratio to delta   ratio to delta^1.5")
last = None
for d in 10. ** -np.arange(2., 10.):
    # |f3|^2 = 1-2 delta g (C_1=1); f3 = |f3| e^{i(Psi+small)} as in 6.3: |f3-u|<=C delta
    f3 = np.sqrt(1 - 2 * d * g) * np.exp(1j * (Psi + d * rng.uniform(-1, 1, N)))
    st = Step(Psi, f3, [(S, t, ww) for (S, t), ww in zip(items0, w)], d, partners)
    fp, B, E = st.eval(ph, True)
    first = np.abs(2 * (np.conj(st.u) * B).real).max()
    sec = np.abs(np.abs(B) ** 2 + 2 * (np.conj(st.u) * E).real - 2 * d * g).max()
    dfct = np.abs(np.abs(fp) ** 2 - 1).max()
    print(f"  {d:.0e}      {first:.2e}              {sec:.2e}                       {dfct:.3e}          {dfct/d:.4f}           {dfct/d**1.5:.2f}")
# V' for the frequencies +-k_j and +-r : Walsh transforms on H
bad = 0.; cnt = 0; minus_at_0 = True
def wave_check(Fp, Fm, tag):
    """coefficient functions of e(k theta), e(-k theta) on H: conj(F)^(chi,-k)=conj(Fhat(chi,k)); need conj(Fhat(-chi,-k)) = S Fhat(chi,k), chi=-chi"""
    global bad, cnt, minus_at_0
    P, M = walsh(Fp), walsh(Fm); lhs = np.conj(M); scale = max(np.abs(P).max(), 1e-300)
    d1, d2 = np.abs(lhs - P), np.abs(lhs + P); bad = max(bad, (np.minimum(d1, d2) / scale).max()); cnt += N
    if np.abs(P[0]) > 1e-9 * scale and d2[0] > 1e-9 * scale: minus_at_0 = False
for j in range(st.J):
    Fp = np.zeros(N, complex); Fm = np.zeros(N, complex)
    for a in range(N):
        for jj, x, y in st.act[a]:
            if jj == j: Fp[a] = x; Fm[a] = y
    wave_check(Fp, Fm, j)
rs = {}
for a in range(N):
    for j, jp, sg, D, Ds in st.corr[a]: rs.setdefault((j, jp, sg), []).append((a, D, Ds))
for r, L in rs.items():
    Fp = np.zeros(N, complex); Fm = np.zeros(N, complex)
    for a, D, Ds in L: Fp[a] = D; Fm[a] = Ds
    wave_check(Fp, Fm, r)
print("pattern condition conj Fhat(-n) = +-Fhat(n) for", st.J, "waves and", len(rs), "correction frequencies,", cnt, "coefficients: largest relative violation", bad, "; sign -1 at chi=0:", minus_at_0)
