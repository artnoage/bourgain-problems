"""|I| = M = 100 (and 1000) with N = 20 open gaps: where is the smallest eigenvalue of -D^2H^*?"""
import numpy as np, fg_np, time
N = 20
def run(name, I, n=64, steps=10):
    t = time.time(); g = fg_np.path(np.maximum(np.array(I, float), 1e-8), n=n, steps=steps).quant()
    H = -(g.Hess+g.Hess.T)/2; w, V = np.linalg.eigh(H); k = np.arange(1, N+1)
    C0 = max(np.max(k**2/g.xm), np.max(g.xp/k**2), np.max(2*g.d/np.sqrt(k)), max(abs(i*i-j*j)/max(g.xm[max(i,j)-1]-g.xp[min(i,j)-1], 1e-300) for i in k for j in k if i != j))
    print("%-34s |I|=%7.1f C0>=%7.1f eig in [%.4f, %.4f]  main component of the lowest eigenvector: n=%d  k*phi in [%.3f,%.3f]  max|J|k(n-k)^2=%.1e (%.0fs)" % (
        name, np.linalg.norm(I), C0, w[0], w[-1], 1+np.argmax(abs(V[:, 0])), np.min(g.phi*k[:, None]), np.max(g.phi*k[:, None]),
        np.max(np.abs(g.K-np.diag(np.diag(g.K)))*k[None, :]*(k[:, None]-k[None, :])**2), time.time()-t), flush=True)
e = np.eye(N)
for M in (100.0, 1000.0):
    for j in (1, 2, 5, 10, 20): run("I = %g e_%d" % (M, j), M*e[j-1])
    run("I = %g (1,...,1)/sqrt N" % M, M*np.ones(N)/np.sqrt(N))
    run("I = %g (1/n) normalized" % M, M*(1/np.arange(1, N+1))/np.linalg.norm(1/np.arange(1, N+1)))
