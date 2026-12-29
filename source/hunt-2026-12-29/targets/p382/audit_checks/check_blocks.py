"""Independent test of the algebra in Sections 3 and 5 of RESULT.md on random toy codings.

Random alphabet, transition matrix, cocycle c(i,j) in SL_2(Z/5), potential f and roof tau (both d_theta-Lipschitz).
The group is small, so all operators T_mu are explicit 120 x 120 matrices.  Checked by brute force over all words:
 (3.1)  factorisation of c_{r+1}(y alpha x) into windows and fixed parts
 (3.2)  exp(-r' kappa_l) nu_1 <= nu_0 <= exp(r' kappa_l) nu_1 pointwise
 (3.3)  T_{nu_1} = sum_F E_0 R(c(alpha_1,x_0)^-1) prod_j R(b_j^-1) A_j   (order of the factors, independence of the windows)
 (3.4)  E(W) <= K_0 E(W') for windows with the same neighbours, K_0 = exp(2pM+L')
 (3.5)  the identity for ||A_j phi||^2 with the displacements ||R(g_W' g_W^-1) phi - phi||
 (5.1)  M^s H(x) = sum_beta sum_alpha ... against s-fold application of the operator
 (5.5)  |exp w(x) - exp w(x')| <= 2 L' exp(L') Delta exp f_s(beta alpha x)   for |b| <= 1
"""
import itertools, math, numpy as np
Q = 5
G = [(a, b, c, d) for a in range(Q) for b in range(Q) for c in range(Q) for d in range(Q) if (a*d-b*c-1) % Q == 0]
IDX = {g: i for i, g in enumerate(G)}; N = len(G)
def mul(g, h): return ((g[0]*h[0]+g[1]*h[2]) % Q, (g[0]*h[1]+g[1]*h[3]) % Q, (g[2]*h[0]+g[3]*h[2]) % Q, (g[2]*h[1]+g[3]*h[3]) % Q)
def inv(g): return (g[3] % Q, -g[1] % Q, -g[2] % Q, g[0] % Q)
E = (1, 0, 0, 1)
MULT = np.array([[IDX[mul(g, h)] for h in G] for g in G])
def R(g):                                   # (R(g)phi)(h) = phi(hg)
    M = np.zeros((N, N)); M[np.arange(N), MULT[:, IDX[g]]] = 1; return M
RM = [R(g) for g in G]
def T(mu):                                  # T_mu = sum mu(h) R(h^-1)
    M = np.zeros((N, N), dtype=complex)
    for i in np.nonzero(mu)[0]: M += mu[i]*RM[IDX[inv(G[i])]]
    return M

def run(seed, k, l, p, rp, t):
    rng = np.random.default_rng(seed); th = 0.6; DEPTH = 14
    while True:
        Tr = rng.random((k, k)) < 0.75
        P = np.linalg.matrix_power(Tr.astype(int), 2)
        if (P > 0).all(): break
    c = [[G[rng.integers(N)] for _ in range(k)] for _ in range(k)]
    uf = rng.random((DEPTH, k)); ut = rng.random((DEPTH, k))
    TH = th**np.arange(DEPTH)
    def f(x): return -1.2+0.2*sum(TH[n]*uf[n, x[n]] for n in range(min(DEPTH, len(x))))
    def tau(x): return 0.5+0.2*sum(TH[n]*ut[n, x[n]] for n in range(min(DEPTH, len(x))))
    # sequences are truncated to length >= DEPTH + something, so nothing is lost
    Lip = 0.2/(1-th)*2; M = 1.2+0.2/(1-th)+0.5+0.2/(1-th); Lp = Lip*th/(1-th)
    def tail(i, rg):                        # admissible sequence x with (i,x) admissible
        s = []; cur = i
        for _ in range(DEPTH+4):
            cur = rg.choice([j for j in range(k) if Tr[cur, j]]); s.append(int(cur))
        return tuple(s)
    om = [tail(i, rng) for i in range(k)]
    x = tail(int(rng.integers(k)), rng)
    y = int(rng.integers(k)); r = l*rp
    def words(n, x0):                       # words (a_n,...,a_1) admissible on x0
        W = [()]; 
        for _ in range(n): W = [(i,)+w for w in W for i in range(k) if Tr[i, (w[0] if w else x0)]]
        return W
    def coc(seq):                           # product c(s0,s1)c(s1,s2)...
        g = E
        for i in range(len(seq)-1): g = mul(g, c[seq[i]][seq[i+1]])
        return g
    kap = Lip*th**(l-p+1)/(1-th); K0 = math.exp(2*p*M+Lp)
    nu0 = np.zeros(N); nu1 = np.zeros(N); terms = {}; bad31 = 0
    fs = {}
    for a in words(r, x[0]):
        if not Tr[y, a[0]]: continue
        al = lambda i: y if i == r+1 else a[r-i]              # alpha_i
        g = coc((y,)+a+(x[0],))
        S0 = sum(f(a[r-i:]+x) for i in range(1, r+1)); nu0[IDX[g]] += math.exp(S0)
        E0 = math.exp(sum(f(a[r-i:]+x) for i in range(1, l-p+1)))
        F = tuple(tuple(al(i) for i in range(j*l-p, (j-1)*l, -1)) for j in range(1, rp+1))
        W = tuple(tuple(al(i) for i in range(j*l, j*l-p, -1)) for j in range(1, rp+1))
        Ej = []; h = E
        for j in range(1, rp+1):
            I = range(j*l-p+1, ((j+1)*l-p if j < rp else rp*l)+1); lo = (j-1)*l+1
            Ej.append(math.exp(sum(f(tuple(al(m) for m in range(i, lo-1, -1))+om[al(lo)]) for i in I)))
        for j in range(rp, 0, -1):
            gW = coc((al(j*l+1),)+W[j-1]+(al(j*l-p),)); b = coc(F[j-1]); h = mul(mul(h, gW), b)
        h = mul(h, c[al(1)][x[0]]); bad31 += (h != g)
        nu1[IDX[g]] += E0*math.prod(Ej)
        for j in range(1, rp+1):
            key = (j, F[j-1], F[j] if j < rp else None); d = terms.setdefault(key, {})
            if W[j-1] in d: assert abs(d[W[j-1]]-Ej[j-1]) < 1e-12, "E_j depends on another window"
            d[W[j-1]] = Ej[j-1]
        fs[F] = E0
    # (3.2)
    ok32 = bool((nu0 <= math.exp(rp*kap)*nu1*(1+1e-12)).all() and (nu0 >= math.exp(-rp*kap)*nu1*(1-1e-12)).all())
    # (3.3), (3.4), (3.5)
    S = np.zeros((N, N), dtype=complex); ok34 = True; err35 = 0.0
    phi = rng.normal(size=N)+1j*rng.normal(size=N); phi -= phi.mean()
    Acache = {}
    for (j, Fj, Fj1), d in terms.items():
        yy = (Fj1[-1] if j < rp else y); zz = Fj[0]
        assert set(d) == {w for w in words(p, zz) if Tr[yy, w[0]]}, "window does not run through W_p(y,z)"
        v = list(d.values()); ok34 &= max(v) <= K0*min(v)
        gs = {w: coc((yy,)+w+(zz,)) for w in d}
        A = sum(e*RM[IDX[inv(gs[w])]] for w, e in d.items()); Acache[j, Fj, Fj1] = A
        lhs = np.linalg.norm(A@phi)**2; tot = sum(v); n2 = np.linalg.norm(phi)**2
        rhs = tot**2*n2-0.5*sum(d[w]*d[w2]*np.linalg.norm(RM[IDX[mul(gs[w2], inv(gs[w]))]]@phi-phi)**2 for w in d for w2 in d)
        err35 = max(err35, abs(lhs-rhs)/n2)
    for F, E0 in fs.items():
        P = E0*RM[IDX[inv(c[F[0][-1]][x[0]])]].astype(complex)
        for j in range(1, rp+1): P = P@RM[IDX[inv(coc(F[j-1]))]]@Acache[j, F[j-1], F[j] if j < rp else None]
        S += P
    err33 = abs(S-T(nu1)).max()/nu1.sum()
    # (5.1): H depends on the first 3 letters
    b = rng.uniform(-1, 1); tab = {}
    def H(z):
        if z[:3] not in tab: tab[z[:3]] = rng.normal(size=N)+1j*rng.normal(size=N)
        return tab[z[:3]]
    def op(fun): return lambda z: sum(np.exp(f((i,)+z)+1j*b*tau((i,)+z))*(RM[IDX[inv(c[i][z[0]])]]@fun((i,)+z)) for i in range(k) if Tr[i, z[0]])
    r5 = 3; s = r5+t; it = H
    for _ in range(s): it = op(it)
    direct = it(x); formula = np.zeros(N, dtype=complex); worst55 = 0.0
    x2 = x[:1]+tail(x[0], rng)
    ff = lambda n, z: sum(f(z[n-i:]) for i in range(1, n+1)); tt = lambda n, z: sum(tau(z[n-i:]) for i in range(1, n+1))
    n0 = next((i for i in range(min(len(x), len(x2))) if x[i] != x2[i]), None); Del = th**n0 if n0 is not None else None
    for w in words(s, x[0]):
        be, a = w[:t], w[t:]; Cb = coc(be); cr = coc((be[-1],)+a+(x[0],)); z = w+x
        val = np.exp(ff(s, z)+1j*b*tt(s, z))
        formula += val*(RM[IDX[inv(cr)]]@(RM[IDX[inv(Cb)]]@H(z)))
        if Del is not None:
            z2 = w+x2; v2 = np.exp(ff(s, z2)+1j*b*tt(s, z2))
            worst55 = max(worst55, abs(val-v2)/(2*Lp*math.exp(Lp)*Del*math.exp(ff(s, z))))
    err51 = np.linalg.norm(direct-formula)/np.linalg.norm(direct)
    print("seed %d k=%d l=%d p=%d r'=%d: words %d | (3.1) failures %d | (3.2) %s | (3.3) err %.1e | (3.4) %s | (3.5) err %.1e | (5.1) err %.1e | (5.5) max ratio %.3f"
          % (seed, k, l, p, rp, len(words(r, x[0])), bad31, ok32, err33, ok34, err35, err51, worst55), flush=True)
    return bad31 == 0 and ok32 and err33 < 1e-10 and ok34 and err35 < 1e-9 and err51 < 1e-10 and worst55 <= 1

res = [run(*a) for a in [(1, 3, 3, 2, 2, 2), (2, 3, 3, 2, 2, 2), (3, 3, 4, 2, 2, 2), (4, 2, 3, 1, 3, 3), (5, 2, 4, 3, 2, 3), (6, 4, 3, 1, 2, 2), (7, 2, 3, 2, 3, 3), (8, 3, 2, 1, 3, 2)]]
print("all passed:", all(res))
