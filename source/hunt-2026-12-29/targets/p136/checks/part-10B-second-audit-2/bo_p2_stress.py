# Adversarial numerical test of (P2), (P3) and of (2.4), (2.5), (g) for Benjamin-Ono.  Double precision; evidence, not proof.
# Part A: for fixed low-frequency u0 the second-order part of  h -> dE(u0+h)[d f(x,u0+h)]  on the frequencies N/2<|n|<=N
#         is a quadratic form; its largest generalised eigenvalue with respect to |h|^2_{H^m} is computed for growing N.
#         Control: the imaginary part of the same pairing (in the text only the real part is bounded by A^2); it must grow like N.
# Part B: maximisation of all ratios over u with frequencies <= N, |u|_{H^2} <= M (random starts, wave packets, Nelder-Mead/L-BFGS).
import numpy as np, sys
from scipy.linalg import eigh
from scipy.optimize import minimize
rng = np.random.default_rng(136)

class Grid:
    def __init__(s, N, fac):
        s.G = int(2**np.ceil(np.log2(fac*N))); s.k = np.fft.fftfreq(s.G, 1/s.G); s.x = 2*np.pi*np.arange(s.G)/s.G
        s.pos = s.k >= 0
        s.k = np.where(np.abs(s.k) == s.G//2, 0, s.k)
def f(x, u): return np.sin(x)+(0.7+np.cos(x))*u+0.5*np.sin(2*x+1)*u**2+u**3/3
hat = lambda a: np.fft.fft(a, axis=-1)/a.shape[-1]
val = lambda c: np.fft.ifft(c, axis=-1)*c.shape[-1]
def Hn(g, c, m):
    k2 = g.k**2; w = sum(k2**j for j in range(m+1))
    return np.sqrt((w*np.abs(c)**2).sum(-1))
def pieces(g, c, m):
    """c: Fourier coefficients of real mean-zero u (rows). returns dict of all quantities of Prop. 2.6"""
    u = val(c).real; vh = 1j*g.k*hat(f(g.x, u)); v = val(vh).real
    P = lambda a: np.where(g.pos, hat(a), 0)
    L = lambda ch: g.k*ch-P(u*val(ch))
    w = [np.where(g.pos, c, 0)]
    for _ in range(m): w.append(L(w[-1]))
    y = np.where(g.pos, vh, 0); dw = y.copy()
    for _ in range(m): dw = L(dw)
    yy = dw.copy()
    s24 = []
    for i in range(m):
        h = P(v*val(w[m-1-i]))
        for _ in range(i): h = L(h)
        s24.append(np.sqrt((np.abs(h)**2).sum(-1))); dw = dw-h
    pair = (dw*w[m].conj()).sum(-1)
    r = w[m]-g.k**m*w[0]
    A = 1+Hn(g, c, m)
    gg = yy-g.k**m*np.where(g.pos, vh, 0)
    return dict(dE=2*pair.real, im=2*pair.imag, E=(np.abs(w[m])**2).sum(-1), A=A, s24=np.array(s24), r0=Hn(g, r, 0), r1=Hn(g, r, 1), g=Hn(g, gg, 0),
                lead=(np.abs(g.k**m*w[0])**2).sum(-1))
def coeffs(g, z):                          # z: complex coefficients for n=1..len
    c = np.zeros(z.shape[:-1]+(g.G,), complex); n = z.shape[-1]
    c[..., 1:n+1] = z; c[..., -1:-n-1:-1] = z.conj(); return c

if 'A' in sys.argv[1:] or len(sys.argv) == 1:
    print('Part A: largest generalised eigenvalue of the second-order part in h (frequencies N/2..N); control = imaginary part')
    for m in (3, 4):
        low = 1.2*(rng.normal(size=3)+1j*rng.normal(size=3))/np.array([1, 4, 9])
        for N in (8, 16, 32, 64, 128):
            g = Grid(N, 10); ns = np.arange(N//2, N+1); d = 2*len(ns)
            base = np.zeros(N, complex); base[:3] += low
            eps = 2e-3*float(N)**(-m)
            basis = np.zeros((d, N), complex)
            for i, n in enumerate(ns): basis[2*i, n-1] = eps; basis[2*i+1, n-1] = 1j*eps
            def F(Z):
                p = pieces(g, coeffs(g, base+Z), m); return np.stack([p['dE'], p['im']])
            f0 = F(np.zeros((1, N), complex))[:, 0]
            fp = F(basis); fm = F(-basis)
            Q = np.zeros((2, d, d))
            for i in range(d):
                pp = F(basis[i]+basis); mm = F(-basis[i]-basis)
                # even part removes the first-order terms
                Q[:, i, :] = ((pp+mm)/2-(fp[:, [i]]+fm[:, [i]])/2-(fp+fm)/2+f0[:, None])/2/eps**2
            W = np.zeros(d); w = sum(ns.astype(float)**(2*j) for j in range(m+1))*2
            W[0::2] = w; W[1::2] = w
            S = np.sqrt(W); out = []
            for q in Q:
                q = (q+q.T)/2/S[:, None]/S[None, :]; ev = np.linalg.eigvalsh(q); out.append(max(abs(ev[0]), abs(ev[-1])))
            print('  m=%d N=%4d   real part (= dE[df]): %9.4f    control, imaginary part: %10.3f  (/N: %.4f)' % (m, N, out[0], out[1], out[1]/N), flush=True)

if 'B' in sys.argv[1:] or len(sys.argv) == 1:
    print('Part B: maxima over |u|_{H^2} <= M')
    names = ['|dE|/A^2', '|r|/A^{(m-3)/(m-2)}', '|r|_{H1}/A', 'max_i (2.4)/A', '(g)/A', '|E^{1/2}-|D^mPu||/A^{(m-3)/(m-2)}', 'control |Im|/A^2']
    def ratios(g, c, m):
        p = pieces(g, c, m); A = p['A']; e = (m-3)/(m-2)
        return np.stack([np.abs(p['dE'])/A**2, p['r0']/A**e, p['r1']/A, p['s24'].max(0)/A, p['g']/A, np.abs(np.sqrt(p['E'])-np.sqrt(p['lead']))/A**e, np.abs(p['im'])/A**2])
    for m in (3, 4):
        for M in (2.0, 6.0):
            for N in (8, 16, 32, 64):
                g = Grid(N, 10); n = np.arange(1, N+1)
                def norm2(z): return np.sqrt(2*((1+n**2+n**4)*np.abs(z)**2).sum(-1))
                Z = []
                for t in range(3000):
                    z = np.zeros(N, complex); s = rng.uniform(0, 5)
                    z += (rng.normal(size=N)+1j*rng.normal(size=N))*n**(-s)*rng.integers(0, 2)
                    z[:3] += rng.uniform(0, 2)*(rng.normal(size=3)+1j*rng.normal(size=3))
                    c0 = rng.integers(max(1, N//2), N+1); wd = rng.uniform(0.5, 4)
                    z += rng.uniform(0, 1)*np.exp(-((n-c0)/wd)**2)*np.exp(1j*(rng.uniform(0, 6.3)*n+rng.uniform(0, 6.3)))*(rng.uniform(0, 30))/N**2
                    Z.append(z*M*rng.uniform(0.3, 1)/norm2(z))
                Z = np.array(Z); R = ratios(g, coeffs(g, Z), m)
                best = R.max(1); 
                # local maximisation of each of the first six ratios
                nopt = 2 if N <= 32 else 1
                for q in range(6):
                    for start in np.argsort(-R[q])[:nopt]:
                        sc = 1/np.sqrt(1+n**2+n**4)
                        def obj(p):
                            z = (p[:N]+1j*p[N:])*sc; nn = norm2(z)
                            if nn > M: z = z*M/nn
                            return z
                        def fun(p):
                            h = 1e-6; Pm = np.concatenate([p[None], p+h*np.eye(2*N), p-h*np.eye(2*N)])
                            Zz = np.array([obj(a) for a in Pm]); v = ratios(g, coeffs(g, Zz), m)[q]
                            return -v[0], -(v[1:2*N+1]-v[2*N+1:])/(2*h)
                        p0 = np.concatenate([(Z[start]/sc).real, (Z[start]/sc).imag])
                        res = minimize(fun, p0, jac=True, method='L-BFGS-B', options=dict(maxiter=60 if N <= 32 else 30))
                        best[q] = max(best[q], -res.fun)
                print('  m=%d M=%.0f N=%3d  ' % (m, M, N)+'  '.join('%s=%.3g' % (a, b) for a, b in zip(names, best)), flush=True)
