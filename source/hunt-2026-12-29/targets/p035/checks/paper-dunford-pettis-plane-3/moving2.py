"""Second data set: lacunary modes, |v_0| close to 1, strong contrast; integrals of Lemmas 17 (iii), 18, 20."""
import numpy as np
from moving import *
rng = np.random.default_rng(11)
k = np.array([1., 2., 5., 11., 23., 47.]); eps = 0.97*np.array([.3, .2, .15, .15, .1, .1]); sg = np.array([1, -1, 1, -1, 1, -1.])
ph = rng.uniform(0, 6, 6); kf = np.array([1., 3., 8., 19., 41.]); b = np.ones(5)/np.sqrt(5); nu = 2*np.pi*kf*np.array([1, -1, 1, -1, 1.])
for scale in (0.35,):
    par = (eps, k, 2*np.pi*k*sg*scale, ph, b, kf, nu)
    for xi, A in ((np.array([2.0, -1.5, 1.8, 1.6, -1.4]), 1.0), (3*np.array([1., 1, 1, 1, 1])/np.sqrt(5), 1.0)):
        for N, dn, dt in ((1024, 0.01, 2e-4), (2048, 0.005, 1e-4)):
            L, Rr, om_, Th = check(N, dn, dt, xi, A, 4.0, 0.1, par, n_a=-17.0, n0=-11.0, nS=2.0)
# integrals
N, dn, dt = 1024, 0.01, 2e-4; h = 1/N; par = (eps, k, 2*np.pi*k*sg*0.35, ph, b, kf, nu); xi = np.array([2.0, -1.5, 1.8, 1.6, -1.4])
R = [Run(0.37+e*dt, N, dn, -17.0, -13.0, 3.0, xi, 1.0, 4.0, 0.1, par) for e in (-1, 0, 1)]; m = R[1]; tot = np.zeros(4)
for j, D_ in enumerate(m.lev):
    v = D_['v']; vp = d1(v, h); W = np.exp(D_['n'])/D_['c']
    Dt = lambda key: (R[2].lev[j][key]-R[0].lev[j][key])/(2*dt)+(v*d1(D_[key], h).T).T
    tot += dn*h*np.array([(W*vp**2).sum(), (W*(Dt('G')**2).sum(1)).sum(), (W*Dt('al')**2).sum(), (W*Dt('Qb')**2).sum()])
print(f'integrals over n >= -13 (Lambda = 1): W v\'^2 {tot[0]:.4f} (<= 1, Lemma 17 (iii)); W |dot G|^2 {tot[1]:.4f}; W dot alpha^2 {tot[2]:.4f} (Lemma 18: <= C); W dot Qbar^2 {tot[3]:.4f} (Lemma 20: <= C)')
