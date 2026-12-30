# Lemma 3.4 (ii),(iv), Lemma 3.7 (i),(iii): numerical sanity checks (not proof)
import numpy as np
from numpy.linalg import eigvalsh, eigh, slogdet
rng = np.random.default_rng(5)
om = (np.sqrt(5)-1)/2

def ham(v, x, a, b):
    n = np.arange(a, b+1)
    return np.diag(v(x+n*om)) + np.diag(np.ones(b-a), 1) + np.diag(np.ones(b-a), -1)

def lyap(v, e, N=600, nx=400):
    # mean over phases of (1/N) log|M_N(x)(1,0)^T| with random start vectors
    x = rng.random(nx); th = rng.random(nx)*np.pi
    p = np.cos(th); q = np.sin(th); l = np.zeros(nx)
    for k in range(N):
        p, q = (e - v(x+k*om))*p - q, p
        if k % 5 == 4:
            r = np.hypot(p, q); p /= r; q /= r; l += np.log(r)
    return float(np.mean(l + np.log(np.hypot(p, q)))/N)

pots = {
 "AMO lam=2.5": lambda x: 5*np.cos(2*np.pi*x),
 "4cos1+5cos2": lambda x: 4*np.cos(2*np.pi*x)+5*np.cos(4*np.pi*x),
 "6cos2":       lambda x: 6*np.cos(4*np.pi*x),
}
M = 60
for name, v in pots.items():
    big = eigvalsh(ham(v, 0.1234, -400, 400))
    worst_ii = -1e9; worst_iv = -1e9; cnt = 0; maxcluster = 0
    for trial in range(60):
        e0 = big[rng.integers(len(big))]
        L = lyap(v, e0)
        for t2 in range(25):
            x = rng.random(); a = -rng.integers(5, M+1); b = rng.integers(5, M+1)
            H = ham(v, x, a, b); ev = eigvalsh(H)
            # e close to an eigenvalue of the box at a random exponential distance, |e-e0| tiny is not needed: recompute L only at e0
            j = np.argmin(abs(ev-e0))
            for e in (e0, ev[j]+np.exp(-rng.uniform(1, 25))*rng.choice([-1, 1]) if abs(ev[j]-e0) < 1e-3 else e0):
                d = np.min(abs(ev-e))
                if d < 1e-13: continue
                logP = np.sum(np.log(abs(ev-e)))
                aa = (b-a+1)*L - logP      # deficit
                ld = np.log(1/d)
                # (ii): a <= C l (1+log+(1/d));  (iv): a >= log(1/d) - C l
                worst_ii = max(worst_ii, aa/(1+max(ld, 0)))
                worst_iv = max(worst_iv, ld-aa)
                cnt += 1
    print(flush=True, *[f"{name:12s} cases {cnt}: max deficit/(1+log+ 1/d) = {worst_ii:.2f};  max(log 1/d - deficit) = {worst_iv:.2f}  (log-size quantities, M={M})"])

# 3.7 (i): sup_x |N_Lambda - |Lambda| N(e)|
for name, v in pots.items():
    n0 = 3000
    ev0 = np.sort(eigvalsh(ham(v, 0.321, 1, n0)))
    out = []
    for n in (50, 100, 200, 400):
        dev = 0
        for x in np.linspace(0, 1, 60, endpoint=False):
            ev = eigvalsh(ham(v, x, 1, n))
            for e in ev0[::150]:
                dev = max(dev, abs(np.sum(ev < e) - n*np.sum(ev0 < e)/n0))
        out.append((n, round(float(dev), 2)))
    print(flush=True, *[f"{name:12s} sup |N_Lambda - |Lambda|N| :", out])

# 3.7 (iii): |X| <= 2|F| nu(S)
for name, v in pots.items():
    n0 = 3000
    ev0 = np.sort(eigvalsh(ham(v, 0.321, 1, n0)))
    worst = 0
    for R in (4, 8, 12):
        F = 2*R+1
        for trial in range(40):
            c = ev0[rng.integers(n0)]; w = 10**rng.uniform(-3, -0.7)
            S = (c-w, c+w)
            nu = np.sum((ev0 >= S[0]) & (ev0 <= S[1]))/n0
            hits = 0; xs = np.linspace(0, 1, 400, endpoint=False)
            for x in xs:
                ev, U = eigh(ham(v, x, -R, R))
                eps = np.sqrt(U[0]**2+U[-1]**2)
                if np.any((ev-2*eps >= S[0]) & (ev+2*eps <= S[1])): hits += 1
            if nu > 0.002:
                worst = max(worst, hits/len(xs)/(2*F*nu))
    print(flush=True, *[f"{name:12s} max |X|/(2|F|nu(S)) = {worst:.3f}  (Lemma: <= 1)"])
