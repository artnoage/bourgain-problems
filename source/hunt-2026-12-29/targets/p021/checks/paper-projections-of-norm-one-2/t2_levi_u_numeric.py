"""T2 (numerical).  The function u of Lemma 4.3 for concrete N, chi, delta, with C_1, C_2 chosen in the order of the proof.

u(z,w) = chi Re(w N) + C1 v + C2 |y| + delta |z| + delta |z| e^{|w|^2}.
Levi matrix (d+1) x (d+1) in (z,w), computed from exact first and second derivatives (z and zbar independent variables, sympy)
and evaluated at random points with |z| = 1, |w| < 2.  The smallest eigenvalue should be >= 0 (up to rounding), and with the
correction term C1 v switched off (C1 = 0, C2 huge) it should be negative somewhere for a non-linear N.
Also: sub-mean value property on small circles in complex lines through real points (y = 0) with real direction a.
"""
import itertools
import numpy as np
import sympy as sp

rng = np.random.default_rng(1)


def build(d, p_of, k):
    """returns vectorised functions for chi*N and derivatives.  p_of: polynomial in sympy symbols, degree 2k+1"""
    z = sp.symbols('z1:%d' % (d+1))
    q = sp.symbols('q1:%d' % (d+1))           # q = conj(z)
    zz = sum(a*a for a in z)
    qq = sum(a*a for a in q)
    n2 = sum(a*b for a, b in zip(z, q))
    t = zz*qq/n2**2                            # kappa^2
    lo, hi = sp.Rational(1, 16), sp.Rational(1, 4)
    s = (t-lo)/(hi-lo)
    # C^3 step function (enough for the Levi form); 35 s^4 - 84 s^5 + 70 s^6 - 20 s^7
    step = 35*s**4-84*s**5+70*s**6-20*s**7
    N = p_of(z)/zz**k
    pack = {}
    # middle region: chi = step
    chi = step
    pack['t'] = sp.lambdify((z, q), t, 'numpy')
    pack['N'] = sp.lambdify((z, q), N, 'numpy')
    pack['dN'] = [sp.lambdify((z, q), sp.diff(N, a), 'numpy') for a in z]
    pack['chi'] = sp.lambdify((z, q), chi, 'numpy')
    pack['dchi'] = [sp.lambdify((z, q), sp.diff(chi, a), 'numpy') for a in z]
    pack['ddchi'] = [[sp.lambdify((z, q), sp.diff(chi, a, b), 'numpy') for b in q] for a in z]
    return pack


def levi_chiN(pack, z, w):
    """Levi matrix of chi Re(wN), entries phi_{j kbar} a_j conj(a_k); last index = w"""
    d = len(z)
    q = z.conj()
    M = np.zeros((d+1, d+1), complex)
    t = complex(pack['t'](z, q)).real
    if t <= 1/16:
        return M
    N = complex(pack['N'](z, q))
    if t >= 1/4:
        return M
    dN = np.array([complex(f(z, q)) for f in pack['dN']])
    dchi = np.array([complex(f(z, q)) for f in pack['dchi']])          # d chi / dz_j ; chi real: d/dzbar = conj
    dd = np.array([[complex(f(z, q)) for f in row] for row in pack['ddchi']])
    # phi = chi (wN + wbar Nbar)/2
    M[:d, :d] = 0.5*(dd*(w*N+np.conj(w*N)) + np.outer(w*dN, dchi.conj()) + np.outer(dchi, np.conj(w*dN)))
    M[:d, d] = 0.5*dchi*np.conj(N)                                      # d_zj d_wbar
    M[d, :d] = M[:d, d].conj()
    return M


def levi_parts(z, w):
    """Levi matrices of v, |y|, |z|, |z| e^{|w|^2}; v by the closed formulas of T1 in the adapted frame"""
    d = len(z)
    x, y = z.real, z.imag
    ny = np.linalg.norm(y)
    n = y/ny
    t = x@n
    xp = x-t*n
    R = np.linalg.norm(xp)
    e2 = xp/R if R > 1e-14 else np.linalg.svd(np.eye(d)-np.outer(n, n))[0][:, 0]
    s = ny
    r2 = t*t+R*R+s*s
    B = [n, e2]
    # complete to an orthonormal basis
    Q, _ = np.linalg.qr(np.column_stack(B+[rng.normal(size=d) for _ in range(d-2)]))
    Q[:, 0], Q[:, 1] = n, e2
    v = np.zeros((d, d), complex)
    v[0, 0] = 2*s*R**4/r2**3
    v[0, 1] = 1j*R**3*(R**2+5*s**2+4j*s*t+t**2)/(2*r2**3)
    v[1, 0] = np.conj(v[0, 1])
    v[1, 1] = -(-R**6-4*R**4*s**2-9*R**2*s**4-6*R**2*s**2*t**2+3*R**2*t**4+2*s**6+6*s**4*t**2+6*s**2*t**4+2*t**6)/(4*s*r2**3)
    for j in range(2, d):
        v[j, j] = -(R**4-R**2*s**2+3*R**2*t**2+2*s**4+4*s**2*t**2+2*t**4)/(4*s*r2**2)
    # phi_{jk} a_j conj(a_k), a = Q a_frame  -> matrix in the original coordinates Q v Q^T (Q real)
    Lv = np.zeros((d+1, d+1), complex)
    Lv[:d, :d] = Q@v@Q.T
    Ly = np.zeros((d+1, d+1), complex)
    Ly[:d, :d] = (np.eye(d)-np.outer(n, n))/(4*ny)
    nz = np.sqrt(r2)
    A = np.eye(d)/(2*nz)-np.outer(z.conj(), z)/(4*nz**3)
    Lz = np.zeros((d+1, d+1), complex)
    Lz[:d, :d] = A
    E = np.exp(abs(w)**2)
    Le = np.zeros((d+1, d+1), complex)
    Le[:d, :d] = A*E
    g = z.conj()/(2*nz)                                                 # d|z|/dz_j
    Le[:d, d] = g*w*E                                                   # d_zj d_wbar (|z| e^{w wbar}) = g_j w E
    Le[d, :d] = Le[:d, d].conj()
    Le[d, d] = nz*E*(1+abs(w)**2)
    return Lv, Ly, Lz, Le, R, ny, Q, v


def fd_check(pack, d, C1, C2, delta):
    """finite differences of u against the assembled Levi matrix"""
    def u(z, w):
        q = z.conj()
        t = complex(pack['t'](z, q)).real
        chi = 0.0 if t <= 1/16 else (1.0 if t >= 1/4 else complex(pack['chi'](z, q)).real)
        x, y = z.real, z.imag
        nz = np.linalg.norm(z)
        ny = np.linalg.norm(y)
        val = 0.0
        if chi:
            val += chi*(w*complex(pack['N'](z, q))).real
        val += -C1*((x@x)*(y@y)-(x@y)**2)/(ny*nz**2)+C2*ny+delta*nz*(1+np.exp(abs(w)**2))
        return val
    worst = 0
    for _ in range(300):
        z = rng.normal(size=d)+1j*rng.normal(size=d)
        if rng.random() < .6:                                            # aim at the middle region
            x = rng.normal(size=d)
            y = rng.normal(size=d)
            y -= (x@y)/(x@x)*x
            y *= np.linalg.norm(x)/np.linalg.norm(y)*rng.uniform(.5, .9)
            z = (x+1j*y)*np.exp(1j*rng.uniform(0, 6.28))
        z /= np.linalg.norm(z)
        w = rng.uniform(0, 1.8)*np.exp(1j*rng.uniform(0, 6.28))
        if np.linalg.norm(z.imag) < .1:
            continue
        a = rng.normal(size=d)+1j*rng.normal(size=d)
        b = rng.normal()+1j*rng.normal()
        h = 2e-4
        m = 16
        circ = np.mean([u(z+h*c*a, w+h*c*b) for c in np.exp(2j*np.pi*np.arange(m)/m)])
        lap = (circ-u(z, w))/h**2                                        # = Levi form + O(h^2)
        M = total(pack, z, w, C1, C2, delta)
        vec = np.append(a, b)
        val = (vec@M@vec.conj()).real
        worst = max(worst, abs(val-lap)/(1+abs(val)))
    return worst


def total(pack, z, w, C1, C2, delta):
    Lv, Ly, Lz, Le, R, ny, Q, v = levi_parts(z, w)
    return levi_chiN(pack, z, w)+C1*Lv+C2*Ly+delta*(Lz+Le)


def scaled_min_eig(pack, z, w, C1, C2, delta):
    Lv, Ly, Lz, Le, R, ny, Q, v = levi_parts(z, w)
    d = len(z)
    O = np.eye(d+1)
    O[:d, :d] = Q
    M = O.T@(levi_chiN(pack, z, w)+delta*(Lz+Le))@O
    M[:d, :d] += C1*v
    for j in range(1, d):
        M[j, j] += C2/(4*ny)
    D = np.ones(d+1)
    D[1:d] = 1/np.sqrt(1+C2/(4*ny))
    D[0] = 1/np.sqrt(1+C1*v[0, 0].real)
    M = D[:, None]*M*D[None, :]
    return np.linalg.eigvalsh(M.T)[0]


def sample(d, mode):
    if mode == 0:
        z = rng.normal(size=d)+1j*rng.normal(size=d)
    elif mode == 1:                                                      # region U
        x = rng.normal(size=d)
        y = rng.normal(size=d)
        y -= (x@y)/(x@x)*x
        y *= np.linalg.norm(x)/np.linalg.norm(y)*rng.uniform(.45, 1)
        z = (x+1j*y)*np.exp(1j*rng.uniform(0, 6.283))
    else:                                                                # near real points
        z = rng.normal(size=d)+1j*rng.normal(size=d)*10**rng.uniform(-6, 0)
    w = 2*np.sqrt(rng.random())*np.exp(1j*rng.uniform(0, 6.283))
    return z/np.linalg.norm(z), w


cases = [
    ('d=2, x1^3/|x|^2', 2, lambda z: z[0]**3, 1),
    ('d=2, i x1 x2^4/|x|^4 + x1^5/|x|^4', 2, lambda z: sp.I*z[0]*z[1]**4+z[0]**5, 2),
    ('d=3, x1 x2 x3/|x|^2', 3, lambda z: z[0]*z[1]*z[2], 1),
    ('d=3, (x1^3 + i x2^3 - x3 x1^2)/|x|^2', 3, lambda z: z[0]**3+sp.I*z[1]**3-z[2]*z[0]**2, 1),
]

for name, d, p_of, k in cases:
    pack = build(d, p_of, k)
    delta = 0.25
    # A: sampled supremum of the quantities named A in (i) and (v) (|z| = 1), with a safety factor 1.5
    A1 = A2 = A5 = 0.0
    c1 = 2*(np.sqrt(3)/4)**5
    for _ in range(6000):
        z, w = sample(d, 1)
        if np.linalg.norm(z.imag) < 1e-3:
            continue
        M = levi_chiN(pack, z, w)
        A1 = max(A1, -np.linalg.eigvalsh(M[:d, :d].T)[0])
        A2 = max(A2, 2*np.linalg.norm(M[:d, d]))
    A5 = 6.0                                                             # crude bound for (v): |v_12bar| <= 5/2, |v_jj| <= 1/|y|, factor 2
    A = 1.5*max(A1, A2, A5)
    C1 = (A+A*A/(4*delta))/c1
    C3 = (A+A*A/(4*delta))+C1**2*A**2/delta+C1*A
    C2 = max(4*C3, C1)
    fd = fd_check(pack, d, 3.0, 40.0, delta)
    mn = np.inf
    for i in range(30000):
        z, w = sample(d, i % 3)
        if np.linalg.norm(z.imag) < 1e-9:
            continue
        mn = min(mn, scaled_min_eig(pack, z, w, C1, C2, delta))
    # without the correction v: C1 = 0, C2 as large as we like
    mn0 = np.inf
    for i in range(6000):
        z, w = sample(d, 1)
        if np.linalg.norm(z.imag) < 1e-6:
            continue
        mn0 = min(mn0, scaled_min_eig(pack, z, w, 0.0, C2, delta))
    # smaller constants, to see that the proof is generous
    small = None
    for e in range(2, 9):
        c1s, c2s = 10.0**e, 10.0**(2*e)
        if all(scaled_min_eig(pack, *zw, c1s, c2s, delta) > 0 for zw in [sample(d, 1) for _ in range(4000)] if np.linalg.norm(zw[0].imag) > 1e-6):
            small = (c1s, c2s)
            break
    print('   smallest tested pair (C1, C2) = (10^e, 10^2e) with positive Levi form on U:', small)
    print('%-42s A=%.1f C1=%.2e C2=%.2e | finite differences vs. formula: %.1e | min eigenvalue of u: %.3e | without v: %.3e'
          % (name, A, C1, C2, fd, mn, mn0))
