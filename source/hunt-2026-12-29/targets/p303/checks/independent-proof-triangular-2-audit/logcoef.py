"""Numerical test of Lemma 3.2: coefficient of the logarithm at a critical angle.
M(e^{i(theta1+i eta)}) is computed by the trapezoidal rule on 𝕋^2 (error ~ e^{-N eta})."""
import numpy as np
from crit import haar, coords, Phi, data, crit

def adj3(A):
    a = np.empty_like(A)
    a[..., 0, 0] = A[..., 1, 1]*A[..., 2, 2]-A[..., 1, 2]*A[..., 2, 1]
    a[..., 0, 1] = A[..., 0, 2]*A[..., 2, 1]-A[..., 0, 1]*A[..., 2, 2]
    a[..., 0, 2] = A[..., 0, 1]*A[..., 1, 2]-A[..., 0, 2]*A[..., 1, 1]
    a[..., 1, 0] = A[..., 1, 2]*A[..., 2, 0]-A[..., 1, 0]*A[..., 2, 2]
    a[..., 1, 1] = A[..., 0, 0]*A[..., 2, 2]-A[..., 0, 2]*A[..., 2, 0]
    a[..., 1, 2] = A[..., 0, 2]*A[..., 1, 0]-A[..., 0, 0]*A[..., 1, 2]
    a[..., 2, 0] = A[..., 1, 0]*A[..., 2, 1]-A[..., 1, 1]*A[..., 2, 0]
    a[..., 2, 1] = A[..., 0, 1]*A[..., 2, 0]-A[..., 0, 0]*A[..., 2, 1]
    a[..., 2, 2] = A[..., 0, 0]*A[..., 1, 1]-A[..., 0, 1]*A[..., 1, 0]
    return a

def Mz(C, th, N):
    """trapezoidal rule; th complex, Im th > 0; row by row to save memory"""
    b = 2*np.pi*np.arange(N)/N; S = np.zeros((3, 3), complex); z = np.exp(1j*th)
    e2 = np.exp(1j*b)
    for b1 in b:
        e1 = np.exp(1j*b1)
        D = np.stack([1/(e1*e2), np.full(N, e1), e2], -1)
        X = np.eye(3)-z*D[:, :, None]*C[None]
        A = adj3(X); p = (X[:, 0, :]*A[:, :, 0]).sum(-1)
        S += (A/p[:, None, None]).sum(0)
    return S/N**2

if __name__ == "__main__":
    rng = np.random.default_rng(11)
    for it in range(3):
        while True:
            C = haar(rng); Z = crit(C); Z = Z[~np.isnan(Z[:, 0])]
            om = np.sort(Z[:, 7]); gap = np.diff(np.append(om, om[0]+2*np.pi)).min()
            if gap > .12 and abs(Z[:, 6]).min() > .1 and abs(Z[:, 4]-Z[:, 0]).min() > .15: break
        rho, gam, phi, delta = data(C)
        print("coin", it, "Phi=%.3f" % Phi(*coords(C)), "critical zeros mod sym:", len(Z)//2)
        # one representative with e2>0 and one with e2<0
        done = set()
        for zrow in Z:
            sg = zrow[6] > 0
            if sg in done: continue
            done.add(sg)
            k, s, g, e, e2, Om = zrow[0], zrow[1:4], zrow[4], zrow[5], zrow[6], zrow[7]
            th1 = (-2*Om-phi)/3
            # alpha_j from rho e^{i alpha}=kappa+i s ; beta=alpha-gamma+(theta+phi)/2
            al = np.angle(k+1j*s); be = al-gam+(th1+phi)/2
            assert abs(np.exp(1j*be.sum())-1) < 1e-8, be.sum()
            V = np.exp(1j*th1)*np.diag(np.exp(1j*be))@C
            Nn = adj3((np.eye(3)-V)[None])[0]; varpi = -2j*np.exp(1j*(3*th1+phi)/2)
            vstar = 1.5*(g-k)
            if e2 > 0:
                sH = -np.sign(s[0]+s[1]); fac = sH      # kappa_eps*sgn(v*) = sgn(Hess)
            else: fac = -1j*np.sign(vstar)
            Bpred = -fac/(2*np.pi*np.sqrt(abs(e2)))*Nn/varpi
            # numerics
            et = np.array([.04, .02, .01]); Ms = [Mz(C, th1+1j*h, int(26/h)) for h in et]
            d1 = (Ms[0]-Ms[1])/np.log(2); d2 = (Ms[1]-Ms[2])/np.log(2)
            sv = np.linalg.svd(Bpred)[1]
            print("  e2=%+.3f g-k=%+.3f |B_pred|=%.4f rank test sv2/sv1=%.1e ;  |diff(.04,.02)-B|=%.4f  |diff(.02,.01)-B|=%.4f  |Richardson-B|=%.4f"
                  % (e2, g-k, np.linalg.norm(Bpred), sv[1]/sv[0], np.linalg.norm(d1-Bpred), np.linalg.norm(d2-Bpred), np.linalg.norm(2*d2-d1-Bpred)))
