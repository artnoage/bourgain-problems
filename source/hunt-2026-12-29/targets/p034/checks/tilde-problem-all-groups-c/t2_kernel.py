"""Test of the use of Lemma 7 in Sections 6 and 7 on finite groups (G = Gamma = Z_N or F_2^d or Z_4^a x Z_2^b).
U = {rho_A < 1/4}, kappa = 1_U/|U|;  checks: symmetry, |A_1| >= 15/16 |A|, |S_delta| <= delta^-2/|U|,
Chang-type bound (d) also for psi != 0 with a GREEDY maximal quasi-independent subset (a lower bound for q), and
the count of S = ((-Lambda u {0}) + Psi) cap S_delta by |Psi| (max_psi |Lambda'_psi| + |Phi| + 1).
"""
import numpy as np, itertools, math, random
rng = np.random.default_rng(3); random.seed(5)

class FG:
    def __init__(s, mods):
        s.m = tuple(mods); s.els = np.array(list(itertools.product(*[range(k) for k in mods])))
        s.n = len(s.els)
        s.idx = {tuple(e): i for i, e in enumerate(s.els)}
        # character table  chi_g(x) = exp(2 pi i sum g_j x_j / m_j)
        ph = (s.els / np.array(mods)) @ s.els.T
        s.T = np.exp(2j*np.pi*ph)          # T[g,x]
    def add(s, a, b): return s.idx[tuple((s.els[a]+s.els[b]) % np.array(s.m))]
    def neg(s, a): return s.idx[tuple((-s.els[a]) % np.array(s.m))]

def greedy_qi(F, cand):
    sums = {0}; B = []
    for a in cand:
        if a in sums: continue
        na = F.neg(a)
        sums = sums | {F.add(s, a) for s in sums} | {F.add(s, na) for s in sums}
        B.append(a)
        if len(sums) >= F.n: break
    return B

def run(mods, A, Lam, Phi, Psi, delta):
    F = FG(mods); A = list(A)
    T = F.T
    rho2 = np.mean(np.abs(T[A]-1)**2, axis=0)
    U = rho2 < 1/16
    mU = U.mean()
    kap = (T.conj() @ U) / U.sum()
    assert np.max(np.abs(kap.imag)) < 1e-9
    kap = kap.real
    neg = np.array([F.neg(i) for i in range(F.n)])
    assert np.max(np.abs(kap-kap[neg])) < 1e-9
    A1 = [a for a in A if kap[a] >= .5]
    assert len(A1) >= 15/16*len(A) - 1e-9
    Sd = [i for i in range(1, F.n) if abs(kap[i]) > delta]
    assert len(Sd) <= delta**-2/mU + 1e-9
    bound = 8*delta**-2*math.log(2/mU)
    mx = 0
    for psi in range(0, F.n, max(1, F.n//40)):
        S = [b for b in range(F.n) if abs(kap[F.add(psi, neg[b])]) > delta]
        random.shuffle(S)
        S = [b for b in S if b != 0]
        B = greedy_qi(F, S); mx = max(mx, len(B)); assert len(B) <= bound
    # counting of S in Section 7
    Lamp = [l for l in Lam if l not in Phi and l != 0]
    R = set(neg[l] for l in Lam) | {0}
    S7 = {F.add(r, p) for r in R for p in Psi} & set(Sd)
    lamp = {p: [l for l in Lamp if abs(kap[F.add(p, neg[l])]) > delta] for p in Psi}
    assert len(S7) <= sum(len(v)+len(Phi)+1 for v in lamp.values())
    # each element of S is psi - lambda with lambda in Lambda'_psi u Phi u {0}
    for c in S7:
        assert any(F.add(p, neg[l]) == c for p in Psi for l in list(lamp[p])+list(Phi)+[0])
    return mU, len(A), len(A1), len(Sd), mx, bound, len(S7)

for mods, desc in [((601,), "Z_601"), ((2,)*9, "F_2^9"), ((4, 4, 4, 2, 2), "Z_4^3 x Z_2^2"), ((3,)*5, "F_3^5"), ((7, 9, 8), "Z_7xZ_9xZ_8")]:
    n = int(np.prod(mods))
    for trial in range(6):
        k = int(rng.integers(2, 25))
        if trial % 2 == 0 or len(mods) > 1: A = rng.choice(np.arange(1, n), size=k, replace=False)
        else: A = np.arange(1, k+1)
        extra = rng.choice(np.arange(1, n), size=30, replace=False)
        Lam = sorted(set(A.tolist()) | set(extra.tolist()))
        Phi = [int(x) for x in extra[:3] if x not in A]; Psi = [int(x) for x in rng.choice(n, size=3, replace=False)]
        out = run(mods, A.tolist(), Lam, Phi, Psi, float(rng.choice([0.03, 0.1, 0.3])))
        print(desc, "|U|=%.4f |A|=%d |A1|=%d |S_d|=%d greedy q<=%d (bound %.0f) |S|=%d" % out)
print("all assertions passed")
