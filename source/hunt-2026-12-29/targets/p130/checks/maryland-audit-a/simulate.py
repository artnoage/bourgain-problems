"""Sanity check of Theorem 1 (c), (d): direct integration of (1.3) in a finite box (d=1 and d=2). Not a proof of anything.
4th order splitting (Blanes-Moan S6 order 4) between the linear part (exact, in the eigenbasis) and the cubic part (exact, sitewise)."""
import numpy as np, sys, time
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def run(d, L, al, eps, M, A, T, dt, th=None, bstar=2.0, kick=None):
    ax = np.arange(-L, L + 1)
    X = np.array(np.meshgrid(*([ax] * d), indexing='ij')).reshape(d, -1).T
    n = len(X); w = np.maximum(1, np.abs(X).max(axis=1)).astype(float)
    th = rng.random() if th is None else th
    V = np.tan(np.pi * (th + X @ np.array(al)))
    H = np.diag(V)
    D1 = np.abs(X[:, None, :] - X[None, :, :]).sum(-1)
    H = H + eps * (D1 == 1)
    lam, U = np.linalg.eigh(H)
    # label the eigenvectors by the site of their maximum
    lab = np.argmax(np.abs(U), axis=0); assert len(set(lab)) == n
    o = np.argsort(lab); lam, U = lam[o], U[:, o]
    b = rng.uniform(1, bstar, n)
    r2 = rng.uniform(0.5, 1, n); z = np.sqrt(r2) * np.exp(2j * np.pi * rng.random(n))
    a = A * w ** (-M)
    q = np.sqrt(a) * z
    B = 2 * np.einsum('x,xi,xj->ij', b, U ** 2, U ** 2); B[np.arange(n), np.arange(n)] = (b[:, None] * U ** 4).sum(0)
    offd = (np.abs(B).sum(1) - np.abs(np.diag(B))).max()
    u0 = U.T @ q; I0 = np.abs(u0) ** 2
    # Strang composition of order 4 (Suzuki)
    p = 1 / (4 - 4 ** (1 / 3)); cs = [p, p, 1 - 4 * p, p, p]
    props = {c: (U * np.exp(-1j * lam * c * dt)) @ U.T for c in set(cs)}
    steps = int(T / dt); mx = np.zeros(n); mn = np.full(n, np.inf); du = np.zeros(n)
    phase = np.zeros(n); up = u0
    rot = np.exp(1j * lam * dt)
    t0 = time.time()
    for s in range(steps):
        for c in cs:
            q = q * np.exp(-0.5j * c * dt * b * np.abs(q) ** 2)
            q = props[c] @ q
            q = q * np.exp(-0.5j * c * dt * b * np.abs(q) ** 2)
        r = np.abs(q) ** 2 / a
        np.maximum(mx, r, out=mx); np.minimum(mn, r, out=mn)
        u = U.T @ q
        du = np.maximum(du, np.abs(np.abs(u) ** 2 / I0 - 1))
        # rotation number of u_j relative to lam_j
        phase += np.angle(u * np.conj(up) * rot); up = u
    om = lam - phase / (steps * dt)               # u_j ~ exp(-i omega_j t)
    pred = lam + B @ I0
    print(f"d={d} L={L} eps={eps} M={M} A={A} theta={th:.4f} T={steps*dt:g}: sum_offdiag B {offd:.2e}; |q|^2/a in [{mn.min():.3f},{mx.max():.3f}] (claim [0.25,2]); "
          f"max_j ||u|^2/|u0|^2-1| = {du.max():.2e}; far half: {du[w > L/2].max():.2e}; max |omega-pred|/a_j = {np.max(np.abs(om-pred)/a):.2e}, far half {np.max((np.abs(om-pred)/a)[w>L/2]):.2e}  [{time.time()-t0:.0f}s]", flush=True)

g = (np.sqrt(5) - 1) / 2
for eps in (0.05, -0.05):
    for M, A in ((5.0, 0.05), (5.0, 0.01), (4.5, 0.2)):
        run(1, 25, [g], eps, M, A, 4000, 0.02)
run(2, 6, [np.sqrt(2) - 1, np.sqrt(3) - 1], 0.03, 9.0, 0.05, 1500, 0.02)
