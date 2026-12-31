"""Why do the two columns differ by 1e-3 for |I| = 292?  Convergence of my double-precision solver in the number n of nodes on a gap."""
import numpy as np, direct_ode as d, fg_np, time
a, Ip = [100.0, 0.0, 40.0], [10.0, 0.1]; nmax = 14; k = np.arange(1, nmax+1)
I, E0, HK, lam0, xm, xp = d.actions(a, nmax, 320); J = np.zeros(nmax); J[:2] = Ip; h = I-J
N1 = int(np.max(np.nonzero(I > 1e-11)[0]))+1
print("true ends of the gaps minus lambda_0 (ODE):", np.round(xm[:5]-lam0, 6), np.round(xp[:5]-lam0, 6))
print("band widths:", np.array2string(np.concatenate([[xm[0]-lam0], xm[1:6]-xp[:5]]), precision=6))
# the exact spectrum of u is known from the ODE: put it into the class FG and look at the formulas for growing n
for n in (48, 64, 96, 128, 192, 256, 384):
    t = time.time()
    g = fg_np.FG(((xm+xp)/2-lam0)[:N1], ((xp-xm)/2)[:N1], n); w, II = g.data(); g.quant(); l0, e0, hk = g.expansion()
    print("n=%d  max|w-pi n|=%.1e  max|I-I(u)|=%.1e  lam0-err=%.1e  H_K-err=%.1e  h^T(-D2H*)h/|h|^2=%.8f (%.1fs)" % (
        n, np.max(abs(w-np.pi*k[:N1])), np.max(abs(II-I[:N1])), l0-lam0, hk-HK, -h[:N1]@g.Hess@h[:N1]/(h@h), time.time()-t), flush=True)
