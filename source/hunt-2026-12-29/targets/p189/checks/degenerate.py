"""Special potential V = const, n+1 = 15 N: an integer combination of eigenvalues that vanishes
together with its whole gradient (so the one-site variation of Step 1 gives nothing).
E_i = v + 2cos(pi i/(n+1)), phi_{n+1-i}(x) = +-(-1)^x phi_i(x).
k = (e_a-e_a') - (e_b-e_b') - (e_c-e_c'), a=(n+1)/5, b=2(n+1)/5, c=(n+1)/3, i'=n+1-i:
f_k = 4cos(pi/5)-4cos(2pi/5)-4cos(pi/3) = 0 and alpha^{(k)}(x) = 0 for every x.
Checks: (1) f_k = 0, max|alpha| = 0; (2) on every block of 2q sites some point is determined at a stage
j <= q-2, i.e. beta_j(x) != 0 and V_x = gamma_j(x)/(2 beta_j(x)) (formula (3.5) with alpha_j(x)=alpha_j(x+1)=0);
(3) f_k is of second order near V = const.  Floating point; illustration only."""
import numpy as np
rng = np.random.default_rng(1)
v = 0.3
for N in (1, 2, 4):
    n = 15*N - 1
    V = np.full(n, v)
    H = np.diag(V) + np.diag(np.ones(n-1), 1) + np.diag(np.ones(n-1), -1)
    E, P = np.linalg.eigh(H)              # increasing order: E[i-1] <-> index n+1-i of the cosine
    k = np.zeros(n)
    for a, s in (((n+1)//5, 1), (2*(n+1)//5, -1), ((n+1)//3, -1)):
        k[n - a] += s                     # eigenvalue v+2cos(pi a/(n+1)) is the (n+1-a)-th smallest
        k[a - 1] -= s                     # partner v-2cos(pi a/(n+1))
    f = k @ E
    al = (P**2) @ k
    S = np.nonzero(k)[0]; q = len(S)
    phi = np.zeros((n+2, n)); phi[1:n+1] = P
    det = {}
    A = lambda j, x: sum(k[i]*E[i]**j*phi[x, i]**2 for i in S)
    for x in range(1, n):
        for j in range(0, q-1):
            pd = E*phi[x] - phi[x-1]
            b = sum(k[i]*E[i]**j*phi[x, i]*pd[i] for i in S)
            g = sum(k[i]*E[i]**j*pd[i]**2 for i in S)
            if abs(A(j, x)) < 1e-10 and abs(A(j, x+1)) < 1e-10 and abs(b) > 1e-6:
                det[x] = (j, abs(V[x-1] - g/(2*b))); break
    blocks = [any(y+s in det for s in range(2*q)) for y in range(1, n-2*q+1)]
    # second order: f_k(V + h W) / h^2 bounded
    W = rng.uniform(-1, 1, n)
    r = []
    for h in (1e-2, 1e-3):
        Eh = np.linalg.eigvalsh(H + h*np.diag(W)); r.append((k @ Eh)/h**2)
    print(f"n={n} q={q} |k|_1={int(abs(k).sum())} sum k={k.sum():.0f}  f_k={f:.1e}  max|alpha|={abs(al).max():.1e}  "
          f"determined points {len(det)}/{n-1}, stages {sorted(set(j for j,_ in det.values()))}, "
          f"max|V-g/2b|={max(e for _,e in det.values()):.1e}, all blocks of 2q ok: {all(blocks)} ({len(blocks)}), "
          f"f_k(V+hW)/h^2: {r[0]:.4f}, {r[1]:.4f}")
