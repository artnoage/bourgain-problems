"""Audit A, test 3: Proposition 6 for explicit Schottky groups in Isom(H^4) (reduced words, exact counting of a finite window).
For a window {b: tau/K <= lambda_b <= K tau} we compute  Q(rho)=max_t #{b: |zeta_tau(b;y,x)-t|<=rho} / #window
for tau^{1/6} <= rho <= 1 and several (y,x). The examples: limit set near / on a circle, y=x on the
axis of the circle (where |p-y| is constant), near a 2-sphere, near two linked circles, x=y in the limit set, x,y far away,
and a tetrahedral group with equal lambda (all |p_i-q_j| equal), which is the most concentrated example I could think of.
Double precision is enough: every element is stored as (p,q,O,lambda) and composed by (1.5)."""
import numpy as np, sys


def J(v): return v / (v * v).sum(-1, keepdims=True)


def orth(rng, sgn=1):
    q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    if np.linalg.det(q) * sgn < 0: q[:, 0] *= -1
    return q


class Els:
    def __init__(s, p, q, l, O, last): s.p, s.q, s.l, s.O, s.last = p, q, l, O, last
    def __len__(s): return len(s.l)


def right_mult(E, g):
    """all E*g with g=(p,q,l,O) one letter: uses (1.5)"""
    e = g['p'] - E.q; n2 = (e * e).sum(-1)
    p = E.p + E.l[:, None] * np.einsum('nij,nj->ni', E.O, J(e))
    lam = E.l * g['l'] / n2
    Re = np.eye(3) - 2 * np.einsum('ni,nj->nij', e, e) / n2[:, None, None]
    O = np.einsum('nij,njk,kl->nil', E.O, Re, g['O'])
    # q_{Eg}=g^{-1}(q_E) = q_g + l O^T J(q_E - p_g)
    q = g['q'] + g['l'] * J(E.q - g['p']) @ g['O']
    return p, q, lam, O


def inverse(g): return dict(p=g['q'], q=g['p'], l=g['l'], O=g['O'].T)


def enumerate_group(gens, lam_min, cap=4_000_000):
    L = []
    for g in gens: L += [g, inverse(g)]
    n = len(L); inv = [i ^ 1 for i in range(n)]
    cur = Els(np.array([g['p'] for g in L]), np.array([g['q'] for g in L]), np.array([g['l'] for g in L]), np.array([g['O'] for g in L]), np.arange(n))
    out_p, out_q, out_l = [cur.p], [cur.q], [cur.l]; tot = n
    while len(cur) and tot < cap:
        P, Q, La, O, last = [], [], [], [], []
        for j in range(n):
            m = cur.last != inv[j]
            sub = Els(cur.p[m], cur.q[m], cur.l[m], cur.O[m], None)
            if not len(sub): continue
            p, q, lam, o = right_mult(sub, L[j]); k = lam > lam_min
            P.append(p[k]); Q.append(q[k]); La.append(lam[k]); O.append(o[k]); last.append(np.full(k.sum(), j))
        cur = Els(np.concatenate(P), np.concatenate(Q), np.concatenate(La), np.concatenate(O), np.concatenate(last))
        out_p.append(cur.p); out_q.append(cur.q); out_l.append(cur.l); tot += len(cur)
    return np.concatenate(out_p), np.concatenate(out_q), np.concatenate(out_l)


def is_schottky(gens):
    c, r = [], []
    for g in gens: c += [g['p'], g['q']]; r += [np.sqrt(g['l'])] * 2
    c = np.array(c); r = np.array(r); D = np.linalg.norm(c[:, None] - c[None], axis=-1) + 1e9 * np.eye(len(c))
    return (D / (r[:, None] + r[None])).min()


def conc(z, rho):
    z = np.sort(z); j = np.searchsorted(z, z + 2 * rho, side='right'); return (j - np.arange(len(z))).max()


def report(name, gens, pts, taus, K=2.0, c1=0.15):
    sep = is_schottky(gens)
    p, q, l = enumerate_group(gens, min(taus) / K)
    line = f'== {name}: Schottky ratio {sep:.2f} (>1 needed); elements {len(l)}'
    ls = np.sort(l)[::-1]; N = lambda t: (l > t).sum()
    t1, t2 = min(taus) * 10, min(taus); line += f'; delta ~ {np.log(N(t2)/N(t1))/np.log(t1/t2):.3f}'
    print(line)
    for (nm, y, x) in pts:
        for tau in taus:
            m = (l > tau / K) & (l < K * tau); w = m.sum()
            dp = np.linalg.norm(p - y, axis=1); dq = np.linalg.norm(q - x, axis=1); m &= (dp > c1) & (dq > c1)
            z = l[m] / tau / dp[m] ** 2 / dq[m] ** 2
            if m.sum() < 200: continue
            z = z / np.median(z); rh = [r for r in (1, .3, .1, .03, .01, .003) if r >= tau ** (1 / 6)]
            print(f'   {nm:26s} tau={tau:.0e} window {w:7d}: ' + ' '.join(f'Q({r:g})={conc(z, r)/w:.3f}' for r in rh))


if __name__ == '__main__':
    rng = np.random.default_rng(5); e1, e2, e3 = np.eye(3); far = np.array([3., 2., 5.])
    circ = lambda t: np.array([np.cos(t), np.sin(t), 0.])
    taus = [1e-6, 1e-8, 3e-10]
    # reflection across the plane orthogonal to the chord composed so that the unit circle is preserved: g=(p,q,l,O) preserves the circle iff
    # it is the extension of an isometry of H^2; built from the inversion in the isometric circle of radius sqrt(l), orthogonal to the unit circle
    def fuchs(tp, tq, r, twist=0.0):
        # isometric spheres orthogonal to the unit circle: centre at distance sqrt(1+r^2) from 0, radius r
        P, Q = np.sqrt(1 + r * r) * circ(tp), np.sqrt(1 + r * r) * circ(tq)
        # inversion in the sphere (Q,r) followed by the isometry x-> P+O(x-Q); the latter preserves the unit circle iff OQ=P and O preserves the plane
        a = tp - tq
        R = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1.]])
        S = np.eye(3) - 2 * np.outer([-np.sin(tq), np.cos(tq), 0], [-np.sin(tq), np.cos(tq), 0])  # orientation inside the disc
        T = np.eye(3); T[2, 2] = np.sign(np.cos(twist)) if twist else 1
        return dict(p=P, q=Q, l=r * r, O=R @ S @ T)
    F = [fuchs(0.2, 2.9, .40), fuchs(1.5, 4.4, .36), fuchs(3.7, 5.4, .30)]
    # check invariance of the unit circle
    for g in F:
        t = np.linspace(0, 6, 7); X = np.array([circ(s) for s in t]); Y = g['p'] + g['l'] * J(X - g['q']) @ g['O'].T
        assert np.allclose(np.linalg.norm(Y, axis=1), 1) and np.allclose(Y[:, 2], 0)
    report('limit set on a circle (Fuchsian)', F, [('x=y=centre (|p-y| const)', 0 * e1, 0 * e1), ('x=y on the axis, h=0.7', .7 * e3, .7 * e3), ('x=y on the circle', circ(1.0), circ(1.0)), ('x,y far', far, -far)], taus)
    N = [dict(p=g['p'] + 1e-3 * rng.normal(size=3), q=g['q'] + 1e-3 * rng.normal(size=3), l=g['l'], O=orth(rng, (-1) ** i)) for i, g in enumerate(F)]
    report('poles near a circle, random O, one reversing', N, [('centre', 0 * e1, 0 * e1), ('x=y on the circle', circ(1.0), circ(1.0)), ('x,y far', far, -far)], taus)
    # two linked circles: p_i on the unit circle, q_i on the z-axis (|p-q|^2=1+z^2 is a product)
    zz = [-2.2, -.6, .7, 2.3]; tt = [0.3, 1.9, 3.5, 5.0]
    Lk = [dict(p=circ(tt[i]), q=zz[i] * e3, l=.16, O=orth(rng, (-1) ** i)) for i in range(4)]
    report('p_i, q_i on two linked circles', Lk, [('y on axis, x on circle', 0.05 * e3, circ(2.7)), ('x=y=centre', 0 * e1, 0 * e1), ('x,y far', far, -far)], taus)
    # 2-sphere
    dirs = rng.normal(size=(6, 3)); dirs = np.array([[1, 1, 1], [-1, -1, 1], [1, -1, -1], [-1, 1, -1], [0, 0, 1.6], [0, 0, -1.7]]) / 1.0; dirs /= np.linalg.norm(dirs, axis=1)[:, None]
    Sp = [dict(p=dirs[2 * i], q=dirs[2 * i + 1], l=.09, O=orth(rng, (-1) ** i)) for i in range(3)]
    report('poles on the unit 2-sphere', Sp, [('x=y=centre (|p-y|~const)', 0 * e1, 0 * e1), ('x=y far', far, far)], taus)
    # regular tetrahedron, equal lambda
    T = dirs[:4]
    for lam in (.2, 1e-2):
        Te = [dict(p=T[0], q=T[1], l=lam, O=orth(rng)), dict(p=T[2], q=T[3], l=lam, O=orth(rng, -1))]
        report(f'regular tetrahedron, equal lambda={lam}', Te, [('x=y=centre', 0 * e1, 0 * e1), ('x=y far', far, far)], [1e-6, 1e-9, 1e-12] if lam > .1 else [1e-8, 1e-12, 1e-16])
