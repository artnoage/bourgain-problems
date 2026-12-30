"""Independent test of the iteration (5.3),(5.6) and of the claim 'the actions are exactly the prescribed ones':
N modes, random rational quartic perturbation eps*P(z,zbar), rational A_j^2.  All k != 0 with |k|_1 <= 12 are removed at each step.
omega^infty is computed exactly up to eps^2 (and eps^3 internally) from the formulas of the paper and compared with
d/dI (K_1+K_2),  K_1 = <P>, K_2 = -1/2 sum_{k != 0} k . d/dI ( P_k P_{-k} / (k.lambda) )   (classical second order perturbation theory
in action-angle variables, I_j = |z_j|^2), evaluated at I_j = A_j^2.  Exact rational arithmetic."""
import itertools, random, sys
from fractions import Fraction as Fr
import t_algebra as T
from t_algebra import C, I
import sympy as sp

def setN(N, A2):
    T.N = N; T.A2 = A2
    T.one = {tuple([0]*2*N): C(1)}

def run(N, A2, lam, seed, order=3, sym=True):
    random.seed(seed); setN(N, A2)
    # quartic P = sum beta_{abcd} z_a z_b z_c z_d over letters, beta depends on the modes only (as in the paper)
    P = {}
    beta = {}
    for js in itertools.combinations_with_replacement(range(N), 4):
        beta[js] = Fr(random.randint(-9, 9), random.randint(1, 9))
    for js in itertools.product(range(N), repeat=4):
        b = beta[tuple(sorted(js))]
        for sg in itertools.product((0, 1), repeat=4):
            e = [0]*(2*N)
            for j, g in zip(js, sg): e[j + N*g] += 1
            P[tuple(e)] = P.get(tuple(e), C()) + b
    P = {k: v for k, v in P.items() if not v.iszero()}
    ser = T.drop_const(T.to_basis(P))
    zero = lambda: [dict() for _ in range(order+1)]
    E = zero(); Q = zero(); E[1] = T.P(ser, 0, 1); Q[1] = T.P(ser, 2, 9)
    om = [[lam[j]] + [Fr(0)]*order for j in range(N)]       # power series in eps
    z = (0,)*N
    def gbr(f, g):
        r = zero()
        for a in range(order+1):
            for b in range(order+1-a):
                if f[a] and g[b]: r[a+b] = T.add(r[a+b], T.B(f[a], g[b]))
        return r
    gadd = lambda f, g, a=1: [T.add(x, y, a) for x, y in zip(f, g)]
    gsc = lambda f, a: [T.scal(x, a) for x in f]
    def invdiv(k):                                              # 1/(k.omega) as a power series in eps
        d = [sum(Fr(k[j])*om[j][a] for j in range(N)) for a in range(order+1)]
        assert d[0] != 0
        r = [1/d[0]] + [Fr(0)]*order
        for a in range(1, order+1): r[a] = -sum(d[b]*r[a-b] for b in range(1, a+1))/d[0]
        return r
    def div(f):
        r = zero()
        for a in range(order+1):
            for (k, m), v in f[a].items():
                if k == z: continue
                inv = invdiv(k)
                for b in range(order+1-a):
                    if inv[b]: r[a+b] = T.add(r[a+b], {(k, m): v*I*inv[b]})
        return r
    from math import factorial
    for step in range(3):
        F0 = div([T.P(x, 0, 0) for x in E])
        Y = gadd(E, [T.P(x, 1, 1) for x in gbr(Q, F0)])
        F = div(Y)
        YR = [{k: v for k, v in x.items() if k[0] != z} for x in Y]
        W = gbr(E, F)
        cur = gadd(E, Q)
        for l in range(1, order+1):
            cur = gbr(cur, F)
            if l >= 2: W = gadd(W, gsc(cur, Fr(1, factorial(l))))
        cur = YR
        for l in range(2, order+1):
            cur = gbr(cur, F); W = gadd(W, gsc(cur, Fr(1, factorial(l))), -1)
        QF = gbr(Q, F)
        for a in range(order+1):
            for j in range(N):
                v = Y[a].get((z, tuple(1 if i == j else 0 for i in range(N))), C())
                assert v.b == 0; om[j][a] += v.a
        E = [T.drop_const(T.P(x, 0, 1)) for x in W]
        Q = gadd(gadd(Q, [T.P(x, 2, 99) for x in QF]), [T.P(x, 2, 99) for x in W])
        lead = next((a for a in range(order+1) if E[a]), None)
        print('  step', step, ' E starts at order eps^', lead)
    # classical formula
    Is = sp.symbols('I1:%d' % (N+1), positive=True)
    Pk = {}
    for e, v in P.items():
        k = tuple(e[j]-e[N+j] for j in range(N))
        t = sp.Rational(v.a.numerator, v.a.denominator)
        for j in range(N): t *= sp.sqrt(Is[j])**(e[j]+e[N+j])
        Pk[k] = Pk.get(k, 0) + t
    K1 = Pk.get(z, 0); K2 = 0
    R = lambda f: sp.Rational(f.numerator, f.denominator)
    for k, p in Pk.items():
        if k == z: continue
        g = sp.expand(p*Pk[tuple(-x for x in k)])/R(sum(Fr(x)*l for x, l in zip(k, lam)))
        K2 += -sp.Rational(1, 2)*sum(k[j]*sp.diff(g, Is[j]) for j in range(N))
    sub = {Is[j]: R(A2[j]) for j in range(N)}
    ok = True
    for j in range(N):
        w1 = sp.nsimplify(sp.diff(K1, Is[j]).subs(sub)); w2 = sp.simplify(sp.diff(K2, Is[j]).subs(sub))
        ok &= (w1 == R(om[j][1])) and (w2 == R(om[j][2]))
        print('  mode', j+1, 'eps^1:', w1, R(om[j][1]), ' eps^2:', w2, R(om[j][2]))
    assert ok
    return ok

print('N=1'); run(1, [Fr(1, 3)], [Fr(8, 7)], 5)
print('N=2'); run(2, [Fr(1, 3), Fr(2, 5)], [Fr(8, 7), Fr(23, 11)], 7)
print('N=2'); run(2, [Fr(3, 4), Fr(1, 50)], [Fr(17, 16), Fr(31, 16)], 11)
print('N=3'); run(3, [Fr(1, 3), Fr(2, 5), Fr(1, 9)], [Fr(8, 7), Fr(23, 11), Fr(40, 13)], 3, order=2)
print('all equal')
