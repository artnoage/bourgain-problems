"""
Test of the geometric facts used in D >= 2 (exact combinatorics on finite pieces of Z^D), random bad sets:
 (a) [G,5.3]  every point of the outer *-boundary of the inner set I(x0,s0) is good;
 (b) [G, Lemma 8, Step 3]: if a ball {|y-x|<r} contains a point of I and a point outside, it contains a point of dI;
 (c) [M,(3.1),(3.2)] for T and for the truncated distance min(T,N0): it changes along a bond only at a good point, by exactly 1;
 (d) [M,(4.1)] sum_x F(x) 2 Im(conj u(x) (Delta u)(x)) = sum over pairs (x,b) of DeltaF(b) j_{x->b}, for F = Phi(min(T,N0)-shift), Phi decreasing;
 (e) |T(x)-T(y)| <= |x-y|_1 ; boxes: a point outside a box has at most one neighbour in it;
 (f) the lower bound |x| <= 2*5^D T(x) + X_* : size of X_* in units of 1 for independent bad points (only an illustration).
Controls: with a weight that is not a function of T the identity (d) must fail; with the 1-neighbour boundary replaced by clusters of the
wrong connectivity (nearest neighbour clusters) (a) must fail for some samples.
"""
import numpy as np, itertools, collections, random
rng = np.random.default_rng(20261230)

def neigh(D, star):
    if star: return [d for d in itertools.product((-1,0,1), repeat=D) if any(d)]
    out = []
    for i in range(D):
        for s in (-1, 1):
            e = [0]*D; e[i] = s; out.append(tuple(e))
    return out

def cluster_of(bad, seeds, N, D, nb):
    seen = set(); dq = collections.deque()
    for s in seeds:
        if bad[s] and s not in seen: seen.add(s); dq.append(s)
    while dq:
        x = dq.popleft()
        for d in nb:
            y = tuple(a+b for a, b in zip(x, d))
            if all(0 <= c < N for c in y) and bad[y] and y not in seen: seen.add(y); dq.append(y)
    return seen

def inner(bad, x0, s0, N, D, nb):
    I = set(itertools.product(*[range(c-s0, c+s0+1) for c in x0]))
    seeds = list(itertools.product(*[range(c-s0-1, c+s0+2) for c in x0]))
    return I | cluster_of(bad, seeds, N, D, nb)

def bdry(I, D):
    nb = neigh(D, True)
    return {tuple(a+b for a, b in zip(x, d)) for x in I for d in nb} - I

def test_inner(D, N, dens, s0, reps, star=True):
    nbad = 0; ntot = 0; skipped = 0
    for _ in range(reps):
        bad = rng.random((N,)*D) < dens
        x0 = (N//2,)*D
        I = inner(bad, x0, s0, N, D, neigh(D, star))
        if any(min(x) < 3 or max(x) > N-4 for x in I): skipped += 1; continue
        dI = bdry(I, D); ntot += len(dI); nbad += sum(bool(bad[b]) for b in dI)
        # (b)
        for _ in range(30):
            r = int(rng.integers(1, 4)); x = tuple(int(c) for c in rng.integers(r+1, N-r-1, size=D))
            ball = list(itertools.product(*[range(c-r+1, c+r) for c in x]))
            ins = [y in I for y in ball]
            if any(ins) and not all(ins): assert any(y in dI for y in ball)
    return ntot, nbad, skipped

def fpp(good, src, N, D):
    """0-1 BFS: minimal number of good points y_1..y_N on nearest neighbour paths from src (the start is not counted)."""
    INF = 10**9; T = np.full((N,)*D, INF); T[src] = 0; dq = collections.deque([src]); nb = neigh(D, False)
    while dq:
        x = dq.popleft()
        for d in nb:
            y = tuple(a+b for a, b in zip(x, d))
            if all(0 <= c < N for c in y):
                w = 1 if good[y] else 0
                if T[x] + w < T[y]:
                    T[y] = T[x] + w; (dq.append if w else dq.appendleft)(y)
    return T

def test_T(D, N, dens, N0, reps):
    maxdev = 0
    for _ in range(reps):
        bad = rng.random((N,)*D) < dens; good = ~bad
        src = (N//2,)*D
        T = fpp(good, src, N, D); assert T[src] == 0
        Tc = np.minimum(T, N0)
        u = rng.normal(size=(N,)*D) + 1j*rng.normal(size=(N,)*D)
        eta = 0.3; shift = 0.37
        F = 1/(1+np.exp(eta*(Tc - shift)))
        lhs = 0.0; rhs = 0.0; nb = neigh(D, False); lhs_bad = 0.0; W = rng.random((N,)*D)
        for x in itertools.product(range(N), repeat=D):
            for d in nb:
                y = tuple(a+b for a, b in zip(x, d))
                if not all(0 <= c < N for c in y): continue
                cur = 2*(np.conj(u[x])*u[y]).imag
                lhs += F[x]*cur; lhs_bad += W[x]*cur
                assert abs(T[x]-T[y]) <= 1
                for S in (T, Tc):
                    if S[y] > S[x]: assert S[y] == S[x]+1 and good[y]
                if Tc[y] == Tc[x]+1:          # pair (x,b=y): b good, j_{x->b} = 2 Im(conj u(b) u(x))
                    b = y; dF = 1/(1+np.exp(eta*(Tc[b]-shift))) - 1/(1+np.exp(eta*(Tc[b]-1-shift)))
                    assert dF < 0
                    rhs += dF*2*(np.conj(u[b])*u[x]).imag
        scale = np.sum(np.abs(u)**2)
        assert abs(lhs-rhs) < 1e-10*scale, (lhs, rhs)
        assert abs(lhs_bad-rhs) > 1e-6*scale
        # (e), (f)
        pts = [tuple(int(c) for c in rng.integers(0, N, size=D)) for _ in range(200)]
        for x, y in zip(pts[::2], pts[1::2]): assert abs(T[x]-T[y]) <= sum(abs(a-b) for a, b in zip(x, y))
        for x in itertools.product(range(N), repeat=D):
            dist = max(abs(a-b) for a, b in zip(x, src)); maxdev = max(maxdev, dist - 2*5**D*T[x])
    return maxdev

print("(a),(b): (D,N,density,s0,reps) -> boundary points tested, bad ones among them (must be 0), samples skipped (cluster too large)")
for (D, N, dens, s0, reps) in [(2, 61, .05, 4, 60), (2, 61, .2, 4, 60), (2, 81, .3, 5, 40), (3, 25, .03, 2, 30), (3, 31, .06, 2, 20)]:
    r = test_inner(D, N, dens, s0, reps); print((D, N, dens, s0, reps), r); assert r[1] == 0 and r[0] > 0
c = test_inner(2, 61, .3, 4, 60, star=False); print("control with nearest-neighbour clusters (bad boundary points must occur):", c); assert c[1] > 0
print("(c),(d),(e): (D,N,density,N0,reps) -> max over x of |x| - 2*5^D T(x)")
for (D, N, dens, N0, reps) in [(2, 41, .1, 7, 5), (2, 41, .3, 5, 5), (3, 15, .05, 4, 4), (3, 15, .3, 3, 3)]:
    print((D, N, dens, N0, reps), test_T(D, N, dens, N0, reps))
# (e) neighbours of a box
for D in (2, 3, 4):
    R = 2; box = set(itertools.product(range(-R, R+1), repeat=D)); out = {tuple(a+b for a, b in zip(x, d)) for x in box for d in neigh(D, False)} - box
    assert max(sum(tuple(a+b for a, b in zip(y, d)) in box for d in neigh(D, False)) for y in out) == 1 and len(out) == 2*D*(2*R+1)**(D-1)
print("ALL CHECKS PASSED")
