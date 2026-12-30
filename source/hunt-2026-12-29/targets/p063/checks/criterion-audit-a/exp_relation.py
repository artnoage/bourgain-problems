#!/usr/bin/env python3
"""Consistency test of Theorem A with condition (X): alpha(y)=log(e^y+1) on E=[0,1] satisfies e^alpha = e^y+1 (c=A=B=1), so (K)_E fails
(f=e(mu e^t), g=e(-mu e^t) give T(f,g)(x)=|E|e(mu e^x)).  (G)_E must fail.  S_mu={t in [-R,R]: {mu e^t}<1/2}.
beta(y)=log(1+e^{-y}):   phase of beta(y)+z:  mu e^z + mu e^{z-y};   phase of beta(y-z+s):  mu + mu e^{z-y-s};
difference mu(e^z-1)+mu e^{z-y}(1-e^{-s}); for s=0 it does not depend on y.  Limit formula: m_S(z,sigma/mu) = int_{E cap (E+z)} (1/2-|mu(e^z-1)+sigma e^{z-y}|_T) dy + o(1)."""
import numpy as np
y = (np.arange(4_000_000)+.5)/4e6; T = lambda x: np.abs(x-np.rint(x))
be = lambda y: np.log1p(np.exp(-y))
def m(mu, z, s):
    w = y-z+s; ok = (w >= 0) & (w <= 1)
    return (ok & ((mu*np.exp(be(y)+z)) % 1 < .5) & ((mu*np.exp(be(w))) % 1 < .5)).mean()
def lim(mu, z, sg):
    w = y[::50]-z; ok = (w >= 0) & (w <= 1); return (ok*(.5-T(mu*(np.exp(z)-1)+sg*np.exp(z-y[::50])))).mean()
rng = np.random.default_rng(0)
for mu in (50, 400, 3200):
    err = []; dif = []; hit = 0
    zs = rng.random(60)*.5
    for z in zs:
        a, b = m(mu, z, 0.), m(mu, z, 1.6/mu); err += [abs(a-lim(mu, z, 0.)), abs(b-lim(mu, z, 1.6))]
        if T(mu*(np.exp(z)-1)) <= 1/16: dif.append(a-b); hit += 1
    print("mu=%5d: max |m-limit| = %.4f;  z in [0,1/2] with |mu(e^z-1)|<=1/16: share %.2f (1/8), min of m(z,0)-m(z,1.6/mu) = %.3f" % (mu, max(err), hit/60, min(dif) if dif else np.nan))
