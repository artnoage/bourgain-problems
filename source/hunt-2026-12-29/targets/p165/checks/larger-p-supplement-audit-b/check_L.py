# Cheap independent checks for the audit of Theorem L' (not a proof of anything)
from fractions import Fraction as F
import sympy as sp, mpmath as mp, numpy as np
print("== 1. exponents (sympy) ==")
p,b,e,d=sp.symbols('p beta epsilon delta',positive=True)
e1=4*d/(1-2*d)
print(" 2/(1-2d)-(2+e1) =",sp.simplify(2/(1-2*d)-(2+e1)))
expo=((2+e/2)*(p-1)-(4+e)*b)/(p+3+e)
print(" 1-(p-1)/(p+3+e) =",sp.factor(1-(p-1)/(p+3+e)))
print(" e1 at e=0       =",sp.factor(expo.subs(e,0)), "; 1-that =",sp.factor(1-expo.subs(e,0)))
print(" d/de[(2+e/2)(p-1)/(p+3+e)] =",sp.factor(sp.diff((2+e/2)*(p-1)/(p+3+e),e)))
print(" d/de[(4+e)/(p+3+e)]        =",sp.factor(sp.diff((4+e)/(p+3+e),e)))
# for p=7: beta needed
print(" p=7: exponent at beta=1/2 :",expo.subs({e:0,p:7,b:sp.Rational(1,2)}))
print("== 2. weight of Lemma 13 ==")
x=sp.symbols('x',real=True)
w0=sp.exp(-sp.sqrt(1+x**2)/2)
r=sp.simplify(sp.diff(w0,x,2)/w0)
print(" w0''/w0 =",r, " sup<=1/4:", sp.simplify(sp.Rational(1,4)-x**2/(4*(1+x**2))))
mp.mp.dps=30
def W(L,h,n=40):
    f=lambda y: sum(mp.e**(-mp.sqrt(1+(y+2*mp.pi*L*j)**2)/2) for j in range(-n,n+1))
    return f
worst=0
for L in (1,2,4,16):
    f=W(L,None)
    for N in (7,8,16,64,256):
        h=2*mp.pi*L/N
        if h>1: continue
        m=max( (f(k*h+h)+f(k*h-h)-2*f(k*h))/h**2/f(k*h) for k in range(N))
        worst=max(worst,m)
print(" max over tests of Delta_h W/W for h<=1:",mp.nstr(worst,8)," (proof needs <= 1/2)")
print(" bound e^{1/2}/4 =",mp.nstr(mp.e**mp.mpf('0.5')/4,8))
print("== 3. f_p(v)-f_p(u)=a(v-u)+b conj(v-u) ==")
import random
random.seed(1)
def f(z,p): return abs(z)**(p-1)*z
for pp in (2,2.5,3,7):
    u=mp.mpc(random.gauss(0,1),random.gauss(0,1)); v=mp.mpc(random.gauss(0,1),random.gauss(0,1))
    a=mp.mpf(pp+1)/2*mp.quad(lambda t:abs(u+t*(v-u))**(pp-1),[0,0.5,1])
    B=mp.mpf(pp-1)/2*mp.quad(lambda t:abs(u+t*(v-u))**(pp-3)*(u+t*(v-u))**2,[0,0.5,1])
    print("  p=",pp," error",mp.nstr(abs(f(v,pp)-f(u,pp)-a*(v-u)-B*mp.conj(v-u)),5), " |b|/(sup|u|^{p-1}(p-1)/2)=",mp.nstr(abs(B)/(mp.mpf(pp-1)/2*max(abs(u),abs(v))**(pp-1)),5))
print("== 4. the example after (7.30) ==")
def expr(n,p,beta,eps0,lr1=3.0):
    lr=lr1
    for _ in range(n-1): lr=max(lr**3,8*lr)
    lrn1=lr**3; lX=lrn1/2
    e=2*(p-1)/(p+3)+eps0
    A=(4*lr)**e                      # theta<=1 for |x|<=r_n^4
    B=lX**(max(e-4*beta/(p+3),0))    # decaying part r_n^4..X_n
    return max(A,B)/lX, lr, lrn1>=8*lr
for (pp,beta,eps0) in ((7,0.6,0.02),(7,0.51,0.005),(9,1.05,0.01),(21,4.1,0.01)):
    print("  p=%g beta=%g eps0=%g:"%(pp,beta,eps0),[ "%.3g"%expr(n,pp,beta,eps0)[0] for n in (1,2,3,4,5)], "8log r_n<=log r_{n+1}:",all(expr(n,pp,beta,eps0)[2] for n in (1,2,3)))
