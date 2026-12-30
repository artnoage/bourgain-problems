#!/usr/bin/env python3
"""Pointwise test (mpmath, 40 digits) of the slow system (15.9):
start from the equations of motion  i dw_n/dt = dH/d(conj w_n),  H = Lambda + Z_4 + P,  P from (15.1)-(15.3)
(ALL translates that touch the modes 0..44(m+3)), at a random point with w_n=0 off E; compute dI_n/dt, dtheta_n/dt
from the complex equations, transform with sigma=-lambda eps^2 t, vartheta=theta+(nu^2+2 lambda M)/(lambda eps^2) sigma,
and compare with dJ/dsigma=-dH/dvartheta, dvartheta/dsigma=dH/dJ, H from (15.9).
Also: invariance of {w_n=0 off E}; both signs of lambda."""
import io, contextlib, random
with contextlib.redirect_stdout(io.StringIO()):
    import my_check_C as C
from my_check_lemma151 import active, modes_E, canon
import mpmath as mp
mp.mp.dps = 40
random.seed(5)

def family(m):
    """all k in K (one representative of +-k) which touch a mode < 44(m+3)"""
    F = {}
    for j in range(0, m + 3):
        for k in C.K0: F[canon(C.shift(k, j))] = -1
        for k in (C.L1v, C.L2v, C.L3v, C.S0v, C.S1v): F[canon(C.shift(k, j))] = -1
        for k in (C.kA, C.kB): F[canon(C.shift(k, j))] = -1
        for k in (C.kP, C.kM): F[canon(C.shift(k, j))] = mp.mpf(1) / 2
    return F

for m, lam in ((1, mp.mpf('0.7')), (1, mp.mpf('-1.3')), (2, mp.mpf('2.1'))):
    F = family(m)
    E = modes_E(m); Es = set(E)
    top = 44 * (m + 4)
    eps = mp.mpf('0.01')
    J = {n: mp.mpf(random.uniform(0.2, 1.5)) for n in E}
    th = {n: mp.mpf(random.uniform(0, 6.283)) for n in E}
    w = {n: eps * mp.sqrt(J[n]) * mp.expj(-th[n]) if n in Es else mp.mpc(0) for n in range(top)}
    Mass = sum(abs(z) ** 2 for z in w.values())
    # dH/d conj(w_n)
    g = {n: n * n * w[n] + 2 * lam * Mass * w[n] - lam * abs(w[n]) ** 2 * w[n] for n in range(top)}
    for kt, gk in F.items():
        # P-term: lam*g*Re z_k = lam*g*(z_k+conj z_k)/2
        zfac = []   # list of (n, conj?, power) for z_k
        for n, v in kt:
            zfac.append((n, v > 0, abs(v)))
        for sgn in (0, 1):      # z_k and its conjugate
            fac = [(n, c != bool(sgn), p) for n, c, p in zfac]      # c True: conj(w)
            for i, (n, c, p) in enumerate(fac):
                if not c: continue
                t = lam * gk / 2 * p * mp.conj(w[n]) ** (p - 1)
                for l, (nn, cc, pp) in enumerate(fac):
                    if l != i: t *= (mp.conj(w[nn]) if cc else w[nn]) ** pp
                g[n] += t
    wdot = {n: -1j * g[n] for n in range(top)}
    off = max(abs(wdot[n]) for n in range(top) if n not in Es)
    # actions and angles: w=sqrt(I)exp(-i theta): d log w/dt = Idot/(2I) - i thetadot
    err1 = err2 = mp.mpf(0)
    per, named, tent, bad = active(m)
    act = [(k, -1) for k in per.values()] + [(k, -1 if X in 'AB' else mp.mpf(1) / 2) for (X, j), k in tent.items()]
    dJ = {n: mp.mpf(0) for n in E}; dth = {n: J[n] for n in E}
    for k, gk in act:
        ph = sum(v * th[n] for n, v in k.items())
        amp = mp.mpf(1)
        for n, v in k.items(): amp *= J[n] ** (mp.mpf(abs(v)) / 2)
        for n, v in k.items():
            dJ[n] += -(eps ** 2 * gk * amp * mp.sin(ph) * v)            # -dH/dvartheta
            dth[n] += -eps ** 2 * gk * amp * mp.cos(ph) * mp.mpf(abs(v)) / 2 / J[n]
    for n in E:
        q = wdot[n] / w[n]
        Idot = 2 * abs(w[n]) ** 2 * mp.re(q); thdot = -mp.im(q)
        dsdt = -lam * eps ** 2
        dJn = Idot / eps ** 2 / dsdt
        dvn = thdot / dsdt + (n * n + 2 * lam * Mass) / (lam * eps ** 2)
        err1 = max(err1, abs(dJn - dJ[n]) / eps ** 2); err2 = max(err2, abs(dvn - dth[n]))
    print(f"m={m} lambda={mp.nstr(lam,3)}: |dw/dt| off E = {mp.nstr(off,3)};  max error dJ/dsigma (units eps^2) = {mp.nstr(err1,3)};  dvartheta/dsigma = {mp.nstr(err2,3)};  max|dJ/ds|/eps^2={mp.nstr(max(abs(x) for x in dJ.values())/eps**2,4)}")
