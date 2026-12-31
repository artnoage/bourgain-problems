import sys; sys.path.insert(0,'.')
from mpmath import *
mp.dps=20
I=lambda n,b: ((-1)**n+expjpi(-mpf(n+1)/3))/3*beta(mpf(n+1)/3,-b-mpf(n+1)/3)
# code formula
import foldcheck as fc
mp.dps=30
for n,b in ((0,mpf(-1)/2),(1,mpf(-3)/2),(2,mpf(-5)/2),(1,mpf(-1)/2),(3,mpf(-1)/2),(0,mpf(1)/2),(4,mpf(-5)/2)): print(n,b,chop(I(n,b)-fc.J(n,b),1e-20), nstr(I(n,b),8))
# direct check of F_0 double series and of phi_{0}: s with Im s>0, t real
def phi(m,l,th,K=30): return sum(binomial(l-mpf(1)/2,k)*3**k*th**k*I(m+k,l-mpf(1)/2-k) for k in range(K))
s=mpc('0.7','0.9'); t=mpf('0.11'); vs=s**(mpf(1)/6); th=t/vs**4
f=lambda x: 1/sqrt(s-x**3+3*t*x) if im(s-x**3+3*t*x)>0 else -1/sqrt(s-x**3+3*t*x)
d=quad(lambda x: 1/sqrt(s-x**3+3*t*x),[-inf,-20,-3,-1,0,1,3,20,inf]); print('F0 direct',nstr(d,12),'series',nstr(phi(0,0,th)/vs,12))
# F_1 via derivative: d/dt int S^{1/2} -> use convergent combination: int x S^{-3/2} = -2 d/ds F_1 ; F_1=vs*phi(1,0)
g=quad(lambda x: x/(s-x**3+3*t*x)**mpf(1.5),[-inf,-20,-3,-1,0,1,3,20,inf]); h=mpf(10)**(-8); F1=lambda s: (s**(mpf(1)/6))*phi(1,0,t/s**(mpf(2)/3)); print('int x S^-3/2',nstr(g,10),'-2dF1/ds',nstr(-2*(F1(s+h)-F1(s-h))/(2*h),10))
