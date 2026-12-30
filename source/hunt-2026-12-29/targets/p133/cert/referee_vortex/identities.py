"""
Referee's exact test of the scaled integer formulas of verify_vortex_int.py (current version), with Fractions:
  Def(tau) = x P'' + (2m+1) P' - h^2 x (P - (h x)^(2m) P^3)  =  2^-(3F+2j+2mj) sum D_n tau^n,
  m P + x P' = 2^-F sum T_n tau^n,   int_0^1 x^(2m+1) P^2 dtau = 2^-2F sum q_n/(n+1),
  L >= h^2 max(1, 3 X^(2m) (A+eta)^2 - 1),  mu >= (e0+e1+d/2)/(1-L/2),  G >= L mu + d,  and the exact residual of (9).
"""
import random
from fractions import Fraction as Q

random.seed(3)
src = open("copies/verify_vortex_int.py").read()
a = "    low = sum(y//(n+1) for n, y in enumerate(q))\n"
assert src.count(a) == 1
src = src.replace(a, "    globals()['DBG'] = dict(c=c, D=D, S=S, T=T, q=q, d=d, L=L, mu=mu, G=G, A=A, m0=m0)\n"+a)
ns = {"__name__": "x", "__file__": "x.py"}
exec(compile(src, "x.py", "exec"), ns)
F, ONE = ns["F"], ns["ONE"]
ns["K"] = 12
cnt = skipped = 0
while cnt < 60:
    m, j = random.randint(0, 4), random.choice([3, 4])
    s = random.choice([0, 1, 5, random.randint(6, 200)])
    r = (s+1)/2**j
    sc = min(1.0, r**-m)
    c0 = int(random.uniform(-1, 1)*sc*2**50)*(ONE >> 50)+random.randint(0, 2**100)
    c1 = 0 if s == 0 else int(random.uniform(-1, 1)*sc*2**50)*(ONE >> 50)//2**j
    e0, e1 = random.randint(0, 2**200), 0 if s == 0 else random.randint(0, 2**200)
    try:
        out = ns["one_step"](m, s, j, c0, c1, e0, e1)
    except AssertionError:                                                        # a priori condition not satisfied: no claim
        skipped += 1
        continue
    d = ns["DBG"]
    h, c = Q(1, 2**j), d["c"]
    P = lambda t: sum(Q(y, ONE)*t**n for n, y in enumerate(c))
    P1 = lambda t: sum(Q(n*y, ONE)*t**(n-1) for n, y in enumerate(c) if n)
    P2 = lambda t: sum(Q(n*(n-1)*y, ONE)*t**(n-2) for n, y in enumerate(c) if n > 1)
    for t in (Q(0), Q(1), Q(random.randint(1, 99), 100), Q(-7, 3), Q(5, 2)):
        x = s+t
        Def = x*P2(t)+(2*m+1)*P1(t)-h**2*x*(P(t)-(h*x)**(2*m)*P(t)**3)
        assert Def == Q(sum(y*t**n for n, y in enumerate(d["D"])))/2**(3*F+2*j+2*m*j)
        assert m*P(t)+x*P1(t) == sum(y*t**n for n, y in enumerate(d["T"]))/ONE
        if 0 < t <= 1:
            assert abs(Def) <= Q(d["d"], ONE)*x                                   # |Def| <= d x
    assert d["S"] == 2**(2*F+2*j+2*m*j)
    # integral of x^(2m+1) P^2 by polynomial arithmetic written independently (in the variable x, by substitution)
    px = [Q(0)]                                                                   # P as a polynomial in x = s+tau
    for y in reversed(c):
        px = [(px[i-1] if i else 0)-(s*px[i] if i < len(px) else 0) for i in range(len(px)+1)]
        px[0] += Q(y, ONE)
    sq = [Q(0)]*(2*len(px))
    for i, u in enumerate(px):
        for k, w in enumerate(px):
            sq[i+k] += u*w
    I = sum(w*(Q(s+1)**(i+2*m+2)-Q(s)**(i+2*m+2))/(i+2*m+2) for i, w in enumerate(sq))
    assert I == sum(Q(y, n+1) for n, y in enumerate(d["q"]))/ONE**2
    H = h**(2*m+2)
    mu, A = Q(d["mu"], ONE), Q(d["A"], ONE)
    er = (s+1)**(2*m+1)*(2*A*mu+mu*mu)
    assert Q(out[6], ONE) <= H*(I-er) and H*(I+er) <= Q(out[7], ONE)
    # bounds of Lemma 5
    X, eta, L = h*(s+1), Q(d["m0"], ONE), Q(d["L"], ONE)
    assert L >= h**2*max(1, 3*X**(2*m)*(A+eta)**2-1) and L < 2
    dd = Q(d["d"], ONE)
    assert mu >= (Q(e0+e1, ONE)+dd/2)/(1-L/2) and mu < eta and Q(d["G"], ONE) >= L*mu+dd
    G = L*mu+dd
    assert Q(out[2], ONE) >= Q(e0+e1, ONE)+G/2 and Q(out[3], ONE) >= Q(s, s+1)**(2*m+1)*Q(e1, ONE)+G
    assert out[0] == sum(c) and Q(out[1], ONE) == P1(Q(1))
    cnt += 1
print(f"program 2: defect, T_n, mass sum, d, L, mu, G, transfer to tau = 1: exact identities and rounding directions hold in {cnt} random steps ({skipped} without claim)")

# recurrence (9) and Lemma 3: residual of the equation in exact rational arithmetic (own code, formulas copied from the text)
for _ in range(20):
    m, rho = random.randint(0, 4), Q(random.randint(1, 200), 8)
    a, N = [Q(random.randint(-20, 20), 10), Q(random.randint(-20, 20), 10)], 7
    conv = lambda x, y, n: sum(x[i]*y[n-i] for i in range(n+1))
    g = lambda n: 0 if n < 0 else a[n]-conv(a, [conv(a, a, k) for k in range(n+1)], n)
    for n in range(N):
        a.append((g(n)+2*g(n-1)/rho+g(n-2)/rho**2-(n+1)*(2*n+1)*a[n+1]/rho-(n*n-m*m)*a[n]/rho**2)/((n+1)*(n+2)))
    # coefficients of r^2 R'' + r R' - (r^2+m^2) R + r^2 R^3 at r = rho+t
    r1, r2 = [rho, Q(1)], [rho**2, 2*rho, Q(1)]
    mul = lambda x, y: [sum(x[i]*y[n-i] for i in range(n+1) if i < len(x) and n-i < len(y)) for n in range(len(x)+len(y)-1)]
    D1 = [n*a[n] for n in range(1, len(a))]
    D2 = [n*(n-1)*a[n] for n in range(2, len(a))]
    cu = mul(mul(a, a), a)
    res = lambda n: sum(p[n] if n < len(p) else 0 for p in (mul(r2, D2), mul(r1, D1), [-y for y in mul(r2, a)], [-m*m*y for y in a], mul(r2, cu)))
    assert all(res(n) == 0 for n in range(N))
    al, v = Q(random.randint(1, 30), 10), []
    v = [al]
    cub = lambda n: 0 if n < 0 else conv(v, [conv(v, v, k) for k in range(n+1)], n)
    for n in range(N):
        v.append((v[n]-cub(n-m))/(4*(n+1)*(n+1+m)))
    # coefficient of r^(2n) in v'' + (2m+1) v'/r - v + r^(2m) v^3
    assert all((2*n+2)*(2*n+1)*v[n+1]+(2*m+1)*(2*n+2)*v[n+1]-v[n]+cub(n-m) == 0 for n in range(N))
print("recurrences (9) and of Lemma 3: residuals of the differential equations vanish exactly (m = 0..4, random data)")
