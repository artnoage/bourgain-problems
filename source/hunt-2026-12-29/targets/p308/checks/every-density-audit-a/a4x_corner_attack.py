# Variant of a4_corner_attack.py with one deleted front site (the set X of definition 3.1) for V and/or for V'.
# Adversarial search against Lemma 3.3: look for a boundary matrix Theta (symmetric, Im >= 0), potentials v (closed for V)
# and v'' (closed for V' = V minus front, with v''|front = the true potentials) such that BOTH
#   max |G_v(Y,f_c)|  and  max |G_{v''}(Y',f'_c)|  are small.   (G' for V' is the restriction of G for V to V'*.)
# The deep interior is replaced by a fixed real random "interior matrix". Small K shows that the search has power.
import numpy as np, sys
from scipy.optimize import minimize
from geom import Shape, nb, CORN
L, K, seed, iters = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
X1, X2 = int(sys.argv[5]), int(sys.argv[6])   # index of the deleted front site for V and for V' (-1: none)
rng = np.random.default_rng(seed)
C1 = 5.0
c = (1, 1)
V = Shape(L, {cc: K for cc in CORN}); Vp = V.cut(c)
# annulus: l1-distance <= 5 from Z
dist = {z: 0 for z in V.Z}; lay = list(V.Z)
for r in range(1, 6):
    new = []
    for x in lay:
        for y in nb(x):
            if y in V.Vs and y not in dist and y != (0, 0): dist[y] = r; new.append(y)
    lay = new
sites = list(dist); ix = {x: i for i, x in enumerate(sites)}; n = len(sites)
A = np.zeros((n, n))
for x in sites:
    for y in nb(x):
        if y in ix: A[ix[x], ix[y]] = 1
inner = [ix[x] for x in lay]                 # last layer: couple to a random real symmetric matrix = deep interior
R0 = rng.normal(size=(len(inner),)*2); R0 = (R0+R0.T)/2/np.sqrt(len(inner))
A[np.ix_(inner, inner)] += R0
iz = np.array([ix[z] for z in V.Z]); nz = len(iz)
iY = np.array([ix[y] for y in V.Y]); iF = np.array([ix[x] for x in V.front[c]])
iY2 = np.array([ix[y] for y in Vp.Y]); iF2 = np.array([ix[x] for x in Vp.front[c]])
nb_ = nz//3
free2 = np.array([i for i in range(n)])      # v'' also free on the front (the true potentials of the front are arbitrary)
def unpack(p):
    R = p[:nz*nz].reshape(nz, nz); B = p[nz*nz:nz*nz+nz*nb_].reshape(nz, nb_)
    q1 = p[nz*nz+nz*nb_:nz*nz+nz*nb_+n]; q2 = p[-n:]
    return R, B, q1, q2
def part(Th, q, iY_, iF_, xd):
    N = A.astype(complex); N[np.ix_(iz, iz)] -= Th
    N[np.arange(n), np.arange(n)] += C1*np.tanh(q)
    if xd >= 0:                               # delete the site: inverse of the compression, 0 on the deleted site
        d = iF_[xd]; N[d, :] = 0; N[:, d] = 0; N[d, d] = 1
        G = np.linalg.inv(N); G[d, d] = 0; iF_ = np.delete(iF_, xd)
    else: G = np.linalg.inv(N)
    P = G[np.ix_(iY_, iF_)]
    J = (abs(P)**2).sum()
    H = G[:, iF_]@P.conj().T@G[iY_, :]
    Hz = H[np.ix_(iz, iz)]
    return J, Hz+Hz.T, -2*np.real(np.diag(H))*C1*(1-np.tanh(q)**2), abs(P).max()
def fun(p):
    R, B, q1, q2 = unpack(p)
    Th = (R+R.T)/2+1j*B@B.T
    J1, H1, g1, m1 = part(Th, q1, iY, iF, X1)
    J2, H2, g2, m2 = part(Th, q2, iY2, iF2, X2)
    H = H1+H2
    fun.m = (m1, m2)
    J = J1+J2
    g = np.concatenate([np.real(H).ravel(), (-2*np.imag(H)@B).ravel(), g1, g2])
    # work with log J: scale-free descent
    return np.log(J), g/J
p0 = np.concatenate([rng.normal(size=nz*nz)*0.5, rng.normal(size=nz*nb_)*0.2, rng.normal(size=2*n)*0.3])
# gradient check
f0, g0 = fun(p0)
d = rng.normal(size=p0.size); h = 1e-6
num = (fun(p0+h*d)[0]-fun(p0-h*d)[0])/(2*h)
print('grad check', num, g0@d, 'n', n, 'nz', nz)
import time
t0 = time.time(); cnt = [0]
def cb(xk):
    cnt[0] += 1
    if cnt[0] % 100 == 0: print('  it', cnt[0], 'max|G_v(Y,f)| %.2e  max|G_v2(Yp,fp)| %.2e  time %.0f' % (*fun.m, time.time()-t0), flush=True)
res = minimize(fun, p0, jac=True, method='L-BFGS-B', callback=cb, options=dict(maxiter=iters, maxfun=iters*2, maxcor=30, ftol=1e-13, gtol=1e-12))
fun(res.x)
R, B, q1, q2 = unpack(res.x)
print('X=%d X\'=%d' % (X1, X2), end=' '); print('L %d K %d seed %d: max|G_v(Y,f)| = %.3e, max|G_v\'\'(Y\',f\')| = %.3e, J = %.3e, ||Theta|| = %.2e, it %d' % (L, K, seed, *fun.m, np.exp(res.fun), np.linalg.norm((R+R.T)/2+1j*B@B.T, 2), res.nit))
