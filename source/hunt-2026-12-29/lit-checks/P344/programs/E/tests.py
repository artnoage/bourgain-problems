"""Sanity tests (floating point; evidence only, not proof) for arXiv:2612.48329v1.
T1  pointwise HLS step of the case d=1 (after (16)): sup of the ratio over random data.
T2  Lemma 2.4 (19) with random measures, r = 2, 3, 4.
T3  three translated dyadic grids: distance to the boundary >= r/3 (exact arithmetic).
T4  lattice sums: d = 2, 3, below and at the critical exponent.
T5  (36) in dimension one, many different widths: no growth with the number of widths."""
import random
from fractions import Fraction as Fr
import numpy as np

rng = np.random.default_rng(1)


def t1():
    print('T1 pointwise HLS step, ratio = sum_{i<=j} T_iT_j/V_ij^(2-q) / (sum (T^a/W^(a-q))^(1/q))^q')
    for (a, q) in [(1.9, 1.2), (1.5, 1.5), (1.5, 1.1), (1.2, 1.05), (1.95, 1.9)]:
        best = 0
        for _ in range(3000):
            n = int(rng.integers(1, 60))
            sc = rng.uniform(0, 12)
            T = np.exp(sc*rng.standard_normal(n))
            W = np.exp(sc*rng.standard_normal(n))
            if rng.random() < .5:                     # near extremal profile for HLS
                i = np.arange(n)-rng.integers(0, n)
                W = np.ones(n)
                T = (1+(i/rng.uniform(.5, 10))**2)**(-q/2.)
            V = (T**(2-a)*W**(a-q))**(1/(2-q))
            cs = np.concatenate([[0], np.cumsum(V)])
            Vij = cs[None, 1:]-cs[:-1, None]
            iu = np.triu_indices(n)
            lhs = (T[iu[0]]*T[iu[1]]/np.maximum(Vij[iu], V[iu[0]])**(2-q)).sum()
            rhs = ((T**a/W**(a-q))**(1/q)).sum()**q
            best = max(best, lhs/rhs)
        print('   a=%.2f q=%.2f  max ratio %.3f' % (a, q, best))


def t2():
    print('T2 Lemma 2.4: lhs/rhs (must be <= 1)')
    for r in (2, 3, 4):
        best = 0
        for _ in range(3000):
            a = rng.uniform(1.05, 1.95)
            q = rng.uniform(1.01, a)
            nz, nv = int(rng.integers(1, 6)), int(rng.integers(1, 6))
            sc = rng.uniform(0, 4)
            G2 = np.exp(sc*rng.standard_normal((r, nv, nz)))
            w = np.exp(sc*rng.standard_normal((r, nv, nz)))
            m = rng.random((r, nv))
            E = lambda X: np.einsum('rv,rvz->rz', m, X)
            W = E(w).max(0)
            Zr = G2**a/w**(a-q)
            K = E(Zr).sum(1).max()
            g = (q-1)/(r-1)
            lhs = (np.prod(E(G2)**(a/r), 0)/W**(a-q)).sum()
            rhs = K**(1-g)*np.prod(E(Zr**(1/r)), 0).sum()**g
            best = max(best, lhs/rhs)
        print('   r=%d max %.6f' % (r, best))


def t3():
    random.seed(2)
    worst = Fr(1)
    for _ in range(20000):
        k = random.randint(0, 12)
        r = Fr(1, 2**k)
        c = Fr(random.randint(0, 3*2**16), 2**16*random.choice([1, 3, 5, 7]))
        best = Fr(0)
        for t in (Fr(0), Fr(1, 3), Fr(2, 3)):
            y = (c-t) % r
            best = max(best, min(y, r-y)/r)
        worst = min(worst, best)
    print('T3 worst case of max_translate dist/r =', worst, '>= 1/3:', worst >= Fr(1, 3))


def t4():
    print('T4 lattice sums: N^-dp/2 * int |sum_{k in [1,N]^d} e(k.x+|k|^2 t)|^p')
    for d, ps in ((2, (3.0, 3.5, 4.0)), (3, (3.0, 3.2, 10/3))):
        for p in ps:
            row = []
            for N in (4, 8, 16, 32, 64, 128):
                nx = 8*N
                nt = 16*N*N
                ks = np.arange(1, N+1)
                acc = 0.
                B = 4096
                for s in range(0, nt, B):
                    t = (np.arange(s, min(nt, s+B))+.5)/nt
                    c = np.zeros((len(t), nx), complex)
                    c[:, ks] = np.exp(2j*np.pi*np.outer(t, ks**2 % (2*nt)))
                    S = np.abs(np.fft.ifft(c, axis=1)*nx)
                    acc += ((S**p).mean(1)**d).sum()
                row.append(acc/nt/N**(d*p/2))
            tag = 'critical' if abs(p-2-4/d) < 1e-9 else 'subcritical'
            print('   d=%d p=%.3f %-11s' % (d, p, tag), ' '.join('%.3f' % x for x in row))


def t5():
    print('T5 (36) in dimension one with n widths 1,2,4,...: max of lhs/rhs over random data')
    x = np.linspace(-6, 6, 2**15, endpoint=False)
    dx = x[1]-x[0]
    B = np.abs(x) <= 1
    w = (1+np.abs(x))**(-6.)
    w /= w.sum()*dx
    for n in (1, 2, 4, 6, 8):
        best = 0
        for _ in range(400):
            a = rng.uniform(1.1, 1.9)
            q = rng.uniform(1.02, a)
            mu = np.exp(rng.uniform(0, 4)*rng.standard_normal(n))
            mu /= mu.sum()
            U = np.zeros(len(x), complex)
            WU = np.zeros(len(x))
            GU = np.zeros(len(x))
            same = rng.random() < .5
            p0 = rng.uniform(-1, 1)
            for j in range(n):
                s = 2.**j
                c = 1.5*s                       # dyadic intervals [s,2s), disjoint
                p = p0 if same else rng.uniform(-1.5, 1.5)
                p2 = p if rng.random() < .5 else rng.uniform(-1.5, 1.5)
                env = np.exp(-np.pi*(s*(x-p)/3)**2)
                Aj = np.exp(rng.uniform(0, 3)*rng.standard_normal())
                f = Aj*env*np.exp(2j*np.pi*(c*x+rng.random()))
                Wj = np.exp(rng.uniform(0, 3)*rng.standard_normal())*(1+s*np.abs(x-p2))**rng.choice([-2, 0, 2])
                U += f
                WU += Wj
                GU += mu[j]**(1-q)*np.abs(f)**(2*a)/Wj**(a-q)
            conv = (w*GU).sum()*dx
            for u in np.quantile(WU[B], [.02, .1, .3, .6, 1]):
                lhs = (np.abs(U)**2*(WU <= u)*B).sum()*dx/2
                best = max(best, lhs/(u**((a-q)/a)*conv**(1/a)))
        print('   n=%d  %.2f' % (n, best))


if __name__ == '__main__':
    t1(); t2(); t3(); t5(); t4()
