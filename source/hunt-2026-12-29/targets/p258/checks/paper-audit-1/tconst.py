# Chain of constants of the paper in the order in which they are chosen; example c0=C0=1, k in [pi/4,3pi/4]
from mpmath import mp, mpf, pi, sin, cos, sqrt, log, exp, quad, linspace, ceil, agm
mp.dps=40
def Phi(v):              # closed form 1/AGM(s,1/s), s-1/s=|v| ; compared with the integral
    v=abs(mpf(v)); s=(v+sqrt(v*v+4))/2; return 1/agm(s,1/s)
for v in ('0.3','1','5'):
    I=quad(lambda t:1/sqrt((cos(t)-mpf(v)*sin(t))**2+sin(t)**2),linspace(0,2*pi,17))/(2*pi); assert abs(I-Phi(v))<mpf(10)**-20
def chain(c0,C0,k1,k2):
    c0,C0,k1,k2=map(mpf,(c0,C0,k1,k2))
    r=min(mpf(1),pi-k2)/2; sig=min(sin(k1),sin(k2+r)); vs=C0/sig; D=C0/sig**2; M=1+vs
    tau=sqrt(1-max(abs(cos(k1)),abs(cos(k2))))
    q0=max(Phi(c0),Phi(vs)); q=(1+q0)/2      # Phi is decreasing in |v|
    ok=lambda K:(lambda e,h:e<=mpf(1)/2 and M*h<1 and (1+e)*exp(4*pi*e)/((1-e)*(1-M*h))*q0<=q)(6*M*M/K,8*pi*D/K)
    K=max(4,2*D,12*M*M,16*pi/r); 
    while not ok(K): K*=mpf('1.01')
    K0=int(ceil(K)); assert ok(K0) and ok(10*K0)
    c=log(1/q)/6
    f1=lambda m:2*pi*q**(m/2)+4*pi*m/tau**2*q**(m/4)<=q**(m/6)
    f2=lambda m:tau/sqrt(2)*q**(-m/4)/(2+m*M)>=q**(-m/6)
    m=mpf(1)
    while not (f1(m) and f2(m)): m=ceil(m*mpf('1.02'))+1
    m0=int(m); assert all(f1(mpf(x)) and f2(mpf(x)) for x in (m0,m0+1,2*m0,5*m0,20*m0))
    g=lambda m:5*exp(-c*m)+12*pi/(c*m)*exp(-c*m/2)<=exp(-c*m/3)
    m=max(mpf(m0),ceil(4/c))
    while not g(m): m=ceil(m*mpf('1.02'))+1
    m1=int(m); assert all(g(mpf(x)) for x in (m1,m1+1,3*m1,30*m1))
    Lam=9*mpf(K0)**3; B=6/c*log(Lam)+2
    print("c0,C0=",c0,C0,"k in [",mp.nstr(k1,5),mp.nstr(k2,5),"]")
    print("  r=%s sigma=%s v*=%s D=%s M=%s tau=%s"%tuple(mp.nstr(x,5) for x in (r,sig,vs,D,M,tau)))
    print("  q0=%s q=%s c=%s"%tuple(mp.nstr(x,8) for x in (q0,q,c)),"K0=",K0,"m0=",m0,"m1=",m1)
    print("  Lambda=%s B=%s 1/B=%s"%tuple(mp.nstr(x,6) for x in (Lam,B,1/B)))
    # Section 6: Lambda (j+1)^(B-2) <= j^(B-1) for large j ; j0
    j=mpf(1)
    F=lambda j:log(Lam)+(B-2)*log(j+1)<=(B-1)*log(j) and ceil(6/c*log(j+1))>=m1
    while not F(j): j=j*2
    print("  j0 <= %s, checked at j0, 10 j0, 1000 j0: %s"%(mp.nstr(j,5),all(F(x) for x in (j,10*j,1000*j))))
chain(1,1,pi/4,3*pi/4); chain('0.1','0.1',pi/4,3*pi/4); chain(1,5,mpf('0.1'),mpf('3.0'))
