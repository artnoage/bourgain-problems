"""Examples 'caps on a lower dimensional set' for Lemma 4.3(b),(c),(d) and (4.7), exact (ranks modulo a large prime, rational data).
Wave j: equal coefficients, all caps focused at 0, frequencies z in a linear subspace Z_j of e_j^perp (the flat part of w=0), labels g=Bz.
At the scale r=alpha^{-rho}:  x_j = rho dim Z_j,  U = {|pi_{Z_j} x| <= 1 for all j},  c = rho dim(sum_j Z_j),
M_{jl} = 0 if the labels lie in one slab in the direction e_l (Z_j orthogonal to B e_l), = rho otherwise.
Checks, divided by rho:   (b) (n-1)c >= X ;  (c) M_{ml} >= X_l-(n-2)c for all m != l ;  (d) x_m <= sum_l M_{ml} if C_m=1.
"""
import random, sys
P = (1 << 61) - 1
def rank(M):
    M = [[x % P for x in r] for r in M if any(x % P for x in r)]; rk = 0
    if not M: return 0
    nc = len(M[0])
    for c in range(nc):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], P-2, P); M[rk] = [x*inv % P for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [(a-f*b) % P for a, b in zip(M[i], M[rk])]
        rk += 1
        if rk == len(M): break
    return rk
def null(M, n):
    """basis of {x: Mx=0}"""
    M = [[x % P for x in r] for r in M if any(x % P for x in r)]; rk = 0; pc = []
    for c in range(n):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], P-2, P); M[rk] = [x*inv % P for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [(a-f*b) % P for a, b in zip(M[i], M[rk])]
        pc.append(c); rk += 1
    out = []
    for f in [c for c in range(n) if c not in pc]:
        v = [0]*n; v[f] = 1
        for i, c in enumerate(pc): v[c] = (-M[i][f]) % P
        out.append(v)
    return out
def restrict(basis, forms, n):
    """subspace of span(basis) on which the linear forms vanish"""
    if not basis: return []
    A = [[sum(f[k]*b[k] for k in range(n)) % P for b in basis] for f in forms]
    if not A: return basis
    return [[sum(c[i]*basis[i][k] for i in range(len(basis))) % P for k in range(n)] for c in null(A, len(basis))]
dot = lambda a, b: sum(x*y for x, y in zip(a, b)) % P

def run(n, N, seed):
    R = random.Random(seed); bad = [0, 0, 0]; eq = [0, 0, 0]; cnt = [0, 0, 0]; closing = 0; tot = 0
    for _ in range(N):
        D = 12; v = [R.choice([0, 1, 3, 6, 12]) for _ in range(n)]
        for i in R.sample(range(n), 2): v[i] = D                     # v/D : at least two components 1
        S = [[R.randint(-3, 3) for _ in range(n)] for _ in range(n)]
        G = [[sum(S[k][i]*S[k][j] for k in range(n)) + (3 if i == j else 0) for j in range(n)] for i in range(n)]   # positive definite
        if R.random() < .4: G = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
        vv = sum(x*x for x in v); Pi = [[(vv if i == j else 0) - v[i]*v[j] for j in range(n)] for i in range(n)]      # vv * projection to v^perp
        T = [[sum(G[i][k]*Pi[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        B = [[sum(Pi[i][k]*T[k][j] for k in range(n)) for j in range(n)] for i in range(n)]                          # B v = 0, positive on v^perp
        e = [[1 if i == j else 0 for j in range(n)] for i in range(n)]; Be = B
        for _ in range(6):
            t = R.random()                                            # a common space Z, then Z_j inside Z cap e_j^perp
            if t < .3: Z = e
            elif t < .6: Z = R.sample(e + Be + [v], R.randint(1, n))
            else: Z = [[R.randint(-2, 2) for _ in range(n)] for _ in range(R.randint(1, n))]
            Zj = []
            for j in range(n):
                F = [e[j]] + [Be[l] for l in range(n) if l != j and R.random() < R.choice([0, .2, .5])]
                W = restrict(Z, F, n)
                if R.random() < .15 and W: W = W[:R.randint(0, len(W))]
                Zj.append(W)
            x = [rank(W) for W in Zj]; c = rank([b for W in Zj for b in W]); X = sum(x); tot += 1
            M = [[0 if (l == j or all(dot(b, Be[l]) == 0 for b in Zj[j])) else 1 for l in range(n)] for j in range(n)]
            cnt[0] += 1; s = (n-1)*c - X; bad[0] += s < 0; eq[0] += s == 0
            for l in range(n):
                Gl = X - x[l] - (n-2)*c; closing += sum(M[m][l] for m in range(n) if m != l) > (n-1)*Gl
                for m in range(n):
                    if m != l: cnt[1] += 1; s = M[m][l] - Gl; bad[1] += s < 0; eq[1] += s == 0
            for m in range(n):
                if v[m] == D: cnt[2] += 1; s = sum(M[m]) - x[m]; bad[2] += s < 0; eq[2] += s == 0
    print(f"n={n}: {tot} examples; (b) tests {cnt[0]} violations {bad[0]} equality {eq[0]}; (c) tests {cnt[1]} violations {bad[1]} equality {eq[1]}; (d) tests {cnt[2]} violations {bad[2]} equality {eq[2]}; pairs (example,l) closing: {closing} of {tot*n}", flush=True)

for n, N in ((4, 4000), (5, 3000), (6, 2000), (7, 1000)): run(n, N, 10+n)
