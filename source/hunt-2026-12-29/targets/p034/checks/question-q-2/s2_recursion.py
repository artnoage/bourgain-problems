"""Direct test of Steps 3 and 4: I_m(beta) is the capacity of the channel x -> x+V, V ~ Q_beta, input alphabet mT_0.
It is computed with the algorithm of Blahut and Arimoto (lower and upper bound), then compared with (B.9), (R1), (R2),
H(V) <= 2a and with the covering steps (C1), (C2). Floating point; evidence, not a proof."""
import itertools, math, numpy as np, time
from multiprocessing import Pool
LOG2 = math.log(2)

def greedy(T, shape):
    f = np.zeros(shape); z = (0,)*len(shape); f[z] = 1.0; m = 0
    ax = tuple(range(len(shape)))
    while True:
        rho = f/f[z]; t = min(T, key=lambda s: rho[s])
        if rho[t] >= .5: return rho, m
        f = sum(2.0**(-k*k)*np.roll(f, [k*a for a in t], axis=ax) for k in range(-31, 32)); m += 1

def capacity(W, tol=1e-7, itmax=4000):
    """W[x,y] transition matrix; returns (lower, upper) bounds for the capacity in nats"""
    n = W.shape[0]; p = np.full(n, 1/n)
    with np.errstate(divide='ignore', invalid='ignore'):
        logW = np.where(W > 0, np.log(np.where(W > 0, W, 1)), 0)
    hx = (W*logW).sum(1)
    for it in range(itmax):
        r = p @ W
        D = hx - W @ np.log(np.where(r > 0, r, 1))
        lo = math.log((p*np.exp(D)).sum()); up = D.max()
        if up - lo < tol: break
        p = p*np.exp(D); p /= p.sum()
    return lo, up

def run(j):
    name, T, shape, q = j
    t0 = time.time()
    T = [tuple(x % N for x, N in zip(t, shape)) for t in T]
    ax = tuple(range(len(shape))); z = (0,)*len(shape); size = int(np.prod(shape))
    rho, m0 = greedy(T, shape); a = math.log(rho.sum()); E = -np.log(np.maximum(rho, 1e-300))
    L = lambda b: math.log((rho**b).sum())
    Q = lambda b: rho**b/(rho**b).sum()
    nn = lambda b: b*(Q(b)*E).sum()
    ok = []; margins = {}
    def test(key, left, right, tol=1e-6):
        ok.append(left <= right + tol); margins[key] = min(margins.get(key, 9e9), right-left)
    for b in [2, 2.5, 3, 4.5, 6, 6.75, 8, 12, 18, 27, 40]:
        test('B9', nn(b), 2*(L(b/2)-L(b)))
        H = -(Q(b)*np.log(np.maximum(Q(b), 1e-300))).sum()
        test('H=L+n', abs(H-L(b)-nn(b)), 0); test('H<=2a', H, 2*a)
    test('L(1)=a', abs(L(1)-a), 0)
    # sumsets
    def sumset(B, C):
        return np.fft.irfftn(np.fft.rfftn(B.astype(float))*np.fft.rfftn(C.astype(float)), s=shape, axes=ax) > .5
    S = np.zeros(shape, bool); S[z] = True
    for t in T: S[t] = True; S[tuple(-x % N for x, N in zip(t, shape))] = True
    sets = {1: S}; M = 1
    while M < 8:
        S2 = sumset(sets[M], sets[M]); M *= 2; sets[M] = S2
        if S2.sum() > 900 or S2.all(): break
    cap = {}
    def C(m, b):
        if (m, b) not in cap:
            idx = list(zip(*np.nonzero(sets[m]))); Qb = Q(b)
            W = np.array([np.roll(Qb, x, axis=ax).ravel() for x in idx])
            cap[m, b] = capacity(W)
        return cap[m, b]
    ms = sorted(sets)
    betas = [2, 3, 4.5, 8]
    for m in ms:
        if m == 1:
            test('I_1<=a+log2', C(1, 8)[1], a+LOG2); continue
        for b in betas:
            test('R1', C(m, b)[1], C(m//2, 4*b)[1] + nn(4*b) + 2*LOG2*b*m)
    for m in ms:
        for b1, b2 in [(8, 3), (8, 2), (12, 4.5), (4.5, 3), (18, 2)]:
            test('R2', C(m, b1)[1], C(m, b2)[1] + L(b2)-L(b1)+nn(b2))
    # covering steps: greedy maximal r-separated subset of A gives a covering of A by translates of B_r
    def sep(A, r):
        todo = [x for x in zip(*np.nonzero(A))]; pts = 0; left = A.copy()
        for x in todo:
            if left[x]:
                pts += 1; left &= ~(np.roll(E, x, axis=ax) <= r)
        return pts
    for R in (.7, 1.5, 3, 7, 14):
        for r in (.3, 1, 2, 4):
            test('C1', sep(E <= R, r), (E <= 2*R+r/2).sum()/(E <= r/4).sum(), 1e-9)
    return (f"{name}: |G|={size}, m0={m0}, a={a:.3f}; I_m(2)=" + ", ".join(f"{C(m,2)[1]:.3f} (m={m}, log|mT_0|={math.log(sets[m].sum()):.2f})" for m in ms)
            + "; smallest right-left: " + ", ".join(f"{k}:{v:.3g}" for k, v in margins.items()) + f"; ok={all(ok)} [{time.time()-t0:.0f}s]"), all(ok)

I = lambda n: [tuple(int(i == j) for j in range(n)) for i in range(n)]
J = [("interval [1,5] in Z/160", [(i,) for i in range(1,6)], (160,), 3),
     ("dyadic n=6 in Z/512", [(2**i,) for i in range(6)], (512,), 6),
     ("T_1 in Z/64", [(1,)], (64,), 1),
     ("T_2 in (Z/20)^2", [t for t in itertools.product((-1,0,1), repeat=2) if any(t)], (20,20), 3),
     ("T_3 in (Z/8)^3", [t for t in itertools.product((-1,0,1), repeat=3) if any(t)], (8,)*3, 5),
     ("roots A_3 in (Z/9)^3", [tuple(int(k==i)-int(k==j) for k in range(3)) for i in range(4) for j in range(4) if i<j], (9,)*3, 3),
     ("basis of F_2^8", I(8), (2,)*8, 8), ("all of F_2^6", list(itertools.product((0,1), repeat=6)), (2,)*6, 6),
     ("basis of F_3^5", I(5), (3,)*5, 5), ("all of F_3^4", list(itertools.product((0,1,2), repeat=4)), (3,)*4, 4),
     ("all of Z/101", [(i,) for i in range(101)], (101,), 6), ("squares mod 101", [(i*i,) for i in range(1,51)], (101,), 6),
     ("{1,3,9,27,81} in Z/500", [(3**i,) for i in range(5)], (500,), 5),
     ("Hadamard 4 in (Z/5)^4", I(4)+[(1,1,1,1),(1,-1,1,-1),(1,1,-1,-1),(1,-1,-1,1)], (5,)*4, 7)]
if __name__ == "__main__":
    with Pool(6) as p:
        res = []
        for s, o in p.imap_unordered(run, J, chunksize=1):
            print(s, flush=True); res.append(o)
    print("all tests ok:", all(res), "number of examples:", len(res))
