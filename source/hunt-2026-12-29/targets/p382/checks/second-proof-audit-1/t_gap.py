# Stress test of Lemma 4.2-4.4: norm of sum_v e^{i theta_v} lambda(v)^{-1} on l^2_0(G_q), phases chosen adversarially.
import numpy as np, itertools, sys, time
rng = np.random.default_rng(1)

def mul(A, B): return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
def inv(A): return (A[3], -A[1], -A[2], A[0])
g = {0: (2, 3, 1, 2), 1: (6, 35, 1, 6)}
g[2] = inv(g[0]); g[3] = inv(g[1])
bar = lambda i: (i+2) % 4

def Vset(a, j):
    return [mul(g[l], g[m]) for l in range(4) for m in range(4) if l != bar(a) and m != bar(l) and m != bar(j)]

def group(q):
    r = np.arange(q, dtype=np.int64)
    a, b, c = np.meshgrid(r, r, r, indexing='ij'); a = a.ravel(); b = b.ravel(); c = c.ravel()
    els = []
    for d in range(q):
        ok = (a*d-b*c) % q == (1 % q)
        els.append(np.stack([a[ok], b[ok], c[ok], np.full(ok.sum(), d)], 1))
    E = np.concatenate(els)
    key = ((E[:, 0]*q+E[:, 1])*q+E[:, 2])*q+E[:, 3]
    o = np.argsort(key); return E[o], key[o]

def leftperm(E, key, v, q):
    a = (v[0]*E[:, 0]+v[1]*E[:, 2]) % q; b = (v[0]*E[:, 1]+v[1]*E[:, 3]) % q
    c = (v[2]*E[:, 0]+v[3]*E[:, 2]) % q; d = (v[2]*E[:, 1]+v[3]*E[:, 3]) % q
    return np.searchsorted(key, ((a*q+b)*q+c)*q+d)

def orbit_size(perms, n):
    seen = np.zeros(n, bool); fr = np.array([0]); seen[0] = True
    while len(fr):
        nx = np.unique(np.concatenate([p[fr] for p in perms])); nx = nx[~seen[nx]]; seen[nx] = True; fr = nx
    return int(seen.sum())

def test(q, starts=3, outer=12, inner=4):
    E, key = group(q); n = len(E)
    neg = leftperm(E, key, (-1, 0, 0, -1), q)
    res = []
    for a in range(4):
        for j in range(4):
            V = Vset(a, j); P = [leftperm(E, key, v, q) for v in V]; Pi = [leftperm(E, key, inv(v), q) for v in V]
            S = [leftperm(E, key, mul(v2, inv(v1)), q) for v1 in V for v2 in V if v1 != v2]
            gen = orbit_size(S, n)
            worst = 0
            for st in range(starts):
                f = rng.normal(size=n)+1j*rng.normal(size=n)
                if st % 3 == 1: f = f-f[neg]
                if st % 3 == 2: f = f+f[neg]
                f -= f.mean(); f /= np.linalg.norm(f)
                th = rng.uniform(0, 2*np.pi, len(V)) if st else np.zeros(len(V))
                for it in range(outer):
                    z = np.exp(1j*th)
                    for _ in range(inner):
                        h = sum(zz*f[p] for zz, p in zip(z, P))
                        f = sum(np.conj(zz)*h[p] for zz, p in zip(z, Pi)); f -= f.mean(); f /= np.linalg.norm(f)
                    F = [f[p] for p in P]
                    G = np.array([[np.vdot(x, y) for y in F] for x in F])
                    for _ in range(20):
                        for k in range(len(V)):
                            w = sum(np.exp(1j*th[m])*G[k, m] for m in range(len(V)) if m != k); th[k] = np.angle(w)
                h = sum(np.exp(1j*t)*f[p] for t, p in zip(th, P)); worst = max(worst, np.linalg.norm(h)/len(V))
            res.append((a, j, len(V), gen, worst))
    return n, res

if __name__ == "__main__":
  for q in [int(x) for x in sys.argv[1:]]:
    t = time.time(); n, res = test(q)
    full = [r for r in res if r[3] == n]; bad = [r for r in res if r[3] != n]
    print(f"q={q} |G_q|={n} sets generating G_q: {len(full)}/16, worst adversarial norm/|V| over these: {max([r[4] for r in full] or [float("nan")]):.4f};",
          "exceptional:", [(r[0], r[1], r[3], round(r[4], 4)) for r in bad], f"{time.time()-t:.0f}s", flush=True)
