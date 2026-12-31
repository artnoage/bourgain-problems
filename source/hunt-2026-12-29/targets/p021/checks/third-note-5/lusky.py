# Evidence only (floating point).
# (1) lift: for g=(1+A)f: ||f||_psi versus ||g||_- = sup_{i>=0} 2^{-i/2}||S_i g||   (hand proof: ||g||_- <= 2||f||_psi, ||f||_psi <= 2||g||_-)
# (2) ||g||_- versus ||g||_{Hv} = sup_r v(r) sup|g(r.)|,  v(r)=(1+psi(1/(1-r)))^{-1/2}-type weights
# (3) Lusky's condition (B) for v(r)=(1-log(1-r))^{-1/2}: rho(t,s)<=b1 but rho(s,t) unbounded
import numpy as np, mpmath as mp
rng = np.random.default_rng(7)
D = 2**12; G = 2**15; n = np.arange(D)
def sup(c):
    a = np.zeros(G, complex); a[:D] = c
    return np.abs(np.fft.ifft(a)*G).max()
def tests():
    for t in range(40):
        c = np.zeros(D, complex); k = t % 5
        if k == 0: c[:] = (rng.normal(size=D)+1j*rng.normal(size=D))*(n+1.0)**(-rng.random()*1.5)
        elif k == 1: c[2**np.arange(0, 12)] = rng.normal(size=12)+1j*rng.normal(size=12)
        elif k == 2: N = int(rng.integers(1, D)); c[:N] = 1-np.arange(N)/N
        elif k == 3: c[1:] = 1.0/n[1:]*np.exp(2j*np.pi*rng.random()*n[1:])
        else: a = int(rng.integers(0, D//2)); L = int(rng.integers(1, D//2)); c[a:a+L] = np.exp(1j*np.pi*rng.random()*np.arange(L)**2/L)
        yield c
r = 1-np.exp(-np.linspace(0, 14, 300))
for name, psi, v in [('|n|^0.5', n**0.5, (1-r)**0.25), ('|n|', 1.0*n, (1-r)**0.5), ('|n|^2', 1.0*n**2, (1-r)), ('log(1+n^2)', np.log(1+1.0*n**2), (1-np.log(1-r))**-0.5)]:
    I = int(np.ceil(np.log2(psi.max()+2)))+4
    q1, q2 = [], []
    for g in tests():
        f = g/(1+psi)
        neg = max(2.0**(-i/2)*sup(g/(1+2.0**-i*psi)) for i in range(0, I))
        pos = max([sup(f)]+[2.0**(i/2)*sup(f*(2.0**-i*psi)/(1+2.0**-i*psi)) for i in range(1, I+6)])
        hv = max(v[a]*sup(g*r[a]**n) for a in range(len(r)))
        q1.append(neg/pos); q2.append(neg/hv)
    print('%-11s ||g||_-/||f||_psi in [%.3f, %.3f] (theory: [.5,2]);  ||g||_-/||g||_Hv in [%.3f, %.3f]' % (name, min(q1), max(q1), min(q2), max(q2)))
mp.mp.dps = 80
b = mp.mpf(1)/2
phi = lambda x: b*mp.log(1-mp.log(x))          # x = 1-e^t
dphi = lambda x: b*(1-x)/(x*(1-mp.log(x)))     # derivative in t
def rho(y, x):  # phi(t)-phi(s)-phi'(s)(t-s), t=log(1-y), s=log(1-x)
    return phi(y)-phi(x)-dphi(x)*(mp.log(1-y)-mp.log(1-x))
for e in (2, 4, 8, 16, 32):
    x = mp.mpf(10)**-e; y = x**2
    print('x=1e-%d, y=x^2: rho(t,s)=%s, rho(s,t)=%s, m=%s, n=%s' % (e, mp.nstr(rho(y, x), 6), mp.nstr(rho(x, y), 6), mp.nstr(dphi(x), 4), mp.nstr(dphi(y), 4)))
print('limit of rho(t,s): (1/2)log 2 =', mp.nstr(b*mp.log(2), 6))
