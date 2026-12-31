"""Numerical test of the auditor's second derivation of Lemma 3.2 (Section 4 of the report): global field X=c grad p~, translation b(sigma,C), no cut-offs.
Psi_s(beta;sigma,C) = beta + b(sigma,C) + i s X(beta).  Homotopies: (b) sigma=Re tau, s:0->s0; (c) s=s0, sigma: Re tau -> tau."""
import numpy as np
from crit import haar, coords, Phi, data, crit
from deform import Coin
from logcoef import Mz

def run(seed, want_def, N=400, s0=.08, dC=2e-3):
    rng = np.random.default_rng(seed)
    while True:
        C0 = haar(rng); Z = crit(C0); Z = Z[~np.isnan(Z[:, 0])]; om = np.sort(Z[:, 7])
        gap = np.diff(np.append(om, om[0]+2*np.pi)).min()
        sel = [z for z in Z if (z[6] > .1) == want_def and abs(z[6]) > .1 and abs(z[4]-z[0]) > .3]
        if gap > .1 and sel: break
    z = sel[0]; base = Coin(C0); Om = z[7]; th1 = (-2*Om-base.phi)/3
    bstar = (np.angle(z[0]+1j*z[1:4])-base.gam+(th1+base.phi)/2)[1:]
    G = rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)); G = (G+G.conj().T)/2; G /= np.linalg.norm(G)
    w, Q = np.linalg.eigh(G); C = C0@(Q*np.exp(1j*dC*w))@Q.conj().T; co = Coin(C)
    co.phi += 2*np.pi*np.round((base.phi-co.phi)/2/np.pi); co.gam += 2*np.pi*np.round((base.gam-co.gam)/2/np.pi)
    vst = float(base.dth(th1, bstar).real); sg = np.sign(vst)
    thC, bC = co.vth(th1, bstar)
    g = 2*np.pi*(np.arange(N)/N-.5); X = np.stack(np.meshgrid(g, g, indexing='ij'), -1); bet = bstar+X
    c = base.dth(th1, bet); grad = base.grad(th1, bet); XX = c[..., None]*grad
    H0 = base.hess(th1, bstar.astype(complex)).real; lam = np.linalg.eigvalsh(H0@H0).min()
    b = lambda sig: co.bc(thC+sig, bC)-bstar
    r2 = (X**2).sum(-1); near = r2 < .35**2
    print("seed", seed, "extremum" if want_def else "saddle", "v*=%.3f lam_min(H0^2)=%.3f" % (vst, lam))
    for tau in (.004+.002j, -.004+.002j, .0005+.004j, .006+.0004j, -.006+.0004j):
        th = thC+tau; ratio = 9; mb = 9; mc = 9
        for s in np.linspace(0, s0, 9):
            v = co.pt(th, bet+b(tau.real)+1j*s*XX); mb = min(mb, abs(v).min())
            ratio = min(ratio, (sg*v.imag[near]/(abs(vst)*tau.imag/4+s*abs(vst)*lam*r2[near]/2)).min())
        for k in np.linspace(0, 1, 9):
            v = co.pt(th, bet+b(tau.real+1j*k*tau.imag)+1j*s0*XX); mc = min(mc, abs(v).min())
            ratio = min(ratio, (sg*v.imag[near]/(abs(vst)*tau.imag/4+s0*abs(vst)*lam*r2[near]/2)).min())
        D = b(tau)+1j*s0*XX; P = bet+D; kk = np.fft.fftfreq(N, 1/N)
        D1 = np.fft.ifft(1j*kk[:, None, None]*np.fft.fft(D, axis=0), axis=0); D2 = np.fft.ifft(1j*kk[None, :, None]*np.fft.fft(D, axis=1), axis=1)
        jac = (1+D1[..., 0])*(1+D2[..., 1])-D1[..., 1]*D2[..., 0]
        Md = (co.integrand(th, P)*jac[..., None, None]).mean((0, 1))
        Mt = Mz(C, th, int(30/tau.imag)) if tau.imag > .001 else None
        print("   tau=%s min|p~| (b) %.2e (c) %.2e ; min over |x|<.35 of sgn(v*)Im p~/(|v*|Im tau/4 + s|v*|lam|x|^2/2) = %.2f ; |M_def-M| = %s"
              % (tau, mb, mc, ratio, "--" if Mt is None else "%.1e" % np.linalg.norm(Md-Mt)))
for seed in (1, 2): run(seed, True)
for seed in (3, 4): run(seed, False)
