"""
Experiment B.  Heights of the zeros (in z, |Im z| <= y_b) of P_N(z,e) = det(e - H_[0,N-1](z)) compared with y_+(e) = l(e)/2pi, y_-(e) = -l(conj e)/2pi.
v(z) = 2 lam [cos 2 pi z + eps cos(4 pi z + phi)].  Quartic matrix polynomial in w = e^{2 pi i z}.
"""
import numpy as np, scipy.linalg as sla, sys
sys.path.insert(0, '.')
import expA
from expA import *
lam, eps, phi = 2.0, 0.15, 0.9
def zeros(N, e):
    n = np.arange(N); u = np.exp(1j*tp*om*n)
    # (e - v) w^2 = -lam eps e^{i phi} u^2 w^4 - lam u w^3 + (e - Delta) w^2 - lam ubar w - lam eps e^{-i phi} ubar^2
    A4 = np.diag(-lam*eps*np.exp(1j*phi)*u**2); A3 = np.diag(-lam*u)
    A2 = e*np.eye(N) - np.diag(np.ones(N-1), 1) - np.diag(np.ones(N-1), -1)
    A1 = np.diag(-lam*np.conj(u)); A0 = np.diag(-lam*eps*np.exp(-1j*phi)*np.conj(u)**2)
    I = np.eye(N); Z = np.zeros((N, N))
    A = np.block([[Z, I, Z, Z], [Z, Z, I, Z], [Z, Z, Z, I], [-A0, -A1, -A2, -A3]]).astype(complex)
    B = sla.block_diag(I, I, I, A4).astype(complex)
    w = sla.eigvals(np.linalg.solve(B, A))
    z = np.log(w)/(2j*np.pi)
    return z.real % 1, z.imag
yb = 0.15
def LL(e, y): return lyap(e, y, n=300, nx=400)
def ypm(e):
    l1 = LL(e, 0) - (LL(e, 0.12) - tp*0.12); l2 = LL(np.conj(e), 0) - (LL(np.conj(e), 0.12) - tp*0.12)
    return l1/tp, -l2/tp
# locate gaps from the periodic approximant
q, p = F[15], F[14]
H = np.diag(v(np.arange(q)*p/q)) + np.diag(np.ones(q-1), 1) + np.diag(np.ones(q-1), -1); H[0, -1] += 1; H[-1, 0] += 1
ev = np.linalg.eigvalsh(H); g = np.diff(ev); idx = np.argsort(-g)[:4]
print("largest gaps:", [(round(ev[i], 5), round(ev[i+1], 5), round((i+1)/q, 5)) for i in idx])
i = idx[0]; Em = (ev[i]+ev[i+1])/2; Eedge = ev[i]
i2 = idx[2]; Em2 = (ev[i2]+ev[i2+1])/2
tests = [("complex e", 1.0+0.3j), ("complex e", 1.0+0.05j), ("complex e", -2.0-0.1j), ("middle of the longest gap", Em), ("middle of 3rd gap", Em2),
         ("left edge of the longest gap", Eedge), ("inside spectrum", ev[q//3])]
for name, e in tests:
    yp, ym = ypm(e)
    print("%-30s e=%s  y+=%.5f y-=%.5f" % (name, np.round(e, 4), yp, ym))
    for N in (34, 89, 233):
        x, y = zeros(N, e)
        s = abs(y) < yb
        ys = y[s]
        dp = abs(ys-yp); dm = abs(ys-ym); d = np.minimum(dp, dm)
        if abs(yp-ym) > 1e-3: cnt = (int((dp < dm).sum()), int((dp >= dm).sum()))
        else: cnt = (int(s.sum()),)
        print("    N=%3d: zeros in strip %d (2N=%d), near y+/y-: %s ; |height - nearest y+-|: median %.1e, 90%% %.1e, max %.1e" % (N, s.sum(), 2*N, cnt, np.median(d), np.quantile(d, .9), d.max()))
