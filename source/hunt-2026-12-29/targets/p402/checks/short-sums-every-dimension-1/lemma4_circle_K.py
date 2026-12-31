"""Lemmas 3 and 4 for polynomials whose zero set carries much mass: GA (d=2), K={|x|=R0} contains the limit set of the subgroup of the four outer inversions.
F_h(v) = (|x0+h v|^2-R0^2)/h normalised, x0 in K n Lambda, P = R F_h^J.  Expected: small values and decay governed by the mass of K^{(rho)} ~ rho^{delta-s4}, delta-s4=0.3252."""
import numpy as np, time
from group2 import Refl, GA
from lemma34 import chi
G = GA; R0 = (2*1.2**2-1)**0.5; rng = np.random.default_rng(8); al = 0.32515
G4 = Refl([1.2+1.2j, -1.2+1.2j, -1.2-1.2j, 1.2-1.2j], [1.0]*4)
def F(v, x0, h): return (2*(np.conj(x0)*v).real+h*abs(v)**2)/max(2*abs(x0.real), 2*abs(x0.imag), h)

def cells_for(x0, h, R, J):
    def tau(z, D):
        a = np.minimum(abs(F((z-x0)/h, x0, h))+2*D/h, 4); return h*np.minimum(0.1, 1.5/np.maximum(R*J*a**(J-1)*2, 1e-9))
    return G.cells(tau, keep=lambda z, D: abs(z-x0) < 2*h+D)

t0 = time.time(); eps = 2.0**-np.arange(1, 12, 2); Rs = [10., 100., 1000., 5000., 20000.]
for h in (1.0, 0.1, 0.01):
    X0 = [G4.limit_point(rng) for _ in range(2)]; M = 0
    for x0 in X0:
        assert abs(abs(x0)-R0) < 1e-9; C = G.cells(2e-4*h, keep=lambda z, D: abs(z-x0) < 2*h+D); y, w = G.quad(C); v = (y-x0)/h; f = abs(F(v, x0, h)); M = np.maximum(M, [(w*((f <= e) & (abs(v) <= 2))).sum()/h**G.delta for e in eps])
    print('h=%-5g Lemma 3, mu{|F|<=eps}/h^delta, eps=2^-1,2^-3,..,2^-11: ' % h, ' '.join('%.4f' % m for m in M), ' slope of the last 4: %.3f (delta-s4=%.3f)' % (np.polyfit(np.log(eps[-4:]), np.log(M[-4:]), 1)[0], al))
    for J in (1, 2, 4):
        r = []
        for R in Rs:
            if R > 3e4: break
            best = 0
            for x0 in X0:
                C = cells_for(x0, h, R, J); tot = 0
                for i in range(0, len(C[0]), 20000):
                    y, w = G.quad(tuple(q[i:i+20000] for q in C)); v = (y-x0)/h; tot = tot+(w*chi(v)*np.exp(1j*R*F(v, x0, h)**J)).sum()
                best = max(best, abs(tot)/h**G.delta)
            r.append(best)
        k = min(4, len(r)); print('   Lemma 4, J=%d, R=10,100,1000,5000,20000: ' % J, ' '.join('%.4f' % a for a in r), '  slope over the last %d: %.3f ; -(delta-s4)/J=%.3f  time %.0f' % (k, np.polyfit(np.log(Rs[len(r)-k:len(r)]), np.log(r[-k:]), 1)[0], -al/J, time.time()-t0), flush=True)
