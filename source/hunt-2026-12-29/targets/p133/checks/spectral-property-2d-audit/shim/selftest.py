import random
from fractions import Fraction as Fr
import flint as f
random.seed(1)
def rnd():
    return Fr(random.randint(-10**9,10**9), random.choice([1,7,10**3,10**6,10**12,3**40]))
def I(a,b): 
    a,b=min(a,b),max(a,b)
    return f.arb(f.fmpq(a.numerator,a.denominator)).union(f.arb(f.fmpq(b.numerator,b.denominator)))
def inside(x,i): return Fr(i.lo,f.ONE)<=x<=Fr(i.hi,f.ONE)
import mpmath as mp
mp.mp.prec=900
bad=0
for k in range(20000):
    a,b,c,d=rnd(),rnd(),rnd(),rnd()
    if k%3==0: b=a+Fr(1,10**20); 
    if k%5==0: d=c
    x,y=I(a,b),I(c,d)
    s,t=random.random(),random.random()
    u=a+(b-a)*Fr(random.randint(0,1000),1000); v=c+(d-c)*Fr(random.randint(0,1000),1000)
    ok=inside(u+v,x+y) and inside(u-v,x-y) and inside(u*v,x*y) and inside(-u,-x) and inside(u**3,x**3) and inside(u*7,x*7) and inside(u/7,x/7) and inside(-3*u,-3*x) and inside(5-u,5-x)
    if not (y.lo<=0<=y.hi): ok=ok and inside(u/v,x/y) and inside(1/v,1/y)
    ok=ok and (not x<y or u<v) and (not x>y or u>v) and (not x<=y or u<=v) and (not x>=y or u>=v)
    ok=ok and inside(abs(u), x.abs_lower().union(x.abs_upper()))
    bad+=not ok
for k in range(3000):
    a=rnd()/10**9*30; b=a+abs(rnd())/10**12
    x=I(a,b).exp()
    lo,hi=mp.mpf(x.lo)/f.ONE,mp.mpf(x.hi)/f.ONE
    ea,eb=mp.exp(mp.mpf(a.numerator)/a.denominator),mp.exp(mp.mpf(b.numerator)/b.denominator)
    ok=lo<=ea and eb<=hi and hi-eb<mp.mpf(2)**(-f.P+60+45*0)*max(1,eb)*2**10 and ea-lo<mp.mpf(2)**(-f.P+70)*max(1,ea)
    bad+=not ok
print("bad:",bad)
for g in (lambda: f.arb(1)*0.5, lambda: 0.5+f.arb(1), lambda: f.arb(0.5), lambda: f.fmpq(1,2)+0.5, lambda: f.arb(1)<0.5, lambda: f.fmpq(1,2)<0.7, lambda: f.arb(1)/0.5):
    try:
        g(); print("float accepted!")
    except TypeError: pass
print("floats are rejected")
