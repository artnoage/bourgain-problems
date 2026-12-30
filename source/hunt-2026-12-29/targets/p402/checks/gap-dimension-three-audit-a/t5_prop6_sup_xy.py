"""Audit A, test 5: Proposition 6 with the supremum over y,x: random search + local refinement of (y,x) in B(0,2.5) which maximises
Q(rho)=max_t #{b in window: |p_b-y|,|q_b-x|>=c1, |zeta/median-t|<=rho} / #window, for fixed groups (same generators as in t3)."""
import numpy as np
from t3_prop6_groups import enumerate_group, orth, J

rng = np.random.default_rng(5); e3 = np.eye(3)[2]
circ = lambda t: np.array([np.cos(t), np.sin(t), 0.])


def fuchs(tp, tq, r):
    P, Q = np.sqrt(1 + r * r) * circ(tp), np.sqrt(1 + r * r) * circ(tq); a = tp - tq
    R = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1.]]); u = np.array([-np.sin(tq), np.cos(tq), 0])
    return dict(p=P, q=Q, l=r * r, O=R @ (np.eye(3) - 2 * np.outer(u, u)))


F = [fuchs(0.2, 2.9, .40), fuchs(1.5, 4.4, .36), fuchs(3.7, 5.4, .30)]
zz = [-2.2, -.6, .7, 2.3]; tt = [0.3, 1.9, 3.5, 5.0]
Lk = [dict(p=circ(tt[i]), q=zz[i] * e3, l=.16, O=orth(rng, (-1) ** i)) for i in range(4)]
dirs = np.array([[1, 1, 1], [-1, -1, 1], [1, -1, -1], [-1, 1, -1]]) / np.sqrt(3)
Te = [dict(p=dirs[0], q=dirs[1], l=.2, O=orth(rng)), dict(p=dirs[2], q=dirs[3], l=.2, O=orth(rng, -1))]
c1 = .15


def Q(yx, p, q, l, rho):
    dp = np.linalg.norm(p - yx[:3], axis=1); dq = np.linalg.norm(q - yx[3:], axis=1); m = (dp >= c1) & (dq >= c1)
    if m.sum() < 50: return 0.
    z = l[m] / dp[m] ** 2 / dq[m] ** 2; z = np.sort(z / np.median(z)); j = np.searchsorted(z, z + 2 * rho, side='right')
    return (j - np.arange(len(z))).max() / len(l)


for name, G, tau in (('circle', F, 1e-9), ('linked circles', Lk, 1e-8), ('tetrahedron 0.2', Te, 1e-11)):
    p, q, l = enumerate_group(G, tau / 2); m = (l > tau / 2) & (l < 2 * tau); p, q, l = p[m], q[m], l[m]
    if len(l) > 40000:
        k = rng.choice(len(l), 40000, replace=False); p, q, l = p[k], q[k], l[k]
    out = []
    for rho in (.3, .1, .05):
        c = [(Q(v, p, q, l, rho), v) for v in rng.uniform(-1.5, 1.5, size=(500, 6))]
        c += [(Q(v, p, q, l, rho), v) for v in np.zeros((1, 6))]
        c.sort(key=lambda t: -t[0]); best, v = c[0]
        for start in c[:4]:
            b, v0 = start; s = .4
            for _ in range(250):
                w = v0 + s * rng.normal(size=6); w = np.clip(w, -2.5, 2.5); f = Q(w, p, q, l, rho)
                if f > b: b, v0 = f, w
                else: s = max(s * .98, 1e-3)
            if b > best: best, v = b, v0
        out.append((rho, best, np.round(v, 2)))
    print(f'{name}: tau={tau:.0e} (tau^(1/6)={tau**(1/6):.3f}), window {len(l)}')
    for r, b, v in out: print(f'   rho={r:4.2f}: sup over (y,x) found = {b:.3f} at y={v[:3]}, x={v[3:]}')
    e = np.log(out[0][1] / out[-1][1]) / np.log(out[0][0] / out[-1][0]); print(f'   effective exponent between rho=0.3 and 0.05: {e:.2f}')
