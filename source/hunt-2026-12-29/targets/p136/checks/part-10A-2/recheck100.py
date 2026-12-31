"""The results with |I| = 100 of adversary.py and big_actions.py again, polished with n = 192 and n = 256 nodes on every gap (chord Newton)."""
import numpy as np, fg_np, time

def res(y, T, n):
    N = len(T); c = y[:N]; dd = np.exp(y[N:])
    if np.any(c-dd <= 0) or np.any((c-dd)[1:] <= (c+dd)[:-1]): return None, None
    g = fg_np.FG(c, dd, n); w, A = g.data()
    return np.concatenate([w-np.pi*np.arange(1, N+1), np.log(A/T)]), g

def polish(T, n):
    T = np.maximum(np.array(T, float), 1e-8); N = len(T)
    g = fg_np.path(T, n=64, steps=8); y = np.concatenate([g.c, np.log(g.d)]); M = np.zeros((2*N, 2*N))
    for i in range(2*N):
        e = 1e-7*max(1.0, abs(y[i])) if i < N else 1e-7
        y2 = y.copy(); y2[i] += e; y3 = y.copy(); y3[i] -= e
        M[:, i] = (res(y2, T, 64)[0]-res(y3, T, 64)[0])/(2*e)
    for it in range(60):
        r, h = res(y, T, n)
        if np.max(abs(r)) < 1e-11: break
        y = y-np.linalg.solve(M, r)
    a = np.linalg.eigvalsh(-(g.quant().Hess+g.Hess.T)/2); h.quant(); b = np.linalg.eigvalsh(-(h.Hess+h.Hess.T)/2)
    return a, b, np.max(abs(r)), h

e = np.eye(20)
cases = [("N=1 I=(100)", [100.0]), ("N=2 I=(94.717,32.074)", [94.717, 32.074]), ("N=2 I=(100,0)", [100.0, 0]), ("N=4 I=100e_1", [100.0, 0, 0, 0]), ("N=8 I=100e_1", [100.0]+[0.0]*7),
         ("N=20 I=100e_1", 100*e[0]), ("N=20 I=100e_2", 100*e[1]), ("N=20 I=100(1/n)", 100*(1/np.arange(1, 21))/np.linalg.norm(1/np.arange(1, 21)))]
for name, T in cases:
    t = time.time()
    for n in (192, 256):
        a, b, r, h = polish(T, n)
        print("%-24s n=64: [%.6f, %.6f]   n=%d: [%.6f, %.6f]  residual %.0e  first band/first gap=%.1e  (%.0fs)" % (name, a[0], a[-1], n, b[0], b[-1], r, h.xm[0]/(2*h.d[0]), time.time()-t), flush=True)
        if len(T) > 8: break
