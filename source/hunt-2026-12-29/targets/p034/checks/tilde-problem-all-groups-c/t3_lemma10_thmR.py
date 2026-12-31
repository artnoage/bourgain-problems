"""Lemma 10: moment identities, and Theorem R: algebra + small examples.  Groups G = Gamma = finite abelian.
All averages over omega in T^B of trigonometric polynomials of degree <= 2 in each omega_g are EXACT with K-th roots of unity, K >= 3
(they are means over a subgroup which sees only exponents divisible by K).
"""
import numpy as np, itertools, math
rng = np.random.default_rng(11)

def group(mods):
    els = list(itertools.product(*[range(k) for k in mods])); idx = {e: i for i, e in enumerate(els)}
    E = np.array(els)
    T = np.exp(2j*np.pi*((E/np.array(mods)) @ E.T))
    add = lambda a, b: idx[tuple((E[a]+E[b]) % np.array(mods))]
    neg = lambda a: idx[tuple((-E[a]) % np.array(mods))]
    return els, idx, T, add, neg

def is_qi(B, add, neg):
    sums = {0}
    for b in B:
        if b in sums: return False
        sums = sums | {add(s, b) for s in sums} | {add(s, neg(b)) for s in sums}
    return True

print("== Lemma 10: identities E W = 1, E[Re p(x) prod] = 1/2 sum c_g, E W^2 <= 1/|V| for quasi-independent B ==")
for mods in [(64,), (2, 2, 2, 2, 2), (4, 4, 2), (3, 3, 3), (2, 27)]:
    els, idx, T, add, neg = group(mods); n = len(els)
    for tr in range(4):
        B = []
        for g in rng.permutation(np.arange(1, n)):
            if is_qi(B+[int(g)], add, neg): B.append(int(g))
            if len(B) == 4: break
        c = rng.uniform(.5, 1, size=len(B))
        V = rng.choice(n, size=max(1, n//5), replace=False)
        K = 4
        om = np.exp(2j*np.pi*np.array(list(itertools.product(range(K), repeat=len(B))))/K)     # (K^|B|, |B|)
        TB = T[B][:, V]                                                                      # (|B|, |V|)
        prod = np.ones((len(om), len(V))); p = np.zeros((len(om), len(V)))
        for i in range(len(B)):
            r = np.real(om[:, [i]]*TB[[i], :]); prod *= 1+r; p += c[i]*r
        W = prod.mean(axis=1); F = p.max(axis=1)
        EW = W.mean(); EW2 = (W**2).mean(); m1 = (p*prod).mean()
        ord2 = sum(1 for b in B if neg(b) == b)
        assert abs(EW-1) < 1e-12 and abs(m1-.5*c.sum()) < 1e-12 and EW2 <= n/len(V)+1e-12
        print(mods, "|B|=%d (order 2: %d)  EW=%.6f  E[pW]=%.6f = c/2=%.6f  E[FW]=%.4f  EW^2=%.4f <= 1/|V|=%.4f" %
              (len(B), ord2, EW, m1, c.sum()/2, (F*W).mean(), EW2, n/len(V)))
# a NON quasi-independent set: the bound E W^2 <= 1/|V| may fail for V = G
els, idx, T, add, neg = group((8,)); B = [1, 2, 3, 6]
val = np.prod([1+.5*np.real(T[b]) for b in B], axis=0).mean()
print("control, B={1,2,3,6} in Z_8 (not q.i.): int prod(1+Re g/2) =", round(val, 4), "> 1, so quasi-independence is really used")

print("== Theorem R: coefficients k_b(m) of K_b ==")
nA = 3; th = .37; b = np.exp(2j*np.pi*rng.uniform(size=nA)); K = 5
grid = np.exp(2j*np.pi*np.array(list(itertools.product(range(K), repeat=nA)))/K)
R = lambda b: np.prod(1+2*th*np.real(grid*b), axis=1)
Kb = .5*(R(b)-1j*R(1j*b))
for m in itertools.product((-1, 0, 1), repeat=nA):
    coeff = np.mean(Kb*np.prod(grid.conj()**np.array(m), axis=1))
    s = sum(map(abs, m)); pred = .5*th**s*np.prod(b**np.array(m))*(1-1j*(1j)**sum(m))
    assert abs(coeff-pred) < 1e-12
    if s == 1 and sum(m) == -1: assert abs(coeff) < 1e-12
    if s == 1 and sum(m) == 1: assert abs(coeff-th*b[m.index(1)]) < 1e-12
    if s >= 2: assert abs(coeff) <= th**2+1e-12
print("k_b(e_g)=theta b_g, k_b(-e_g)=0, |k_b(m)|<=theta^2 for |m|>=2: ok;  ||K_b||_1 =", np.abs(Kb).mean(), "<= 1")

print("== Theorem R on small sets: rho (numerically minimised) and Sidon constant (numerically maximised) ==")
def experiment(mods, A, Kq=12, restarts=40):
    els, idx, T, add, neg = group(mods); A = [idx[a] for a in A]; k = len(A); TA = T[A]
    # expectation over omega by Monte Carlo with common random numbers (or product grid if small)
    if k <= 4:
        om = np.exp(2j*np.pi*np.array(list(itertools.product(range(Kq), repeat=k-1)))/Kq); om = np.hstack([np.ones((len(om), 1)), om])
    else:
        om = np.exp(2j*np.pi*rng.uniform(size=(4000, k)))
    def Eabs(c): return np.abs((om*c) @ TA).max(axis=1).mean()
    from scipy.optimize import minimize
    best = 9; 
    for _ in range(restarts//2):
        x0 = rng.exponential(size=k)
        r = minimize(lambda x: Eabs(np.abs(x)/np.abs(x).sum()), x0, method="Nelder-Mead", options=dict(maxiter=400))
        best = min(best, r.fun)
    S = 0
    for _ in range(restarts):
        x0 = rng.normal(size=2*k)
        g = lambda x: -(np.abs(x[:k]+1j*x[k:]).sum()/np.abs((x[:k]+1j*x[k:]) @ TA).max())
        r = minimize(g, x0, method="Nelder-Mead", options=dict(maxiter=3000, maxfev=3000)); S = max(S, -r.fun)
    return best, S
for mods, A in [((3,), [(1,), (2,)]), ((2, 2), [(0, 1), (1, 0), (1, 1)]), ((5,), [(1,), (2,), (3,), (4,)]), ((2, 2, 2), [e for e in itertools.product((0, 1), repeat=3) if any(e)]),
                ((7,), [(j,) for j in range(1, 7)]), ((32,), [(j,) for j in range(1, 6)]), ((4,), [(1,), (2,), (3,)])]:
    rho, S = experiment(mods, A)
    print(mods, "|A|=%d  rho ~ %.4f   S(A) >~ %.4f   4 rho^-4 = %.2f" % (len(A), rho, S, 4*rho**-4)); assert S <= 4*rho**-4
