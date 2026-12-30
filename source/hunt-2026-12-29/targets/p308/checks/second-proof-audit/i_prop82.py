"""Faithful one-ring-variable test of Prop. 8.2 (and 7.1): cluster of 4 sites, phi restricted to cal W (Z_sigma(c) >= a_1/2, e-lines with |L cap W| >= h_1),
fine averaging along e-lines.  Closed formulas for a rank one environment Xi(v) = B B^T/(v-s), s = exterior pole (Im s >= 0), B real, B_e = 0:
  q = -i sigma - rho p0/(1-rho b),  rho = 1/(v-s),  p0 = (B.phi)^2,  b = B^T (0 + M_{F'F'}^{-1}) B,   T ~ sigma |rho (B.phi)/(1-rho b)|^2/|q|^2.
(For one ring variable T is the same for every source up to a constant factor.)
Root set A = [V00-1, V00+1] minus gaps at all dyadic distances from V00, relative gap length  frac(k) = f0 2^{-k g}.
Exterior optimised by random search + Nelder-Mead for r2 = E[|mu| T]/E T."""
import numpy as np, sys
NOREST = len(sys.argv) > 4 and sys.argv[4] == 'all'      # 'all': no restriction to cal W (then the hypothesis of Lemma 8.1 fails)
from scipy.optimize import minimize
C = 4; phi0 = np.array([1, .7, -.6, .45])
Zs = np.array([[0.3, -1, .25, -.4], [-1, 0, -1, 0], [.25, -1, -.2, .5], [-.4, 0, .5, .1]])
v2 = 0.; w = 1/64; h = 1/4

def gapset(frac, rng, levels):
    g = []
    for k in range(levels):
        for s in (-1, 1):
            f = frac(k); u = rng.uniform(0, 1-f); d = 2.0**-k
            a, b = sorted((s*d*(.5+.5*u), s*d*(.5+.5*(u+f)))); g.append((a, b))
    return np.array(sorted(g))

def intervals(g):
    iv = []; cur = -1.
    for lo, hi in g:
        if lo > cur: iv.append((cur, lo))
        cur = max(cur, hi)
    if cur < 1: iv.append((cur, 1.))
    return np.array(iv)

def calA(z, iv):                       # argument relative to V00
    z = np.asarray(z, complex); out = np.ones_like(z)
    P = np.ones_like(z)                  # sum of the arguments of the factors is pi * harmonic measure < pi: principal root of the product
    for lo, hi in iv: P *= (hi-z)/(lo-z)
    ww = np.sqrt(P)
    return np.pi*(ww-1)/(ww+1)

def setup(h1, sigma, f0, gexp, rng, ne=160, no=2):
    iv = intervals(gapset(lambda k: f0*2.0**(-k*gexp), rng, 40))
    a1 = calA(np.array([1e-13j]), iv)[0].imag/np.pi
    b1 = calA(np.array([1e-13j]), iv)[0]
    ae = -h1+2*h1*(np.arange(ne)+rng.random(ne))/ne
    ao = np.linspace(-h1, h1, no+2)[1:-1]
    PH = np.array([[1, phi0[1]+x, phi0[2]+y, phi0[3]+z_] for y in ao for z_ in ao for x in ae])
    c = (PH@Zs.T)[:, 0]-(Zs@phi0)[0]
    Zsig = calA(c+1j*sigma, iv).imag/np.pi
    ok = Zsig >= a1/2
    if NOREST: ok = np.ones(len(c), bool)
    lin = ok.reshape(no*no, ne).mean(1)*2*h1 >= h1
    ok &= np.repeat(lin, ne)
    PH, c, Zsig = PH[ok], c[ok], Zsig[ok]
    Zp = PH@Zs.T; Vb = Zp[:, 1:]/PH[:, 1:]
    MF = np.zeros((len(PH), 3, 3)); MF[:] = -Zs[1:, 1:]
    for i in range(3): MF[:, i, i] += Vb[:, i]
    Minv = np.linalg.inv(MF)
    # delta_1-type average of the cone maximal function
    u = -h1+2*h1*(np.arange(120)+.5)/120
    hs = h1*2.0**-np.arange(0, 34); xs = np.linspace(-3, 3, 7)
    zz = u[:, None, None]+hs[None, :, None]*(xs[None, None, :]+1j)
    Mu = np.abs(calA(zz, iv)-b1).max((1, 2)).mean()
    return dict(iv=iv, a1=a1, b1=b1, PH=PH, c=c, Zsig=Zsig, Minv=Minv, frac=ok.mean(), Mu=Mu)

gb = gapset(lambda k: .3/(1+k)**.7, np.random.default_rng(77), 24)*h
def quad(s, width):
    lo, hi = v2-h, v2+2*h
    pts = [np.array([lo, hi, v2]), gb.ravel(), np.array([s.real])]
    for c, sc, n in ((s.real, max(width, 1e-15)*.05, 45), (v2, w*.05, 12)):
        t = np.geomspace(sc, 1., n); pts += [c+t, c-t]
    g = np.unique(np.concatenate(pts)); g = g[(g >= lo) & (g <= hi)]
    a, b = g[:-1], g[1:]; x, wt = np.polynomial.legendre.leggauss(2)
    v = (.5*(a+b)[:, None]+.5*(b-a)[:, None]*x).ravel(); ww = (.5*(b-a)[:, None]*wt).ravel()
    keep = np.ones(len(v), bool)
    for lo_, hi_ in gb: keep &= ~((v > lo_) & (v < hi_))
    v, ww = v[keep], ww[keep]
    return v, ww*(w/np.pi)/((v-v2)**2+w**2)

def evaluate(par, S, sigma, c0=.02):
    s = par[0]+1j*10**par[1]
    d = np.array([par[2], 0, par[3], par[4]]); d = d/np.linalg.norm(d)
    B2 = c0*sigma*w*10**(-abs(par[5]))                     # |Xi_base| <= |B|^2/w <= S_0
    B = np.sqrt(B2)*d
    Bp = S['PH']@B; b = np.einsum('i,nij,j->n', B[1:], S['Minv'], B[1:]); p0 = Bp**2
    v, wv = quad(s, s.imag+np.median(p0)/sigma)
    rho = 1/(v-s)
    den = 1-rho[:, None]*b[None]
    q = -1j*sigma-rho[:, None]*p0[None]/den
    T = sigma*np.abs(rho[:, None]*Bp[None]/den)**2/np.abs(q)**2
    WT = T*wv[:, None]; tot = WT.sum()
    r1 = WT[np.abs(rho)*B2 >= np.sqrt(sigma)].sum()/tot
    # mu only where weight matters
    idx = np.where(WT > 1e-5*WT.max())
    cc = S['c'][idx[1]]; qq = q[idx]; zeta = cc-1j*sigma-qq; xib = cc+1j*sigma
    good = zeta.imag > 0
    mu = np.zeros(len(cc))
    mu[good] = np.abs(qq[good]/(np.pi*S['Zsig'][idx[1]][good])*(calA(zeta[good], S['iv'])-calA(xib[good], S['iv']))/(zeta[good]-xib[good]))
    r2 = (WT[idx]*mu).sum()/tot
    return r1, r2, mu.max()

if __name__ == '__main__':
    f0, gexp = float(sys.argv[1]), float(sys.argv[2]); nst = int(sys.argv[3])
    print('gaps: relative length %.2f*2^(-%.2f k)' % (f0, gexp), ' ALL phi' if NOREST else ' phi in cal W')
    for h1 in (0.1, 0.02, 0.004):
        for sigma in (1e-4, 1e-6, 1e-8):
            rng = np.random.default_rng(11)
            S = setup(h1, sigma, f0, gexp, rng)
            best = (0,); b1 = 0; mm = 0
            cand = []
            for t in range(nst):
                p = np.array([rng.choice([0, rng.uniform(-.2, .4)])+rng.choice([-1, 1])*10**rng.uniform(-8, -1), rng.uniform(-13, 0.5), *rng.normal(size=3), rng.uniform(0, 4)])
                r = evaluate(p, S, sigma); cand.append((r[1], tuple(p))); b1 = max(b1, r[0]); mm = max(mm, r[2])
            cand.sort(reverse=True)
            for r0, p in cand[:2]:
                o = minimize(lambda x: -evaluate(x, S, sigma)[1], np.array(p), method='Nelder-Mead', options=dict(maxfev=60))
                best = max(best, (-o.fun, tuple(o.x)))
            print('h1 %.3f sigma %.0e  |W|/|W0| %.2f  mean cone max of |A-b1| %.3f   sup r2 = %.4f   sup|mu| seen %.2f   sup r1 = %.4f' % (h1, sigma, S['frac'], S['Mu'], best[0], mm, b1), flush=True)
