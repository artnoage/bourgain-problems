# Independent computation of the five constants of Lemma 7.10.
# No Gamma formula: the periods X^(j) are computed by numerical integration over a closed curve,
# as functions of xi = sigma^(1/6) on a circle, eps is treated as a formal variable (order <= 3),
# the Laurent coefficients in xi come from a discrete Fourier transform.
from mpmath import mp, mpf, mpc, pi, exp, sqrt, matrix, quad, binomial, conj, cos, sin
import sys
mp.dps = 34

c = 1
NT = 360                # nodes on the closed curve
NX = 96                 # nodes for the Fourier transform in xi
rho = mpf('0.02')       # |sigma|

# closed curve around the zeros 4^(-1/3), 4^(-1/3) e^{2 pi i/3} of 1-4 theta^3, not around the third zero.
# ellipse with centre m and axis direction along the segment of the two zeros
r0 = mpf(4)**(-mpf(1)/3)
z1, z2, z3 = r0, r0*exp(2j*pi/3), r0*exp(-2j*pi/3)
mid = (z1+z2)/2
half = (z2-z1)/2
A, B = mpf('1.45'), mpf('0.75')
def curve(t):
    return mid + half*(A*cos(t) + 1j*B*sin(t))
def dcurve(t):
    return half*(-A*sin(t) + 1j*B*cos(t))
nodes = [2*pi*k/NT for k in range(NT)]
th = [curve(t) for t in nodes]
dth = [dcurve(t)*2*pi/NT for t in nodes]
# winding check
def wind(z):
    s = mpc(0)
    for a, d in zip(th, dth): s += d/(a-z)
    return s/(2j*pi)
print('winding numbers', [mp.nstr(wind(z), 5) for z in (z1, z2, z3)])

# branch of (1-4 th^3)^(-1/2): on gamma_0, continuous, equal to the branch which is positive on the negative real axis.
# starting value: follow a straight path from theta=-3 (value 1/sqrt(109)>0) to the first node, below z1? we go from -3 to
# the point of the curve; the segment must not cross [z2 .. ] region between the two zeros -> start at the node of the curve closest to -3
import math
k0 = min(range(NT), key=lambda k: abs(th[k]-mpf(-3)))
def cont_sqrt(poly, path):
    """continue sqrt(poly) along the list path; start with the principal value at path[0]"""
    s = sqrt(poly(path[0]))
    out = [s]
    for z in path[1:]:
        t = sqrt(poly(z))
        if abs(t - s) > abs(t + s): t = -t
        out.append(t); s = t
    return out
def branch(eta):
    p = lambda z: 1 - 4*z**3 - c*eta*z**4
    p0 = lambda z: 1 - 4*z**3
    seg = [mpf(-3) + (th[k0]+3)*mpf(j)/400 for j in range(401)]
    s0 = cont_sqrt(p0, seg)[-1]                      # eta = 0
    # move eta from 0 to eta at the node k0
    s = s0
    for j in range(1, 21):
        t = sqrt(1 - 4*th[k0]**3 - c*eta*mpf(j)/20*th[k0]**4)
        if abs(t-s) > abs(t+s): t = -t
        s = t
    # along the curve
    vals = [None]*NT
    vals[k0] = s
    for j in range(1, NT):
        k = (k0+j) % NT
        t = sqrt(p(th[k]))
        if abs(t-s) > abs(t+s): t = -t
        vals[k] = t; s = t
    # closed?
    t = sqrt(p(th[k0]))
    if abs(t-s) > abs(t+s): t = -t
    assert abs(t - vals[k0]) < 1e-20, 'not single valued'
    return vals
# orientation: the curve must be positively oriented (winding +1): checked above.

xi = [rho**(mpf(1)/6)*exp(2j*pi*k/NX) for k in range(NX)]
# X[j][k][alpha]: coefficient of eps^alpha of X^(j) at the node xi_k
X = [[[None]*4 for _ in range(NX)] for _ in range(3)]
cache = {}
for k in range(NX):
    eta = xi[k]**2
    sq = branch(eta)
    for al in range(4):
        w = [dth[i]*sq[i]**(-(1+2*al)) for i in range(NT)]
        for j in range(3):
            F = binomial(mpf(-1)/2, al)*mp.fsum(w[i]*th[i]**(j+al) for i in range(NT))
            # X^(j) = xi^(2j-1) F_j(eps xi^-4, xi^2)
            X[j][k][al] = xi[k]**(2*j-1)*F*xi[k]**(-4*al)
# power series in eps, order <= 3
def mul(a, b): return [mp.fsum(a[i]*b[n-i] for i in range(n+1)) for n in range(4)]
def add(*t): return [mp.fsum(co*f[n] for co, f in t) for n in range(4)]
def inv(a):
    b = [1/a[0]]
    for n in range(1, 4): b.append(-mp.fsum(a[i]*b[n-i] for i in range(1, n+1))/a[0])
    return b
one = [mpf(1), 0, 0, 0]; e1 = [0, mpf(1), 0, 0]
G = {n: [] for n in ('g0', 'g1', 'g2', 'g3', 'r')}
for k in range(NX):
    X0, X1, X2 = X[0][k], X[1][k], X[2][k]
    J0 = X0; J1 = add((1, X0), (1, X1), (-pi, one)); J2 = add((1, X0), (2, X1), (1, X2))
    J3 = add((3, J1), (-2, J0), (mpf(1)/4, mul(e1, J0)))
    i0 = inv(J0)
    G['g0'].append(i0); G['g1'].append(mul(J1, i0))
    G['g2'].append(add((1, J2), (-1, mul(mul(J1, J1), i0))))
    G['g3'].append(add((1, J3), (-1, mul(mul(J1, J2), i0))))
    G['r'].append(mul(J2, i0))
# Laurent coefficients
R = rho**(mpf(1)/6)
W = [exp(-2j*pi*k/NX) for k in range(NX)]
def laurent(f):
    out = {}
    for al in range(4):
        for n in range(-NX//2+1, NX//2):
            out[n, al] = mp.fsum(f[k][al]*W[(k*n) % NX] for k in range(NX))/NX/R**n
    return out
L = {n: laurent(f) for n, f in G.items()}
def S(f, g, order):
    s = mpc(0)
    for n in range(-40, 41):
        m = -6-n
        if abs(m) > 40: continue
        fac = 1 - exp(1j*pi*mpf(n)/3)
        for al in range(order+1):
            s += fac*conj(f[m, al])*g[n, order-al]
    return s
for a, b in (('g1', 'g2'), ('g1', 'g3'), ('g2', 'g2'), ('g2', 'g3'), ('g3', 'g3')):
    print('S', a, b, mp.nstr(S(L[a], L[b], 3), 22))
print('zeros of Lemma 7.9 (orders 0..3):')
for a, b in (('g0', 'g0'), ('g0', 'g1'), ('g1', 'g1'), ('g0', 'r'), ('g1', 'r'), ('r', 'r')):
    print(a, b, [mp.nstr(abs(S(L[a], L[b], o)), 3) for o in range(4)])
print('lower orders of S_ij:')
for a, b in (('g1', 'g2'), ('g1', 'g3'), ('g2', 'g2'), ('g2', 'g3'), ('g3', 'g3')):
    print(a, b, [mp.nstr(abs(S(L[a], L[b], o)), 3) for o in range(3)])
s12, s13, s22, s23, s33 = [S(L[a], L[b], 3).real for a, b in (('g1', 'g2'), ('g1', 'g3'), ('g2', 'g2'), ('g2', 'g3'), ('g3', 'g3'))]
print('det', mp.nstr(2*s12*s23*s13 - s12**2*s33 - s13**2*s22, 15))
