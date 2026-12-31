# Elementary version of the proof for Question Q, all abelian groups.
# For a sequence Y=(y_1..y_m) in T: f(chi)=sum over x in Z^m with sum x_i y_i=chi of 2^{-|x|^2}, rho=f/f(0), S=sum rho=theta^m/f(0).
# (P) rho(a+b)rho(a-b)>=rho(a)^2rho(b)^2 ; greedy: append t while rho(t)<1/2 ; claims: S>=(theta/(theta-1/2))^m, S<=(theta/2)^m B(m), m<20q.
import math, random
from collections import defaultdict
import mpmath as mp
mp.mp.dps=50
random.seed(5)
R=11
W=[mp.mpf(2)**(-k*k) for k in range(R+1)]
theta=W[0]+2*sum(W[1:])
def red(y,mod): return tuple(a%m if m else a for a,m in zip(y,mod))
def append(f,t,mod,tol=mp.mpf(10)**(-34)):
    new=defaultdict(lambda: mp.mpf(0))
    for x,c in f.items():
        for k in range(-R,R+1):
            v=c*W[abs(k)]
            if v>tol: new[red(tuple(a+k*b for a,b in zip(x,t)),mod)]+=v
    return dict(new)
def qi(Q,mod):
    r=len(mod); sums=defaultdict(int); sums[(0,)*r]=1
    for b in Q:
        new=defaultdict(int)
        for x,c in sums.items():
            for k in(-1,0,1): new[red(tuple(a+k*bb for a,bb in zip(x,b)),mod)]+=c
        sums=new
    return sums[(0,)*r]==1
def q_of(T,mod):
    fam=[()]
    for t in T: fam+=[Q+(t,) for Q in fam if qi(Q+(t,),mod)]
    return max(map(len,fam))
def B(m,q): return sum(math.comb(m,j) for j in range(q+1))
def P_test(f,mod,cap=45):
    z=f[(0,)*len(mod)]; pts=[x for x in f if f[x]/z>mp.mpf(10)**(-7)]
    if len(pts)>cap: pts=random.sample(pts,cap)
    w=mp.mpf(9)
    for a in pts:
        for b in pts:
            l=f.get(red(tuple(i+j for i,j in zip(a,b)),mod),mp.mpf(0))*f.get(red(tuple(i-j for i,j in zip(a,b)),mod),mp.mpf(0))
            w=min(w,l*z*z/(f[a]**2*f[b]**2))
    return w
stat=defaultdict(lambda:[0,mp.mpf(9),0.0,0.0]);
for it in range(150):
    mod=random.choice([(0,),(0,),(0,),(0,0),(0,0),(2,),(4,),(12,),(2,2,2),(2,4),(3,3),(0,2),(0,4),(0,3),(30,)])
    r=len(mod); H=random.choice([3,8,20])
    T=list(dict.fromkeys(tuple(random.randint(-H,H) if m==0 else random.randrange(m) for m in mod) for _ in range(random.randint(1,7))))
    q=q_of(T,mod)
    if q==0: continue
    f={(0,)*r:mp.mpf(1)}; Y=[]
    while True:
        z=f[(0,)*r]; bad=[t for t in T if f.get(red(t,mod),mp.mpf(0))/z<mp.mpf(1)/2]
        S=theta**len(Y)/z
        assert S>=(theta/(theta-mp.mpf(1)/2))**len(Y)*(1-mp.mpf(10)**(-20))
        assert S<=(theta/2)**len(Y)*B(len(Y),q)*(1+mp.mpf(10)**(-20)),(T,mod,Y)
        assert len(Y)<20*q
        if not bad: break
        t=random.choice(bad); Y.append(t); f=append(f,t,mod)
    w=P_test(f,mod)
    key="2-torsion" if any(m and m%2==0 for m in mod) else ("odd torsion" if any(mod) else "torsion-free")
    s=stat[key]; s[0]+=1; s[1]=min(s[1],w); s[2]=max(s[2],float(mp.log(S))/q); s[3]=max(s[3],len(Y)/q)
for k,s in stat.items(): print(k,"cases",s[0],"min (P) ratio",mp.nstr(s[1],25),"max a/q",round(s[2],3),"max m/q",round(s[3],3))
print("theta=",mp.nstr(theta,15)," log(theta/2)=",mp.nstr(mp.log(theta/2),8)," log(2/(theta-1/2))=",mp.nstr(mp.log(2/(theta-mp.mpf(1)/2)),8),
      " at m/q=20: lhs",mp.nstr(20*mp.log(2/(theta-mp.mpf(1)/2)),8),"> rhs",mp.nstr(1+mp.log(20),8)," a/q bound",mp.nstr(20*mp.log(theta/2)+1+mp.log(20),8))
