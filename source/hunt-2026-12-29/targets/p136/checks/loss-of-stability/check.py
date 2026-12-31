"""Log-scale check of the 'for small eps' inequalities, and random tests of the algebraic lemmas.
Not part of the proof. Quantities are represented by natural logarithms."""
import numpy as np
from math import log, sqrt, factorial, inf
from fractions import Fraction as Fr

def lsum(*a): return float(np.logaddexp.reduce(a))

def check(l, s, R, lam1, a1, version):
    L = l*l; lm = l; d = 60*l; D = 2*d; r = R/4; Om = abs(lam1)+a1*R*R+1
    lmu = -lm/4; llam = 2*L if version == 1 else (2*s+4)*lm
    ltau = log(8)-lmu-llam
    N = 2 if version == 1 else 4
    lN = 2*s*(log(N)+lm)
    lP = -lN-log(D)-D*log(L)
    lT = lsum(ltau, log(4*R*sqrt(D))+L-lP-lmu)
    le = -L
    out = {}
    out['T<=eps^-9/8'] = lT-9*L/8
    out['T/tau<=eps^-4'] = lT-ltau-4*L
    out['3.2a'] = lT-ltau+d*(log(2)+lmu)+3*L
    out['3.2b'] = lT-ltau+(D-1)*(log(2)+lmu)+10*L
    # (3.3): log log of the exponential against the prefactor
    pre = log(4)+lsum(0, log(8)+llam+lT-lmu)
    out['3.3'] = log(pre)-(lm+2*lmu-log(128))
    if version == 1:
        C1 = 3*R*Om/r**2
        out['J box'] = log(4*C1)+le+ltau+lT-(-L/2-log(8))
        out['phi box'] = log(2*C1)+le+ltau+lsum(0, log(2*r*r)+lT)+lT-(-L/2-log(8))
        out['3sqrt(eps)<=mu'] = log(3)-L/2-lmu
        out['(1+3 sqrt eps)^D'] = log(3*D)-L/2-log(0.5)
        out['eps^10<=Om tau'] = -10*L-log(Om)-ltau
        out['f err'] = lsum(2*log(Om)+2*ltau, -10*L)-(log(D)-L/2)
        out['gamma/100'] = log(28)+1.5*log(D)-L/2-lmu+log(100)
        out['c: alpha'] = lsum(log(4*a1*R)+le+ltau, log(16/R)+le)-log(0.5)
    else:
        k = 12*l; lw = (2*s+2)*lm; lb = log(24*Om*sqrt(k))-lw; beta = r/sqrt(k)
        C3 = 100*(1+R+Om+a1*R*R+Om/R); C2 = 3*C3/r**2
        leta = log(C2)+2*(le+lP)+log(D)+lN+2*ltau
        out['k om tau<=1/m'] = log(k)+lw+ltau+lm
        out['k b*<=1'] = log(k)+lb
        out['sqrt k (4m)^2s b*<=1'] = 0.5*log(k)+lN+lb
        out['(4m)^2s b*<=1/m'] = lN+lb+lm
        out['2R/m<=beta/4'] = log(2*R)-lm-log(beta/4)
        out['J box'] = log(4)+leta+lT+log(8)+lm
        out['phi box'] = log(2)+leta+lsum(0, log(2*r*r)+lT)+lT+log(8)+lm
        out['3/m<=mu'] = log(3)-lm-lmu
        out['3D/m'] = log(3*D)-lm-log(0.5)
        out['eps^10<=Om tau'] = -10*L-log(Om)-ltau
        out['eps^10 R<=eps P tau^2'] = -10*L+log(2*R)-(le+lP+2*ltau)
        out['f_i remainder'] = log(R*Om)+ltau-2*k*lm-(le+lP+2*ltau)
        out['interp sum'] = log(360*Om)+2.5*log(k)-lm
        out['f err'] = lsum(2*log(Om)+2*ltau, -10*L)-(log(D)-lm)
        out['gamma/100'] = log(28)+1.5*log(D)-0.75*lm+log(100)
        out['16 beta^2<=k om'] = log(16*beta**2)-log(k)-lw
        out['chi: 4 k e'] = log(4*k*R*R)-lw-log(0.3)
        out['T>=1'] = -lT
    bad = {q: v for q, v in out.items() if v > 0}
    return bad, max(out.values())

for version in (1, 2):
    for (s, R, lam1, a1) in ((1, 1, 0, 1), (0.1, 5, 3, 1), (3, 0.2, -2, 0.5), (6, 10, 1, 1)):
        for l in (2.5e4, 1e5, 1e6):
            print(version, s, R, l, check(l, s, R, lam1, a1, version))

rng = np.random.default_rng(1)
worst = 0
for _ in range(300):
    n, M, d = rng.integers(2, 6), rng.integers(1, 12), rng.integers(1, 5)
    c = rng.normal(size=(M, n))+1j*rng.normal(size=(M, n)); u = rng.normal(size=n)+1j*rng.normal(size=n)
    G = (np.abs(c.conj()@c.T)**d).sum(axis=1).max()
    worst = max(worst, (np.abs(c.conj()@u)**(2*d)).sum()/(G*np.linalg.norm(u)**(2*d)))
print("Lemma 2, largest ratio lhs/rhs:", worst)
for k in range(1, 9):
    for p in range(1, k+1):
        prod = Fr(1)
        for q in range(1, k+1):
            if q != p: prod *= Fr(q*q, abs(q*q-p*p))
        assert prod == Fr(2*factorial(k)**2, factorial(k-p)*factorial(k+p)) and prod <= 2
    w0 = Fr(3, 7); w = [Fr(5*p) + Fr(1, 9+p) for p in range(1, k+1)]
    chi = []
    for p in range(k):
        x = Fr(-1)
        for q in range(k):
            if q != p: x *= (w[q]**2-w0**2)/(w[q]**2-w[p]**2)
        chi.append(x)
    assert all(w0**(2*l)+sum(c*x**(2*l) for c, x in zip(chi, w)) == 0 for l in range(k))
print("product formula and interpolation identity: exact check passed")
