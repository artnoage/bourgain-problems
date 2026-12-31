# Section 12: (12.1), (12.2), (12.3), Proposition 17 arithmetic, and the recursion of the second derivation of Proposition 16.
# Algebra B = M(Z_m) = (l^1(Z_m), *), elements are given by their Fourier coefficients c(n), n in Z_m; norm = l^1-norm of the measure.
import numpy as np
rng = np.random.default_rng(5)
m = 210
def nB(c): return np.abs(np.fft.ifft(c, axis=-1)).sum(-1)            # norm in B (last axis = frequency)
def nM(P): return nB(P).sum(1).max()                                  # sup_i sum_j ||P_ij||
def mul(P, Q): return np.einsum('ijn,jkn->ikn', P, Q)
def eye(k): return np.repeat(np.eye(k)[:, :, None], m, axis=2).astype(complex)
def rand_small(a, b, size):                                           # random matrix over B with norm about size
    M = np.zeros((a, b, m), complex)
    for i in range(a):
        for j in range(b):
            v = rng.normal(size=m)*(rng.random(m) < 0.05)+1j*rng.normal(size=m)*(rng.random(m) < 0.05)
            M[i, j] = np.fft.fft(v)
    return M*size/nM(M)
def inv(P): return np.transpose(np.linalg.inv(np.transpose(P, (2,0,1))), (1,2,0))

# random idempotents P = T diag(1,..,1,0,..,0) T^{-1}, T = 1 + small; J_1 = first k1 indices, D small
errs = np.zeros(9)
for trial in range(200):
    k1, k2 = rng.integers(1, 4), rng.integers(1, 7); k = k1+k2; rk = rng.integers(0, k1+1)
    T = eye(k)+rand_small(k, k, 0.3); E0 = np.zeros((k, k, m), complex)
    for i in range(rk): E0[i, i] = 1
    P = mul(mul(T, E0), inv(T))
    A, B, B1, D = P[:k1,:k1], P[:k1,k1:], P[k1:,:k1], P[k1:,k1:]
    assert nM(D) < 1
    R = inv(eye(k2)-D); F = A+mul(mul(B, R), B1)
    N = lambda X: np.abs(X).max()
    errs = np.maximum(errs, [N(mul(P,P)-P), N(mul(A,A)+mul(B,B1)-A), N(mul(A,B)-mul(B,eye(k2)-D)), N(mul(B1,A)-mul(eye(k2)-D,B1)),
        N(mul(B1,B)-mul(D,eye(k2)-D)), N(mul(A,F)-A), N(mul(B1,F)-B1), N(mul(F,F)-F), max(N(mul(F,A)-A), N(mul(F,B)-B))])
    assert abs(np.einsum('iin->n', F)-np.einsum('iin->n', P)).max() < 1e-8       # rank F = rank P at every frequency
print("(12.1): 200 random idempotents over M(Z_210), J_1 up to 3, J_2 up to 6 points; largest error in P^2=P, 4 block identities, AF=A, B'F=B', F^2=F, [FA=A, FB=B]:", " ".join("%.0e" % e for e in errs))

# (12.3): G with small coefficients; measures kappa = pi_h - pi_{h+1} on T_210 (norm not small, coefficients small), times unimodular matrices
def psi(primes): n = np.arange(m); return sum((n % p != 0).astype(float) for p in primes)
ps = psi([2,3,5,7]); S = lambda h: 1/(1+2.0**h*ps)
worst = 0; tested = 0
for trial in range(4000):
    k = rng.integers(1, 5); G = np.zeros((k, k, m), complex)
    kind = rng.integers(0, 3)
    for i in range(k):
        for j in range(k):
            h = rng.integers(-2, 9)
            if kind == 0: G[i, j] = rng.normal()*(S(h)-S(h+1))*np.exp(2j*np.pi*rng.random())
            elif kind == 1: G[i, j] = np.fft.fft(rng.normal(size=m)+1j*rng.normal(size=m))
            else: G[i, j] = np.fft.fft((rng.normal(size=m))*(rng.random(m) < .03))
    if nM(G) == 0: continue
    G *= rng.random()**2*1.0/nM(G)
    coef = np.abs(G).sum(1).max()
    if coef > 1/8: G *= (1/8)/coef*rng.random()
    r = G-mul(G, G); nr = nM(r)
    if 4*nr < 1 and nr > 0:
        tested += 1; worst = max(worst, nM(G)/(2*nr))
        # second derivation: Catalan series H = sum c_k r^{k+1}
        if trial % 40 == 0 and 4*nr < 0.9:
            H = np.zeros_like(G); pw = r.copy(); c = 1.0
            for q in range(0, 400):
                H += c*pw; pw = mul(pw, r); c = c*2*(2*q+1)/(q+2)
            assert np.abs(H-G).max() < 1e-8 and nM(H) <= (1-(1-4*nr)**.5)/2+1e-9
print("(12.3): %d random G with ||G^(n)||<=1/8, 4||r||<1: max ||G||/(2||r||) = %.4f (<=1); Catalan series = G" % (tested, worst))
# necessity of the condition on the coefficients: an idempotent measure (Haar measure of a subgroup): r = 0, ||G|| = 1
g = np.array([1.0 if n % 7 == 0 else 0.0 for n in range(m)])[None, None, :].astype(complex)
print("    without the condition on the coefficients (12.3) fails: ||G|| = %.1f, ||r|| = %.1e" % (nM(g), nM(g-mul(g, g))))
# measures with small coefficients and norm not small: ||r|| cannot be < 1/4 and < ||G||/2 at the same time
for h in (1,2,3,4,5):
    k = (S(h)-S(h+1)); k = k/np.abs(np.fft.ifft(k)).sum(); G = k[None, None, :].astype(complex); r = G-mul(G, G)
    print("    kappa_h/||kappa_h||, h=%d: max coeff %.3f, ||G|| = 1, ||r|| = %.3f" % (h, np.abs(k).max(), nM(r)))

# Recursion of the second derivation of Proposition 16: finite sets J_1 = L_0 < L_1 < ... < L_q, rows outside J_1 with norm <= 1/2.
# Systems P = X Y, Y X = 1 (rank k1 at every frequency), X = (1; X2), Y = (1-Y2 X2, Y2), Y2 with slowly decreasing columns, plus rank-0 parts
stat = np.zeros(4); cnt = 0; Cmax = 0; rowmax = 0
for trial in range(4000):
    k1 = int(rng.integers(1, 3)); k = k1+12; q = int(rng.integers(1, 6)); b = 4*rng.random(); a = .5*rng.random()
    X2 = np.zeros((k-k1, k1, m), complex); Y2 = np.zeros((k1, k-k1, m), complex)
    for i in range(k-k1):
        for j in range(k1):
            X2[i, j] = np.fft.fft((rng.normal(size=m)+1j*rng.normal(size=m))*(rng.random(m) < 0.02))
            Y2[j, i] = np.fft.fft((rng.normal(size=m)+1j*rng.normal(size=m))*(rng.random(m) < 0.02))*rng.choice([.5,.7,.9])**i
    if nM(X2) == 0 or nM(Y2) == 0: continue
    X2 *= a/nM(X2); Y2 *= b/nM(Y2)
    X = np.concatenate([eye(k1), X2]); Y = np.concatenate([eye(k1)-mul(Y2, X2), Y2], axis=1); P = mul(X, Y)
    row = nB(P).sum(1)
    if row[k1:].max() > .5: continue
    cnt += 1; C = row.max(); Cmax = max(Cmax, C); rowmax = max(rowmax, row[k1:].max())
    cuts = [k1]+sorted(rng.integers(k1, k+1, size=q).tolist())                                    # L_p = {0..cuts[p]-1}
    eps = max([nB(P[i, cuts[p+1]:]).sum() for p in range(q) for i in range(cuts[p])]+[0])
    H = np.zeros((k, k1, m), complex); hmax = 0                                                   # H^{(q)} = 0
    for p in range(q-1, 0, -1):
        Hn = np.zeros_like(H)
        for l in range(k1, cuts[p]):
            Hn[l] = P[l, :k1]+np.einsum('an,ajn->jn', P[l, k1:cuts[p+1]], H[k1:cuts[p+1]])
        H = Hn; hmax = max(hmax, nB(H).sum(1).max())
    G = P[:k1, :k1]+np.einsum('ian,ajn->ijn', P[:k1, k1:cuts[1]], H[k1:cuts[1]])
    rho = C*(2.0**(-q)+2*eps*C+eps)
    d1 = nB(P[:k1]-np.einsum('iln,ljn->ijn', G, P[:k1])).sum(1).max(); d2 = nM(G-mul(G, G))
    coefG = np.abs(G).sum(1).max(0); ri = np.abs(P[:k1]).sum(1).max(0)
    assert np.abs(mul(P, P)-P).max() < 1e-10
    assert hmax <= .5+1e-12 and d1 <= rho+1e-12 and d2 <= rho+1e-12 and (coefG <= ri+1e-12).all()
    stat = np.maximum(stat, [hmax, d1/rho, d2/rho, (coefG/ri).max()])
print("second derivation of Prop. 16: %d random systems (C up to %.2f, rows outside J_1 up to %.3f): max h_p %.3f (<=1/2), max ||P_1-G P_1||/rho %.3f, max ||G-G^2||/rho %.3f, max ||G^(n)||/r(n) %.3f (all <=1)" % ((cnt,Cmax,rowmax)+tuple(stat)))
