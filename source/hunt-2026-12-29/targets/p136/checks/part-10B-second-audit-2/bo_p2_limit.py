# Quantitative test of the structure of (P2) for Benjamin-Ono (extended precision, evidence only).
# u = u0 + h, u0 = three fixed low modes, h real with frequencies |n| in [N-W,N+W].  The second-order part in h of
#    dE(u)[d f(x,u)] / |h|^2_{H^m}
# should converge for N -> infinity to the Hermitian Toeplitz matrix ((m+1/2) c^(n-k)), c = (d/dx)[f_u(x,u0(x))], since only
#    <d^{m+1}(f_u h),d^m h> = (m+1/2) int c (d^m h)^2 + lower order   has 2m derivatives on h.
# All eigenvalues are compared.  Control: the imaginary part of the same pairing, 2 Im<D^m Pi v,D^m Pi u>, should behave like N*(f_u^(n-k)), i.e. be unbounded.
import numpy as np
LD, CD = np.longdouble, np.clongdouble
rng = np.random.default_rng(136); PI = LD('3.14159265358979323846264338327950288')
def run(m, low, N, W):
    G = int(2**np.ceil(np.log2(2*((m+4)*4+(3)*(N+W)+20)*1.0)))          # only terms up to second (third) order in h matter; h tiny
    G = max(G, 256); k = np.fft.fftfreq(G, 1/G).astype(LD); k = np.where(np.abs(k) == G//2, 0, k); pos = k >= 0
    x = 2*PI*np.arange(G).astype(LD)/G
    band = np.abs(k) <= G//2-8
    hat = lambda a: np.fft.fft(a.astype(CD), axis=-1)/G*band
    val = lambda c: np.fft.ifft(c, axis=-1)*G
    s, co, s2 = np.sin(x), np.cos(x), np.sin(2*x+1)
    f = lambda u: s+(LD('0.7')+co)*u+s2*u**2/2+u**3/3
    ns = np.arange(N-W, N+W+1)
    def F(Z):                                                            # Z: rows of coefficients for ns
        c = np.zeros((len(Z), G), CD); c[:, 1:4] = low; c[:, -1:-4:-1] = low.conj()
        c[:, ns] += Z; c[:, -ns] += Z.conj()
        u = val(c).real; vh = 1j*k*hat(f(u)); v = val(vh).real; P = lambda a: np.where(pos, hat(a), 0)
        L = lambda h: k*h-P(u*val(h))
        w = [np.where(pos, c, 0)]
        for _ in range(m): w.append(L(w[-1]))
        d = np.where(pos, vh, 0)
        for j in range(m): d = L(d)-P(v*val(w[j]))                       # d(w_{j+1}) = L d(w_j) - T_v w_j  (independent of the sum formula)
        p = (d*w[m].conj()).sum(-1); return np.stack([2*p.real, 2*p.imag])
    return F, ns
def run2(m, low, N, W):
    F, ns = run(m, low, N, W); D = len(ns); eps = LD(N)**(-m)       # |h|_{H^m}=O(1), so sup|h|=O(N^{-m}) and the terms of order >= 4 in h are negligible
    B = np.zeros((2*D, D), CD)
    for i in range(D): B[2*i, i] = eps; B[2*i+1, i] = 1j*eps
    f0 = F(np.zeros((1, D), CD))[:, 0]; fp, fm = F(B), F(-B); Q = np.zeros((2, 2*D, 2*D))
    for i in range(2*D):
        Q[:, i, :] = (((F(B[i]+B)+F(-B[i]-B))/2-(fp[:, [i]]+fm[:, [i]])/2-(fp+fm)/2+f0[:, None])/2/eps**2).astype(float)
    wt = np.repeat(2*sum(ns.astype(float)**(2*j) for j in range(m+1)), 2)
    return [np.linalg.eigvalsh((q+q.T)/2/np.sqrt(wt)[:, None]/np.sqrt(wt)[None, :]) for q in Q]
W = 8
for m in (3, 4, 5):
    low = (LD('0.6')*(rng.normal(size=3)+1j*rng.normal(size=3))/np.array([1, 4, 9])).astype(CD)
    xx = 2*np.pi*np.arange(1024)/1024; lo = low.astype(complex)
    u = 2*sum((lo[n-1]*np.exp(1j*n*xx)).real for n in (1, 2, 3)); ux = 2*sum((1j*n*lo[n-1]*np.exp(1j*n*xx)).real for n in (1, 2, 3))
    fu = 0.7+np.cos(xx)+np.sin(2*xx+1)*u+u**2; c = -np.sin(xx)+2*np.cos(2*xx+1)*u+(np.sin(2*xx+1)+2*u)*ux
    T = lambda a: np.array([[(np.fft.fft(a)/1024)[(i-j) % 1024] for j in range(2*W+1)] for i in range(2*W+1)])
    pr = np.repeat(np.linalg.eigvalsh((m+.5)*T(c)), 2); pi_ = np.sort(np.repeat(np.linalg.eigvalsh(T(fu)), 2))
    print('m=%d  predicted: largest |eigenvalue| = %.4f (sup of the symbol %.4f)' % (m, np.abs(pr).max(), (m+.5)*np.abs(c).max()))
    for N in (32, 64, 128, 256, 512):
        re, im = run2(m, low, N, W)
        print('   N=%5d  largest |eigenvalue| %.4f   max deviation of all %d eigenvalues from the prediction: %.4f (times N: %.1f)   control/N: %.4f, max deviation from the prediction (f_u^): %.4f'
              % (N, np.abs(re).max(), len(re), np.abs(re-pr).max(), N*np.abs(re-pr).max(), np.abs(im).max()/N, np.abs(im/N-pi_).max()), flush=True)
