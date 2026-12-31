# (A) Remark at the end of Section 11: the two sums in (10.1) for nu = kappa*V_{s2} - kappa*V_{s1-1}, N_L = 30, kappa = pi_0 - pi_1 (norm 0.2895)
# (B) Proposition 14: the operators a, b for a purely atomic row (kappa on T_30, rotated by a generic angle), error of ba - kappa*iota_K
import numpy as np
N_L = 30; idx = np.arange(N_L); ps = sum((idx % p != 0).astype(float) for p in (2,3,5))
kc = 1/(1+ps)-1/(1+2*ps); mass = np.fft.ifft(kc).real; kn = np.abs(mass).sum()
def fejer_int(M, a, b, cnt=200001):      # integral dm of V-type kernels is done by fine quadrature
    t = np.linspace(a, b, cnt); return t
def F(M, t):
    s = np.sin(t/2); out = np.where(np.abs(s) < 1e-15, float(M), (np.sin(M*t/2)/np.where(np.abs(s)<1e-15,1,s))**2/M); return out
def V(s, t): return 2*F(2**(s+1), t)-F(2**s, t)
for k, s1, s2 in ((1,5,17),(2,5,21),(3,5,24)):
    assert 2**(s2-s1) >= 2**12*k**4 and 2**s1 >= N_L
    N = 2**(s1+6)*k**2; rho = k/N; r0 = 1/(k*N)
    # values nu at the points y*e^{it}, |t| <= rho, by the T_30-convolution
    n_pts = 400001; t = np.linspace(-rho, rho, n_pts); w = np.full(n_pts, t[1]-t[0]); w[0] = w[-1] = w[0]/2; w = w/(2*np.pi)
    Vs2 = np.array([V(s2, t+2*np.pi*p/N_L) for p in range(N_L)]); Vs1 = np.array([V(s1-1, t+2*np.pi*p/N_L) for p in range(N_L)])
    first = second = 0
    for y in range(N_L):
        dens = sum(mass[x]*(Vs2[(y-x) % N_L]-Vs1[(y-x) % N_L]) for x in range(N_L))
        inner = np.abs(t) <= r0
        first += abs((dens*w)[inner].sum()); second += (np.abs(dens)*w)[~inner].sum()
    print("(A) k=%d: first sum %.4f >= ||kappa||(1-3/(16k)) = %.4f ; second sum %.4f <= ||kappa||/(8k) = %.4f ; 1/k = %.3f" % (k, first, kn*(1-3/(16*k)), second, kn/(8*k), 1/k))

rng = np.random.default_rng(1); th = 0.7123
for K in (1, 3):
    for k in (20, 80, 320, 1280):
        N = 30*k+7; M = -(-N//2); SZ = 1
        while SZ < 8*N*(K+1): SZ *= 2
        tt = 2*np.pi*np.arange(SZ)/SZ
        ys = 2*np.pi*idx/N_L+th                                  # atoms y = e^{i ys}, masses mass
        d = lambda a: np.abs((a+np.pi) % (2*np.pi)-np.pi)
        phi = lambda x: np.clip(2-4*x, 0, 1)                      # 1 on [0,1/4], 0 on [1/2,inf)
        assert 2*k/N < 2*np.pi/N_L
        G0 = np.zeros(SZ, complex); c0 = np.zeros(SZ, complex)
        for y, mu in zip(ys, mass):
            D = d(tt+y); G0 += np.sign(mu)*phi(N*D/k); c0 += np.exp(1j*N*y)*phi(N*D/(2*k))
        fr = np.fft.fftfreq(SZ, 1/SZ); FM = np.maximum(0, 1-np.abs(fr)/M)
        G = np.fft.ifft(np.fft.fft(G0)*FM); c = np.fft.ifft(np.fft.fft(c0)*FM)
        assert np.abs(G).max() <= 1+1e-12 and np.abs(c).max() <= 1+1e-12
        kap = np.abs(mass).sum(); FN = np.maximum(0, 1-np.abs(fr)/N); err = np.zeros((K, K+3), complex)
        minfreq = 0
        for l in range(1, K+1):
            fh = np.fft.fft(np.exp(1j*l*N*tt)*c**l*G)/SZ
            minfreq = max(minfreq, np.abs(fh[fr < 0]).max())
            hh = fh*sum(mu*np.exp(-1j*fr*y) for y, mu in zip(ys, mass))     # coefficients of kappa * f
            for q in range(0, K+3):                                          # q-th coefficient of b: sum_r F_N^(r) h^(qN-r)
                rr = np.arange(-N+1, N); err[l-1, q] = (np.maximum(0,1-np.abs(rr)/N)*hh[(q*N-rr) % SZ]).sum()-(kap if q == l else 0)
        print("(B) K=%d k=%5d N=%6d: negative frequencies of f_j %.1e ; sum_l,q |ba-kappa iota| coefficients %.4f ; times k^{1/2}/K: %.3f" % (K, k, N, minfreq, np.abs(err).sum(1).max(), np.abs(err).sum(1).max()*k**.5/K))
