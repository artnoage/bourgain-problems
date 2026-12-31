from flint import acb, arb, fmpq as Q, ctx
ctx.prec = 256; W = 12; pi = arb.pi(); half = Q(1, 2)
B = lambda x: acb(arb(x))                          # ball around a rational number
def binom(a, n):
    r = Q(1)
    for i in range(n): r = r*(a - i)/(i + 1)
    return r
def k(q, s):                                       # the number k_{q,s}
    u = Q(q + 1, 3)
    if u.q == 1: return acb(0)
    return (acb(0, 1)*2*pi/3*(-B(u)*arb(4).log()).exp()*B(-2*u).exp_pi_i()
            *B(s - u).gamma()*B(s).rgamma()*B(1 - u).rgamma())
# a series is a dictionary {(n,a): coefficient of sigma^(n/6) eps^a}, n+4a <= W, a <= 3
def add(*L):
    r = {}
    for c, f in L:
        for m, v in f.items(): r[m] = r.get(m, acb(0)) + c*v
    return r
def mul(f, g):
    r = {}
    for (n, a), u in f.items():
        for (m, b), v in g.items():
            if a + b <= 3 and n + m + 4*(a + b) <= W:
                r[n+m, a+b] = r.get((n+m, a+b), acb(0)) + u*v
    return r
def X(j):                                          # the series X^(j)
    return {(2*j - 1 - 4*a + 2*b, a):
            B(binom(-half, a+b)*binom(Q(a+b), a)*(-1)**b)*k(j + a + 4*b, half + a + b)
            for a in range(4) for b in range(W) if 2*j - 1 + 2*b <= W}
X0, X1, X2 = X(0), X(1), X(2); one, eps = {(0, 0): acb(1)}, {(0, 1): acb(1)}
J0 = X0; J1 = add((1, X0), (1, X1), (-pi, one)); J2 = add((1, X0), (2, X1), (1, X2))
J3 = add((3, J1), (-2, J0), (Q(1, 4), mul(eps, J0)))
x0 = X0[-1, 0]; h = {(n+1, a): -v/x0 for (n, a), v in X0.items() if (n, a) != (-1, 0)}
g0 = p = one
for i in range(W): p = mul(p, h); g0 = add((1, g0), (1, p))       # geometric series
g0 = {(n+1, a): v/x0 for (n, a), v in g0.items()}                 # 1/J0
g1 = mul(J1, g0); g2 = add((1, J2), (-1, mul(J1, g1))); g3 = add((1, J3), (-1, mul(J2, g1)))
def S(f, g):                                       # coefficient of eps^3 in S[f,g]
    return sum((u.conjugate()*v*(1 + B(Q(m - n, 6)).exp_pi_i()) for (n, a), u in f.items()
                for (m, b), v in g.items() if a + b == 3 and n + m == -6), acb(0))
for f, g in ((g1, g2), (g1, g3), (g2, g2), (g2, g3), (g3, g3)): print(S(f, g).str(15))
