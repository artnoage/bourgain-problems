"""End-to-end check of Lemma 1.1 on the circle (floating point, FFT grid).  k = 2, explicit finite Blaschke products
   theta = z (p + z^m)/(1 + z^m conj p),  p = G_omega/z,  m > deg p,
for the operators  S f = (f(z)+f(-z))/2,  S f = h f,  S = id,  S f = sum_n f(z_n) F_n (range isomorphic to l^infty).
Prints the 2k x 2k matrix (S theta^j, theta^l) statistics and the norm of b on random g.
"""
import numpy as np, sys
rng = np.random.default_rng(7)
k = 2

def fejer_arc_coeffs(d, L):
    n = np.arange(-d, d+1)
    c = np.where(n == 0, 1.0/L, np.sin(np.pi*n/L)/(np.pi*np.where(n == 0, 1, n)))   # arc centred at 0, measure 1/L
    return n, c*(1-np.abs(n)/(d+1))

def setup(L, dL, R, N):
    d = dL*L
    n, c = fejer_arc_coeffs(d, L)
    sp = np.zeros(N, dtype=complex); sp[n % N] = c
    g0 = np.fft.ifft(sp).real*N                       # F_d 1_{I_0} on the grid, arc centred at 0
    Phi = (d+1)*np.array([2**a*3**b for a in range(R) for b in range(R)])
    return d, g0, Phi

def sample(L, d, g0, Phi, N, m_extra=17):
    Q = 4*k+1
    al = np.exp(2j*np.pi*rng.integers(Q, size=L)/Q); ns = rng.choice(Phi, size=L)
    t = np.arange(N)
    G = np.zeros(N, dtype=complex); step = N//L
    for s in range(L):
        ph = np.exp(2j*np.pi*((t*int(ns[s])) % N)/N)
        G += al[s]*np.roll(g0, s*step)*ph
    z = np.exp(2j*np.pi*t/N)
    p = G/z
    m = int(max(ns))+d+m_extra
    w = np.exp(2j*np.pi*((t*m) % N)/N)
    th = z*(p+w)/(1+w*np.conj(p))
    return z, G, th

def P_plus_coeffs(f):
    return np.fft.fft(f)/len(f)

def interp_functions(Nmax_levels):
    """radial sequence z_n = 1-2^{-n}, n = 1..levels; P. Jones' formula for F_n (used only through boundary values)"""
    r = 1-0.5**np.arange(1, Nmax_levels+1)
    return r

def jones(z, r, idx):
    one = 1-r**2
    B = np.ones_like(z); B0 = 1.0
    for i, a in enumerate(r):
        if i == idx: continue
        B = B*(a-z)/(1-a*z); B0 = B0*(a-r[idx])/(1-a*r[idx])
    A = np.zeros_like(z); A0 = 0.0
    for i, a in enumerate(r):
        if i >= idx:
            A = A+one[i]*(1+a*z)/(1-a*z); A0 = A0+one[i]*(1+a*r[idx])/(1-a*r[idx])
    delta = 0.02
    c = 1/(2*np.log(2/delta))
    return (B/B0)*(one[idx]/(1-r[idx]*z))**2*np.exp(-c*(A-A0))

def main(L, dL, R, logN, trials):
    N = 2**logN
    d, g0, Phi = setup(L, dL, R, N)
    t = np.arange(N); z = np.exp(2j*np.pi*t/N)
    h = np.exp(-1.0/(1.05-z)*0.3)*(0.5+0.5*z)        # some H^infty function, sup norm <= 1 checked below
    h = h/np.abs(h).max(); h0 = h.mean()
    r = interp_functions(14)
    Fs = [jones(z, r, i) for i in range(len(r))]
    M_int = np.max(sum(np.abs(F) for F in Fs))
    v = np.array([1.0]*(k+1)+[2-l/k for l in range(k+1, 2*k+1)])
    res = {'id': [], 'even': [], 'mult': [], 'interp': []}
    nb = []; dist = []
    for tr in range(trials):
        zz, G, th = sample(L, d, g0, Phi, N)
        dist.append((np.sqrt(np.mean(np.abs(th-G)**2)), np.sqrt(max(0, 1-np.mean(np.abs(G)**2))), np.abs(np.abs(th)-1).max(), abs(th.mean())))
        pw = [th**j for j in range(1, 2*k+1)]
        for name in res:
            Mat = np.zeros((2*k, 2*k), dtype=complex)
            for j in range(2*k):
                if name == 'id': S = pw[j]
                elif name == 'even': S = 0.5*(pw[j]+np.roll(pw[j], N//2))
                elif name == 'mult': S = h*pw[j]
                else:
                    S = np.zeros(N, dtype=complex)
                    for i, a in enumerate(r):
                        val = np.mean(pw[j]*(1-a*a)/np.abs(z-a)**2)      # value at z_n = a (Poisson)
                        S = S+val*Fs[i]
                for l in range(2*k):
                    Mat[j, l] = np.mean(S*np.conj(pw[l]))
            res[name].append(Mat)
        # norm of b on a random unimodular-ish H^infty function: g = theta^2 * (another sample) etc.
        z2, G2, th2 = sample(L, d, g0, Phi, N)
        for g in (th, th2, 0.5*(th+th2), th**3, h):
            coef = np.array([np.mean(g*np.conj(pw[l])) for l in range(2*k)])
            u = np.exp(2j*np.pi*np.arange(256)/256)
            bg = sum(v[l]*coef[l-1]*u**l for l in range(1, 2*k+1))
            nb.append(np.abs(bg).max()/np.abs(g).max())
    print('L=%d d=%d deg_max=%d N=2^%d trials=%d  M_interp=%.2f h(0)=%.4f' % (L, d, Phi.max()+d, logN, trials, M_int, abs(h0)))
    dist = np.array(dist)
    print('  mean ||theta-G||_2 = %.4f, sqrt(1-||G||^2) = %.4f, max ||theta|-1| = %.1e, max |theta(0)| (grid mean) = %.1e' % (dist[:, 0].mean(), dist[:, 1].mean(), dist[:, 2].max(), dist[:, 3].max()))
    for name, lst in res.items():
        A = np.array(lst)
        c = A[:, 0, 0].mean()
        dev = np.abs(A-c*np.eye(2*k)[None])
        print('  %-6s c(S) = %.4f%+.4fi ; mean |(S theta^j,theta^l)-delta c|: max over j,l %.4f (diag %.4f)' % (name, c.real, c.imag, dev.mean(0).max(), np.diag(dev.mean(0)).max()))
    print('  max ||b g||/||g|| over samples = %.3f (bound 4)' % max(nb))
    sys.stdout.flush()

main(8, 24, 3, 20, 12)
main(16, 24, 3, 21, 10)
main(32, 24, 3, 22, 8)
main(64, 24, 3, 23, 5)
