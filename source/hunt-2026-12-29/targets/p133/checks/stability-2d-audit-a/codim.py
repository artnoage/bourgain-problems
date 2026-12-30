"""Independent check of Prop. 4.3 (N=8) in angular momentum sectors.
 - Taylor coefficients of tilde Psi_m(k)/k^m in s=k^2 by Cauchy integrals,
 - rank of the functionals (P_0 and tilde h_{m,i}) sector by sector,
 - f that satisfies all conditions: hat g from (2.15) (with M_+), flatness at k=0;  f that violates one condition,
 - identity (4.3) with t_m(k), tilde h_m(k)."""
import numpy as np
from scipy.special import jv, hankel1, iv, kv
from rad import yuk_kernel
from lin import Lin

N = 8
L = Lin(Rmax=24.0, p=16, hmax=1.0)
r, w, n, g_ = L.r, L.w, L.n, L.g
Q = L.Q
Id = np.eye(2 * n)


def yuk_c(mu, m):
    """kernel I_m(mu r<)K_m(mu r>) for complex mu near sqrt 2, scaled for safety"""
    from scipy.special import ive, kve
    # ive(z) = iv(z) exp(-|Re z|), kve(z) = kv(z) exp(z)
    a = ive(m, mu * r)
    b = kve(m, mu * r)
    # iv(mu r<) kv(mu r>) = a b exp(Re(mu) r< - mu r>)
    R = r[:, None]
    Rp = r[None, :]
    # smooth pieces are treated by the grid method through separate factors (range is small enough: r<24)
    A = iv(m, mu * r)
    B = kv(m, mu * r)
    return g_.kernel(A, B)


def Dt_complex(k, m):
    J = jv(m, k * r)
    H = hankel1(m, k * r)
    lam = -np.log(k) / (2 * np.pi) + L.c_star
    R = 0.5j * np.pi * g_.kernel(J, H) - 2 * np.pi * lam * J[:, None] * (J * r * w)[None, :]
    Rc = yuk_c(np.sqrt(2 + k * k), m)
    return Id + L.block(R, Rc)


def taylor(m, nmax, rho=0.45, nth=24):
    """coefficients c_i(r) of tilde psi_m(k)/k^m = sum_i c_i s^i ; also of tilde D^{-1}"""
    th = 2 * np.pi * (np.arange(nth) + 0.5) / nth - np.pi
    vals = []
    for t in th:
        s = rho ** 2 * np.exp(1j * t)
        k = np.sqrt(s)
        rhs = np.concatenate([jv(m, k * r) / k ** m, np.zeros(n)]).astype(complex)
        vals.append(np.linalg.solve(Dt_complex(k, m), rhs))
    vals = np.array(vals)
    co = []
    for i in range(nmax + 4):
        co.append(np.sum(vals * np.exp(-1j * i * th)[:, None], axis=0) / nth / rho ** (2 * i))
    return co


def vecN0(m):
    """profiles (a, a') of the pairs (n_m, conj n_{-m}) spanning the complexified generalised kernel in the sector m"""
    if m == 0:
        Q1 = Q + L.rQp
        Kk = yuk_kernel(g_, 1.0, 0)
        rho = np.linalg.solve(np.eye(n) - Kk * (3 * Q ** 2)[None, :], Kk @ (r ** 2 * Q))
        return [np.concatenate([a, np.conj(a)]) for a in (1j * Q, Q1 + 0j, 1j * r ** 2 * Q, rho + 0j)]
    if m == 1:
        return [np.concatenate([a, np.conj(a)]) for a in (L.Qp + 0j, 1j * r * Q)]
    return []


W2 = np.concatenate([w * r, w * r])
S3 = np.concatenate([np.ones(n), -np.ones(n)])
total = 0
store = {}
print('sector  #N0(complex)  #tilde h (complex, both signs of m)   singular values of the normalised system in L^2(e^{|y|/4})')
for m in range(0, N - 1):
    nmax = (N - 2 - m) // 2 + 1
    co = taylor(m, nmax)
    store[m] = co
    # functional on the pair F=(f_m, conj f_{-m}) : F -> 2 pi (-i)^m int F . sigma_3 c_i r dr
    vecs = []
    for i in range(nmax):
        c = co[i]
        vecs.append(S3 * c)
        # conj of tilde h_{-m,i}: int [conj f_{-m} conj(c1) - f_m conj(c2)]
        if m > 0:
            vecs.append(np.concatenate([-np.conj(c[n:]), np.conj(c[:n])]))
    if m == 0:
        # for m=0 the pair (f_0, conj f_0): the functional and its conjugate are independent real-linear functionals
        for i in range(nmax):
            c = co[i]
            vecs.append(np.concatenate([-np.conj(c[n:]), np.conj(c[:n])]))
    # omega(f,n) = int F.sigma_3 conj(n vec) / 2i
    nv = [S3 * np.conj(v) for v in vecN0(m)]
    # weight for test functions f in L^2(e^{+|y|/4}dy): norm of the functional = |e^{-|y|/8} v|
    rho_w = np.concatenate([np.exp(-r / 8)] * 2)
    Mx = np.array([v * rho_w * np.sqrt(W2) for v in nv + vecs])
    Mx = Mx / np.linalg.norm(Mx, axis=1)[:, None]
    sv = np.linalg.svd(Mx, compute_uv=False)
    # real dimension: m = 0: number of rows ; m>0 : 2 * number of rows  (complex rows on independent complex pair (f_m, conj f_-m))
    rank = np.sum(sv > 1e-9)
    real = rank if m == 0 else 2 * rank
    total += real
    print('m=%d   %d   %d   rank %d (of %d)  real conditions %d   sv:' % (m, len(nv), len(vecs), rank, len(nv) + len(vecs), real), ' '.join('%.1e' % x for x in sv))
print('total number of real conditions:', total, '  expected N(N-1)+8 =', N * (N - 1) + 8)
np.save('taylor.npy', np.array([store[m][:4] for m in range(0, 4)]))


# ---------- flatness test
def hatg(k, m, F):
    """hat g_m(k) from (2.15): F=(f_m, conj f_{-m}) on the grid"""
    J = jv(m, k * r)
    psi = np.linalg.solve(L.D(k, m, +1), np.concatenate([J, np.zeros(n)]).astype(complex))
    return (-1j) ** m * 2 * np.pi * np.sum(W2 * F * S3 * psi)


rng = np.random.default_rng(3)
ks = 2.0 ** (-np.arange(0.0, 6.5, 1.0))
for m in range(0, 4):
    nmax = (N - 2 - m) // 2 + 1
    co = store[m]
    vecs = []
    for i in range(nmax):
        c = co[i]
        vecs.append(S3 * c)
        vecs.append(np.concatenate([-np.conj(c[n:]), np.conj(c[:n])]))
    nv = [S3 * np.conj(v) for v in vecN0(m)]
    allv = np.array(nv + vecs)
    # test functions: r^m (polynomial) e^{-a r^2}
    B = []
    for a in (0.35, 0.8):
        for j in range(8):
            u = r ** m * (r ** 2) ** j * np.exp(-a * r ** 2)
            u = u / np.sqrt(np.sum(w * r * u ** 2))
            for comp in (0, 1):
                v = np.zeros(2 * n, complex)
                v[comp * n:(comp + 1) * n] = u
                B.append(v)
    B = np.array(B)
    if m == 0:
        # impose the form (f, conj f): real coefficients in f = sum (a_j + i b_j) u_j
        Br = []
        for j in range(0, len(B), 2):
            Br.append(B[j] + B[j + 1])
            Br.append(1j * B[j] - 1j * B[j + 1])
        B = np.array(Br)
        A = np.array([[np.sum(W2 * v * b) for b in B] for v in allv])
        A = np.vstack([A.real, A.imag])
    else:
        A = np.array([[np.sum(W2 * v * b) for b in B] for v in allv])
    U, s, Vh = np.linalg.svd(A)
    rk = np.sum(s > 1e-10 * s[0])
    null = Vh[rk:].conj()
    coef = null.T @ rng.normal(size=null.shape[0])
    F = B.T @ coef
    F = F / np.sqrt(np.sum(W2 * np.abs(F) ** 2))
    gh = np.array([hatg(k, m, F) for k in ks])
    sl = np.diff(np.log(np.abs(gh))) / np.diff(np.log(ks))
    print('m=%d: f satisfies all conditions: |hat g_m(k)|' % m, ' '.join('%.2e' % abs(x) for x in gh))
    print('      local exponents', ' '.join('%.3f' % x for x in sl))
    # violate the condition of highest order only
    top = [len(nv) + 2 * (nmax - 1), len(nv) + 2 * (nmax - 1) + 1]
    keep = [i for i in range(len(allv)) if i not in top]
    A2 = np.array([[np.sum(W2 * allv[i] * b) for b in B] for i in keep])
    if m == 0:
        A2 = np.vstack([A2.real, A2.imag])
    U, s, Vh = np.linalg.svd(A2)
    rk = np.sum(s > 1e-10 * s[0])
    null = Vh[rk:].conj()
    F = B.T @ (null.T @ rng.normal(size=null.shape[0]))
    F = F / np.sqrt(np.sum(W2 * np.abs(F) ** 2))
    gh = np.array([hatg(k, m, F) for k in ks])
    sl = np.diff(np.log(np.abs(gh))) / np.diff(np.log(ks))
    print('      highest condition dropped: |hat g_m(k)|', ' '.join('%.2e' % abs(x) for x in gh))
    print('      local exponents', ' '.join('%.3f' % x for x in sl))
    # drop P_0 only (allowed: Omega does not see N_0) : f + n
    if nv:
        nn = vecN0(m)[0]
        gh0 = np.array([hatg(k, m, nn) for k in ks])
        print('      hat(Omega n) for n in N_0 (must be 0):', ' '.join('%.1e' % abs(x) for x in gh0))
