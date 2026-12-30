"""Own test potentials with an exceptional point (independent of num1F/common.py).
General form (forced by (10.1)): v - e_* = a*w/(1+kap*w), w real analytic with w(s-x) = -w(x), w(x_*)=0, omega = s-2x_*.
Then 1/(v(x_*+Y)-e_*) + 1/(v(x_*-Y+omega)-e_*) = (1/a)(1/w + kap - 1/w + kap) = 2 kap/a = c_*.
"""
from mpmath import mp, mpf, mpc, sin, cos, pi, acos, diff
import os
mp.dps = int(os.environ.get('DPS','60'))
S = lambda t: sin(2*pi*t)
C = lambda t: cos(2*pi*t)

def mk(w, xs, s, a=mpf(1), kap=mpf(0), e0=mpf(0)):
    v = lambda x: e0 + a*w(x)/(1+kap*w(x))
    om = s - 2*xs
    return dict(v=v, xs=xs, om=om, es=v(xs), cs=2*kap/a)

xa = acos(mpf(-5)/8)/(2*pi)          # cos 2 pi x = -5/8
xb = acos(mpf(1)/3)/(2*pi)           # cos 2 pi x = 1/3
w1 = lambda x: S(x)+mpf(4)/5*S(2*x)
wj = lambda j: (lambda x: S(x)*(C(x)-mpf(1)/3)**j)
POT = {
 'P1  M=1 c=0':        (mk(w1, xa, mpf(0)), 1),
 'P2  M=1 c!=0':       (mk(w1, xa, mpf(0), a=mpf(2), kap=mpf(3)/10, e0=mpf(7)/10), 1),
 'P3  M=2 c=0':        (mk(wj(2), xb, mpf(0)), 2),
 'P4  M=2 c!=0':       (mk(wj(2), xb, mpf(0), a=mpf(-3)/2, kap=mpf(2)/5, e0=mpf(-1)/4), 2),
 'P5  M=3 c=0':        (mk(wj(3), xb, mpf(0)), 3),
 'P6  M=3 c!=0':       (mk(wj(3), xb, mpf(0), a=mpf(1), kap=mpf(1)/7, e0=mpf(1)/9), 3),
 'P7  M=4 c=0':        (mk(wj(4), xb, mpf(0)), 4),
 'P8  M=5 c!=0':       (mk(wj(5), xb, mpf(0), a=mpf(3), kap=mpf(1)/11), 5),
 # smaller period 1/2, s = 1/2: omega = -2 x_* + 1/2 ; w(x)=w1(2x), zero x_* with cos 4 pi x_* = -5/8
 'P9  M=1 period 1/2, om=-2x*+1/2': (mk(lambda x: w1(2*x), xa/2, mpf(1)/2, kap=mpf(1)/5), 1),
 'P10 M=2 period 1/2, om=-2x*+1/2': (mk(lambda x: wj(2)(2*x), xb/2, mpf(1)/2), 2),
 # odd about a point p != 0 : w(2p - x) = -w(x), s = 2p
 'P11 M=2 odd about p=0.1371': (mk(lambda x: wj(2)(x-mpf('0.1371')), xb+mpf('0.1371'), 2*mpf('0.1371'), kap=mpf(-1)/3), 2),
 # non-polynomial analytic w: exp of trigonometric function
 'P12 M=2 w=S*(C-1/3)^2*exp(C)': (mk(lambda x: S(x)*(C(x)-mpf(1)/3)**2*mp.exp(C(x)), xb, mpf(0), kap=mpf(1)/6), 2),
}

def fgs(P):
    v, xs, om, es = P['v'], P['xs'], P['om'], P['es']
    f = lambda Y: v(xs+Y)-es
    g = lambda Y: v(xs-Y+om)-es
    f2 = lambda Y: v(xs+2*Y+om)-es
    g2 = lambda Y: v(xs-2*Y+3*om)-es
    return f, g, f2, g2

def PsiF2(P, iota, Y):
    """the closed formulas (F.2) of the object"""
    f, g, f2, g2 = fgs(P)
    F, G, F2, G2 = f(Y), g(Y), f2(Y), g2(Y)
    u = P['cs']*G-1
    ui = P['cs']*F-1
    a = F2 if iota[0] else mpf(1)
    b = G2 if iota[1] else mpf(1)
    fp = diff(f, Y)
    return (F*G*a*b, -2*fp*u*a*b, (u+ui)*a*b, iota[0]*u*b+iota[1]*ui*a)

def site(P, X, Y, j):
    """x_{k+j} for X=x_k, Y=y_k, computed by iterating T, T^{-1} (not by the closed formula)"""
    om = P['om']; x, y = X, Y
    if j >= 0:
        for _ in range(j): x, y = x+y, y+om
    else:
        for _ in range(-j): y = y-om; x = x-y
    return x

def cf(P, X, Y, e, mu, nl, nr):
    """lambda*(G_{L'\\k}(k+1,k+1)+G_{L'\\k}(k-1,k-1)) exactly, block [k-nl,k+nr]; continued fractions"""
    v = P['v']
    r = mpf(0)
    for j in range(nr, 0, -1): r = 1/((v(site(P, X, Y, j))-e)-mu*r)
    l = mpf(0)
    for j in range(nl, 0, -1): l = 1/((v(site(P, X, Y, -j))-e)-mu*l)
    return r+l

def Riota(P, xi, nu, mu, Y, iota):
    v, xs, om, es = P['v'], P['xs'], P['om'], P['es']
    p1 = v(xs+xi+Y)-es-nu; q1 = v(xs+xi-Y+om)-es-nu
    p2 = v(xs+xi+2*Y+om)-es-nu if iota[0] else mpf(1)
    q2 = v(xs+xi-2*Y+3*om)-es-nu if iota[1] else mpf(1)
    return 1/(p1-iota[0]*mu/p2)+1/(q1-iota[1]*mu/q2)

def WN(P, xi, nu, mu, Y, iota):
    v, xs, om, es = P['v'], P['xs'], P['om'], P['es']
    p1 = v(xs+xi+Y)-es-nu; q1 = v(xs+xi-Y+om)-es-nu
    p2 = v(xs+xi+2*Y+om)-es-nu if iota[0] else mpf(1)
    q2 = v(xs+xi-2*Y+3*om)-es-nu if iota[1] else mpf(1)
    W = (p1*p2-iota[0]*mu)*(q1*q2-iota[1]*mu)
    N = p2*(q1*q2-iota[1]*mu)+q2*(p1*p2-iota[0]*mu)
    return W, N
