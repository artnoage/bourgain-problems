# Example 2: L(t)=t*M(e^t), M(w)=M0+log log log(w+16)
import sympy as sp, mpmath as mp
t,M0=sp.symbols('t M0',positive=True)
X=sp.log(sp.exp(t)+16); Y=sp.log(X); xi=sp.exp(t)/(sp.exp(t)+16)
L=t*(M0+sp.log(Y))
d1=M0+sp.log(Y)+t*xi/(X*Y)
d2=xi/(X*Y)*(2+t*(1-xi)-t*xi*(Y+1)/(X*Y))
f1=sp.lambdify((t,M0),sp.diff(L,t)-d1,'mpmath')
f2=sp.lambdify((t,M0),sp.diff(L,t,2)-d2,'mpmath')
g2=sp.lambdify(t,d2,'mpmath'); g1=sp.lambdify(t,d1-M0,'mpmath')
mp.mp.dps=60
mx1=mx2=0; mn=mp.inf; mn1=mp.inf
for k in range(0,4000):
    v=mp.mpf(10)**(mp.mpf(k)/400-4)   # 1e-4 .. 1e6
    if v>3000: 
        # for large t use dps enough for exp
        pass
    mx1=max(mx1,abs(f1(v,mp.mpf(10)**15))); mx2=max(mx2,abs(f2(v,mp.mpf(10)**15)))
    mn=min(mn,g2(v)); mn1=min(mn1,g1(v))
print("max |L'-formula|",mp.nstr(mx1,5)," max |L''-formula|",mp.nstr(mx2,5))
print("min of L'' on the sample",mp.nstr(mn,5)," min of L'-M0",mp.nstr(mn1,5))
print("value at t=0: y=log log 17 =",mp.nstr(mp.log(mp.log(17)),8)," L''(0)=",mp.nstr(g2(mp.mpf(0)),8))
