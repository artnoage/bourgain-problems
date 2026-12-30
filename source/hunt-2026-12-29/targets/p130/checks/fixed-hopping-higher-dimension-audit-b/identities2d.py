"""Sanity check (floating point, no proof) of the algebraic identities of Sections 5 and 6 of [G] on a box of Z^2:
(5.6), ad_{F_B} N_lambda = Z_4 - P^<=, (6.3), (6.7), and of (5.9): the remainder after the first normal form
has degree 6.  R_1 is replaced by a cut-off of the diameter (diam <= D); the identities need only that R_1
is a family of sets which is closed under subsets."""
import itertools, numpy as np
rng = np.random.default_rng(5)
n = 3; sites = [(a, b) for a in range(n) for b in range(n)]; N = len(sites); W = 200.0
dist = np.array([[max(abs(p[0]-q[0]), abs(p[1]-q[1])) for q in sites] for p in sites])
l1 = np.array([[abs(p[0]-q[0])+abs(p[1]-q[1]) for q in sites] for p in sites])
V = W*rng.random(N); b = rng.choice([1.0], N)*(0.5+rng.random(N))
H0 = np.diag(V) + (l1 == 1)
lam, U = np.linalg.eigh(H0)
perm = [None]*N                                   # labels: site of the largest entry
for k in range(N): perm[np.argmax(abs(U[:, k]))] = k
assert None not in perm
U = U[:, perm]; lam = lam[perm]                   # U[x,j] = phi_j(x)
for D in (1, 2):
    in1 = lambda S: all(dist[p, q] <= D for p in S for q in S)
    P = {}
    def add(d, key, val):
        d[key] = d.get(key, 0.0) + val
    mono = lambda up, dn, h: (tuple(sorted(up)), tuple(sorted(dn)), tuple(sorted(h)))
    for x in range(N):
        for i in range(N):
            for j in range(N):
                add(P, mono([i], [j], [x]), U[x, i]*U[x, j])
    for i, j, m, k in itertools.product(range(N), repeat=4):
        add(P, mono([i, j], [m, k], []), 0.5*np.sum(b*U[:, i]*U[:, j]*U[:, m]*U[:, k]))
    supp = lambda key: set(key[0]) | set(key[1]) | set(key[2])
    Ple = {k: v for k, v in P.items() if in1(supp(k))}
    diag = {k: v for k, v in Ple.items() if k[0] == k[1]}
    S = (U**2).T                                  # S[j,x]
    G = np.array([np.sum(b*U[:, j]**4) for j in range(N)])
    B = np.array([[(2-(i == j))*np.sum(b*S[i]*S[j]) for j in range(N)] for i in range(N)])
    Sle = np.where(dist <= D, S, 0); Ble = np.where(dist <= D, B, 0)
    Z4 = {}
    for j in range(N):
        for x in range(N):
            if Sle[j, x] != 0: add(Z4, mono([j], [j], [x]), Sle[j, x])
    for i in range(N):
        for j in range(N):
            if Ble[i, j] != 0: add(Z4, mono([i, j], [i, j], []), 0.5*Ble[i, j])
    err56 = max(abs(diag.get(k, 0)-Z4.get(k, 0)) for k in set(diag) | set(Z4))
    # F_B
    FB = {}
    for k, v in Ple.items():
        if k[0] != k[1]:
            FB[k] = 1j*v/(sum(lam[i] for i in k[0])-sum(lam[i] for i in k[1]))
    # reality: coefficient of the conjugate monomial is the complex conjugate
    errreal = max(abs(FB[(k[1], k[0], k[2])]-np.conj(v)) for k, v in FB.items())
    # {N,F} by the formula (4.9), derivative by derivative
    adN = {}
    for (up, dn, h), v in FB.items():
        # -i sum_j ( lam_j ubar_j dF/dubar_j - lam_j u_j dF/du_j )
        add(adN, (up, dn, h), -1j*v*(sum(lam[j] for j in dn)-sum(lam[j] for j in up)))
    want = {k: Z4.get(k, 0)-Ple.get(k, 0) for k in set(Z4) | set(Ple)}
    errad = max(abs(adN.get(k, 0)-want.get(k, 0)) for k in set(adN) | set(want))
    # (6.3)
    h = rng.normal(size=N); xi = rng.random(N)
    g = h + 2*b*(Sle.T @ xi); v = -G*xi
    Delta = Ble + np.diag(G) - 2*np.einsum('x,ix,jx->ij', b, Sle, Sle)
    err63 = np.max(abs(Sle@h + Ble@xi - (Sle@g + v + Delta@xi)))
    # (5.9): flow of F_B, scaling of the remainder
    def dF(u, hh):
        du = np.zeros(N, complex); c = np.conj(u)
        for (up, dn, hx), val in FB.items():
            base = val*np.prod([hh[x] for x in hx])*np.prod([u[i] for i in up])
            for a in range(len(dn)):
                r = base
                for a2 in range(len(dn)):
                    if a2 != a: r = r*c[dn[a2]]
                du[dn[a]] += r
        return -1j*du
    def flow(u, hh, T=1.0, m=8):
        dt = T/m
        for _ in range(m):
            k1 = dF(u, hh); k2 = dF(u+dt/2*k1, hh); k3 = dF(u+dt/2*k2, hh); k4 = dF(u+dt*k3, hh)
            u = u + dt/6*(k1+2*k2+2*k3+k4)
        return u
    def ev(d, u, hh):
        c = np.conj(u); s = 0
        for (up, dn, hx), val in d.items():
            s += val*np.prod([hh[x] for x in hx])*np.prod([u[i] for i in up])*np.prod([c[i] for i in dn])
        return s
    res = []
    if D <= 1:
        u0 = rng.normal(size=N)+1j*rng.normal(size=N); h0 = rng.normal(size=N)
        for eps in (0.4, 0.2, 0.1):
            u = eps*u0; hh = eps**2*h0; w = flow(u, hh)
            r = (np.sum(lam*(abs(w)**2-abs(u)**2)) + ev(Ple, w, hh) - ev(Z4, u, hh)).real
            res.append(abs(r)/eps**6)
    print(f"D={D}: |(5.6)|={err56:.1e} reality={errreal:.1e} |ad_F N-(Z4-P)|={errad:.1e} |(6.3)|={err63:.1e}",
          "remainder/eps^6 =", ["%.3e" % r for r in res], f"max|Delta|={np.max(abs(Delta)):.1e}")
