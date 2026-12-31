# Evidence only. f(z)=sum_{1<=l<=k} (1-l/(k+1)) (z^{Nl}-z^{-Nl})/l ; ratio ||R f||_psi/||f||_psi, ||f||_psi=sup_i ||D_i f||
import numpy as np, mpmath as mp, random
mp.mp.dps = 40
random.seed(5)
def vals(psi, N, k): return np.array([float(psi(N*l)) for l in range(1, k+1)])
def ratio(v, k):
    G = 16*k; G = 2**int(np.ceil(np.log2(G)))
    c = (1-np.arange(1, k+1)/(k+1))/np.arange(1, k+1)
    def sup(mult, both):
        a = np.zeros(G, complex); a[1:k+1] = c*mult
        if both: a[-k:] = -(c*mult)[::-1]
        return np.abs(np.fft.ifft(a)*G).max()
    one = np.ones(k); nf, nr = sup(one, True), sup(one, False)
    imax = int(np.ceil(np.log2(v.max()+2)))+6
    for i in range(1, imax+1):
        g = 2.0**(i/2)*(2.0**-i*v)/(1+2.0**-i*v)
        nf = max(nf, sup(g, True)); nr = max(nr, sup(g, False))
    return nr/nf
def pw(a): return lambda n: mp.mpf(n)**a
lg = lambda n: mp.log(1+mp.mpf(n)**2)
def cantor(w):
    def f(n):
        s = mp.mpf(0); J = n.bit_length()+45
        for l in range(1, J+1):
            r = n % (1 << l)
            if r: s += w(l)*(1-mp.cos(2*mp.pi*mp.mpf(r)/mp.mpf(1 << l)))
        return s
    return f
d = cantor(lambda l: mp.sqrt(mp.log(l+2))); c1 = cantor(lambda l: mp.mpf(1))
ks = [4, 16, 64, 256]
print('sup norm only (psi=0):', ['%.2f' % ratio(np.zeros(k), k) for k in ks], ' k=', ks)
for name, psi, Ns in [('|n|^0.5', pw(.5), [1, 2**20, 2**200]), ('|n|', pw(1), [1, 2**20, 2**200]), ('|n|^2', pw(2), [1, 2**20, 2**200]),
                      ('log(1+n^2)', lg, [1, 2**20, 2**200, 2**2000])]:
    for N in Ns:
        print('%-11s N=2^%-5d' % (name, N.bit_length()-1), ['%.2f' % ratio(vals(psi, N, k), k) for k in ks])
for name, psi in [('Thm S(d)', d), ('Prop 2.6', c1)]:
    for J in (20, 100, 400):
        N = random.getrandbits(J) | (1 << (J-1))
        print('%-11s random N, %4d bits' % (name, J), ['%.2f' % ratio(vals(psi, N, k), k) for k in ks[:3]])
