# Test of Step 3 of the second derivation for an atom phi(zeta) which is NOT given by an inner function:
# T = conditional expectation E(.|u), u a Blaschke product of degree 3, u(0)=0; mu_zeta = sum over the 3 preimages, weights 1/|u'|.
# phi(zeta) = next preimage (counterclockwise).  Claim: for g in the ball of H^infty, |int g phi^{n i} d sigma| is small for i>=1 (not for i<0).
import numpy as np
a, b = 0.5+0.2j, -0.3+0.4j
def A(t):          # continuous increasing argument of u(e^{it})
    s = t.copy()
    for c in (a, b):
        z = np.exp(1j*t)
        s += t + 2*np.angle(1-c*np.conj(z))            # arg of (z-c)/(1-conj(c) z) = t + 2 arg(1-c conj z)
    return s
def dA(t):
    z = np.exp(1j*t)
    return 1+sum((1-abs(c)**2)/abs(z-c)**2 for c in (a,b))
M = 2**19
t = 2*np.pi*np.arange(M)/M
# solve A(s) = A(t)+2 pi
s = t+2*np.pi/3
for _ in range(80):
    step = (A(s)-A(t)-2*np.pi)/dA(s)
    s -= np.clip(step, -0.3, 0.3)
print("residual", np.max(abs(A(s)-A(t)-2*np.pi)), " phi increasing:", np.all(np.diff(s) > 0))
phi = np.exp(1j*s); z = np.exp(1j*t)
u = lambda x: x*(x-a)/(1-np.conj(a)*x)*(x-b)/(1-np.conj(b)*x)
print("u(phi)=u:", np.max(abs(u(phi)-u(z))))
# is phi the boundary function of an H^infty function?  mass of negative Fourier coefficients:
fc = np.fft.fft(phi)/M
neg = np.sqrt(np.sum(abs(fc[M//2:])**2)); print("L2 norm of the negative part of phi: %.4f (so phi is not inner)" % neg)
th0 = 2.0
for d, n in [(1e-2, 400), (1e-3, 4000), (3e-4, 14000)]:
    w = (1-d)*np.exp(1j*th0)
    P = (1-abs(w)**2)/abs(1-np.conj(w)*z)**2/M
    O = abs(np.angle(z*np.exp(-1j*th0))) < 30*d
    sig = P*O
    for i in (1, 2, -1, -2):
        # sup over g=z^m, m=0..M/2, of |int z^m phi^{ni} dsigma| ; frequencies by FFT
        F = np.fft.ifft(sig*phi**(n*i))*M                 # F[m] = sum_j sig phi^{ni} e^{2 pi i j m/M} = int z^m phi^{ni} dsigma
        val = np.max(abs(F[:M//2]))
        print(f"1-|w|={d:g} n={n} i={i:+d}:  max_m |int z^m phi^(n i) dsigma| = {val:.4f}   (sigma(T)={sig.sum():.4f})")
