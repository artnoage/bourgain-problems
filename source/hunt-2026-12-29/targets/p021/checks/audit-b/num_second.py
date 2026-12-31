#!/usr/bin/env python3
"""Numerical illustration (not a proof) of the SECOND derivation of Proposition 2.1, same example as num_prop21.py:
B = A(D), F = conformal map onto the disc cut by a chord, |F| = 1 only on the lower half circle.

H_p := H^(phi), phi = p o h_w :  H_p = phi s + int_D phi(z) P_z dsigma(z)      (limit n -> oo of H_{a_n(p)})
O outer, |O| = 1+T,  T = |s| + int_D P_z d|sigma|(z);   R a_n(p) -> H_p/O
b_1(x)(u) = sum_{l=0}^{2k} v_l u^l int x conj(h_w)^l P_w dm
Claim tested: b_1(H_p/O) -> c_1 p + c_2 p(-u0),  c_1 = (s/O)(u0), c_2 = (S_0/O)(u0), as r -> 1; |b_1| <= 3; H_p/O in z H^oo.
"""
import contextlib
import io
import numpy as np

buf = io.StringIO()
src = open("num_prop21.py").read().split("V = lambda l, k")[0]
with contextlib.redirect_stdout(buf):
    exec(src)                                   # gives N, t, z, F, J, tau, dF, tJ ...

M = 2**18
ph = 2*np.pi*(np.arange(M)+0.5)/M
zeta = np.exp(1j*ph)

# s on the arc {th1 < arg < 2pi-th1}
argJ = np.unwrap(np.angle(F[J]))
argJ += 2*np.pi*np.round((np.pi-argJ[len(argJ)//2])/(2*np.pi))
order = np.argsort(argJ)
aj, tauJ, dJ = argJ[order], tau[J][order], np.abs(dF[order])
print("arc of |F|=1:", aj[0], aj[-1], " expected", th1, 2*np.pi-th1)
sJ = tauJ/dJ
s = np.interp(ph, aj, sJ.real, left=0, right=0)+1j*np.interp(ph, aj, sJ.imag, left=0, right=0)

# interior part: points F(t), t in the upper half circle, masses tau(t) dt/2pi ; sub-sampled grid
step = 2**7
idx = np.nonzero(~J)[0][step//2::step]
zi, mi = F[idx], tau[idx]*step/N
print("interior nodes", len(zi), " total variation", np.abs(mi).sum(), " (full grid:", np.abs(tau[~J]).sum()/N, ")")


def sweep(vals):
    """int_D vals(z) P_z(zeta) dsigma(z) on the grid, through Fourier coefficients of the Poisson kernel."""
    # int P_z(zeta) dnu(z) = sum_n nu_n zeta^n , nu_n = int conj(z)^n dnu (n>=0), int z^|n| dnu (n<0)
    L = 6000
    out = np.zeros(M, complex)
    pw = np.ones(len(zi), complex)
    cpos = np.zeros(L, complex)
    cneg = np.zeros(L, complex)
    for n in range(L):
        cneg[n] = (vals*pw).sum()
        cpos[n] = (vals*np.conj(pw)).sum()
        pw = pw*zi
    c = np.zeros(M, complex)
    c[:L] = cpos
    c[-(L-1):] = cneg[1:][::-1]
    nn = np.fft.fftfreq(M, 1/M).round().astype(int)
    out = np.fft.ifft(c*np.exp(1j*np.pi*nn/M))*M
    return out


S0 = sweep(mi)
Sabs = sweep(np.abs(mi)).real
T = np.abs(s)+Sabs
print("min T", T.min(), " |s|<=T:", np.all(np.abs(s) <= T+1e-9))
nn = np.fft.fftfreq(M, 1/M).round().astype(int)


def co(g):
    return np.fft.fft(g)/M*np.exp(-1j*np.pi*nn/M)


def sy(c):
    return np.fft.ifft(c*np.exp(1j*np.pi*nn/M))*M


c = co(np.log1p(T))
O = np.exp(sy(np.where(nn > 0, 2*c, 0))+c[0].real)
print("| |O|-(1+T) | max", np.abs(np.abs(O)-(1+T)).max())

V = lambda l, k: 1.0 if abs(l) <= k else 2-abs(l)/k
for a0 in (np.pi, 2.0, 2*np.pi-1.8):
    i0 = np.argmin(np.abs(ph-a0))
    u0 = zeta[i0]
    c1, c2 = s[i0]/O[i0], S0[i0]/O[i0]
    print(f"\nu0 = {u0:.4f}: c1 = {c1:.5f}, c2 = {c2:.5f}, |c1| = {abs(c1):.4f}")
    for k in (2, 4):
        for r in (0.9, 0.99, 0.999):
            w = r*u0
            hz = (zeta-w)/(1-np.conj(w)*zeta)
            P = (1-r*r)/np.abs(1-np.conj(w)*zeta)**2
            hi = (zi-w)/(1-np.conj(w)*zi)
            errs, supR, neg = 0.0, 0.0, 0.0
            for j in range(k+1):
                H = hz**j*s+sweep(mi*hi**j)
                x = H/O
                supR = max(supR, np.abs(x).max())
                cx = co(x)
                neg = max(neg, np.abs(cx[(nn <= 0) & (nn > -200)]).max())
                col = np.array([V(l, k)*(x*np.conj(hz)**l*P).mean() for l in range(2*k+1)])
                tgt = np.zeros(2*k+1, complex)
                tgt[j] += c1
                tgt[0] += c2*(-u0)**j
                errs += np.abs(col-tgt).sum()
            print(f" k={k} r={r}: sum_j |b1 R a(z^j) - (c1 z^j + c2 (-u0)^j)| <= {errs:.3e};  sup|R a(z^j)| = {supR:.4f} (<=1);  Fourier coeffs of index <=0: {neg:.1e}")
