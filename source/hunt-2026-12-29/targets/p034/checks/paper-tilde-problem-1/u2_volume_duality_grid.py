"""Floating point illustrations for Section 5 and Section 9 (not proofs).
(A) (5.9) vol K(g) <= vol K(0) on Z_m, |A_1| = 1 (planar sets, computed exactly up to the angular grid by polygon area) for random g in V,
    and convexity of g -> vol^(1/2n) along segments.
(B) Step 1 (duality) of Prop. 5.1 by linear programming on finite groups:
    max over probability sigma with |sigma^| <= delta on S (polygonal approximation of the disc from outside) of int f dsigma
    equals min { delta*||a|| + max(f - Re g_a) }.  Checks strong duality, i.e. the statement that the separation argument gives.
(C) grid of Section 9: law nu of (sgn X_i, sgn Y_j), X = UY/2 + sqrt(3)/2 Z, U = Hadamard/sqrt N: all Fourier coefficients by Monte Carlo
    (N = 2, 4, 8), and int p dnu for p = N^(-3/2) sum h_ij s_i t_j.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import HalfspaceIntersection, ConvexHull
rng = np.random.default_rng(3)
cs = np.exp(-2)/(3*np.sqrt(2))

# (A) ------------------------------------------------------------------
def volK(m, a, g):
    # h = z * chi_a, z in C = R^2:  Re(i^j z chi_a(x)) <= 3c + Re g_j(x)
    x = np.arange(m); H = []
    for j in range(4):
        w = 1j**j*np.exp(2j*np.pi*a*x/m)
        rhs = 3*cs+g[j].real
        H += [[w[t].real, -w[t].imag, -rhs[t]] for t in range(m)]
    H = np.array(H)
    # interior point by LP
    nrm = np.linalg.norm(H[:, :2], axis=1)
    res = linprog([0, 0, -1], A_ub=np.hstack([H[:, :2], nrm[:, None]]), b_ub=-H[:, 2], bounds=[(None, None)]*3, method='highs')
    if res.status != 0 or res.x[2] <= 1e-10: return 0.0
    pts = HalfspaceIntersection(H, res.x[:2]).intersections
    return ConvexHull(pts).volume
worst = 0; conv_bad = 0; ntests = 0
for m in [5, 7, 8, 12, 15]:
    x = np.arange(m); a = 1
    v0 = volK(m, a, [np.zeros(m, complex)]*4)
    chars = np.array([np.exp(-2j*np.pi*c*x/m) for c in range(1, m)])
    for _ in range(120):
        g1 = [cs*rng.uniform(0, 3)*((rng.normal(size=m-1)+1j*rng.normal(size=m-1))/np.sqrt(m)) @ chars for _ in range(4)]
        g2 = [cs*rng.uniform(0, 3)*((rng.normal(size=m-1)+1j*rng.normal(size=m-1))/np.sqrt(m)) @ chars for _ in range(4)]
        v1, v2 = volK(m, a, g1), volK(m, a, g2)
        vm = volK(m, a, [(p+q)/2 for p, q in zip(g1, g2)])
        ntests += 1
        worst = max(worst, v1/v0, v2/v0, vm/v0)
        if v1 > 0 and v2 > 0 and np.sqrt(vm) < (np.sqrt(v1)+np.sqrt(v2))/2-1e-9: conv_bad += 1
print("(A) (5.9), |A_1| = 1, %d random pairs g, g' in V: max vol K(g)/vol K(0) = %.4f, violations of concavity of vol^(1/2): %d" % (ntests, worst, conv_bad))

# (B) ------------------------------------------------------------------
def duality(m, S, delta, f, K=48):
    x = np.arange(m); ang = np.exp(2j*np.pi*np.arange(K)/K)
    # primal: max f.sigma,  sigma>=0, sum=1, Re(u sigma^(chi)) <= delta for all u in the K-gon
    A = []; b = []
    for c in S:
        ch = np.exp(-2j*np.pi*c*x/m)
        for u in ang: A.append((u*ch).real); b.append(delta)
    P = linprog(-f, A_ub=np.array(A), b_ub=b, A_eq=np.ones((1, m)), b_eq=[1], bounds=[(0, None)]*m, method='highs')
    # dual: a_chi = sum_u t_{chi,u} u, t >= 0, cost delta*sum t + M, f - Re g_a <= M
    A2 = np.hstack([-np.array(A).T, -np.ones((m, 1))])
    D = linprog(np.concatenate([delta*np.ones(len(A)), [1]]), A_ub=A2, b_ub=-f, bounds=[(0, None)]*len(A)+[(None, None)], method='highs')
    return -P.fun, D.fun, D.x[-1]
for m in [11, 16, 24]:
    x = np.arange(m)
    for _ in range(4):
        A1 = rng.choice(np.arange(1, m), size=4, replace=False); S = rng.choice(np.arange(1, m), size=5, replace=False)
        c = rng.normal(size=4)+1j*rng.normal(size=4); p = c @ np.array([np.exp(2j*np.pi*a*x/m) for a in A1]); p /= np.abs(p).max()
        pr, du, M = duality(m, S, 0.1, p.real)
        assert abs(pr-du) < 1e-7, (pr, du)
        assert M >= -1e-9          # max u >= 0 because 0 is not in A_1, S
print("(B) Step 1: strong duality max_sigma int f = min (delta||a||_1 + max(f - Re g_a)) in 12 random cases, and max u >= 0: ok")

# (C) ------------------------------------------------------------------
def had(N):
    H = np.array([[1.0]])
    while len(H) < N: H = np.block([[H, H], [H, -H]])
    return H
def wht(v):
    v = v.astype(float).copy(); h = 1
    while h < len(v):
        v = v.reshape(-1, 2*h); a = v[:, :h].copy(); b = v[:, h:].copy()
        v[:, :h] = a+b; v[:, h:] = a-b; v = v.reshape(-1); h *= 2
    return v
for N, reps in [(2, 40), (4, 40), (8, 60)]:
    H = had(N); U = H/np.sqrt(N); hist = np.zeros(2**(2*N)); M = 0
    for _ in range(reps):
        Y = rng.normal(size=(200000, N)); X = 0.5*Y @ U.T+np.sqrt(.75)*rng.normal(size=(200000, N))
        bits = np.hstack([X < 0, Y < 0]).astype(np.int64) @ (1 << np.arange(2*N))
        hist += np.bincount(bits, minlength=2**(2*N)); M += 200000
    c = wht(hist/M)
    idx = np.arange(2**(2*N)); pc = lambda z: np.array([bin(int(t)).count('1') for t in z])
    I, J = pc(idx & (2**N-1)), pc(idx >> N)
    k = np.maximum(I, J); err = 4/np.sqrt(M)
    assert np.all(np.abs(c[1:]) <= 2.0**(-k[1:])+err)
    ip = sum(H[i, j]*c[(1 << i) | (1 << (N+j))] for i in range(N) for j in range(N))/N**1.5
    ex = np.sqrt(N)*2/np.pi*np.arcsin(.5/np.sqrt(N))
    print("(C) N=%d: max off 0 of |nu^| = %.4f (MC error about %.4f), |nu^(I,J)| <= 2^-max(|I|,|J|) ok; int p dnu = %.4f, exact %.4f >= 1/pi = %.4f" % (N, np.abs(c[1:]).max(), err/4, ip, ex, 1/np.pi))
for N in [16, 64, 256, 1024]:
    print("    N=%4d: coefficient at s_i+t_j: +-%.4f, int p dnu = %.4f" % (N, 2/np.pi*np.arcsin(.5/np.sqrt(N)), np.sqrt(N)*2/np.pi*np.arcsin(.5/np.sqrt(N))))
