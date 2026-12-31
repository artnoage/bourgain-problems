"""|I| = 292 again: the integral of (53.3) over the segment, now with an accurate solver:
continuation downwards from the exact spectrum of u at s = 1, chord Newton with n = 256 nodes on every gap."""
import numpy as np, direct_ode as d, fg_np, sys, time
from numpy.polynomial.legendre import leggauss
a, Ip = [100.0, 0.0, 40.0], [10.0, 0.1]; nmax = 14; k = np.arange(1, nmax+1)
I, E0, HK, lam0, xm, xp = d.actions(a, nmax, 320); J = np.zeros(nmax); J[:2] = Ip; h = I-J
N = int(np.max(np.nonzero(I > 1e-11)[0]))+1; K = np.arange(1, N+1); NN = 256

def res(y, T, n):
    c = y[:N]; dd = np.exp(y[N:])
    if np.any(c-dd <= 0) or np.any((c-dd)[1:] <= (c+dd)[:-1]): return None, None
    g = fg_np.FG(c, dd, n); w, A = g.data()
    return np.concatenate([w-np.pi*K, np.log(A/T)]), g

def jac(y, T, n):
    M = np.zeros((2*N, 2*N))
    for i in range(2*N):
        e = 1e-7*max(1.0, abs(y[i])) if i < N else 1e-7
        y2 = y.copy(); y2[i] += e; y3 = y.copy(); y3[i] -= e
        M[:, i] = (res(y2, T, n)[0]-res(y3, T, n)[0])/(2*e)
    return M

def solve(y, T):
    M = jac(y, T, 128); old = 1e9
    for it in range(40):
        r, g = res(y, T, NN); nr = np.max(abs(r))
        if nr < 3e-12 or (it > 6 and nr >= old and nr < 1e-9): return y, g, nr
        if it in (4, 9, 14): M = jac(y, T, 128)
        dy = np.linalg.solve(M, -r); t = 1.0
        while res(y+t*dy, T, 32)[0] is None: t /= 2
        y = y+t*dy; old = nr
    raise RuntimeError("no convergence")

y = np.concatenate([(xm+xp)[:N]/2-lam0, np.log((xp-xm)[:N]/2)])
for m in (6, 10, 16):
    S, W = leggauss(m); S = (S+1)/2; W = W/2; z = y; tot = 0; t = time.time(); worst = 0; sold = 1.0
    for s, w in sorted(zip(S, W), reverse=True):
        for s2 in np.linspace(sold, s, 1+int(np.ceil((sold-s)/0.04)))[1:]:
            z, g, nr = solve(z, J[:N]+s2*h[:N]+1e-300)
        sold = s; g.quant(); Q = -h[:N]@g.Hess@h[:N]; tot += 2*w*(1-s)*Q; worst = max(worst, nr)
        if m == 10: print("   s=%.4f  Q/|h|^2=%.8f  residual %.1e" % (s, Q/(h@h), nr), flush=True)
    print("%d Gauss nodes: 2 int (1-s) Q ds/|h|^2 = %.8f   worst residual %.1e  (%.0fs)" % (m, tot/(h@h), worst, time.time()-t), flush=True)
V = np.sum((2*np.pi*k)**3*I)-HK
for n in (64, 128, 256):          # tangent plane at I' with n nodes
    old = fg_np.path
    fg_np.path = lambda A, n=64, steps=6, nn=n: old(A, nn, steps)
    Vp, oms = d.finite_gap(Ip, nmax); fg_np.path = old
    print("I' with n=%d nodes: V(I')=%.8f, 2D/|h|^2=%.8f" % (n, Vp, 2*(V-Vp+np.sum(oms*h))/(h@h)), np.round(oms[:4], 6), flush=True)
