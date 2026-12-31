"""Exact (symbolic) check of the exponent identities in arXiv:2612.48329v1.
Every line prints OK or FAIL.  Nothing numerical is used."""
from sympy import symbols, Rational, simplify, expand, solve, Eq

a, A, q, d, D, r = symbols('a A q d D r', positive=True)
theta = a*(A-a)/(2*A*(a-1))
beta = (a-1)/(A-1)
delta = (q-1)*(A-a)/(2*A)
bad = 0


def ok(name, e):
    global bad
    good = simplify(e) == 0
    bad += (not good)
    print(('OK   ' if good else 'FAIL ') + name)


# Section 2
ok('(13) Hoelder powers sum to one', a/(2*A)+(Rational(1, 2)-theta/a)+theta-1)
ok('(13) power of |U|', 2*A*a/(2*A)-a)
ok('(13) power of |V|', 2*a*(Rational(1, 2)-theta/a)+2*theta-a)
ok('(13) power of T_U', -(A-a)*a/(2*A)+(a-1)*theta)
u = symbols('u', positive=True)
tt = 2*(a-u)/(a*(2-u))
ok('Lemma 2.1: 1/a=(1-t)/u+t/2', (1-tt)/u+tt/2-1/a)
ok('Lemma 2.1: exponent (a-u)/(2-u)', a*tt/2-(a-u)/(2-u))
ok('Lemma 2.1 at u=(1+a)/2', ((a-u)/(2-u)).subs(u, (1+a)/2)-(a-1)/(3-a))
g = (q-1)/(r-1)
ok('Lemma 2.4: r*gamma+1-gamma=q', r*g+1-g-q)
t = 2*(a-1)/a
ok('(22) power of T_U', t*a/2-(a-1))
ok('(22) power of T_V', t*a/2+a*(1-t)-1)
ok('(22) power of K', t*(2-q)+(1-t)-(1-2*(a-1)*(q-1)/a))
ok('(22) power of 1/kappa_0', t*a*(q-1)/2-(a-1)*(q-1))
ok('Lemma 2.5: power of K', a/(2*A)+Rational(1, 2)-theta/a
   + theta*(1-2*(a-1)*(q-1)/a)-(1-2*theta*(a-1)*(q-1)/a))
ok('d=1: power of T after interpolation', -(2-a)*(a-1)+(a-1)*(2-a))
ok('d=1: power of W after interpolation', (a-q)*(a-1)+(a-q)*(2-a)-(a-q))
ok('d=1: HLS relation 2/p+lambda=2, p=2/q, lambda=2-q', q+(2-q)-2)

# Section 3
ok('gap: 2a=2A*beta+2(1-beta)', 2*A*beta+2*(1-beta)-2*a)
ok('gap: power of T_j', -(A-a)*beta+(a-1)*(1-beta))
ok('gap: Hoelder over groups', beta/a+(1-beta)+beta*(a-1)/a-1)
al, h, v = symbols('alpha h v', positive=True)
ok('gap: powers of M cancel', al*h+al*(1-v-h)-al*(1-v))
bs = 1/(d*(a-1))
uu = 2*a*d/(d+1)
ok('1/u=beta_*/2+(1-beta_*)/(2a)', 1/uu-(bs/2+(1-bs)/(2*a)))
ok('Kakeya exponent 2a/((d+1)u)=1/d', 2*a/((d+1)*uu)-1/d)
ok('tube weights: ((rho/r)^d)^((d+1)/d) cancels (r/rho)^(d+1)', d*(d+1)/d-(d+1))
k = [4*D]
for i in range(8):
    k.append(expand(2*k[-1]-D))
for i in range(9):
    ok('k_%d=(3*2^%d+1)D' % (i, i), k[i]-(3*2**i+1)*D)
ok('Lemma 2.4 with r=d+1, q=a: gamma=(a-1)/d', g.subs({q: a, r: d+1})-(a-1)/d)
ok('(35) power of |U|', A*beta+(1-beta)-a)
ok('(35) power of T_U', -(A-a)*beta/2+(1-beta)*(a-1)/2)
ok('(35) with (20): power of K', beta+(2-q)*(1-beta)-1+(q-1)*(1-beta))
ok('3.4: u-integral scales as W_V^{(q-a)(1-1/a)}', (a-q)/a+(q-a-1)+1-(q-a)*(1-1/a))
ok('3.4: power of J_k in the mixed term', a/(2*A)+Rational(1, 2)-theta/a+theta*(1-1/a)-(1-theta/a))

# Section 4
sig = -2*(3-a)
eps = (q-1)*(A-a)/(2*d*a*(3-a))
ok('Sec 4: overlap exponent (q-1)/(3-a)', (q-1)/(a-1)*(a-1)/(3-a)-(q-1)/(3-a))
ok('Sec 4: the two terms balance', sig*(q-1)*(a-1)/(a*(3-a))+2*(a-1)*(q-1)/a)
ok('Sec 4: M^{a eps/(2A)}=X^delta', -d*sig*a*eps/(2*A)-delta)
ok('Sec 4: 2(a-1)(q-1)theta/a=2 delta', 2*(a-1)*(q-1)*theta/a-2*delta)
ok('Sec 4: s/s_* small, M^eps=kappa_0^{-a delta}', 2*d*(a*delta/(2*d))-a*delta)

print('2 beta_* = 1 exactly at a =', solve(Eq(2*bs, 1), a))
print('number of failures:', bad)
