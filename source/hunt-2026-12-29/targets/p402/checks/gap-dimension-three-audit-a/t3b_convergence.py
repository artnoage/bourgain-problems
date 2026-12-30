"""Audit A, test 3b: two checks on test 3.
(1) Is the enumeration complete in the case of the linked circles? (Test 3 stops after the first level at which 4e6 elements are reached.)
(2) Does Q(rho) for the circle with |p-y| constant level off when tau decreases? (Test 3: 0.272, 0.281, 0.289 at rho=0.1.)
Here the enumeration runs until no word is left (cap 1e9), so every window is complete: lambda decreases along a reduced word up to a
bounded factor, which is tested below by lowering the cut-off lam_min by a factor 'slack'."""
import numpy as np, sys, time
import t3_prop6_groups as T3

e1, e2, e3 = np.eye(3)
circ = lambda t: np.array([np.cos(t), np.sin(t), 0.])


def fuchs(tp, tq, r):
    P, Q = np.sqrt(1 + r * r) * circ(tp), np.sqrt(1 + r * r) * circ(tq); a = tp - tq
    R = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1.]])
    n = np.array([-np.sin(tq), np.cos(tq), 0]); S = np.eye(3) - 2 * np.outer(n, n)
    return dict(p=P, q=Q, l=r * r, O=R @ S)


def run(name, gens, pts, taus, K=2.0, c1=0.15, slack=1.0):
    t0 = time.time(); p, q, l = T3.enumerate_group(gens, min(taus) / K / slack, cap=10 ** 9)
    print(f'== {name}: elements {len(l)}, slack {slack:g}, {time.time()-t0:.0f}s', flush=True)
    for nm, y, x in pts:
        for tau in taus:
            m = (l > tau / K) & (l < K * tau); w = m.sum()
            dp = np.linalg.norm(p[m] - y, axis=1); dq = np.linalg.norm(q[m] - x, axis=1); k = (dp > c1) & (dq > c1)
            z = l[m][k] / tau / dp[k] ** 2 / dq[k] ** 2; z = z / np.median(z)
            rh = [r for r in (1, .3, .1, .03, .01) if r >= tau ** (1 / 6)]
            print(f'   {nm:26s} tau={tau:.0e} window {w:8d}: ' + ' '.join(f'Q({r:g})={T3.conc(z, r)/w:.3f}' for r in rh), flush=True)


if __name__ == '__main__':
    F = [fuchs(0.2, 2.9, .40), fuchs(1.5, 4.4, .36), fuchs(3.7, 5.4, .30)]
    pts = [('x=y=centre (|p-y| const)', 0 * e1, 0 * e1), ('x=y on the circle', circ(1.0), circ(1.0))]
    run('circle', F, pts, [1e-6, 1e-7, 1e-8, 1e-9, 3e-10], slack=4.0)
    run('circle', F, pts, [1e-9, 1e-10, 1e-11], slack=1.0)
    rng = np.random.default_rng(5); far = np.array([3., 2., 5.])
    zz = [-2.2, -.6, .7, 2.3]; tt = [0.3, 1.9, 3.5, 5.0]
    # the same random orthogonal matrices as in test 3 (there two draws per element of the perturbed circle group come first)
    for i in range(3): rng.normal(size=3); rng.normal(size=3); T3.orth(rng, (-1) ** i)
    Lk = [dict(p=circ(tt[i]), q=zz[i] * e3, l=.16, O=T3.orth(rng, (-1) ** i)) for i in range(4)]
    pl = [('y on axis, x on circle', 0.05 * e3, circ(2.7)), ('x=y=centre', 0 * e1, 0 * e1), ('x,y far', far, -far)]
    run('linked circles', Lk, pl, [1e-6, 1e-8, 3e-10])
