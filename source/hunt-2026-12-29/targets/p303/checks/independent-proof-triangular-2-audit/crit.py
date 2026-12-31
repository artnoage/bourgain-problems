"""Numerical attack on Proposition 4.3: all critical zeros of random coins.
Reduction used: critical zero <=> (kappa,s) with kappa^2+s_j^2=rho_j^2, e1(s)=sin(sigma+delta), e^{i sigma}=prod(kappa+i s_j)/prod rho_j.
Curve parametrisation: j0 = index of smallest rho: (kappa,s_j0)=rho_j0(cos t, sin t), other s_j = eps_j sqrt(rho_j^2-kappa^2)."""
import numpy as np
from itertools import product

def haar(rng):
    Z = (rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)))/np.sqrt(2)
    Q, R = np.linalg.qr(Z); return Q*(np.diag(R)/abs(np.diag(R)))

def coords(C):
    B = abs(C)**2; S = np.trace(B)
    x = np.diag(B)-S/3
    y = np.array([(S-1)/3, (B[0, 1]+B[1, 2]+B[2, 0]-1)/3, (B[0, 2]+B[1, 0]+B[2, 1]-1)/3])
    return x, y

def mu(v):
    """the unique mu(v) of Lemma 4.2, by bisection/closed form"""
    v = np.sort(np.asarray(v, float)); a, b, c = v
    if c-a < 1e-300: return 0.0
    lo, hi = -a, (c-4*a)/3+1e-18
    f = lambda m: np.sqrt(max(a+m, 0)/(b+m) if b+m > 0 else 1.0)+np.sqrt(max(a+m, 0)/(c+m))-1
    if b-a < 1e-15*(c-a): return -a
    for _ in range(200):
        mid = .5*(lo+hi)
        if f(mid) < 0: lo = mid
        else: hi = mid
    return .5*(lo+hi)
Phi = lambda x, y: 3*mu(x)+3*mu(y)

def data(C):
    rho = abs(np.diag(C)); gam = np.angle(np.diag(C)); phi = np.angle(np.linalg.det(C))
    return rho, gam, phi, phi-gam.sum()

def crit(C, n=6000):
    """returns array of rows (kappa, s0,s1,s2, g, e, e2, Omega=sigma+delta mod 2pi)"""
    rho, gam, phi, delta = data(C)
    j0 = int(np.argmin(rho)); oth = [j for j in range(3) if j != j0]
    out = []
    def FF(t, eps, full=False):
        k = rho[j0]*np.cos(t); s = [None]*3; s[j0] = rho[j0]*np.sin(t)
        for j, e in zip(oth, eps): s[j] = e*np.sqrt(rho[j]**2-k**2)
        pr = (k+1j*s[0])*(k+1j*s[1])*(k+1j*s[2])/rho.prod()
        w = pr*np.exp(1j*delta)
        F = s[0]+s[1]+s[2]-w.imag
        return (F, k, s, w) if full else F
    t = (np.arange(n+1)+0.123)*2*np.pi/n
    for eps in product((1, -1), repeat=2):
        F = FF(t, eps)
        idx = np.nonzero(F[:-1]*F[1:] < 0)[0]
        lo, hi = t[idx].copy(), t[idx+1].copy(); Fl = F[idx].copy()
        for _ in range(60):
            mid = .5*(lo+hi); Fm = FF(mid, eps); left = Fm*Fl <= 0
            hi = np.where(left, mid, hi); Fl = np.where(left, Fl, Fm); lo = np.where(left, lo, mid)
        tt = .5*(lo+hi)
        if len(tt):
            F_, k, s, w = FF(tt, eps, True)
            for i in range(len(tt)):
                S = [s[0][i], s[1][i], s[2][i]]
                out.append([k[i], *S, w[i].real, w[i].imag, S[0]*S[1]+S[1]*S[2]+S[2]*S[0], np.angle(w[i])])
        # local extrema of |F| that are close to zero without sign change (possible double roots)
        aF = abs(F); m = np.nonzero((aF[1:-1] < aF[:-2]) & (aF[1:-1] <= aF[2:]) & (F[:-2]*F[2:] > 0) & (aF[1:-1] < 1e-5))[0]
        for i in m: out.append([np.nan, t[i+1], *eps, F[i+1], 0, 0, 0])
    return np.array(out)

if __name__ == "__main__":
    import sys
    rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    worst = dict(id43=0., mingk=9., mine2=9., minsep=9., near=0, odd=0)
    cnt = {}; recs = []
    for it in range(N):
        C = haar(rng); x, y = coords(C); P = Phi(x, y)
        Z = crit(C)
        bad = np.isnan(Z[:, 0]); near = bad.sum(); Z = Z[~bad]
        eta = abs(C[0, 1])**2-abs(C[1, 0])**2
        k, g, e2 = Z[:, 0], Z[:, 4], Z[:, 6]
        r = (g-k)**2*((g-k)*(g+3*k)+4*e2)-eta**2
        worst['id43'] = max(worst['id43'], abs(r).max())
        worst['mingk'] = min(worst['mingk'], abs(g-k).min()); worst['mine2'] = min(worst['mine2'], abs(e2).min())
        # separation of the angles Omega
        om = np.sort(Z[:, 7]); gap = np.diff(np.append(om, om[0]+2*np.pi)).min() if len(om) > 1 else 9
        worst['minsep'] = min(worst['minsep'], gap); worst['near'] += near
        # signature: extrema/saddles and side of Phi=1
        key = (P > 1, len(Z), int((e2 > 0).sum()))
        cnt[key] = cnt.get(key, 0)+1
        recs.append((abs(P-1), abs(e2).min(), abs(g-k).min(), gap,
                     min(abs(x[0]-x[1]), abs(x[1]-x[2]), abs(x[0]-x[2])), min(abs(y[0]-y[1]), abs(y[1]-y[2]), abs(y[0]-y[2]))))
    print("N =", N, worst)
    print("(Phi>1, number of (kappa,s) solutions [each critical zero mod the 2pi/3 shift counted twice], number with e2>0): count")
    for kk in sorted(cnt): print("  ", kk, cnt[kk])
    recs = np.array(recs); np.save("recs.npy", recs)
    for name, col in (("|e2|", 1), ("|g-kappa|", 2), ("angle gap", 3)):
        i = np.argsort(recs[:, col])[:6]
        print("smallest", name); 
        for r in recs[i]: print("    |Phi-1|=%.2e  e2=%.2e  g-k=%.2e  gap=%.2e  dx=%.2e dy=%.2e" % tuple(r))
