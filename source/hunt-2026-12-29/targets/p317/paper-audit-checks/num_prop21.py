#!/usr/bin/env python3
"""Numerical test of Proposition 2.1 on random solutions of -Lap u = u (plane waves, Fourier-Bessel sums, cos+cos)."""
import mpmath as mp, random
mp.mp.dps = 30
ka = mp.mpf(2)/25; sig = 4 - mp.pi

def rho(l): return l*(1-l)/(1+l)**2
from functools import lru_cache
def zfun(t): return mp.quad(lambda s: 4*rho(s*s)*(1+t)/(1+s*s*t), [0, 1])
def alfun(t): return mp.quad(lambda s: 8*rho(s*s)*(3+t-s*s*(1-t))/((1+s*s)*(1+s*s*t)), [0, 1])
def etfun(t): return mp.quad(lambda s: 4*rho(s*s)*(5+s*s)*(1-s*s)/((1+s*s)*(1+s*s*t)), [0, 1])

def jets(waves, X):
    """u = sum c cos(k.X + phase), |k| = 1 ; returns u,P,Q,R with D = d1 - i d2 (complex numbers)"""
    u = mp.mpf(0); P = mp.mpc(0); Q = mp.mpc(0); R = mp.mpc(0)
    for c, th, ph in waves:
        k1, k2 = mp.cos(th), mp.sin(th)
        kk = mp.mpc(k1, -k2)
        a = k1*X[0] + k2*X[1] + ph
        u += c*mp.cos(a); P += -c*kk*mp.sin(a); Q += -c*kk**2*mp.cos(a); R += c*kk**3*mp.sin(a)
    return u, P, Q, R

def field(waves, X):
    u, P, Q, R = jets(waves, X)
    Pb = mp.conj(P); Qb = mp.conj(Q)
    W = u*u + 2*abs(P)**2; Z = W + abs(Q)**2
    x = u/mp.sqrt(W); t = x*x; y = abs(Q)**2/W; r = 1+y; q = 1+t
    z = zfun(t); al = alfun(t); et = etfun(t); m = q*z; be = 2 - z
    om = (mp.re(Q*Pb**2) - u*abs(Q)**2)/W**mp.mpf('1.5')
    a = x*(1+(1-al/2)*y/r) + ka*x*y*q*((4*t+2)*y+3*t-3)/(4*r*r)
    b = 3+(1-al/2-z)*y/r + ka*y*((8*t*t+4*t)*y+11*t*t+6*t-1)/(4*r*r)
    A = -(al+be*y)/r**2 - ka*((2*t*t-t-1)*y*y-(t*t+9*t+6)*y+3-3*t*t)/(2*r**3)
    B = -x*et/r**2 + ka*x*((7*t+1)*y+15*t+9)/(2*r**3)
    h = sig - m/r + ka*(q**3/r**2 - q*(q*q+12*t)/(4*r))
    L = R*Qb + Q*Pb
    J = (a+A*om)*P/mp.sqrt(W) + (b+B*om)*Q*Pb/W + h*L/(4*Z)
    k = 4 - al/2 - z + ka*(2*t*t+t)
    KK = -k*(u*P+Q*Pb)/W
    V = J + KK
    j = 2 + al + (1-3*t)*z/q + ka*(6*t*t-2*t-1)
    return dict(V=mp.matrix([mp.re(V), -mp.im(V)]), u=u, P=P, Q=Q, W=W, Z=Z, t=t, y=y, j=j, L=L, om=om, J=mp.matrix([mp.re(J), -mp.im(J)]))

def div(waves, X, name='V'):
    h = mp.mpf(10)**(-8)
    f = lambda a, b: field(waves, (X[0]+a, X[1]+b))[name]
    # 4th order central differences
    d1 = (8*(f(h,0)[0]-f(-h,0)[0]) - (f(2*h,0)[0]-f(-2*h,0)[0]))/(12*h)
    d2 = (8*(f(0,h)[1]-f(0,-h)[1]) - (f(0,2*h)[1]-f(0,-2*h)[1]))/(12*h)
    return d1 + d2

random.seed(5)
worst = 1e9; ratio3 = 0
for trial in range(60):
    if trial % 6 == 0:
        waves = [(mp.mpf(1), mp.mpf(0), mp.mpf(0)), (mp.mpf(1), mp.pi/2, mp.mpf(0))]   # cos X1 + cos X2
    else:
        n = random.randint(2, 6)
        waves = [(mp.mpf(random.gauss(0, 1)), mp.mpf(random.uniform(0, 6.283)), mp.mpf(random.uniform(0, 6.283))) for _ in range(n)]
    X = (mp.mpf(random.uniform(-6, 6)), mp.mpf(random.uniform(-6, 6)))
    F = field(waves, X)
    dv = 1 + div(waves, X)
    p2 = abs(F['P']/F['u'])**2
    tau = 1/(1+2*p2)
    assert abs(tau - F['t']) < 1e-20
    Psi = 4*tau**2*F['j']
    D2g = F['Q']/F['u'] - (F['P']/F['u'])**2
    detH = ((1+p2)**2 - abs(D2g)**2)/4
    gap = dv - max(Psi*detH, 0)
    worst = min(worst, gap)
    gradlogZ = F['L']/F['Z']
    dev = mp.sqrt((F['V'][0]-sig/4*mp.re(gradlogZ))**2 + (F['V'][1]+sig/4*mp.im(gradlogZ))**2)
    ratio3 = max(ratio3, dev/(1+abs(gradlogZ)/(1+F['y'])))
    if trial % 6 == 0:
        print("cos+cos: 1+div V - Psi det H =", mp.nstr(dv - Psi*detH, 8), " detH", mp.nstr(detH, 5))
print("min of 1+div V - max(Psi det H,0) =", mp.nstr(worst, 8), "   max |V - s/4 grad log Z|/(1+|grad log Z|/(1+y)) =", mp.nstr(ratio3, 8))
print("integral of Psi:", mp.quad(lambda s: 2*mp.pi*s*4*(1/(1+2*s*s))**2*(lambda t: 2+alfun(t)+(1-3*t)*zfun(t)/(1+t)+ka*(6*t*t-2*t-1))(1/(1+2*s*s)), [0, 1, 4, mp.inf], maxdegree=5)/(2*mp.pi**2))
