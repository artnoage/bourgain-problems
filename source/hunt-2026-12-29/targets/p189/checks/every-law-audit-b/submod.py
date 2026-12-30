# High precision check of the submodularity inequality in (5.6) (first part):
#   log det(1+tQ)+log det(1+tQ') - log det(1+t Q v Q') - log det(1+t Q ^ Q') >= 0,  t = e^{-s},
# and of a sign test: the opposite inequality must fail for generic non-commuting Q, Q' (so the test is not vacuous).
import mpmath as mp, random
mp.mp.dps = 150
random.seed(12)
def rand_mat(q, scale):
    A = mp.matrix(q, q)
    for i in range(q):
        for j in range(q): A[i, j] = mp.mpf(random.gauss(0, 1))
    D = mp.diag([mp.exp(mp.mpf(random.uniform(-scale, scale))) for _ in range(q)])
    return A*D
viol = 0; pos = 0; tot = 0; mn = None
for rep in range(1500):
    q = random.randint(2, 6)
    W = rand_mat(q, random.choice([0, 3, 15]))
    sc = random.choice([1, 5, 25])
    t1 = [mp.exp(mp.mpf(random.uniform(-sc, sc))) for _ in range(q)]
    t2 = [mp.exp(mp.mpf(random.uniform(-sc, sc))) for _ in range(q)]
    def Q(t): return W*mp.diag(t)*W.T
    mx = [max(a, b) for a, b in zip(t1, t2)]; mi = [min(a, b) for a, b in zip(t1, t2)]
    for _ in range(3):
        t = mp.exp(mp.mpf(random.uniform(-40, 40)))
        f = lambda ta: mp.log(mp.det(mp.eye(q)+t*Q(ta)))
        d = f(t1)+f(t2)-f(mx)-f(mi)
        tot += 1
        if d < -mp.mpf(10)**-80: viol += 1
        if d > mp.mpf(10)**-80: pos += 1
        rel = d
        if mn is None or rel < mn: mn = rel
print('tests', tot, 'violations', viol, 'strictly positive', pos, 'smallest value', mp.nstr(mn, 5))
