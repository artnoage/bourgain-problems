"""End-to-end numerical test of 5.2 and 5.3 (d=2): the sum over gamma equals the double sum over (i,g) with the
weights Theta_i(p_g) (Corollary 3, exact) and Theta_i(Z_g) (Corollary 4, error <= C X^delta s^2); and the exact
variant for Corollary 4 with Theta_i(p_g), used in my second derivation (roles of s and t exchanged).
Group: reflection group of 5 disjoint discs in R^2 (torsion, orientation reversing elements).  Floating point; no proof."""
import numpy as np, math
G = [((1., 0.), .5), ((-.5, .85), .45), ((-.6, -.75), .45), ((.2, -.1), .25), ((.35, 1.15), .35)]
A = np.array([a for a, _ in G]); R2 = np.array([r*r for _, r in G])
for i in range(5):
    for j in range(i): assert np.hypot(*(A[i]-A[j])) > G[i][1]+G[j][1], (i, j, np.hypot(*(A[i]-A[j])), G[i][1]+G[j][1])
def inv(j, P):                       # P: array (...,3), last coordinate = height
    v = P - np.append(A[j], 0.); return np.append(A[j], 0.) + R2[j]*v/np.sum(v*v, -1, keepdims=True)
def act(w, P):
    for j in reversed(w): P = inv(j, P)
    return P
# all elements with lambda >= lmin, by appending letters on the right: gamma*sigma_j
def elements(lmin):
    lev = [((j,), np.append(A[j], 0.), np.append(A[j], 0.), R2[j]) for j in range(5)]
    out = []
    while lev:
        new = []
        for w, p, q, l in lev:
            if l < lmin: continue
            out.append((w, p, q, l))
            for j in range(5):
                if j != w[-1]:
                    aj = np.append(A[j], 0.)
                    # lambda_{w j} = lambda_w lambda_j |p_j - q_w|^{-2};  p = w(a_j), q = sigma_j(q_w)
                    new.append((w+(j,), act(w, aj), inv(j, q), l*R2[j]/np.sum((aj-q)**2)))
        lev = new
    return out
def bump(x, a, b):                    # smooth, 1 for x<=a, 0 for x>=b
    y = np.clip((x-a)/(b-a), 1e-9, 1-1e-9)
    f = np.exp(-1/y); g = np.exp(-1/(1-y)); return np.where(x <= a, 1., np.where(x >= b, 0., g/(f+g)))
def chi(v):                           # smooth bump supported in [1/2,3]
    v = np.asarray(v, float); return np.where((v > .5) & (v < 3), np.exp(-1/np.maximum((v-.5)*(3-v), 1e-12)), 0.)
E = elements(1e-6)
P = np.array([e[1] for e in E]); Q = np.array([e[2] for e in E]); L = np.array([e[3] for e in E])
print('elements:', len(E))
# delta from the counting function
xs = np.array([1e-2, 1e-3, 1e-4]); print('counts', [(x, int((L > x).sum())) for x in xs])
delta = np.polyfit(np.log(1/xs), np.log([(L > x).sum() for x in xs]), 1)[0]; print('delta ~ %.3f' % delta)
o = np.array([.1, .3, .8])
O = np.array([act(e[0], o) for e in E])
def ch(P1, P2): return (np.sum((P1[..., :2]-P2[..., :2])**2, -1)+P1[..., 2]**2+P2[..., 2]**2)/(2*P1[..., 2]*P2[..., 2])
CH = ch(O, o)
limit = P[L < 1e-4]                   # approximates the limit set within 1e-4
def cover(t):
    pts = []; rest = limit.copy()
    while len(rest):
        x = rest[0]; pts.append(x); rest = rest[np.sum((rest-x)**2, -1) >= t*t]
    v = []
    for x in pts:
        idx = np.where((L > t/3) & (L < 3*t))[0]
        v.append(idx[np.argmin(np.sum((P[idx]-x)**2, -1))])
    return np.array(pts), np.array(v)
def psi_all(pts, x, t):               # matrix psi_i(x_n) of (1.6)
    D = np.sqrt(((x[:, None, :2]-pts[None, :, :2])**2).sum(-1))/t
    th = bump(D, 2., 4.); prod = np.cumprod(1-th, axis=1)
    return th*np.concatenate([np.ones((len(x), 1)), prod[:, :-1]], axis=1)
def run(X, T, s, t, K=1e5):
    pts, v = cover(t)
    # Corollary 3
    sel = chi(X*L) > 0
    lhs3 = np.sum(chi(X*L[sel])*np.exp(1j*T*np.log(L[sel])))
    q = np.where((L > s/K) & (L < K*s))[0]
    rhs3 = 0; rhs4 = 0; rhs4b = 0; npairs = 0; c2 = 9.
    Zg = O[q]*np.array([1, 1, 0.])
    for i, vi in enumerate(v):
        w = E[vi][0]
        with np.errstate(divide='ignore', invalid='ignore'):
            vp = act(w, P[q]); vz = act(w, Zg)
            same = np.sum((P[q]-Q[vi])**2, -1) < 1e-24          # v_i g = 1
            thp = np.where(same, 0., psi_all(pts, np.nan_to_num(vp, nan=1e9, posinf=1e9), t)[:, i])
            thz = np.where(same, 0., psi_all(pts, np.nan_to_num(vz, nan=1e9, posinf=1e9), t)[:, i])
            lam = L[vi]*L[q]/np.sum((P[q]-Q[vi])**2, -1)
        ok = thp > 0; npairs += int(ok.sum())
        if ok.any(): c2 = min(c2, np.sqrt(np.sum((P[q][ok]-Q[vi])**2, -1)).min())
        rhs3 += np.sum(thp[ok]*chi(X*lam[ok])*np.exp(1j*T*np.log(lam[ok])))
        wi = act(w[::-1], o); c = ch(wi, O[q])
        ok4 = thz > 0
        rhs4 += np.sum(thz[ok4]*chi(c[ok4]/X)*np.exp(1j*T*np.log(c[ok4])))
        rhs4b += np.sum(thp[ok]*chi(c[ok]/X)*np.exp(1j*T*np.log(c[ok])))
    lhs4 = np.sum(chi(CH/X)*np.exp(1j*T*np.log(CH)))
    N = X**delta
    print('X=%g T=%g s=%.4f t=%.4f: %d points x_i, pairs %d, c2>=%.2f | Cor.3: |sum|/X^d=%.4f, |diff|/X^d=%.1e | Cor.4: |sum|/X^d=%.4f, |diff|/X^d=%.1e (s^2=%.1e), exact variant %.1e'
          % (X, T, s, t, len(pts), npairs, c2, abs(lhs3)/N, abs(lhs3-rhs3)/N, abs(lhs4)/N, abs(lhs4-rhs4)/N, s*s, abs(lhs4-rhs4b)/N))
for X, T in ((300., 500.), (1000., 5000.), (3000., 20000.)):
    r = X**-.5
    run(X, T, r, r); run(X, T, 2*r, r/2); run(X, T, r/2, 2*r)
