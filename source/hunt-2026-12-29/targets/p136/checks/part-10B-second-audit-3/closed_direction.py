"""Audit 3: numerical control of the second derivation of 4.4 (c) in the report, Section 4.3.
Base point: S = {1,3}, I = (2,0,1), gap 2 closed.  Direction h = (0.3, 1, -0.7): the closed gap 2 opens (h_2 != 0, not covered by Theorem 4).
The derivative at tau = 0+ is taken from the curves at tau = k e, k = 0..9 (one-sided formula of order 9; e is not small, because the
quadrature of hess_delta.py needs a gap 2 that is not tiny).
Claims:  h_n = -(1/pi) oint_{Gamma_n} Delta-dot (2 sinh F)^(-1) d lambda  for every n, open or closed gap  (2 cosh F = Delta);
         Delta-dot(mu) = sum_n Delta-dot(c_n) Delta'(mu) / (Delta''(c_n) (mu - c_n));   Delta-dot(c_n) = 0 for a closed gap n with h_n = 0."""
from mpmath import mp, mpf, mpc, pi, cos, sin, sqrt, exp, nstr
import hess_delta as hd
from hess_delta import solve, ev, legendre
hd.GL = legendre(60)
XS, WS = legendre(60)
ORD = 9; e = mpf(1)/100

def weights(m):
    """w_k with f'(0) = sum w_k f(k), exact for degree <= m"""
    w = [mpf(0)]*(m+1)
    for k in range(1, m+1):
        v = mpf(1)/k
        for j in range(1, m+1):
            if j != k: v *= mpf(j)/(j-k)
        w[k] = v
    w[0] = -sum(w); return w

def tail(C, z):
    r = mpc(1)
    for a, b in C.gap:
        m = (a+b)/2; d = (b-a)/2; r *= (z-m)*sqrt(1-(d/(z-m))**2)
    return r

def p(C, lam, Y=mpf(25)):
    """p(lambda) = int_{lambda_0}^lambda Q/(2 sqrt R), Im lambda != 0; path lambda_0 -> lambda_0 +- i Y -> lambda"""
    s = 1 if lam.imag > 0 else -1; l0 = C.E[0]; mid = mpc(l0, s*Y); w = mid-l0; tot = mpc(0); K = 6
    for x, c in zip(XS, WS):                                                  # first piece, lambda = l0 + w t^2
        t = (x+1)/2; z = l0+w*t*t; tot += c/2*ev(C.Q, z)/tail(C, z)*sqrt(w)
    for k in range(K):
        a = mid+(lam-mid)*k/K; b = mid+(lam-mid)*(k+1)/K
        for x, c in zip(XS, WS):
            z = (a+b)/2+(b-a)/2*x; tot += c*(b-a)/2*ev(C.Q, z)/(2*sqrt(z-l0)*tail(C, z))
    return tot

I = [mpf(2), mpf(0), mpf(1)]; h = [mpf(3)/10, mpf(1), -mpf(7)/10]; W = weights(ORD)
E0, C0, _, _ = solve((1, 3), [I[0], I[2]]); Cs = [C0]
for k in range(1, ORD+1): Cs.append(solve((1, 2, 3), [i+k*e*x for i, x in zip(I, h)])[1])
print("width of gap 2 at tau = k e:", [nstr(C.gap[1][1]-C.gap[1][0], 4) for C in Cs[1:]])
De = lambda C, z: 2*cos(p(C, z))
dot = lambda z: sum(w*De(C, z) for w, C in zip(W, Cs))/e
D1 = lambda z: -2*sin(p(C0, z))*ev(C0.Q, z)/(2*sqrt(z-E0[0])*tail(C0, z))
def closed(n, x):                                                             # closed gap of the base potential: p = n pi
    for _ in range(12):
        z = mpc(x, mpf(10)**(-20)); dx = ((p(C0, z)-n*pi)*2*sqrt(z-E0[0])*tail(C0, z)/ev(C0.Q, z)).real; x -= dx
        if abs(dx) < mpf(10)**(-18): break
    return x
c = [C0.c[0], closed(2, mpf(4)*pi**2), C0.c[1], closed(4, mpf(16)*pi**2)]
print("c_n:", [nstr(x, 12) for x in c], " gaps 1, 3:", [[nstr(x, 8) for x in g] for g in C0.gap])
ends = [C0.gap[0], (c[1], c[1]), C0.gap[1], (c[3], c[3])]; left = [E0[0]]+[x[1] for x in ends]; right = [x[0] for x in ends]+[25*pi**2]; res = []; M = 48
for n in range(4):
    L = (left[n]+ends[n][0])/2; R = (ends[n][1]+right[n+1])/2; m = (L+R)/2; rad = (R-L)/2; tot = rs = mpc(0)
    for k in range(M):
        z = m+rad*exp(2j*pi*(k+mpf(1)/2)/M); q = p(C0, z); dd = dot(z); tot += dd/(2j*sin(q))*(z-m)
        rs += dd/(-2*sin(q)*ev(C0.Q, z)/(2*sqrt(z-E0[0])*tail(C0, z)))*(z-m)
    tot *= 2j/M; res.append((rs/M).real)
    print("n = %d: -(1/pi) oint Delta-dot/(2 sinh F) = %s   h_n = %s" % (n+1, nstr(tot.real, 14), nstr(h[n] if n < 3 else mpf(0), 5)), flush=True)
print("Delta-dot(c_n)/Delta''(c_n) = residue of Delta-dot/Delta' in Gamma_n:", [nstr(x, 12) for x in res])
for mu in (mpc(30, 20), mpc(120, -45), mpc(-15, 8)):
    print("mu = %s: Delta-dot %s   interpolation %s" % (nstr(mu, 4), nstr(dot(mu), 12), nstr(D1(mu)*sum(res[n]/(mu-c[n]) for n in range(3)), 12)), flush=True)
