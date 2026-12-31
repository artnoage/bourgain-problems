# Lemma 5.4 in the simplest case X = A = H^oo, e = 1, q = m_1 = 1, mu = z m, lambda = z^{-1} m, F = z, tau = z m:
# coefficient of x^l in b(a(z^j)) / v_l  =  int h_w^j conj(h_w)^l z P_w dm.
import numpy as np
M=2**16; z=np.exp(2j*np.pi*np.arange(M)/M)
for w in (0.9*np.exp(1j),0.99*np.exp(1j),0.999*np.exp(1j)):
    h=(z-w)/(1-np.conj(w)*z); P=(1-abs(w)**2)/abs(1-np.conj(w)*z)**2
    e=0; off=0
    for j in range(5):
        for l in range(9):
            c=np.mean(h**j*np.conj(h)**l*z*P)
            ex=w if j==l else (0 if j>l else np.conj((-w)**(l-j)*(abs(w)**2-1)/w))
            e=max(e,abs(c-ex)); off=max(off,abs(c-(w if j==l else 0)))
    print('|w|=%.3f  max error of the closed formula %.1e,  max |coefficient - w delta_jl| %.2e'%(abs(w),e,off))
