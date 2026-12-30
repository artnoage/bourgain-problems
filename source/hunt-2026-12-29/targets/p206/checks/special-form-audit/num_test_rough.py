"""Rough random test of Proposition S1 (double precision, FFT), and tests of the side claims:
 A. rough (q,k) on the cross, random excursions into the four arms, overshooting b in [0,pi] on [c1,c2]
 B. Riemann sums on grids whose length is NOT divisible by 4 (no built-in cancellation)
 C. Theorem S for general d: f(x) = f_1(-d x)
 D. Proposition S1 without the free interval I: glue the sheets at c_2 (all four values are 1 there)
 E. symmetric double kink (q odd, k even): theta odd, winding number -2; and the parity obstruction for odd d
"""
import numpy as np
rng = np.random.default_rng(20261230)
gam = np.array([1., 0, -1, 0]); sig = np.array([0., 1, 0, -1]); dlt = np.array([1., -1, 1, -1])

def rough(t, H, nmin=3, nmax=14, seed=0):
    r = np.random.default_rng(seed)
    s = np.zeros_like(t)
    for j in range(nmin, nmax):
        s += 2.0**(-H*(j-nmin))*np.cos(2*np.pi*(2**j*t+r.random()))
    return s

def excursions_to_cross(r, amp, seed):
    """r: rough real function on a grid interval, vanishing at both ends; each excursion of r away from 0 goes to a random arm"""
    g = np.random.default_rng(seed)
    q = np.zeros_like(r); k = np.zeros_like(r)
    sgn = np.sign(r)
    a = np.minimum(np.abs(r)*amp, 0.999)
    start = 0; n = len(r)
    ch = np.flatnonzero(np.diff(sgn) != 0)+1
    idx = np.concatenate(([0], ch, [n]))
    for i0, i1 in zip(idx[:-1], idx[1:]):
        arm = g.integers(4)
        seg = a[i0:i1]
        if arm == 0: q[i0:i1] = seg
        elif arm == 1: q[i0:i1] = -seg
        elif arm == 2: k[i0:i1] = seg
        else: k[i0:i1] = -seg
    return q, k

def UV(q, k):
    """arrays shape (4,N)"""
    a = np.abs(q)
    s = 2*np.sqrt(np.clip(a*(1-a), 0, None))
    U = np.where(q > 0, s*sig[:, None], s*gam[:, None])
    V = q+(1-a)*dlt[:, None]
    z = (k != 0)
    U = np.where(z, k, U)
    V = np.where(z, np.sqrt(np.clip(1-k*k, 0, None))*dlt[:, None], V)
    return U, V

def build(N, H=0.4, seed=1, vI=0.05, c=(0.30, 0.37, 0.46, 0.52)):
    y = np.arange(N)/N                       # y in [0,1); y=1 is identified by (S.2)
    c0, c1, c2, c3 = c
    q = np.zeros(N); k = np.zeros(N)
    def pin(mask, seedr, target_end=None):
        t = y[mask]; a, b = t[0], t[-1]
        w = np.sqrt(np.clip((t-a)*(b-t), 0, None))/((b-a)/2)
        return rough(t, H, seed=seedr)*w
    m1 = (y >= vI) & (y <= c0)
    q[m1], k[m1] = excursions_to_cross(pin(m1, seed), 0.45, seed+10)
    # kink: rough b
    m = (y >= c0) & (y <= c1); t = (y[m]-c0)/(c1-c0)
    b = -(np.pi/2)*(1-t) + 0.4*rough(y[m], H, seed=seed+1)*np.sqrt(np.clip(t*(1-t), 0, None))
    b = np.clip(b, -np.pi/2, 0); q[m] = np.cos(b); k[m] = 0
    kink = (y >= c1) & (y <= c2); t = (y[kink]-c1)/(c2-c1)
    b2 = (np.pi/2)*t + 1.2*(1+0.5*rough(y[kink], H, seed=seed+2))*np.sqrt(np.clip(t*(1-t), 0, None))
    b2 = np.clip(b2, 0, np.pi); q[kink] = np.cos(b2); k[kink] = np.sin(b2)
    m = (y >= c2) & (y <= c3); q[m] = 0; k[m] = 1
    # from (0,1) back to (0,0), rough, then excursions
    m = (y >= c3) & (y <= 0.60); t = (y[m]-c3)/(0.60-c3)
    k[m] = np.clip(1-t+0.5*rough(y[m], H, seed=seed+3)*np.sqrt(np.clip(t*(1-t), 0, None)), 0, 1); q[m] = 0
    m = (y >= 0.60) & (y <= 1-vI)
    q[m], k[m] = excursions_to_cross(pin(m, seed+4), 0.45, seed+11)
    U, V = UV(q, k)
    U[:, kink] = k[kink]; V[:, kink] = q[kink]
    m = (y >= c2) & (y <= c3); U[:, m] = 1; V[:, m] = 0
    m = (y >= 1-vI); psi = np.pi*(y[m]-(1-vI))/vI
    U[:, m] = np.sin(psi)*(gam+sig)[:, None]; V[:, m] = np.cos(psi)*dlt[:, None]
    m = (y < vI); U[:, m] = 0; V[:, m] = dlt[:, None]
    return y, q, k, U, V, kink, (b2 if True else None)

def wind(f):
    d = np.angle(np.roll(f, -1)/f)
    return d.sum()/(2*np.pi), np.abs(d).max()

print('A. rough pairs')
for seed in range(6):
    N = 2**20
    y, q, k, U, V, kink, b2 = build(N, H=[0.6, 0.5, 0.45, 0.6, 0.5, 0.45][seed], seed=100*seed+1)
    assert np.all((np.abs(q*k) < 1e-15) | kink)
    f = (U+1j*V).reshape(-1)                 # x = (y+l)/4 : sheets one after the other
    u, v = f.real, f.imag
    w, big = wind(f)
    fu, fv = np.fft.fft(u)/len(u), np.fft.fft(v)/len(v)
    n = np.arange(len(u))
    off = np.abs(fu*fv)[n % 4 != 0].max()
    kj, qj = np.fft.fft(k)/N, np.fft.fft(q)/N
    print('  seed %d: max||f|-1| = %.1e  wind = %.12f  max|d arg| = %.3f  max_{4 !| n}|u^v^| = %.1e  max|u^(4j)-k^(j)| = %.1e  max|v^(4j)-q^(j)| = %.1e  range b2/pi = [%.2f,%.2f]'
          % (seed, np.abs(np.abs(f)-1).max(), w, big, off, np.abs(fu[::4]-kj).max(), np.abs(fv[::4]-qj).max(), b2.min()/np.pi, b2.max()/np.pi))

print('B. Riemann sums on odd grids (smooth pair): max over 1<=n<=40, 4 !| n of |u^(n) v^(n)|')
def smooth_uv(x):
    """smooth explicit pair; returns u,v at x in [0,1)"""
    x = np.asarray(x) % 1.0
    l = np.floor(4*x).astype(int); y = 4*x-l
    q = np.zeros_like(y); k = np.zeros_like(y)
    bump = lambda a, b: np.where((y > a) & (y < b), np.sin(np.pi*(y-a)/(b-a))**2, 0)
    q += np.sin(1.2*bump(.05, .12))**2 - np.sin(1.4*bump(.12, .2))**2 + np.sin(1.5*bump(.62, .72))**2
    k += -np.sin(np.pi/2*bump(.2, .29)) + 0.8*bump(.72, .82) - 0.3*bump(.82, .93)
    c0, c1, c2, c3 = .30, .37, .46, .52
    m = (y >= c0) & (y <= c1); t = (y-c0)/(c1-c0); q = np.where(m, np.cos(-(np.pi/2)*(1-t)), q)
    K = (y > c1) & (y < c2); t = (y-c1)/(c2-c1); b = np.pi/2*t+1.0*np.sin(np.pi*t)**2
    m2 = (y >= c2) & (y <= c3); k = np.where(m2, 1.0, k)
    m3 = (y > c3) & (y < .62); k = np.where(m3, np.cos(np.pi/2*(y-c3)/(.62-c3))**2, k)
    a = np.abs(q); s = 2*np.sqrt(np.clip(a*(1-a), 0, None))
    g, sg, d = gam[l], sig[l], dlt[l]
    U = np.where(q > 0, s*sg, s*g); V = q+(1-a)*d
    U = np.where(k != 0, k, U); V = np.where(k != 0, np.sqrt(np.clip(1-k*k, 0, None))*d, V)
    U = np.where(K, np.sin(b), U); V = np.where(K, np.cos(b), V)
    e = y >= .95; psi = np.pi*(y-.95)/.05
    U = np.where(e, np.sin(psi)*(g+sg), U); V = np.where(e, np.cos(psi)*d, V)
    return U, V
for M in (1001, 10001, 100003, 1000003, 4000037):
    x = np.arange(M)/M
    U, V = smooth_uv(x)
    fu = np.fft.fft(U)/M; fv = np.fft.fft(V)/M
    ns = np.array([n for n in range(1, 41) if n % 4])
    w, big = wind(U+1j*V)
    print('   M = %8d: %.3e   (even n=2 mod 4: |u^| <= %.2e, odd n: |v^| <= %.2e)  wind = %.10f'
          % (M, np.abs(fu*fv)[ns].max(), np.abs(fu[ns[ns % 4 == 2]]).max(), np.abs(fv[ns[ns % 2 == 1]]).max(), w))

print('C. f(x) = f_1(-d x)')
M = 2**20
for d in (-3, -2, -1, 1, 2, 5):
    x = np.arange(M)/M
    U, V = smooth_uv((-d*x) % 1.0)
    w, big = wind(U+1j*V)
    fu = np.fft.fft(U)/M; fv = np.fft.fft(V)/M
    U1, V1 = smooth_uv(x); f1u = np.fft.fft(U1)/M; f1v = np.fft.fft(V1)/M
    ns = np.arange(-60, 61)
    err = 0
    for n in ns:
        tu = f1u[(-n//d) % M] if n % d == 0 else 0
        tv = f1v[(-n//d) % M] if n % d == 0 else 0
        err = max(err, abs(fu[n % M]-tu), abs(fv[n % M]-tv))
    # signs of Remark 2
    F = fu+1j*fv; G = fu-1j*fv
    r2 = max(abs(G[n % M]+F[n % M]) for n in ns if (n-2*d) % (4*d) == 0)
    r3 = max(abs(G[n % M]-F[n % M]) for n in ns if n % d == 0 and (n//d) % 2 == 1)
    r4 = max([max(abs(F[n % M]), abs(G[n % M])) for n in ns if n % d != 0] or [0])
    print('   d = %2d: wind = %.8f, coefficient formula error %.1e, Remark 2: %.1e %.1e %.1e' % (d, w, err, r2, r3, r4))
