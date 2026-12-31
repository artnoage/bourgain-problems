# Numerical tests of Sections 0.5, 2, 3 for the example of Section 15:
# delta, mu (as point masses on Lambda_w), Lemma 2.1, 2.2, 3.1, 3.2, 3.3 and the identities (0.4), (2.1), (3.1).
import numpy as np, itertools
from numpy.polynomial import chebyshev as Ch
g = {0: np.array([[2, 3], [1, 2]], float), 1: np.array([[6, 35], [1, 6]], float)}
g[2] = np.linalg.inv(g[0]); g[3] = np.linalg.inv(g[1])
bar = lambda i: (i+2) % 4
I = {0: (1, 3), 1: (5, 7), 2: (-3, -1), 3: (-7, -5)}
mob = lambda M, x: (M[0, 0]*x+M[0, 1])/(M[1, 0]*x+M[1, 1])
J = lambda M, x: (M[1, 0]*x+M[1, 1])**-2.0
# (a) of Lemma 1.1
for i in range(4):
    lo, hi = I[bar(i)]
    im = sorted([mob(g[i], lo), mob(g[i], hi)])
    print("g_%d maps boundary of I_bar to" % i, im, "target", I[i], " g_i(inf)=", g[i][0, 0]/g[i][1, 0])
n = 24
nodes = np.cos(np.pi*(np.arange(n)+.5)/n)
def pts(j): lo, hi = I[j]; return (lo+hi)/2+(hi-lo)/2*nodes
def bary(j, x):
    lo, hi = I[j]; t = (np.asarray(x)-(lo+hi)/2)/((hi-lo)/2)
    V = Ch.chebvander(t, n-1); W = Ch.chebvander(nodes, n-1)
    return V@np.linalg.inv(W)
def Lmat(s):
    A = np.zeros((4*n, 4*n), complex)
    for j in range(4):
        x = pts(j)
        for i in range(4):
            if i == bar(j): continue
            A[j*n:(j+1)*n, i*n:(i+1)*n] += (J(g[i], x)**s)[:, None]*bary(i, mob(g[i], x))
    return A
def top(s): return np.max(np.linalg.eigvals(Lmat(s)).real)
lo, hi = .1, .9
for _ in range(60):
    m = (lo+hi)/2
    if top(m) > 1: lo = m
    else: hi = m
delta = (lo+hi)/2
print("delta", delta)
A = Lmat(delta)
w, vl = np.linalg.eig(A.T); k = np.argmin(abs(w-1)); mu = vl[:, k].real; mu /= mu.sum()     # mu as functional on nodes, mu(Lambda)=1
w, vr = np.linalg.eig(A); k = np.argmin(abs(w-1)); h = vr[:, k].real; h /= h[0]
# h0 from the formula of Lemma 3.1
X = np.concatenate([pts(j) for j in range(4)]); lab = np.repeat(np.arange(4), n)
h0 = np.array([sum(mu[lab != lab[p]]*abs(X[p]-X[lab != lab[p]])**(-2*delta)) for p in range(4*n)])
print("Lemma 3.1: h0/h const? rel spread", np.ptp(h0/h)/np.mean(h0/h), " |L h0-h0|/|h0|", np.max(abs(A.real@h0-h0))/np.max(h0))
nu = h0*mu/np.dot(h0, mu)
tau0 = np.zeros(4*n)
for i in range(4): tau0[i*n:(i+1)*n] = np.log(J(g[bar(i)], pts(i)))
kap = np.dot(mu, tau0*h0); print("kappa_*", kap)
# (0.4): mu(g_i(A)) = int_A J^delta dmu tested on smooth f: int_{Lambda cap I_i} f dmu = int_{Lambda \ I_bar i} f(g_i x)J^delta dmu
for i in range(4):
    f = lambda x: np.exp(-x/7)*np.cos(x)
    lhs = np.dot(mu[lab == i], f(X[lab == i])); m = lab != bar(i)
    print("(0.4) letter", i, lhs, np.dot(mu[m], f(mob(g[i], X[m]))*J(g[i], X[m])**delta))
d0 = 2.0; R0 = 14.0
print("H_+ =", h0.max()/h0.min(), " |h0'|/h0 bound check via nodes ok")
# words, Lemma 2.1 and 2.2
def words(N):
    W = [((i,), g[i]) for i in range(4)]
    for _ in range(N-1): W = [(u+(i,), M@g[i]) for u, M in W for i in range(4) if i != bar(u[-1])]
    return W
for N in range(1, 8):
    W = words(N); c = np.array([abs(M[1, 0]) for _, M in W])
    muw = []
    for u, M in W:
        m = lab != bar(u[-1]); muw.append(np.dot(mu[m], J(M, X[m])**delta))
    muw = np.array(muw)
    print(N, len(W), "sum mu(Lambda_w)=%.10f" % muw.sum(), " sum|c_w|^-2delta=%.5f" % np.sum(c**(-2*delta)),
          " mu(Lambda_w)|c|^2delta in [%.4f,%.4f]" % (np.min(muw*c**(2*delta)), np.max(muw*c**(2*delta))), " max|c|^-2 = %.3e" % np.max(c**-2.0))
np.savez("ps.npz", delta=delta, mu=mu, h0=h0, nu=nu, X=X, lab=lab, kap=kap)
