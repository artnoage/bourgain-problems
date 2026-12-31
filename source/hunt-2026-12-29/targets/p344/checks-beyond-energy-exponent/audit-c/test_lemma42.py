"""Exact random tests for Lemma 4.2 (dimension inequality) of NOTE-BEYOND-THE-ENERGY-EXPONENT.md.

sum_{j != l,m} dim(Z cap e_j^perp) + dim(Z cap E_m) <= (n-2) dim Z,   E_m = span(e_m, B e_l)^perp.

Exact arithmetic (Fractions).  Subspaces Z are generated from "special" vectors (e_j, B e_j, v, B e_l minus
components, small integer combinations) and as intersections of orthogonal complements, so that special positions occur.
Also checks how often equality occurs (sharpness), and that the inequality FAILS if N_m is replaced by R e_m
(control: the lemma really needs the second good direction).
"""
import random, itertools, sys
from fractions import Fraction

def rank(rows):
    M = [list(map(Fraction, r)) for r in rows if any(r)]
    if not M: return 0
    rk = 0; ncol = len(M[0])
    for c in range(ncol):
        piv = None
        for i in range(rk, len(M)):
            if M[i][c] != 0: piv = i; break
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        for i in range(rk+1, len(M)):
            if M[i][c] != 0:
                f = M[i][c]/pv
                M[i] = [a - f*b for a, b in zip(M[i], M[rk])]
        rk += 1
        if rk == len(M): break
    return rk

def nullspace(rows, n):
    M = [list(map(Fraction, r)) for r in rows if any(r)]
    piv = []; rk = 0
    for c in range(n):
        p = None
        for i in range(rk, len(M)):
            if M[i][c] != 0: p = i; break
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        pv = M[rk][c]; M[rk] = [a/pv for a in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f*b for a, b in zip(M[i], M[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(n) if c not in piv]
    out = []
    for f in free:
        v = [Fraction(0)]*n; v[f] = Fraction(1)
        for i, c in enumerate(piv): v[c] = -M[i][f]
        out.append(v)
    return out

def dim_int_perp(Zb, N):
    """dim( span(Zb) cap N^perp ), Zb a basis, N list of vectors"""
    # Z cap N^perp = {sum a_i z_i : <sum a_i z_i, nu> = 0}: dim Z - rank(<z_i,nu>)
    G = [[sum(a*b for a, b in zip(z, nu)) for nu in N] for z in Zb]
    return len(Zb) - rank(G)

def basis(vs):
    out = []
    for v in vs:
        if rank(out+[v]) > len(out): out.append(list(map(Fraction, v)))
    return out

def rand_system(n, rng):
    # v in {0..3}^n / 3 with at least two entries equal to the maximal value 3 (C_m = 1)
    v = [rng.choice([0,0,1,2,3,3]) for _ in range(n)]
    i, j = rng.sample(range(n), 2); v[i] = v[j] = 3
    ns = nullspace([v], n)
    # B = sum w w^T with w integer combinations spanning v^perp ; sometimes the projection to v^perp ("isotropic")
    ws = []
    while rank(ws) < n-1 if ws else True:
        ws = []
        for _ in range(n-1 + rng.choice([0,1])):
            co = [rng.randint(-2,2) for _ in ns]
            ws.append([sum(c*a[k] for c, a in zip(co, ns)) for k in range(n)])
    if rng.random() < 0.3:
        vv = sum(x*x for x in v)
        B = [[Fraction(int(a==b)) - Fraction(v[a]*v[b], vv) for b in range(n)] for a in range(n)]
    else:
        B = [[sum(w[a]*w[b] for w in ws) for b in range(n)] for a in range(n)]
    return v, B

def run(n, N, seed):
    rng = random.Random(seed)
    E = [[Fraction(int(i==j)) for j in range(n)] for i in range(n)]
    viol = 0; eq = 0; ctrl = 0; tot = 0
    for it in range(N):
        v, B = rand_system(n, rng)
        assert all(sum(B[a][b]*v[b] for b in range(n)) == 0 for a in range(n)) and rank(B) == n-1
        m, l = rng.sample(range(n), 2)
        Bel = [B[a][l] for a in range(n)]
        assert B[l][l] > 0
        special = E + [[B[a][j] for a in range(n)] for j in range(n)] + [list(map(Fraction, v))]
        for _ in range(12):
            mode = rng.random(); d = rng.randint(1, n)
            if mode < 0.35:
                vs = [rng.choice(special) for _ in range(d)]
            elif mode < 0.6:
                vs = []
                for _ in range(d):
                    a, b = rng.choice(special), rng.choice(special); s, t = rng.randint(-2,2), rng.randint(-2,2)
                    vs.append([s*x+t*y for x, y in zip(a, b)])
            elif mode < 0.8:   # intersections of orthogonal complements
                vs = nullspace([rng.choice(special) for _ in range(rng.randint(1, n-1))], n)
            else:
                vs = [[Fraction(rng.randint(-2,2)) for _ in range(n)] for _ in range(d)]
            Zb = basis([w for w in vs if any(w)])
            if not Zb: continue
            dd = len(Zb); tot += 1
            s = sum(dim_int_perp(Zb, [E[j]]) for j in range(n) if j not in (l, m))
            lhs = s + dim_int_perp(Zb, [E[m], Bel])
            if lhs > (n-2)*dd: viol += 1; print("VIOLATION", n, v, m, l, Zb)
            if lhs == (n-2)*dd: eq += 1
            if s + dim_int_perp(Zb, [E[m]]) > (n-2)*dd: ctrl += 1
    print(f"n={n}: {tot} subspaces, violations {viol}, equality {eq}, control (N_m=R e_m) violated {ctrl}")

for n, N in ((4, 4000), (5, 3000), (6, 1500), (7, 600)):
    run(n, N, 1000+n)
