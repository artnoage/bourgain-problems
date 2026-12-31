#!/usr/bin/env python3
"""Lemma 7.1: (i) sup of Sigma_i/|kappa_i| (case (1), extremal kappa_j = |kappa_i| rho(i)/rho(j)) for many w, i;
   (ii) case (2) with the weight j^(1/2);  (iii) random integer vectors kappa with sum 0: the choice of i, i' of the proof is carried
   out literally and the ratio (Sigma_i+Sigma_i'+|kappa_i'|+(1/i+1/i') sum|kappa_j|/j)/|kappa_i| is recorded;
   (iv) why rho is needed: the naive choice 'i active with |kappa_i| i^(1/2) maximal' fails.   d_ij as in (4.2)."""
import numpy as np
rng = np.random.default_rng(7)
def dinv(i, j):
    i, j = np.broadcast_arrays(np.asarray(i, float), np.asarray(j, float))
    t = np.abs(i-j); t[t == 0] = np.inf
    r = np.maximum(1/np.maximum(i, j), t**-8.); r[np.isinf(t)] = 0
    return r
print("(i) case (1)")
for w in (32, 100, 1000, 10**4, 10**5):
    wp = 4*w; j = np.arange(1, wp)
    rho = np.where(j <= w, j**.5, w**.5*(1.+np.maximum(j-w, 0))**-4)
    best = (0, 0)
    I = np.unique(np.r_[np.arange(1, min(wp//2, 200)), np.geomspace(1, wp//2-1, 60).astype(int), np.arange(max(1, w-60), min(w+60, wp//2))])
    for i in I:
        # splitting of the text: 1/max(i,j) only for j < w (the rest is <= K/w <= 1), |i-j|^-8 for all j < w'
        t = np.abs(i-j).astype(float); t[t == 0] = np.inf
        s = (rho[i-1]/rho*((j < w)*(j != i)/np.maximum(i, j) + t**-8.)).sum() + 2
        if s > best[0]: best = (s, i)
    print(f"   w={w:>6}: sup_i of the bound of Sigma_i/|kappa_i| in the proof = {best[0]:.3f} at i={best[1]}")
print("(ii) case (2): N modes, all active")
for N in (10, 1000, 10**5):
    j = np.arange(1, N+1); best = (0, 0)
    for i in np.unique(np.r_[np.arange(1, min(N, 100)+1), np.geomspace(1, N, 80).astype(int)]):
        s = ((i/j)**.5*dinv(i, j)).sum()
        if s > best[0]: best = (s, i)
    print(f"   N={N:>6}: sup_i Sigma_i/|kappa_i| = {best[0]:.3f} at i={best[1]}")
print("(iii) random kappa, literal choice of i and i'")
def test1(w, K, N):
    wp = 4*w
    n = rng.integers(2, 12); supp = set()
    supp.add(int(rng.integers(1, w)))
    while len(supp) < n:
        t = rng.integers(0, 4)
        x = int(rng.integers(1, w)) if t == 0 else int(np.clip(w+rng.integers(-8, 9), 1, N)) if t == 1 else int(rng.integers(1, N+1)) if t == 2 else int(rng.integers(1, 20))
        supp.add(x)
    supp = np.array(sorted(supp)); k = np.zeros(len(supp), int)
    m = K//2
    for _ in range(m):
        x, y = rng.choice(len(supp), 2, replace=False, p=None); k[x] += 1; k[y] -= 1
    if rng.random() < .5:                          # concentrate
        x, y = rng.choice(len(supp), 2, replace=False); k[:] = 0; k[x] = K//2-1; k[y] = -(K//2-1)
        z = [q for q in range(len(supp)) if supp[q] < w]
        z = z[0]; 
        if k[z] == 0:
            k[z] = 1; k[y if y != z else x] -= 1
    s0 = k != 0; supp, k = supp[s0], k[s0]
    if not (supp < w).any() or abs(k).sum() > K: return None
    rho = np.where(supp <= w, supp**.5, w**.5*(1.+np.maximum(supp-w, 0))**-4)
    inA1 = supp < wp
    q = np.argmax(np.where(inA1, abs(k)*rho, -1)); i = supp[q]
    assert 2*i < wp
    Si = (abs(k)*dinv(i, supp)).sum()
    cand = [x for x in range((w+1)//2, w) if x not in set(supp.tolist())]
    c = np.array(cand); v = (abs(k)[None, :]*np.minimum(1, np.abs(c[:, None]-supp[None, :]).astype(float)**-8.)).sum(1)
    good = c[v <= 1]; assert len(good)
    ip = int(good[rng.integers(len(good))])
    Sip = (abs(k)*dinv(ip, supp)).sum()
    return (Si+Sip+(1/i+1/ip)*(abs(k)/supp).sum())/abs(k[q])
for (w, K) in ((640, 20), (3200, 100), (32000, 1000)):
    r = [t for t in (test1(w, K, 8*w) for _ in range(4000)) if t is not None]
    print(f"   w={w}, K={K}: {len(r)} vectors, max ratio = {max(r):.3f}")
def test2(N, K):
    n = min(N, int(rng.integers(2, 10))); supp = rng.choice(np.arange(1, N+1), n, replace=False); k = np.zeros(n, int)
    for _ in range(K//2):
        x, y = rng.choice(n, 2, replace=False); k[x] += 1; k[y] -= 1
    s0 = k != 0; supp, k = supp[s0], k[s0]
    if not len(k): return None
    q = np.argmax(abs(k)*supp**.5); i = supp[q]; kk = np.zeros(N+1, int); kk[supp] = k
    c = np.array([x for x in range(max(1, -(-i//100)), N+1) if x != i and (kk[x]*kk[i] <= 0 or 2*abs(kk[x]) <= abs(kk[i]))])
    assert len(c)
    out = 0
    for ip in rng.choice(c, min(5, len(c))):
        num = (abs(k)*dinv(i, supp)).sum()+(abs(k)*dinv(ip, supp)).sum()+(1/i+1/ip)*(abs(k)/supp).sum()+abs(kk[ip])
        assert 2*abs(kk[i]-kk[ip]) >= abs(kk[i]); out = max(out, num/abs(kk[i]-kk[ip]))
    return out
for (N, K) in ((2, 6), (3, 8), (10, 30), (300, 50), (5000, 200)):
    r = [t for t in (test2(N, K) for _ in range(3000)) if t is not None]
    print(f"   all active, N={N}, K={K}: {len(r)} vectors, max error ratio/|kappa_i-kappa_i'| = {max(r):.2f}")
print("(iv) naive choice (i active, |kappa_i| i^(1/2) maximal among active modes): kappa = e_(w-1) - (L+1) e_w + L e_(5w)")
for L in (10, 100, 1000):
    w = 32*(2*L+2)
    print(f"   L={L}: Sigma_i/|kappa_i| >= |kappa_w|/d_(w-1,w) = {L+1};   with rho: i = w, |kappa_i| = {L+1}, Sigma_i/|kappa_i| = {(1+L/(5*w))/(L+1):.4f}")
