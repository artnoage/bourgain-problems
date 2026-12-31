"""Truncated matrices in the form of Proposition 6.3 (synthetic Hermitian data).

(T4) (C4) fails in Case I  -> R derogatory for ALL L (exact example).
(T5) (C5) fails in Case I (g=4, b_0 != 0) -> derogatory for all L up to errors allowed by Prop 6.3 (exact example, Phi_4=Phi_5=0).
(T6) (C5) fails in Case II (g=3, k=4, c_2=0; (C1)-(C4),(C6) hold) -> derogatory for all L (exact example).
(T3) generic data + adversarial constants rho_i: measure of the distance to 'derogatory' in the regimes.
Measure: dist(L) = min_r sigma_3( G^{-1/2} (R - r G) G^{-1/2} ), sigma_3 = 2nd smallest singular value (rank<=2 <=> 0)."""
import mpmath as mp, random, itertools
mp.mp.dps = 60
random.seed(5)
I = mp.mpc(0, 1)
def C(): return mp.mpc(random.gauss(0, 1), random.gauss(0, 1))
def herm(n):
    A = mp.matrix(n, n)
    for i in range(n):
        for j in range(n): A[i, j] = C()
    return (A + A.H)/2
def block(xx, xf, fx, ff):
    M = mp.matrix(4, 4)
    for i in range(2):
        for j in range(2):
            M[i, j] = xx[i, j]; M[i, 2+j] = xf[i, j]; M[2+i, j] = fx[i, j]; M[2+i, 2+j] = ff[i, j]
    return M
Z2 = mp.zeros(2)

def minors3(X):
    """vector of all 3x3 minors (16)"""
    out = []
    for r in itertools.combinations(range(4), 3):
        for c in itertools.combinations(range(4), 3):
            out.append(mp.det(mp.matrix([[X[i, j] for j in c] for i in r])))
    return out

def dist(R, G):
    """min over r of the 2nd smallest singular value of L^{-1}(R-rG)L^{-*}: candidates r = means of eigenvalue pairs, refined."""
    Lc = mp.cholesky(G) if max(abs(G[i, j]-mp.conj(G[j, i])) for i in range(4) for j in range(4)) < mp.mpf(10)**(-40) else None
    if Lc is not None:
        Li = Lc**-1; A = Li*R*Li.H
    else:
        A = G**-1*R
    ev = mp.eig(A, left=False, right=False)
    best = None
    for i, j in itertools.combinations(range(4), 2):
        r = (ev[i]+ev[j])/2
        s = mp.svd_c(A - r*mp.eye(4), compute_uv=False)
        s = sorted([abs(x) for x in s])
        if best is None or s[1] < best[0]: best = (s[1], r)
    # local refinement (pattern search) around the best r
    val, r = best
    step = val
    while step > val*mp.mpf(10)**(-6) and val > mp.mpf(10)**(-50):
        improved = False
        for d in (1, -1, I, -I):
            s = sorted([abs(x) for x in mp.svd_c(A - (r+step*d)*mp.eye(4), compute_uv=False)])
            if s[1] < val: val, r, improved = s[1], r+step*d, True; break
        if not improved: step /= 2
    return val

def L_power(theta, x):
    """|L| = |t|^-theta, Re L = x"""
    m = mp.e**(-theta*x); return mp.mpc(x, mp.sqrt(m**2 - x**2))
def solve_L(p, c, n):
    """t^p L^... : solve p*L + log L = log c + 2 pi i n   (t^p L = c)"""
    rhs = mp.log(c) + 2*mp.pi*I*n
    L = rhs/p
    for _ in range(80): L = (rhs - mp.log(L))/p
    return L

print("=== T4: (C4) violated, Case I, K(lambda)=lambda g^* Phi_3^-1 g")
g3 = C(); Phi3 = mp.matrix([[0, g3], [mp.conj(g3), 0]])
gg = mp.matrix([[C(), C()], [C(), C()]])
K1 = gg.H*Phi3**-1*gg
G = mp.eye(4)
for L in [mp.mpf(-10), mp.mpf(-40), L_power(mp.mpf(1)/4, -30), solve_L(1, mp.mpf('0.1'), 200), solve_L(1, mp.mpc(0.05, .1), 2000)]:
    t = mp.e**L
    R = block(t*Phi3/L**3, t**2*gg/L, t**2*gg.H/L, t**3*L*K1)
    print("  L=%s |t|=%s |tL|=%s  dist=%s" % (mp.nstr(L, 5), mp.nstr(abs(t), 3), mp.nstr(abs(t*L), 3), mp.nstr(dist(R, G), 5)))

print("=== T5: (C5) violated, Case I, g=4, b_0 != 0:  R - rG = t^2 [ mu Phi_3 + q e0 e0^* ; e0 f1^* + p/L^2 ; ... ; K(tL) ], mu=1/(tL^3)")
q = mp.mpf('0.7'); p1, ps = C(), C()
def Kfun(lam, lamb=None):
    pr = mp.matrix([[p1, ps]])
    E = mp.matrix([[1, 0]])
    return lam*(pr.H*E + E.H*pr) - q*lam**2*(pr.H*pr)
print("   check (C5): K(f*,f*)-q det K =", mp.nstr(Kfun(mp.mpf('.3'))[1, 1] - q*mp.det(Kfun(mp.mpf('.3'))), 5), "  det K_1 =", mp.nstr(-abs(ps)**2, 5))
for L in [mp.mpf(-10), mp.mpf(-40), L_power(mp.mpf(1)/4, -30), solve_L(3, mp.mpf(1), 40), solve_L(1, mp.mpf('0.1'), 200), solve_L(1, mp.mpc(0.05, .1), 2000)]:
    t = mp.e**L; mu = 1/(t*L**3)
    if L.imag != 0 and abs(abs(t*L**3)-1) < .5: pass
    xx = mp.matrix([[0, mu], [mu, q]])
    xf = mp.matrix([[p1/L**2, ps/L**2], [1, 0]])
    fx = mp.matrix([[mp.conj(p1)/L**2, 1], [mp.conj(ps)/L**2, 0]])
    R = t**2*block(xx, xf, fx, Kfun(t*L))
    print("  L=%s |t|=%s |tL|=%s |mu|=%s  dist/t^2=%s" % (mp.nstr(L, 5), mp.nstr(abs(t), 3), mp.nstr(abs(t*L), 3), mp.nstr(abs(mu), 3), mp.nstr(dist(R, G)/abs(t)**2, 5)))

print("=== T6: (C5) violated, Case II, g=3, k=4, c_2=0")
phi = mp.mpf('1.3'); b = mp.matrix([[1, 0]]); be = mp.matrix([[C(), C()]])
def K2(lam): return (lam*(b.H*be + be.H*b) + lam**2*(be.H*be))/phi
print("   check (C5): K(f*,f*) + phi det K =", mp.nstr(K2(mp.mpf('.3'))[1, 1] + phi*mp.det(K2(mp.mpf('.3'))), 5))
# x-space: xi = e_1 isotropic for Phi_3 = offdiag, Phi_4(xi,xi)=phi; second x-direction carries a different eigenvalue at order t^0 (g=3)
for L in [mp.mpf(-10), mp.mpf(-40), L_power(mp.mpf(1)/4, -30), solve_L(mp.mpf(1)/2, mp.mpf(1), 40), solve_L(2, mp.mpf('0.1'), 200), solve_L(2, mp.mpc(0.05, .1), 2000)]:
    t = mp.e**L
    # Schur form on G = C v_xi + C^2_f : S_xx = t phi L^-4 (1), S_xf = t^2 b L^-2 + t^4 L^-1 be, S_ff = t^3 (phi^-1 b^*b + K(t^2 L))
    # the full 4x4 matrix with x_2: R_12 = t g/L^3, R_22 = 1 + ..., chosen so that the Schur complement on G is exactly the above
    g12 = t*(0.8+0.3j)/L**3; g21 = t*(0.8-0.3j)/L**3; R22 = mp.mpf(1)
    r2f = mp.matrix([[t**2*(0.2+0.1j)/L**2, t**2*(0.4-0.3j)/L**2]]); rf2 = mp.matrix([[t**2*(0.2-0.1j)/L**2, t**2*(0.4+0.3j)/L**2]])
    Sxf = t**2*b/L**2 + t**4/L*be
    Sfx = t**2*b/L**2 + t**4/L*mp.matrix([[mp.conj(be[0]), mp.conj(be[1])]])
    Sff = t**3*(b.H*b/phi + K2(t**2*L))
    R = mp.matrix(4, 4)
    R[0, 0] = t*phi/L**4 + g12*g21/R22; R[0, 1] = g12; R[1, 0] = g21; R[1, 1] = R22
    for j in range(2):
        R[0, 2+j] = Sxf[j] + g12*r2f[j]/R22; R[2+j, 0] = Sfx[j] + rf2[j]*g21/R22
        R[1, 2+j] = r2f[j]; R[2+j, 1] = rf2[j]
        for k in range(2): R[2+j, 2+k] = Sff[j, k] + rf2[j]*r2f[k]/R22
    print("  L=%s |t|=%s |t^2L|=%s |1/(tL^2)|=%s  dist/|t|^3=%s" % (mp.nstr(L, 5), mp.nstr(abs(t), 3), mp.nstr(abs(t**2*L), 3), mp.nstr(abs(1/(t*L**2)), 3), mp.nstr(dist(R, G)/abs(t)**3, 5)))
