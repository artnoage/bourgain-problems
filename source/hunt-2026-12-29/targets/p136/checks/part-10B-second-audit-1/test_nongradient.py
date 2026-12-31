"""Theorem 1 does not assume that omega is a gradient (A need not be symmetric), so conservation of the
total energy is not available in general.  Test: w = (I1 + 5 I2, I2 - 5 I1), A = [[1,5],[-5,1]],
<Ah,h> = h1^2 + h2^2 (so (H2) holds), F = 2 Re(z1 z2), resonance (1,1) on the line 4 I1 = 6 I2.
Compare with the same w, but A replaced by [[1,5],[-5,-1]] with resonance (1,1): <A k,k> = 0, (H2') fails:
w = (I1 + 5 I2, -I2 - 5 I1): k.w = -4 I1 + 4 I2, resonance I1 = I2, growth expected."""
import numpy as np
def run(sig, eps, z1, z2, T, dt=0.025):
    def f(z1, z2):
        I1, I2 = abs(z1)**2, abs(z2)**2
        return (-1j*(I1+5*I2)*z1-1j*eps*np.conj(z2), -1j*(sig*I2-5*I1)*z2-1j*eps*np.conj(z1))
    n = int(np.ceil(T/dt)); dt = T/n
    I10, I20 = abs(z1)**2, abs(z2)**2; best = np.zeros(z1.shape)
    for _ in range(n):
        a = f(z1, z2); b = f(z1+dt/2*a[0], z2+dt/2*a[1]); c = f(z1+dt/2*b[0], z2+dt/2*b[1]); d = f(z1+dt*c[0], z2+dt*c[1])
        z1 = z1+dt/6*(a[0]+2*b[0]+2*c[0]+d[0]); z2 = z2+dt/6*(a[1]+2*b[1]+2*c[1]+d[1])
        best = np.maximum(best, abs(abs(z1)**2-I10)+abs(abs(z2)**2-I20))
    return best
ph = np.linspace(0, 2*np.pi, 24, endpoint=False); q = np.linspace(0.02, 0.35, 12); r = np.linspace(0, 0.35, 12)
Q, P = np.meshgrid(q, ph, indexing='ij'); R1, R2, P2 = np.meshgrid(r, r, ph, indexing='ij')
for sig, rat, name in ((1, np.sqrt(1.5), 'A=[[1,5],[-5,1]]  (H2) holds, omega not a gradient'), (-1, 1.0, 'A=[[1,5],[-5,-1]] (H2\') fails')):
    z1 = np.concatenate([(rat*Q*np.exp(1j*P)).ravel(), (R1*np.exp(1j*P2)).ravel()]); z2 = np.concatenate([Q.ravel()+0j, R2.ravel()+0j])
    print(name)
    for eps in (0.04, 0.01, 0.0025, 0.000625):
        b = run(sig, eps, z1.copy(), z2.copy(), 1/eps)
        print('   eps %.6f  sup |I(t)-I(0)|_1 = %.5f' % (eps, b.max()))
