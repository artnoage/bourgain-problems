# Checks for the second derivation of Lemma 7 (no submodularity, no function p, no (5.7)):
#   A_+ = Q_T + Q_T',  A_- = 2 (Q_T^-1 + Q_T'^-1)^-1,  M(Q) = log det Q + q L0.
# (a) 1_{v in Q_T}+1_{v in Q_T'} <= 1_{v in A_+}+1_{v in A_-};  (b) lower and upper bounds of A_+-;
# (c) det A_+ det A_- = 2^q det Q_T det Q_T';  (d) |mean M(A_+-) - M(Q)| <= 2 q n0 l;
# (e) M(A_+)-M(A_-) = log prod (1+rho)^2/(2 rho) >= 2 s when min rho <= e^{-2s}.
# (f) exact tree recursion for small n:  P(v_n in Q) <= mean over the 2^n leaves of 1(v_0 in Q_leaf).
import mpmath as mp, random, itertools, math
mp.mp.dps = 120
random.seed(7)

def rand_orth(q):
    A = mp.matrix(q, q)
    for i in range(q):
        for j in range(q):
            A[i, j] = mp.mpf(random.gauss(0, 1))
    Q, R = mp.qr(A)
    return Q

def rand_pd(q, spread):
    O = rand_orth(q)
    D = mp.diag([mp.exp(mp.mpf(random.uniform(-spread, spread))) for _ in range(q)])
    return O*D*O.T

def diag(l): return mp.diag(l)
def inside(v, Q):
    x = mp.lu_solve(Q, v)
    return (v.T*x)[0] <= 1
def eigs(A):
    return [mp.re(z) for z in mp.eig(A, left=False, right=False)]
def eigsy(A):
    return list(mp.eigsy((A+A.T)/2, eigvals_only=True))

viol = dict(a=0, b=0, c=0, d=0, e=0, e2=0)
worst_d = 0; cnt = 0
for rep in range(250):
    q = random.randint(2, 5); n0 = random.randint(1, 3); l = random.choice([1, 1.5, 3])
    spread = random.choice([1, 5, 20, 40])
    Q = rand_pd(q, spread)
    Th = [diag([mp.exp(mp.mpf(random.uniform(-l, l))) for _ in range(q)]) for _ in range(n0)]
    k = random.randrange(n0)
    T = [j for j in range(n0) if j != k and random.random() < .5]
    P = mp.eye(q)
    for j in T: P = P*Th[j]
    Pi = P**-1
    QT = Pi*Q*Pi
    Tk = Th[k]**-1
    QTp = Tk*QT*Tk
    Ap = QT+QTp
    Am = 2*(QT**-1+QTp**-1)**-1
    # (a)
    for _ in range(12):
        v = mp.matrix([mp.mpf(random.gauss(0, 1)) for _ in range(q)])
        base = random.choice([QT, QTp, Ap, Am])
        x = mp.lu_solve(base, v); nv = mp.sqrt((v.T*x)[0])
        v = v/nv*mp.mpf(random.uniform(.6, 1.2))
        if inside(v, QT)+inside(v, QTp) > inside(v, Ap)+inside(v, Am): viol['a'] += 1
    # (b)
    lamQ = eigsy(Q); lo = min(lamQ); hi = max(lamQ)
    for A in (Ap, Am):
        w = eigsy(A)
        if min(w) < lo*mp.exp(-2*n0*l)*(1-mp.mpf(10)**-60) or max(w) > 2*mp.exp(2*n0*l)*hi*(1+mp.mpf(10)**-60): viol['b'] += 1
    # (c)
    r = mp.det(Ap)*mp.det(Am)/(mp.mpf(2)**q*mp.det(QT)*mp.det(QTp))
    if abs(r-1) > mp.mpf(10)**-50: viol['c'] += 1
    # (d)
    Mp, Mm, M0 = mp.log(mp.det(Ap)), mp.log(mp.det(Am)), mp.log(mp.det(Q))
    dd = abs((Mp+Mm)/2-M0)/(2*q*n0*l)
    worst_d = max(worst_d, dd)
    if dd > 1: viol['d'] += 1
    # (e)
    rho = eigs(QT**-1*QTp)
    pr = mp.mpf(1)
    for z in rho: pr *= (1+z)**2/(2*z)
    if abs(mp.log(pr)-(Mp-Mm)) > mp.mpf(10)**-30: viol['e'] += 1
    s = -mp.log(min(rho))/2
    if Mp-Mm < 2*s-mp.mpf(10)**-40: viol['e2'] += 1
    cnt += 1
print('random cases', cnt, 'violations', viol, 'largest |mean change|/(2 q n0 l) =', mp.nstr(worst_d, 5))

# (f) tree recursion, n0 = 1
mp.mp.dps = 60
bad = 0; tot = 0; lst = []
for rep in range(60):
    q = random.randint(2, 4); n = random.randint(4, 8)
    kind = random.choice(['cont', 'int'])
    if kind == 'cont':
        th = [[mp.exp(mp.mpf(random.uniform(-1, 1))) for _ in range(q)] for _ in range(n)]
    else:
        th = [[mp.mpf(x) for x in random.sample([1, 2, 3, 4, 5], q)] for _ in range(n)]
    # b chosen so that many sums vanish: orthogonal to q-1 of the vectors v_S
    vs = []
    for S in itertools.product([0, 1], repeat=n):
        v = [mp.mpf(1)]*q
        for k in range(n):
            if S[k]: v = [v[i]*th[k][i] for i in range(q)]
        vs.append(v)
    best = None
    for _ in range(40):
        sub = random.sample(range(2**n), q-1)
        A = mp.matrix(q, q)
        for a in range(q-1):
            nr = mp.sqrt(sum(x*x for x in vs[sub[a]]))
            for i in range(q): A[a, i] = vs[sub[a]][i]/nr
        for i in range(q): A[q-1, i] = mp.mpf(random.gauss(0, 1))
        rhs = mp.matrix(q, 1); rhs[q-1] = 1
        try: b = mp.lu_solve(A, rhs)
        except ZeroDivisionError: continue
        nb = mp.sqrt(sum(b[i]**2 for i in range(q))); b = b/nb
        z = sum(1 for v in vs if abs(sum(b[i]*v[i] for i in range(q))) < mp.mpf(10)**-30)
        if best is None or z > best[0]: best = (z, b)
    if best is None: continue
    b = best[1]
    L0 = 40; big = max(sum(x*x for x in v) for v in vs)
    Q = mp.exp(-L0)*(b*b.T)+2*big*(mp.eye(q)-b*b.T)
    p = sum(1 for v in vs if inside(mp.matrix(v), Q))/mp.mpf(2**n)
    leaves = [Q]
    for g in range(n-1, -1, -1):
        Ti = diag([1/th[g][i] for i in range(q)])
        new = []
        for X in leaves:
            Y = Ti*X*Ti
            new += [X+Y, 2*(X**-1+Y**-1)**-1]
        leaves = new
    one = mp.matrix([1]*q)
    est = sum(1 for X in leaves if inside(one, X))/mp.mpf(2**n)
    tot += 1
    if p > est+mp.mpf(10)**-20: bad += 1
    lst.append((q, n, float(p), float(est)))
print('tree test:', tot, 'cases, violations of P(v_n in Q) <= mean over leaves:', bad)
for x in lst[:14]: print('   q=%d n=%d  P(v_n in Q)=%.4f  mean over leaves=%.4f' % x)
