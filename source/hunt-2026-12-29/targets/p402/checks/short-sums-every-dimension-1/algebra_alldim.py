"""Checks of identities and of the elementary inequalities used in 3.4, 3.7, 4 and in the second derivation of 3.7 (random and adversarial configurations)."""
import numpy as np, itertools
from scipy.optimize import minimize
rng = np.random.default_rng(3)

# 1. (3.2), u_omega: |y+t om - w|^2 = N |1-t u|^2 for real t, |u|^2 = 1/N, 1/u -> (<om,p>, N)
err = 0
for d in (2, 3, 5):
    for _ in range(2000):
        p = rng.normal(size=d); q = abs(rng.normal())*rng.integers(0, 2); om = rng.normal(size=d); om /= np.linalg.norm(om); t = rng.normal()
        N = p@p+q*q; s = om@p; u = (s+1j*np.sqrt(max(N-s*s, 0)))/N
        err = max(err, abs((np.sum((t*om-p)**2)+q*q)/(N*abs(1-t*u)**2)-1), abs(abs(u)**2*N-1), abs((1/u).real-s)/(1+abs(s)))
print('1. (3.2)/u_omega: largest relative error %.1e' % err)

# 2. (4.1): log|x-w| = A(w)+B(x) for x in S, w in the dual circle: rank of the matrix log|x_i-w_j| - row/column means
worst = 0
for d in (2, 3, 5):
    for it in range(300):
        x1 = rng.normal(size=d); hyper = it % 3 == 0
        if hyper:
            e = rng.normal(size=d); e /= np.linalg.norm(e); X = rng.normal(size=(40, d)); X = X-np.outer((X-x1)@e, e); ph = np.pi*rng.random(40)
            Wp = x1+np.cos(ph)[:, None]*e; Wq = np.sin(ph)
        else:
            R = np.exp(rng.normal(size=1)[0]*1.5); e = rng.normal(size=d); e /= np.linalg.norm(e); xc = x1-R*e; Y = rng.normal(size=(40, d)); X = xc+R*Y/np.linalg.norm(Y, axis=1)[:, None]
            A0 = np.sqrt(1+R*R); ph = np.pi*rng.random(40); Wp = xc+(A0+np.cos(ph))[:, None]*e; Wq = np.sin(ph)
            assert abs(np.linalg.norm(xc+A0*e-x1)-(A0-R)) < 1e-9 and A0-R <= 1
        L = 0.5*np.log(((X[:, None]-Wp[None])**2).sum(2)+Wq[None]**2); L = L-L.mean(1, keepdims=True); L = L-L.mean(0, keepdims=True); worst = max(worst, abs(L).max())
print('2. (4.1): largest deviation from A(w)+B(x): %.1e' % worst)

# 3. f = ||D|^2+q'^2-q^2| + q|D| >= c (|D|^2+(q-q')^2) for q,q'>=0 (homogeneous of degree 2): minimum on a grid of the simplex
g = np.linspace(0, 1, 2001); D, q = np.meshgrid(g, g); qq = 1-D-q; k = qq >= -1e-12; D, q, qq = D[k], q[k], np.maximum(qq[k], 0)
f = abs(D**2+qq**2-q**2)+q*D; th = D**2+(q-qq)**2; r = f[th > 1e-9]/th[th > 1e-9]
print('3. min f/theta^2 on a grid: %.4f (the proof gives >= 1/6 up to the limit case)' % r.min())
# without the condition q'>=0 (point below R^d) the inequality fails: q'=-q, D=0
print('   for q=1, q\'=-1, D=0: f=0, theta^2=4, so the condition q,q\'>=0 is needed (it is used in the note as Im u >= 0)')

# 4. separation in 3.7: max(|p-p'|,|N-N'|)/|w-w'|^2 bounded below for w,w' in the half ball |w|<=2
def sep(v, d=2):
    p, p2 = v[:d], v[d:2*d]; q, q2 = abs(v[2*d]), abs(v[2*d+1]); th = np.sum((p-p2)**2)+(q-q2)**2
    return max(np.linalg.norm(p-p2), abs(p@p+q*q-p2@p2-q2*q2))/max(th, 1e-300)+10*max(0, p@p+q*q-4)+10*max(0, p2@p2+q2*q2-4)
b = min(minimize(sep, rng.normal(size=6), method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-10, fatol=1e-12)).fun for _ in range(200))
print('4. separation: smallest value found of max(|p-p\'|,|N-N\'|)/|w-w\'|^2 in the half ball of radius 2: %.4f' % b)

# 5. the statement of the second derivation: max_l prod_{l'} |w_l-w0_{l'}|^2 <= C max_{1<=|beta|<=2k}|P_beta(D)-P_beta(D0)| ; adversarial search for large ratios, d=2
def coeffs(P, Q, order):
    """Taylor coefficients of sum_l log l_{w_l}(v) at v=0 up to the given order, d=2; returns array [i,j]"""
    n = order+1; tot = np.zeros((n, n))
    for (a, b), q in zip(P, Q):
        N = a*a+b*b+q*q; s = np.zeros((n, n)); s[1, 0] = -2*a/N; s[0, 1] = -2*b/N; s[2, 0] += 1/N; s[0, 2] += 1/N
        pw = np.zeros((n, n)); pw[0, 0] = 1
        for m in range(1, order+1):
            new = np.zeros((n, n))
            for i, j in ((1, 0), (0, 1), (2, 0), (0, 2)): new[i:, j:] += s[i, j]*pw[:n-i, :n-j]
            pw = new; tot += (-1)**(m+1)/m*pw
    i, j = np.indices((n, n)); return np.where((i+j <= order) & (i+j >= 1), tot, 0)
def conf(v, k):
    v = v.reshape(k, 3); r = np.sqrt((v**2).sum(1)); rr = 1+np.tanh(r); v = v/np.maximum(r, 1e-12)[:, None]*rr[:, None]; return v[:, :2], abs(v[:, 2])     # 1<=|w-y_*|<=2, q>=0
def neglogratio(v, k):
    P, Q = conf(v[:3*k], k); P0, Q0 = conf(v[3*k:], k); d2 = ((P[:, None]-P0[None])**2).sum(2)+(Q[:, None]-Q0[None])**2
    den = abs(coeffs(P, Q, 2*k)-coeffs(P0, Q0, 2*k)).max(); return -np.log(max(np.prod(d2, 1).max(), 1e-300)/max(den, 1e-300))
for k in (1, 2, 3):
    best = -1e9; rnd = []
    for it in range(60):
        v = rng.normal(size=6*k)*1.5
        if it % 4 == 1: v[3*k:] = v[:3*k]+10.0**rng.uniform(-5, -1)*rng.normal(size=3*k)
        if it % 4 == 2: v[2::3] = 0; v = v+1e-3*rng.normal(size=6*k)
        rnd.append(-neglogratio(v, k)); s = minimize(neglogratio, v, args=(k,), method='Nelder-Mead', options=dict(maxiter=1500*k, maxfev=1500*k)); best = max(best, -s.fun)
    print('5. k=%d: ratio max_l prod|w_l-w0_l\'|^2 / max|Delta P_beta|: random start up to %.2f, after adversarial search %.2f (bounded, as proved)' % (k, np.exp(max(rnd)), np.exp(best)), flush=True)
