"""Audit A: cheap floating point test of the inequality of Lemma 4 (F=0) along solutions of NLS, p=6 (and 5).
Ratio = LHS / (sum_i M^{3/2}E^{1/2}(t_i) + int (M E/d + M^{3/2}E^{1/2}/d^2) dt), with tau=0, tau'=1/2.
Data: focusing chirped Gaussians, several colliding packets, random data, plane waves, clusters. Not a proof."""
import numpy as np
rng = np.random.default_rng(7)

def solve(v0, Lx, p, T, nt, d, x):
    N = len(x); k = 2*np.pi*np.fft.fftfreq(N, d=Lx/N); h = Lx/N; dt = T/nt
    lin = np.exp(-1j*k**2*dt/2)
    v = v0.astype(complex)
    inner = np.abs(x) <= d/2          # c^{[0]}
    outer = np.abs(x) <= d            # c^{[1/2]}
    Q = 0.0; R = 0.0; bd = 0.0; sup = 0.0
    def quant(v):
        vx = np.fft.ifft(1j*k*np.fft.fft(v)); a = np.abs(v)
        rx = 2*(np.conj(v)*vx).real
        q = h*np.sum((rx**2 + a**(p+3))[inner]); M = h*np.sum((a**2)[outer]); E = h*np.sum((np.abs(vx)**2+a**(p+1))[outer])
        return q, M, E, a[inner].max()
    q, M, E, s = quant(v); bd += M**1.5*E**0.5
    for n in range(nt):
        w = 0.5 if n == 0 else 1.0
        Q += w*q*dt; R += w*(M*E/d + M**1.5*E**0.5/d**2)*dt; sup = max(sup, s)
        v = np.fft.ifft(lin*np.fft.fft(v)); v = v*np.exp(-1j*dt*np.abs(v)**(p-1)); v = np.fft.ifft(lin*np.fft.fft(v))
        q, M, E, s = quant(v)
    Q += 0.5*q*dt; R += 0.5*(M*E/d + M**1.5*E**0.5/d**2)*dt; bd += M**1.5*E**0.5
    return Q, bd, R, sup

best = 0
N = 4096; Lx = 160.0; x = np.arange(N)*Lx/N - Lx/2
for p in (5.0, 6.0):
    worst = []
    # focusing chirps: width s, chirp b, amplitude A
    for d in (10.0, 30.0):
        for s in (2.0, 6.0):
            for foc in (0.5, 2.0, 5.0):
                for A in (0.2, 0.7, 1.3):
                    v0 = A*np.exp(-(x/s)**2/2 - 1j*x**2/(4*foc))
                    Q, bd, R, sup = solve(v0, Lx, p, 2*foc, 1500, d, x)
                    worst.append((Q/(bd+R), 'chirp', d, s, foc, A, sup, Q))
        # colliding packets
        for kk in (1.0, 3.0):
            for A in (0.3, 0.8):
                v0 = sum(A*np.exp(-((x-c)/2.0)**2/2 - 1j*kk*np.sign(c)*(x-c)) for c in (-12, -6, 6, 12))
                Q, bd, R, sup = solve(v0, Lx, p, 12/kk, 2000, d, x)
                worst.append((Q/(bd+R), 'collide', d, kk, A, sup, Q))
        # random band limited data
        for K in (1.0, 3.0):
            for A in (0.1, 0.4, 0.8):
                k = 2*np.pi*np.fft.fftfreq(N, d=Lx/N)
                f = np.fft.ifft((np.abs(k) < K)*(rng.normal(size=N)+1j*rng.normal(size=N))); f *= A/np.sqrt(np.mean(abs(f)**2))
                Q, bd, R, sup = solve(f, Lx, p, 20.0/K, 3000, d, x)
                worst.append((Q/(bd+R), 'random', d, K, A, sup, Q))
        # constants / plane waves
        for A in (0.3, 1.0):
            v0 = A*np.ones(N)
            Q, bd, R, sup = solve(v0, Lx, p, 50.0, 1000, d, x)
            worst.append((Q/(bd+R), 'const', d, A, sup, Q))
    worst.sort(key=lambda r: -r[0])
    print('p =', p, ' number of runs', len(worst))
    for w in worst[:6]: print('   ratio %.3f ' % w[0], w[1:])
