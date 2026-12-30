# Lemma 13 at a level that consists of isolated points: v=2-cos(2 pi x)-cos(2 pi y), e=0, Q=x^2+y^2 (norm 1).
# On the complex branch x=iX the value of Q is (2 pi^2/3) y^4+O(y^6): the measure of the set of Lemma 13 is ~ c delta^(1/4).
from mpmath import mp, mpf, acosh, cos, pi, sqrt
mp.dps=50
for y in ('0.05','0.01','0.001'):
    y=mpf(y); X=acosh(2-cos(2*pi*y))/(2*pi); print("y=",mp.nstr(y,3)," Q on the branch / ((2pi^2/3) y^4) =",mp.nstr((y**2-X**2)/(2*pi**2/3*y**4),12))
# second example: the function v_0 of 11.1 at level 0: x=iy gives v_0=0 and Q=0 for all y, so the lemma would be false without the
# complex branches in the definition: the factor 1-exp(-(x^2+y^2)) vanishes identically on x=iy.
print("1-exp(-(x^2+y^2)) on x=iy:",1-mp.e**(-((1j*mpf('0.3'))**2+mpf('0.3')**2)))
# products: highest frequency term survives on every line that is not parallel to an axis
import sympy as sp
a,b=sp.symbols('A B')
print(sp.simplify(sp.expand_trig((2+sp.cos(a))*(2+sp.cos(b))-(4+2*sp.cos(a)+2*sp.cos(b)+sp.cos(a+b)/2+sp.cos(a-b)/2))))
print(sp.simplify(sp.expand_trig(sp.expand(sp.sin(a)*sp.sin(b)-(sp.cos(a-b)-sp.cos(a+b))/2))))
print(sp.simplify(sp.expand_trig(1+sp.cos(2*a)+sp.cos(2*b)+sp.cos(2*a+2*b)-4*sp.cos(a)*sp.cos(b)*sp.cos(a+b))))
