# Condition (G6) and the use of Lemma 7 in Lemma 8 for Bernoulli potentials.
# theta_ik = tau_ik(w)^2/tau_ik(w')^2, tau_ik(v) = <a*_{i,k+1}, A_{lambda_i}(v) a_ik>.
# (A) empirical probability of |theta_ik-theta_jk| >= t for several t and energy distances;
# (B) r=14 sites: largest proportion (over adversarial b) of subsets S with |sum b_i prod_{k in S} theta_ik| <= eps*max_i|b_i|.
import numpy as np, itertools
rng = np.random.default_rng(21)
def A(e, v): return np.array([[e-v, -1.0], [1.0, 0.0]])
def direction(e, w, x, transpose=False):
    x = np.array(x, float)
    seq = w[::-1] if transpose else w
    for v in seq:
        M = A(e, v); x = (M.T if transpose else M)@x; x /= np.linalg.norm(x)
    return x
def thetas(lam, letters, r, d):
    L = np.array(letters, float)
    segs = [rng.choice(L, d) for _ in range(r+1)]
    w = rng.choice(L, r); wp = rng.choice(L, r)
    th = np.empty((len(lam), r))
    for i, e in enumerate(lam):
        for k in range(r):
            a = direction(e, segs[k], [1, 0]); s = direction(e, segs[k+1], [1, 0], True)
            t = s@A(e, w[k])@a; tp = s@A(e, wp[k])@a
            th[i, k] = t*t/(tp*tp)
    return th, w != wp
print('(A) proportion of sites with |theta_i-theta_j| >= t (all sites; about half of them have w=w\' and theta=1)')
for letters in [(1, -1), (0, 1), (0, 3), (2, -2)]:
    for de in (None, 1e-2, 1e-4, 1e-6):
        res = []
        for rep in range(12):
            e1 = rng.uniform(-2, 2)+rng.choice(letters)*rng.integers(0, 2)
            e2 = rng.uniform(-2, 2) if de is None else e1+de
            th, ne = thetas([e1, e2], letters, 60, 60)
            res.append(np.abs(th[0]-th[1])/(1 if de is None else de))
        res = np.concatenate(res)
        print(' letters', letters, 'distance', 'random' if de is None else de, ' t/distance:', ' '.join('%g:%.2f' % (t, (res >= t).mean()) for t in (1, .1, .01, .001)))
# exceptional energies for +-1 and {0,1}: e.g. E=0
for letters, lam in [((1, -1), (0.0, 1.0)), ((1, -1), (0.0, -0.0+1e-3)), ((0, 1), (0.0, 1.0)), ((0, 1), (0.5, -0.5)), ((1, -1), (1.0, -1.0))]:
    th, ne = thetas(lam, letters, 600, 60)
    res = np.abs(th[0]-th[1]); print(' special energies', letters, lam, ' '.join('%g:%.2f' % (t, (res >= t).mean()) for t in (1, .1, .01, .001, 1e-6)))
print('(B) adversarial b, r=14')
r = 14
masks = np.array(list(itertools.product([0, 1], repeat=r)), float)
for letters in [(1, -1), (0, 1), (0, 3), (2, -2)]:
    for q in (2, 3, 4):
        worst = {1e-3: 0, 1e-6: 0, 1e-9: 0}
        for rep in range(6):
            lam = rng.uniform(-2, 2, q)
            th, ne = thetas(lam, letters, r, 60)
            V = np.exp(masks@np.log(th).T)             # 2^r x q
            for _ in range(150):
                sub = rng.choice(len(V), q-1, replace=False)
                M = V[sub]/np.linalg.norm(V[sub], axis=1)[:, None]
                b = np.linalg.svd(np.vstack([M, np.zeros((1, q))]))[2][-1]
                b = b/np.abs(b).max()
                s = np.abs(V@b)
                for e in worst: worst[e] = max(worst[e], (s <= e).mean())
        print(' letters', letters, 'q=%d' % q, ' largest proportion of small sums:', ' '.join('eps=%g:%.3f' % (e, worst[e]) for e in worst), ' (1-1/(4q)=%.3f)' % (1-1/(4*q)))
