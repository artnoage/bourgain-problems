# Literal implementation of Steps A-D of Lemma 4.2 (Solovay-Kitaev from U=exp(t e), L=exp(t f)), scaled constants:
# kappa0=1/10, m0=24 instead of 1/100, 800.  Checks: tau windows, p1 windows, measured error delta, word length, halving in Step D.
import sys, random, math
import mpmath as mp
from mpmath import mpf
random.seed(5)
kap=mpf(1)/10
Om=mpf(300)            # Omega = log(1/t)
qmax=int(sys.argv[1]) if len(sys.argv)>1 else 40000
mp.mp.prec=int((2.2*qmax+3000)/math.log(2))
t=mp.exp(-Om)
m0=24; pstar=m0*Om
def mul(a,b): return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def inv(a): return (a[3],-a[1],-a[2],a[0])
def com(a,b): return mul(mul(a,b),mul(inv(a),inv(b)))
def logm(g):   # log in sl2 of g near 1: (g-g^-1)/2 = (sinh s/s) X
    A=(g[0]-g[3])/2; B=g[1]; C=g[2]
    s2=A*A+B*C  # = sinh^2 s
    f=1-s2/6+3*s2*s2/40-15*s2**3/336
    return (A*f,B*f,C*f)   # X=[[A,B],[C,-A]]
basis={'e':(0,1,0),'f':(0,0,1),'h':(1,0,0)}
def err(g,tau,b):
    X=logm(g); z=[X[i]/tau-basis[b][i] for i in range(3)]
    return mp.sqrt(2*z[0]**2+z[1]**2+z[2]**2)
stats={'p1lo':mpf(10),'p1hi':mpf(-10)}
def base(b,p):
    k=int(mp.ceil(mp.exp(-p)/t)); tau=k*t
    assert mp.exp(-p)<=tau<=2*mp.exp(-p)
    return ((mpf(1),tau,mpf(0),mpf(1)) if b=='e' else (mpf(1),mpf(0),tau,mpf(1))),tau,k
rel={'h':('e','f',1),'e':('h','e',2),'f':('f','h',2)}   # [b1,b2]=kappa*b
def stepA(b,p,m):
    assert m*((1-kap)*Om+2)<=p+mpf(10)**-20 and p<=m*(Om-2)+mpf(10)**-20, ('range',b,p,m)
    if m==1: return base(b,p)
    pp=p*(m-1)/m
    if m%2==0: assert b=='h'; g1,t1,l1=stepA('e',pp,m-1); kp=1
    else: g1,t1,l1=stepA('h',pp,m-1); kp=2
    p1=p+mp.log(kp*t1)
    assert (1-kap)*Om<=p1<=Om, 'p1 window'
    if b=='h': g2,t2,l2=base('f',p1); g=com(g1,g2)
    elif b=='e': g2,t2,l2=base('e',p1); g=com(g1,g2)
    else: g2,t2,l2=base('f',p1); g=com(g2,g1)
    tau=kp*t1*t2
    assert mp.exp(-p)*(1-mpf(10)**-20)<=tau<=2*mp.exp(-p)*(1+mpf(10)**-20)
    return g,tau,2*(l1+l2)
def pickm(b,p):
    lo=mp.ceil(p/(Om-2)); hi=mp.floor(p/((1-kap)*Om+2))
    for m in range(int(lo),int(hi)+1):
        if (m%2==0)==(b=='h'): return m
    raise Exception('no m of the right parity')
cache={}
def avail(b,p):
    key=(b,mp.nstr(p,30))
    if key in cache: return cache[key]
    if p<=3*pstar: r=stepA(b,p,pickm(b,p))
    else:
        b1,b2,kp=rel[b]
        g1,t1,l1=avail(b1,p/2); p1=p+mp.log(kp*t1)
        assert p/2<=p1<=p/2+2*mp.log(2)+mpf(10)**-20
        g2,t2,l2=avail(b2,p1); g=com(g1,g2); r=(g,kp*t1*t2,2*(l1+l2))
    cache[key]=r; return r
print('t=exp(-%d), p*=%d, prec=%d bits'%(int(Om),int(pstar),mp.mp.prec))
for p in [pstar,pstar+137,2*pstar+11,3*pstar,4*pstar+3,qmax*mpf('0.5'),mpf(qmax)]:
    for b in 'efh':
        g,tau,l=avail(b,mpf(p)); d=err(g,tau,b)
        print('p=%9.1f b=%s  log10(length)=%.2f  log(delta)=%.1f'%(float(p),b,math.log10(l),float(mp.log(d)) if d>0 else float('-inf')))
def exp2(X):
    A,B,C=X; s2=A*A+B*C
    c=mpf(1);s=mpf(1);term=mpf(1)
    c=1+s2/2+s2**2/24+s2**3/720; s=1+s2/6+s2**2/120+s2**3/5040
    return (c+s*A,s*B,s*C,c-s*A)
def norm(X): return mp.sqrt(2*X[0]**2+X[1]**2+X[2]**2)
def powm(g,k):
    if k<0: g=inv(g); k=-k
    r=(mpf(1),mpf(0),mpf(0),mpf(1))
    while k:
        if k&1: r=mul(r,g)
        g=mul(g,g); k>>=1
    return r
def approx(g,eta,q):
    steps=0;length=0;worst=mpf(0)
    while eta>mp.exp(-q)/2:
        X=logm(g); assert norm(X)<=eta
        p=mp.log(100/eta); ks={}
        w=(mpf(1),mpf(0),mpf(0),mpf(1))
        for b,al in (('e',X[1]),('f',X[2]),('h',X[0])):
            gb,tb,l=avail(b,p); assert eta/100*(1-mpf(10)**-20)<=tb<=eta/50*(1+mpf(10)**-20)
            k=int(mp.nint(al/tb)); assert abs(k)<=101
            w=mul(w,powm(gb,k)); length+=abs(k)*l
        g=mul(inv(w),g); nx=norm(logm(g)); worst=max(worst,nx/eta)
        assert nx<=eta/2, ('halving fails',nx/eta)
        eta=eta/2; steps+=1
    return steps,length,worst
eta1=mp.exp(-pstar)*100*mpf('0.9')
for trial in range(2):
    v=[mpf(random.uniform(-1,1)) for _ in range(3)]; nv=norm(v); v=[x/nv*eta1*mpf('0.99') for x in v]
    q=mpf(min(qmax,9000) if trial==0 else min(qmax,8000))
    s,l,w=approx(exp2(v),eta1,q)
    print('Step D: q=%d steps=%d (<=2q) log10(length)=%.2f worst ratio |log(w^-1 g)|/eta=%.4f'%(int(q),s,math.log10(l),float(w)))
