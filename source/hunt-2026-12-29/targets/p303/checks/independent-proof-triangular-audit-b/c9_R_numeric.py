# R(C_*) numerically: (1) first-return amplitudes from the renewal equation for n up to NN (power series inversion, FFT Newton),
# (2) boundary integral for p(psi_a) with F = 2F1(1/3,2/3;1;Xi) on |w|=1 ; (3) direct evolution (double precision) up to 3000 steps.
import numpy as np, time
from mpmath import mp, mpf, mpc, quad, hyp2f1, pi, sin, cos, exp
NN = 2**17
y = np.zeros(NN+1); Y = np.zeros(NN+1); y[0]=Y[0]=1; y[1]=2/3; Y[1]=4/3
for n in range(2, NN+1):
    y[n] = (2/3*y[n-1]+(n-2)*y[n-2])/n; Y[n] = (4/3*Y[n-1]+(n-2)*Y[n-2])/n
sg = np.where(np.arange(NN+1)%2==0, 1.0, -1.0)
f = 0.5*sg*y*Y; f[0]=0; T = y*y; T[0]=0
def mul(a,b,n):
    L = 1
    while L < 2*n: L *= 2
    return np.fft.irfft(np.fft.rfft(a[:n],L)*np.fft.rfft(b[:n],L),L)[:n]
def inv(a, N):
    b = np.array([1/a[0]]); n = 1
    while n < N:
        n = min(2*n,N); bb = np.zeros(n); bb[:len(b)] = b
        c = -mul(a, bb, n); c[0] += 2; b = mul(bb, c, n)
    return b
N = NN
one = np.zeros(N); one[0] = 1
# psi_a: scalar
A = one-inv(one+f[:N], N)
pa = np.cumsum(A**2)
# symmetric block, basis e0, psi_s
s2 = np.sqrt(2)
m00, m01, m10, m11 = one+2/3*f[:N], s2*(f[:N]/3+T[:N]/2), s2*(f[:N]/3-T[:N]/2), one+f[:N]/3
det = mul(m00,m11,N)-mul(m01,m10,N); di = inv(det, N)
i00, i01, i10, i11 = mul(m11,di,N), -mul(m01,di,N), -mul(m10,di,N), mul(m00,di,N)
A00, A01, A10, A11 = one-i00, -i01, -i10, one-i11
for K in (60, 100, 1000, 10000, 100000, N-1):
    R = np.array([[np.sum(A00[:K+1]**2+A10[:K+1]**2), np.sum(A00[:K+1]*A01[:K+1]+A10[:K+1]*A11[:K+1])],[0, np.sum(A01[:K+1]**2+A11[:K+1]**2)]]); R[1,0]=R[0,1]
    ev = np.linalg.eigvalsh(R)
    print("returns n<=%6d: p(psi_a)=%.8f  p(e0)=%.8f p(psi_s)=%.8f  eigenvalues %.8f %.8f %.8f" % (K, pa[K], R[0,0], R[1,1], ev[0], pa[K], ev[1]))
# decay of the terms
for K in (1000, 10000, 100000):
    print("  n=%d: n^2 |a_{3n} psi_a|^2 = %.5g, n^2|a_{3n}e0|^2 = %.5g, n^2|a_{3n}psi_s|^2 = %.5g" % (K, K**2*A[K]**2, K**2*(A00[K]**2+A10[K]**2), K**2*(A01[K]**2+A11[K]**2)))
# (2)
mp.dps = 20
def F(phi):
    # w = e^{i phi}(1-0): Xi = -4w/(1-w)^2 = 1/sin^2(phi/2) ; side of the cut from |w|<1
    X = 1/sin(phi/2)**2
    w = exp(mpc(0,1)*phi)*(1-mpf(10)**-16); Xi = -4*w/(1-w)**2
    sgn = 1 if Xi.imag > 0 else -1
    z = mpc(X, sgn*mpf(10)**-25)
    return hyp2f1(mpf(1)/3, mpf(2)/3, 1, z)
g = lambda phi: 4/abs(1+F(phi))**2
val = quad(g, [mpf(10)**-12, 1e-6, 1e-3, 0.03, 0.3, 1, 2, 3, 3.1, 3.14, pi-mpf(10)**-6, pi-mpf(10)**-12])/pi-1
print("boundary integral p(psi_a) =", mp.nstr(val, 12))
