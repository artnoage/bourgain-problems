#!/usr/bin/env python3
"""T7: orientation conventions for N (which of N, N^perp is seen at the left / right end of a bad window).
Model: V in Gr(p+1,d) arbitrary, W with O_m W = V^perp, S^- = S(p_m, . ; V), S^+ = S(q_m, . ; W); y_u in S^-, x_v in S^+.
Checks: (5.2) holds exactly; the plane N along the orbit with value V^perp at x_u has value W at y_v up to C r^{v-u};
dir_u(S^-) = N^perp, dir_v(S^+) = N  (5.5(a), 5.9, 5.11); pure left end: chords a span [y] with [y] perp N;
pure right end: chords b span [R] inside N (5.5(b)); gap near u on the left / near v on the right (5.11)."""
import numpy as np
from geom_tests import Moeb, family, orth, subs, proj, dist, R, J, sphere, rng
def dirn(L, y):                      # direction of L at y: L cap F(y,R^d) -> R^d part modulo v(y)
    d = len(y); v = np.concatenate([y, [y @ y, 1.]])
    B = np.zeros((d + 2, d + 2)); B[d, d + 1] = B[d + 1, d] = 1; B[:d, :d] = -2 * np.eye(d)
    f = L.T @ (B @ v)
    K = np.linalg.svd(f[None, :])[2][1:].T            # kernel of B(v,.) on L (coordinates)
    M = L @ K                                          # basis of L cap F(y,R^d)
    H = M[:d] - np.outer(y, M[d + 1])                  # subtract t*v(y): last coordinate = t
    u, s, _ = np.linalg.svd(H, full_matrices=False)
    return u[:, :L.shape[1] - 2]
for p in (1, 2, 3):
    d = 2 * p + 2; worst = {}
    for _ in range(60):
        G = family(d, 3, .04); w = [int(rng.integers(6))]
        while len(w) < 6:
            a = int(rng.integers(6))
            if a != w[-1] ^ 1: w.append(a)
        g = [G[a] for a in w]
        pm, qm, O = g[0].p, g[0].q, g[0].O
        for h in g[1:]:                                # product formulas [D3,(1.5)]
            O = O @ R(h.p - qm) @ h.O; qm = h.inv(qm)
        pt = g[-1].p
        for h in g[-2::-1]: pt = h(pt)
        pm = pt
        V = subs(p + 1, d); Vp = np.linalg.svd(V.T)[2][p + 1:].T; W = O.T @ Vp
        z0, w0 = rng.normal(size=d) * .7, rng.normal(size=d) * .7
        ys = [pm + J(z0 + V @ rng.normal(size=p + 1) * .7) for _ in range(p + 2)]
        xs = [qm + J(w0 + W @ rng.normal(size=p + 1) * .7) for _ in range(p + 2)]
        A = np.array([J(y - pm) - J(ys[0] - pm) for y in ys[1:]]); B = np.array([J(x - qm) - J(xs[0] - qm) for x in xs[1:]])
        y, xv = ys[0], xs[0]
        yv, xu = y, xv
        for h in g: yv = h.inv(yv)
        for h in g[::-1]: xu = h(xu)
        N0 = R(xu - y) @ Vp                            # value of N at y_u
        Nv = N0; yy = y
        for h in g: yy = h.inv(yy); Nv = h.o(yy).T @ Nv
        r = .04 ** 6
        Sm, Sp = sphere(pm, y, V), sphere(qm, xv, W)
        res = {'(5.2)': np.abs(A @ O @ B.T).max(), 'N at y_v = W': dist(Nv, W),
               'dir_u(S^-) = N^perp (at x_u)': dist(dirn(Sm, xu), V), 'dir_v(S^+) = N (at y_v)': dist(dirn(Sp, yv), Nv),
               'dir_u(S^-) = N^perp (at y_u)': np.linalg.norm(dirn(Sm, y).T @ N0, 2),
               'dir_v(S^+) = N (at x_v)': dist(dirn(Sp, xv), R(xv - yv) @ Nv),
               '[y] perp N at x_u': np.linalg.norm(proj(A[:p].T) @ Vp, 2), '[R] in N at y_v': np.linalg.norm(B[:p] - B[:p] @ proj(Nv), 2)}
        for k, v_ in res.items(): worst[k] = max(worst.get(k, 0), v_)
    print(f'p={p}, r^(v-u)={.04**6:.1e}:', {k: f'{v:.1e}' for k, v in worst.items()})
