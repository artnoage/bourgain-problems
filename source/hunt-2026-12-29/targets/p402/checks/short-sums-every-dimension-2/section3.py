"""Section 3 as second reader.  (1) constants of 3.1 for many (d,kappa,gamma), exact rationals;
(2) identity sum_{|beta|=j} c_beta(w) omega^beta = -(1/j) Re u_omega(w)^j and |u|^2 = 1/N, exact, by power series;
(3) recovery of points of the closed upper half-space from the power sums of d directions, high precision."""
from fractions import Fraction as F
import math, random, itertools
import mpmath as mp
# (1)
for d in (2, 3, 5, 8):
    for ka in (F(1), F(1, 2), F(1, 10), F(1, 100)):
        for ga in (F(1), F(1, 3), F(1, 50)):
            kp = min(ka, F(1, 20)); Q0 = (1+2/ka)**d
            k = math.ceil((Q0+3)/(kp*ga))
            mhi, mlo, J, c0, eta, sig = ka/2, F(1, 4*k), 8*k, ka/8, ka/32, F(1, 16*k)
            assert k >= 12/ka and mlo < mhi and sig < ka
            assert k*kp*ga >= Q0+3
            assert 1-mlo*(J+1) <= -1                         # Taylor error in Lemma 7
            assert c0+ka/2-ka <= -c0                         # |z(y)-y| in Lemma 7
            assert c0/2+eta < c0                             # N_{i+1}
            assert mlo*2*k == F(1, 2) and 2*k <= J           # (3.3)
            assert eta-F(1, 2)+4*sig*(k-1) <= -F(1, 5)       # 3.7
            assert math.ceil(2/ka)**d <= Q0                  # number of beta with |beta|<2/kappa
print('(1) constants of 3.1: consistent in all cases')
# (2) exact: log|y+t om - w| along rational directions, with p, q^2 rational
random.seed(3)
def rat(): return F(random.randint(-9, 9), random.randint(1, 7))
def unit(n):
    u = [rat() for _ in range(n-1)]; s = sum(a*a for a in u)
    return [2*a/(1+s) for a in u]+[(s-1)/(1+s)]
Jm = 7
for d in (2, 3, 4):
    for _ in range(20):
        p = [rat() for _ in range(d)]; q2 = F(random.randint(0, 30), 7); om = unit(d)
        N = sum(a*a for a in p)+q2
        if N == 0: continue
        a = sum(x*y for x, y in zip(om, p))
        assert N-a*a >= 0
        # power series of (1/2) log(1 + (t^2-2 a t)/N) up to t^Jm
        s = [F(0), -2*a/N, 1/N]+[F(0)]*(Jm-2)
        ser = [F(0)]*(Jm+1); pw = [F(1)]+[F(0)]*Jm
        for n in range(1, Jm+1):
            pw = [sum(pw[i]*s[m-i] for i in range(m+1)) for m in range(Jm+1)]
            for m in range(Jm+1): ser[m] += F((-1)**(n+1), 2*n)*pw[m]
        # Re u^j, u = (a + i sqrt(N-a^2))/N : recursion x_{j+1} = 2 Re u x_j - |u|^2 x_{j-1}
        x = [F(1), a/N]
        for j in range(2, Jm+1): x.append(2*a/N*x[-1]-x[-2]/N)
        for j in range(1, Jm+1): assert ser[j] == -x[j]/j
print('(2) jets along a direction: exact identity')
# (3)
mp.mp.dps = 60
random.seed(7)
def recover(d, k, delta):
    W0 = [[mp.mpf(random.uniform(-1, 1)) for _ in range(d)]+[mp.mpf(random.uniform(0, 1))] for _ in range(k)]
    # w = tuple with almost the same power sums: exact solution (a permutation) moved by delta
    perm = list(range(k)); random.shuffle(perm)
    W = [[c+delta*mp.mpf(random.uniform(-1, 1)) for c in W0[j][:d]]+[abs(W0[j][d]+delta*mp.mpf(random.uniform(-1, 1)))] for j in perm]
    dirs = []
    while len(dirs) < d:
        v = [random.gauss(0, 1) for _ in range(d)]; n = math.sqrt(sum(a*a for a in v)); dirs.append([a/n for a in v])
    def u(om, w):
        a = sum(mp.mpf(o)*c for o, c in zip(om, w[:d])); N = sum(c*c for c in w)
        return mp.mpc(a, mp.sqrt(N-a*a))/N
    err = 0; psum = 0
    for om in dirs:
        U0 = [u(om, w) for w in W0]; U = [u(om, w) for w in W]
        psum = max([psum]+[abs(sum(mp.re(a**j) for a in U)-sum(mp.re(a**j) for a in U0)) for j in range(1, 2*k+1)])
        for l in range(k):
            Q0 = 1; low = 1
            for b in U0: Q0 *= (U[l]-b)*(U[l]-mp.conj(b)); low *= abs(U[l]-b)**2
            assert low <= abs(Q0)*(1+mp.mpf(10)**-40)                 # (3.5)
            err = max(err, abs(Q0))
    # candidates: for each multi-index (l_1..l_d) the point (p~,H^{1/2})
    M = mp.matrix(d, d)
    for i in range(d):
        for j in range(d): M[i, j] = dirs[i][j]
    cand = []
    for ls in itertools.product(range(k), repeat=d):
        b = mp.matrix([sum(mp.mpf(o)*c for o, c in zip(dirs[i], W0[ls[i]][:d])) for i in range(d)])
        pt = mp.lu_solve(M, b); H = max(mp.mpf(0), sum(c*c for c in W0[ls[0]])-sum(c*c for c in pt))
        cand.append([pt[i] for i in range(d)]+[mp.sqrt(H)])
    dist = max(min(mp.sqrt(sum((a-b)**2 for a, b in zip(w, c))) for c in cand) for w in W)
    return psum, err, dist, len(cand)
for d, k in ((2, 3), (3, 3), (2, 5)):
    for dl in ('1e-6', '1e-12'):
        a, b, c, n = recover(d, k, mp.mpf(dl))
        print('(3) d=%d k=%d: power sums differ by %s, max |Q_0(u_l)| = %s, distance of the w_l from the %d candidates %s'
              % (d, k, mp.nstr(a, 2), mp.nstr(b, 2), n, mp.nstr(c, 2)))
