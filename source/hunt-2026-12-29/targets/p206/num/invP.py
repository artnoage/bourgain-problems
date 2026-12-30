"""q=2, class 0 equal up to a constant P != 0 (exceptional n in all classes), odd class: g_1 = a u + b v, f_1 = u+v.
K_P = {(u,w)} : |f0 +- (u+v)| = 1, |f0+P +- (a u + b v)| = 1, w = conj(v).  Is there a polynomial in (u,w) real on K_P?"""
import numpy as np, itertools
def sample(a, b, P, n, rng):
    z = rng.normal(size=(n, 6))*0.8                       # f0,u,v real/imag
    def res(z):
        f0 = z[:, 0]+1j*z[:, 1]; u = z[:, 2]+1j*z[:, 3]; v = z[:, 4]+1j*z[:, 5]
        L = [f0+u+v, f0-u-v, f0+P+a*u+b*v, f0+P-a*u-b*v]; C = [(1, 1, 1), (1, -1, -1), (1, a, b), (1, -a, -b)]
        r = np.stack([abs(l)**2-1 for l in L], 1)
        J = np.stack([np.stack(sum([[2*(np.conj(l)*c).real, 2*(np.conj(l)*1j*c).real] for c in cc], []), 1) for l, cc in zip(L, C)], 1)
        return r, J
    for it in range(300):
        r, J = res(z)
        if abs(r).max() < 1e-14: break
        st = np.einsum('nij,nj->ni', np.linalg.pinv(J, rcond=1e-8), r); m = abs(st).max(1, keepdims=True)
        z = z-st*np.minimum(1, 0.5/np.maximum(m, 1e-300))
    r, J = res(z); ok = abs(r).max(1) < 1e-13; z = z[ok]
    return z[:, 2]+1j*z[:, 3], z[:, 4]-1j*z[:, 5]
def nul(a, b, P, D, rng):
    ex = [(i, j) for i in range(D+1) for j in range(D+1) if i+j <= D]; n = 8*len(ex)+100
    u, w = sample(a, b, P, n, rng); s = 1.3
    C = np.stack([(s*u)**i*(s*w)**j for i, j in ex], 1); A = np.concatenate([C.imag, C.real], 1); nr = np.linalg.norm(C, axis=0); A = A/np.concatenate([nr, nr])
    sv = np.linalg.svd(A, compute_uv=False); t = 1e-9*sv[0]; return (sv < t).sum()-1, sv[sv >= t].min()/sv[0], len(u), len(ex)
rng = np.random.default_rng(5)
for name, a, b in [("signs a=1,b=-1 (B2)", 1, -1), ("a=-i,b=i (++--|+--+)", -1j, 1j), ("a=1,b=i", 1, 1j), ("a=e(.1),b=e(.37)", np.exp(.2j*np.pi), np.exp(.74j*np.pi)), ("a=e(.2),b=-e(.2)", np.exp(.4j*np.pi), -np.exp(.4j*np.pi))]:
    for P in (0.0, 0.3+0.2j):
        print("%-24s P=%s" % (name, P), "  ".join("deg<=%d: %d (gap %.0e, %d pts)" % ((D,)+nul(a, b, P, D, rng)[:3]) for D in (2, 4, 6, 8)))
