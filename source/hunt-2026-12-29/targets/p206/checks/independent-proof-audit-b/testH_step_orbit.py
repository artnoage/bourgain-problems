# Test H: one complete step (6.2, 6.3, 6.7 - 6.9) on ONE orbit of H(5,3), idealised gadget; target Gamma = 0.
# Every active line is one wave with its own carrier phase z (|z| = 1, independent, as for dissociated carriers).
import numpy as np, itertools, sys
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, vstack, csr_matrix
K = 5; m = 3; h = float(sys.argv[1]); Xi = 6.0; theta = float(sys.argv[2]); rng = np.random.default_rng(1)
S = K**m; n = K*S; p0 = 1/(K+1); j = np.arange(K)
g = np.linspace(0, 2*np.pi, 40001); cdf = (g+np.sin(3*g)/6)/(2*np.pi)
Psi = np.interp(rng.uniform(size=(K, S)), cdf, g).reshape(-1); u = np.exp(1j*Psi)
dig = np.array(list(itertools.product(range(K), repeat=m))); pw = K**np.arange(m-1, -1, -1)
T1 = lambda x: np.clip(2-np.abs(x), 0, 1); T = lambda x: np.clip(1-np.abs(x), 0, None)
def S_alpha(alpha, a):                                    # multiplies the character j -> e(cj/K) by alpha(c)
    F = np.fft.fft(a)/K                                   # a_j = sum_c F_c e(cj/K)
    return np.fft.ifft(alpha*F)*K
lines = []                                                # (idx[5], w, a[5], Sa[5])
for v in dig:
    idx = np.stack([jj*S+((dig+jj*v) % K)@pw for jj in range(K)], 1)
    psi = Psi[idx]; xi = 1/np.tan(psi); z = np.tan(psi)
    C0 = xi.mean(1); Wc = np.prod(T1(xi/Xi), 1); Wt = np.prod(T1(z/Xi), 1)
    a0 = 1j*(xi+1j)
    al = -np.ones(K); al[1] = 1; al_t = np.ones(K); al_t[0] = -1
    fam = [(Wc, C0, a0*np.exp(2j*np.pi*j/K), al), (Wt, z.mean(1), 1+1j*z, al_t)]
    for r in range(1, (K-1)//2+1):
        Cr = (xi*np.exp(-2j*np.pi*r*j/K)).mean(1); ga = np.angle(Cr)
        al2 = al.copy(); al2[1+r] = 1
        for s in (1, -1):
            hh = (np.exp(2j*np.pi*j/K)-s*np.exp(1j*ga)[:, None]*np.exp(2j*np.pi*(1+r)*j/K))/np.sqrt(2)
            fam.append((Wc*np.clip(np.abs(Cr)-1, 0, 1), C0-s*np.abs(Cr), a0*hh, al2))
    for W, kap, a, alpha in fam:
        w = W*T(kap/h)/h
        for i in np.flatnonzero(w > 0):
            lines.append((idx[i], w[i], a[i], S_alpha(alpha, a[i])))
nc = len(lines); I = np.array([l[0] for l in lines]); w = np.array([l[1] for l in lines]); a = np.array([l[2] for l in lines]); Sa = np.array([l[3] for l in lines])
M = coo_matrix(((p0*np.abs(a)**2*w[:, None]/S).ravel(), (I.ravel(), np.repeat(np.arange(nc), K))), shape=(n, nc)).tocsr()
prof = np.asarray(M.sum(1)).ravel(); s2 = np.sin(2*Psi); s1 = np.sin(Psi)
e0 = theta*rng.choice([-1.0, 1.0], size=n)                # perturbation e_0 of (H1)
beta = np.mean((prof+e0)*s2)/(2*np.mean(s1*s2))           # b_0 = delta*beta
e = prof+e0-2*beta*s1-prof                                # e = g_3/delta - E[w]
A = vstack([hstack([M, csr_matrix((n, 1))]), hstack([-M, csr_matrix((n, 1))])]).tocsr()
Id = coo_matrix((np.ones(nc), (np.arange(nc), np.arange(nc))), shape=(nc, nc)); o = csr_matrix(-np.ones((nc, 1)))
A = vstack([A, hstack([Id, o]), hstack([-Id, o])]).tocsr(); tol = 1e-3*theta
r = linprog(np.r_[np.zeros(nc), 1.0], A_ub=A, b_ub=np.concatenate([e+tol, -e+tol, np.zeros(2*nc)]), bounds=[(None, None)]*nc+[(0, None)], method='highs')
s = r.x[:-1]; print("h=%g: %d waves, LP status %d, max|Omega'|/w = %.3f (must be <= 1), theta = %g" % (h, nc, r.status, r.x[-1], theta))
Om = (1+s)*w; assert Om.min() >= 0
# good directions for the harmonics: for every line the best of 40 random v'
best = []
def quality(pts, vp):
    q = np.inf
    for pt in pts:
        i0, d0 = divmod(pt, S); ln = [((i0+jj) % K)*S+((dig[d0]+jj*vp) % K)@pw for jj in range(K)]
        om = Psi[ln]; Th = np.cos(om[0])+np.sin(om[0])*np.sum(1/np.tan(om[1:])); q = min(q, np.abs(np.sin(om[1:])).min(), abs(Th))
    return q
for l in range(nc):
    c = [(quality(I[l], vp), tuple(vp)) for vp in dig[rng.integers(0, S, 40)]]; best.append(max(c))
print("c_1 of the chosen directions v': min %.3f, median %.3f" % (min(b[0] for b in best), np.median([b[0] for b in best])))
al = -np.ones(K); al[1] = 1
kal = np.array([np.mean(al*np.exp(-2j*np.pi*np.arange(K)*q/K)) for q in range(K)]); Smat = np.array([[kal[(l-q) % K] for l in range(K)] for q in range(K)])
sol = {}
at = [[] for _ in range(n)]
for l in range(nc):
    for q in range(K): at[I[l, q]].append((l, q))
print("waves through a point: max %d, mean %.1f" % (max(map(len, at)), np.mean(list(map(len, at)))))
def run(delta, seed, weights, harmonics=True, slow=True):
    rg = np.random.default_rng(seed); z = np.exp(2j*np.pi*rg.uniform(size=nc)); c = np.sqrt(delta*p0*weights/(2*S))
    f = np.sqrt(1-delta*(prof+e0))*u; f3 = f+1j*delta*beta if slow else f
    Aw = c[:, None]*a; Ah = c[:, None]*np.conj(Sa)
    Z = np.zeros(n, complex); np.add.at(Z, I, Aw*z[:, None]+Ah*np.conj(z)[:, None]); Z2 = np.zeros(n, complex)
    if harmonics:
        for pt in range(n):
            L = at[pt]
            for x, (l, q) in enumerate(L):                # iota(r) = l ; partners with smaller index and r = 2k
                B, Bh = Aw[l, q], Ah[l, q]; Tt = B*np.conj(Bh)*z[l]**2
                for (l2, q2) in L[:x]:
                    Tt += (B*np.conj(Aw[l2, q2])+np.conj(Bh)*Ah[l2, q2])*z[l]*np.conj(z[l2])+(B*np.conj(Ah[l2, q2])+np.conj(Bh)*Aw[l2, q2])*z[l]*z[l2]
                key = (pt, best[l][1])
                if key not in sol:
                    i0, d0 = divmod(pt, S); ln = [((i0+jj) % K)*S+((dig[d0]+jj*np.array(best[l][1])) % K)@pw for jj in range(K)]
                    mat = np.diag(np.conj(u[ln]))+np.diag(u[ln])@Smat; sol[key] = (ln, np.linalg.inv(mat)[:, 0])
                ln, G = sol[key]; D = -Tt*G; Dh = -u[ln]**2*np.conj(D); Dh[0] -= u[ln[0]]*np.conj(Tt); Z2[ln] += D+Dh
    fp = f3+Z+Z2; first = 2*np.real(np.conj(u)*Z)
    return np.abs(fp)**2-1, first, np.abs(Z).max(), np.abs(Z2).max()
print("defect before the step: sup|1-|f|^2|/delta = %.2f" % np.abs(prof+e0).max())
for delta in (1e-3, 1e-5, 1e-7, 1e-9):
    out = [run(delta, sd, Om) for sd in range(3)]
    full = max(np.abs(o[0]).max() for o in out)/delta; fo = max(np.abs(o[1]).max() for o in out)/delta; rest = max(np.abs(o[0]-o[1]).max() for o in out)/delta
    nb = max(np.abs(o[0]-o[1]).max() for o in [run(delta, sd, w) for sd in range(1)])/delta
    nh = max(np.abs(o[0]-o[1]).max() for o in [run(delta, sd, Om, harmonics=False) for sd in range(1)])/delta
    print("delta=%.0e  (|f+|^2-1)/delta: first order %.3f = %.2f h delta^-1/2 ; rest %.4f ; rest with Omega=w only %.4f ; rest without Z_2 %.2f ; |Z| %.1e |Z2| %.1e" % (delta, fo, fo/(h*delta**-0.5), rest, nb, nh, out[0][2], out[0][3]))
