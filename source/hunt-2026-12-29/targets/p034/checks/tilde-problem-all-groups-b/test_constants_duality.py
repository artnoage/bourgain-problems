"""(1) exact check of the constants in Sections 4 and 5 (sympy);
(2) Step 1 of Proposition 8 (duality), numerically, with complex characters and complex kappa^:
      min_a [ max_G(Re Tp - Re g_a) + delta sum|a_chi| ]  =  max_sigma { int Re Tp dsigma : |sigma^| <= delta on S }
    primal and dual are solved separately as linear programs; |z| is replaced by the polyhedral norm
    max_{t<64} Re(z e^{2 pi i t/64}) (dual: its polar), so both programs are exact duals of each other and agree
    with the original ones up to a factor cos(pi/64) = 0.9988 in delta.
"""
import itertools, math
import numpy as np
import sympy as sp
from scipy.optimize import linprog

# ---------------------------------------------------------------- constants
cs = sp.exp(-2) / (3 * sp.sqrt(2))
d = sp.symbols("delta", positive=True)
beta = 2 * sp.sqrt(2) * cs / d
eta = d / 18
assert sp.simplify(6 * beta * eta - 2 * sp.sqrt(2) / 3 * cs) == 0
assert (2 * sp.sqrt(2) / 3 < 1) == True
assert sp.simplify(sp.sqrt(2) * 2 * cs / d - beta) == 0
assert sp.simplify(3 * sp.sqrt(2) * cs - sp.exp(-2)) == 0
assert (4 - sp.log(4) > 2) == True
print("c_* =", sp.N(cs, 12), " 6 beta eta / c_* =", sp.N(2 * sp.sqrt(2) / 3, 12), " 4 - log 4 =", sp.N(4 - sp.log(4), 12))
lam, B, L = sp.symbols("lambda B L", positive=True)
# exponent in Lemma 7 (d):  lambda delta B - 2 lambda^2 B  at lambda = delta/4
assert sp.simplify((lam * d * B - 2 * lam ** 2 * B).subs(lam, d / 4) - d ** 2 * B / 8) == 0
# optimal lambda is delta/4
assert sp.solve(sp.diff(lam * d * B - 2 * lam ** 2 * B, lam), lam) == [d / 4]
# Markov step of (b)
assert sp.Rational(1, 32) / sp.Rational(1, 2) == sp.Rational(1, 16)
# monotonicity of k log(e(1+4s/k)) in k: derivative 1 + log(1+u) - u/(1+u) >= 1/(1+u) > 0 with u = 4s/k
k, s, u = sp.symbols("k s u", positive=True)
der = sp.diff(k * sp.log(sp.E * (1 + 4 * s / k)), k)
assert sp.simplify(der.subs(s, u * k / 4) - (1 + sp.log(1 + u) - u / (1 + u))) == 0
print("constants OK")

# ---------------------------------------------------------------- duality
rng = np.random.default_rng(3)
DIR = np.exp(2j * np.pi * np.arange(64) / 64)


def char_table(mods):
    pts = np.array(list(itertools.product(*[range(m) for m in mods])))
    return pts, np.exp(2j * np.pi * (pts / np.array(mods)) @ pts.T)      # tab[g, x]


def test(mods, A1, S, delta):
    pts, tab = char_table(mods)
    N = len(pts)
    kap = rng.dirichlet(np.ones(N) * 0.3)                                 # a random probability measure
    khat = tab.conj() @ kap
    coef = rng.normal(size=len(A1)) + 1j * rng.normal(size=len(A1))
    p = coef @ tab[A1]
    Tp = np.array([np.sum(kap * np.array([p[np.flatnonzero((pts == (pts[x] + pts[y]) % mods).all(1))[0]]
                                          for y in range(N)])) for x in range(N)])      # int p(x+y) dkappa(y)
    neg = [np.flatnonzero((pts == (-pts[a]) % mods).all(1))[0] for a in A1]
    assert np.allclose(Tp, (coef * khat[neg]) @ tab[A1])                  # Tp = sum p^ kappa^(-gamma) gamma
    f = Tp.real
    # max over sigma
    shat = tab[S].conj()                                                  # sigma^(chi) = sum sigma(x) conj chi(x)
    rows = np.vstack([(w * shat).real for w in DIR])
    r1 = linprog(-f, A_ub=rows, b_ub=np.full(len(rows), delta), A_eq=np.ones((1, N)), b_eq=[1], bounds=(0, None), method="highs")
    # min over a = sum_t c_t w_t, c_t >= 0 (atomic norm of the 64-gon), and lam: f - Re g_a <= lam
    nS = len(S)
    cost = np.concatenate([np.full(64 * nS, delta), [1.0]])
    G = np.zeros((N, 64 * nS + 1))
    for t in range(64):
        for j in range(nS):
            G[:, t * nS + j] = -(DIR[t] * tab[S[j]].conj()).real           # - Re(a conj chi)
    G[:, -1] = -1
    r2 = linprog(cost, A_ub=G, b_ub=-f, bounds=[(0, None)] * (64 * nS) + [(None, None)], method="highs")
    lamopt = r2.x[-1]
    # any sigma allowed by |sigma^| <= delta: value of L(sigma, 0) = Re int p d(sigma*kappa)
    sig = r1.x
    conv = np.zeros(N)
    for x in range(N):
        for y in range(N):
            conv[np.flatnonzero((pts == (pts[x] + pts[y]) % mods).all(1))[0]] += sig[x] * kap[y]
    assert abs(np.sum(p * conv).real + r1.fun) < 1e-7                     # int Tp dsigma = int p d(sigma*kappa)
    print(f"G=Z{mods}: max_sigma = {-r1.fun:.9f}, min_a = {r2.fun:.9f}, lambda at the minimum = {lamopt:.6f} (>= 0)")
    assert abs(r1.fun + r2.fun) < 1e-6 and lamopt > -1e-9


for mods, A1, S in (([7], [1, 3], [2, 5, 6]), ([12], [1, 5, 6], [1, 2, 3, 11]), ([3, 4], [1, 5, 7], [2, 4, 8, 9, 11]),
                    ([2, 2, 5], [3, 9, 14, 17], [1, 6, 11, 16, 19]), ([5], [1, 4], [1, 4])):
    for delta in (0.05, 0.3):
        test(mods, A1, S, delta)
print("duality OK")
