"""
T2. Independent blocks in F_2-spaces and in products of cyclic groups.

(a) (3.2):  || mu^|_{Lambda_I} ||_{A(Lambda_I)} <= pi * max_m || mu^|_{F_m} ||_{A(F_m)}      (LP, real case, F_2)
(b) explicit construction used in the second derivation: given h_m in L^1(G_m), ||h_m||_1 <= a, the function
      H = a * sum_{r=0}^{3} i^r  prod_m u_m^{(r)}(x_m),   u_m^{(r)} = h_m^{(r)}/a + (1 - int h_m^{(r)}/a) >= 0
    satisfies ||H||_1 <= 4a and H^ = h_m^ on Gamma_m \ {0} for every m.
(c) Lemma 3.3 with random mean-zero complex functions on finite sets; worst ratio sum||p_m|| / ||sum p_m(x_m)||.
"""
import itertools, random
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(5)

def chars2(n):
    N = 2**n
    return np.array([[1 - 2*(bin(g & x).count('1') & 1) for x in range(N)] for g in range(N)], dtype=float)

def quotient_norm(phi, A):
    """A: |F| x N matrix of character values; min ||f||_1 with (1/N) A f = phi"""
    N = A.shape[1]
    r = linprog(np.ones(2*N)/N, A_eq=np.hstack([A, -A])/N, b_eq=phi, bounds=(0, None), method='highs')
    assert r.status == 0, r.message
    return r.fun, r.x[:N]-r.x[N:]

def test_a():
    worst = 0
    for trial in range(60):
        dims = random.choice([(2, 2), (2, 3), (3, 3), (2, 2, 2), (1, 2, 3)])
        blocks = []
        for d in dims:
            k = random.randint(1, 2**d-1)
            blocks.append(random.sample(range(1, 2**d), k))
        Ms = [chars2(d) for d in dims]
        N = int(np.prod([2**d for d in dims]))
        pts = list(itertools.product(*[range(2**d) for d in dims]))
        rows = []; phi = []; a = []
        # random real measure (with atoms) on the product
        w = rng.standard_normal(N) * (rng.random(N) < rng.choice([0.1, 0.3, 1.0]))
        if np.abs(w).sum() == 0:
            w[0] = 1
        w /= np.abs(w).sum()
        for m, F in enumerate(blocks):
            A = np.array([[Ms[m][g, x[m]] for x in pts] for g in F])
            ph = A @ w
            a.append(quotient_norm(ph, Ms[m][F])[0])
            rows.append(A); phi.append(ph)
        tot = quotient_norm(np.concatenate(phi), np.vstack(rows))[0]
        ratio = tot / max(a) if max(a) > 1e-12 else 0
        assert tot >= max(a) - 1e-8
        assert tot <= np.pi*max(a) + 1e-8
        worst = max(worst, ratio)
    print('(a) max of ||.||_union / max ||.||_block =', worst, ' (real F_2 case; Lemma 3.3 allows pi, for real functions 2)')

def test_b():
    err = 0; worst = 0
    for trial in range(200):
        orders = [int(o) for o in rng.integers(2, 7, size=rng.integers(1, 5))]
        hs = []
        for o in orders:
            h = rng.standard_normal(o) + 1j*rng.standard_normal(o)
            h *= rng.random() / np.mean(np.abs(h))   # norm <= 1 with respect to normalised counting measure
            hs.append(h)
        a = max(np.mean(np.abs(h)) for h in hs)
        H = 0
        for r in range(4):
            U = np.ones([1]*0) if False else None
            for h in hs:
                part = {0: np.maximum(h.real, 0), 1: np.maximum(h.imag, 0), 2: np.maximum(-h.real, 0), 3: np.maximum(-h.imag, 0)}[r]
                u = part/a + (1 - np.mean(part)/a)
                assert u.min() >= -1e-12 and abs(u.mean()-1) < 1e-12
                U = u if U is None else np.multiply.outer(U, u)
            H = H + a * (1j**r) * U
        worst = max(worst, np.mean(np.abs(H))/a)
        FH = np.fft.fftn(H)/H.size
        for m, h in enumerate(hs):
            fh = np.fft.fft(h)/h.size
            idx = [0]*len(orders)
            for g in range(1, orders[m]):
                idx[m] = g
                err = max(err, abs(FH[tuple(idx)] - fh[g]))
    print('(b) max coefficient error', err, '; max ||H||_1/a =', worst, '(bound 4)')

def test_c():
    worst = 0
    for trial in range(20000):
        M = int(rng.integers(1, 6))
        tot = 0; sets = []
        for m in range(M):
            q = int(rng.integers(2, 7))
            wt = rng.dirichlet(np.ones(q)*rng.choice([0.05, 0.3, 1.0]))
            v = rng.standard_normal(q) + 1j*rng.standard_normal(q)
            v *= np.exp(rng.normal(0, 2, q))
            v -= (wt*v).sum()
            tot += np.abs(v).max(); sets.append(v)
        # sup of |sum v_m| over independent choices: maximise over directions (exact up to grid; lower bound for the sup)
        th = np.linspace(0, 2*np.pi, 721)[:-1]
        sup = max(sum((np.exp(-1j*t)*v).real.max() for v in sets) for t in th)
        worst = max(worst, tot/sup)
    # the extremal configuration: rare large values in M equidistributed directions
    M = 720; e = 1e-6
    al = 2*np.pi*np.arange(M)/M
    th = al + np.pi/M/2
    sup = max(np.maximum(np.cos(al - t), -e*np.cos(al-t)).sum() for t in np.concatenate([al, th]))
    print('(c) worst random ratio', worst, '; equidistributed rare values: ratio', M/sup, ' pi =', np.pi)

random.seed(3)
test_a(); test_b(); test_c()
