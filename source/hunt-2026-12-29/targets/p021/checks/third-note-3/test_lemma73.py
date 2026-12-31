"""Numerical test of Lemma 7.3 and of the inequality behind Theorem 20 for theta = z*B_N.

E = span{1/(zeta-lambda) : lambda zero of theta}.  U(xi,.) = sum_{l<=L} d0_l(xi) Phi_l(conj(xi) .).
We compute dist(U(xi,.),E) in sup norm (SOCP on a grid) and compare with sum_l d0_l(xi) = U(xi,xi).
"""
import numpy as np, cvxpy as cp, sys, time

def fejer_values(l, u):
    n = 2**l
    # K_l(u) = 2^{-l} |1+u+...+u^{n-1}|^2
    d = u - 1
    small = np.abs(d) < 1e-14
    s = np.where(small, n, (u**n - 1)/np.where(small, 1, d))
    return np.abs(s)**2/n

def Phi(l, u):
    return u**(3*2**l)*fejer_values(l, u)/2**l

def rho2(z, lam):
    return np.abs((z-lam)/(1-np.conj(lam)*z))**2

def M_number(zeros, rs=None, nth=400):
    best = 0
    for r in np.concatenate([[0], 1-np.logspace(-0.05, -4, 60)]):
        th = np.exp(2j*np.pi*np.arange(nth)/nth)
        z = r*th
        s = sum(1-rho2(z, lam) for lam in zeros)
        best = max(best, s.max())
    return best

def L_number(zeros, nth=400):
    best = 0
    for r in np.concatenate([[0], 1-np.logspace(-0.05, -4, 60)]):
        th = np.exp(2j*np.pi*np.arange(nth)/nth)
        z = r*th
        s = 0
        for lam in zeros:
            t = np.maximum(1-rho2(z, lam), 1e-300)
            s = s + t*np.log(np.e/t)
        best = max(best, s.max())
    return best

def d_l(l, xi, zeros):
    return sum((1-abs(lam))*2**l/(1+2**l*abs(xi-lam))**2 for lam in zeros)

def d0_l(l, xi, zeros):
    s = 0
    for lam in zeros:
        if 1-abs(lam) <= 2.0**(-l):
            e = lam/abs(lam) if abs(lam) > 0 else 1.0
            s += (1-abs(lam))*fejer_values(l, np.array([xi*np.conj(e)]))[0]
    return s

def dist_to_E(Uvals, grid, zeros):
    A = np.array([[1/(z-lam) for lam in zeros] for z in grid])
    # scale columns
    sc = np.array([1-abs(lam) if abs(lam) > 0 else 1.0 for lam in zeros])
    A = A*sc
    n = A.shape[1]
    x = cp.Variable(n, complex=True)
    t = cp.Variable()
    prob = cp.Problem(cp.Minimize(t), [cp.abs(A@x-Uvals) <= t])
    prob.solve(solver=cp.CLARABEL)
    return t.value

if __name__ == "__main__":
    print(" N  M(theta)  L(theta)  xi  sum d0_l(xi)  dist(U(xi,.),E)   dist using d_l instead of d0_l (L=log2N+3)")
    for N in [2, 4, 8, 16, 32, 64]:
        r = 0.5**(1/N)
        zeros = [0.0]+[r*np.exp(2j*np.pi*j/N) for j in range(N)]
        M = M_number(zeros, nth=40*N if N < 32 else 10*N)
        Lnum = L_number(zeros, nth=40*N if N < 32 else 10*N)
        L = int(np.ceil(np.log2(N)))+3
        ng = 4*4*2**L
        for frac in [0.0, 0.25, 0.5]:
            xi = np.exp(2j*np.pi*frac/N)
            # grid adapted: uniform grid containing xi
            grid = xi*np.exp(2j*np.pi*np.arange(ng)/ng)
            dl0 = [d0_l(l, xi, zeros) for l in range(L+1)]
            dl = [d_l(l, xi, zeros) for l in range(L+1)]
            U0 = sum(dl0[l]*Phi(l, np.conj(xi)*grid) for l in range(L+1))
            U1 = sum(dl[l]*Phi(l, np.conj(xi)*grid) for l in range(L+1))
            t0 = time.time()
            D0 = dist_to_E(U0, grid, zeros)
            D1 = dist_to_E(U1, grid, zeros)
            print(f"{N:3d} {M:8.3f} {Lnum:8.3f} {frac:5.2f} {sum(dl0):10.4f} {D0:12.4f}   | {sum(dl):10.4f} {D1:10.4f}   ({time.time()-t0:.1f}s)", flush=True)
