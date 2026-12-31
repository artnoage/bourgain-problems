# Exact check of the degree-eight term g of Lemma 5.1 (nu=3, F=0):
# (1) d=1: the cubic NLS is integrable, so all non-trivial resonant octic coefficients with indices <=N/3 must vanish.
# (2) size of the contraction indices (<=3x) and of the coefficients.
from nf_exact import *
import time
for x,N in ((3,9),(4,12)):
    S=Sys(1,[[Fr(1)]],lambda p,N=N:abs(p[0])<=N)
    t0=time.time(); tot=nz=0; w=[]
    for n,m in resonances(S,[(k,) for k in range(-x,x+1)],4):
        if n>m: continue
        tot+=1; c=S.octic(n,m)
        if c!=0: nz+=1; w.append((n,m,c))
    print("d=1, indices <=%d, B=[-%d,%d]: nontrivial octic resonances (n<m) %d, nonzero coefficients %d  (%.1fs)"%(x,N,N,tot,nz,time.time()-t0),w[:3])
# the same with a wrong factor, to see that the test has power
S=Sys(1,[[Fr(1)]],lambda p:abs(p[0])<=9)
nz=0;tot=0
for n,m in resonances(S,[(k,) for k in range(-3,4)],4):
    if n>m: continue
    tot+=1
    if S.bracket(S.b1H,n,m)/2+S.bracket(S.b1h,n,m)/6!=0: nz+=1
print("wrong factor 1/2 instead of 1/3: nonzero %d of %d"%(nz,tot))
# d=2: the example of Remark 8.4: n=(0,2q,p+q,p+q), m=(q,q,p,p+2q)
G=[[Fr(1),Fr(1234567,10**7+19)],[Fr(1234567,10**7+19),Fr(17654321,10**7+79)]]
def ip(p,q): return sum(G[i][j]*p[i]*q[j] for i in range(2) for j in range(2))
for p,q in (((1,0),(0,1)),((1,1),(0,1)),((2,1),(1,-1))):
    S=Sys(2,G,lambda x:True)
    add=lambda a,b,c=1:(a[0]+c*b[0],a[1]+c*b[1])
    n=tuple(sorted([(0,0),add(q,q),add(p,q),add(p,q)])); m=tuple(sorted([q,q,p,add(p,q,2)]))
    c=S.octic(n,m); A1,A2,A3=ip(p,p),ip(p,q),ip(q,q)
    f=8*(A1*A3-A2**2)**2*(A1*A3+A2**2)/(A1*A2**2*A3*(A1**2-4*A2**2)*(A2**2-4*A3**2))
    print("Remark 8.4 p=%s q=%s: coefficient %s, formula %s, equal: %s"%(p,q,float(c),float(f),c==f))
