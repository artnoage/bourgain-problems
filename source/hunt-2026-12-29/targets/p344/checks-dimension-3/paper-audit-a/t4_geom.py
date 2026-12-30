# Lemma 3.9 with random L1; Lemma 2.1/Prop. E counts
import numpy as np
rng=np.random.default_rng(5)
worst=dict(a=0,b=0,c=1e9,row=1e9,v0=1e9)
cnt=0
for t in range(400000):
    b=10**rng.uniform(-2,-0.02)
    L1=rng.normal(size=(3,2)); L1*=rng.uniform(0.3,1)/b/np.linalg.norm(L1,2)
    m12=abs(np.linalg.det(L1[[0,1]])); m23=abs(np.linalg.det(L1[[1,2]]))
    if min(m12,m23)<b: continue
    cnt+=1
    u=rng.normal(size=2); x=L1@u
    for i in (0,2):
        o=[j for j in range(3) if j!=i]
        worst['a']=max(worst['a'],np.linalg.norm(x)/np.max(np.abs(x[o]))*b**3)
    v0=np.cross(L1[:,0],L1[:,1])
    worst['v0']=min(worst['v0'],min(abs(v0[0]),abs(v0[2]))/np.linalg.norm(v0)/b**3)
    worst['row']=min(worst['row'],np.linalg.norm(L1,axis=1).min()/b**2)
    # (b)
    sig=rng.uniform(0.05,1)/np.linalg.norm(L1,2); 
    kap=min(0.25,b**3/8)
    B=sig**2*L1@L1.T
    beta=rng.uniform(0.01,1)
    i=rng.choice([0,2]); e=np.eye(3)[i]
    G=rng.normal(size=3); G*=4*kap/np.linalg.norm(G)*rng.uniform(0,1)      # g+g'
    d=rng.normal(size=3)
    if rng.random()<0.7: d=v0/np.linalg.norm(v0)+1e-3*rng.normal(size=3)   # worst direction
    gg=np.linalg.norm(B@d); ww=abs((e+beta*G)@d)/beta
    C=(1/(sig**2*b**4))*(1+2*(1+4*kap)/b**3)+2/b**3
    worst['b']=max(worst['b'],np.linalg.norm(d)/(gg+ww)/C)
    # (c)
    ks=min(0.24,b**6/6, b**3/4/np.sqrt(2)); j=rng.integers(3)
    e1=np.eye(3)[j]+ks*(lambda y:y/np.linalg.norm(y))(rng.normal(size=3)); e2=np.eye(3)[j]+ks*(lambda y:y/np.linalg.norm(y))(rng.normal(size=3))
    worst['c']=min(worst['c'],(e1@(L1@L1.T)@e2)/(0.5*b**4))
print('Lemma 3.9: samples',cnt,'(a) max |x|/max|x_j|*b^3 = %.4f (<=sqrt2)'%worst['a'],' |e_i.v0|/|v0|/b^3 min %.3f (>=1)'%worst['v0'],' row/b^2 min %.3f (>=1)'%worst['row'],' (b) ratio to explicit C: %.3f (<=1)'%worst['b'],' (c) min of e.Be\'/(sigma^2 b^4/2) = %.3f (>=1)'%worst['c'])

# Prop. E: exact 4th moments of F_N, comparison with N^4 log N, and the count of the listed rectangles
from collections import Counter
from math import gcd,log,isqrt,pi
for N in (4,8,16,24,32,48):
    pts=[(a,b) for a in range(-N,N+1) for b in range(-N,N+1) if a*a+b*b<=N*N]
    P=np.array(pts); n2=(P**2).sum(1)
    key=((P[:,None,0]+P[None,:,0]+2*N)*(4*N+1)+(P[:,None,1]+P[None,:,1]+2*N))*(2*N*N+1)+(n2[:,None]+n2[None,:])
    _,c=np.unique(key.ravel(),return_counts=True)
    I4=int((c.astype(np.int64)**2).sum())
    # listed rectangles
    kk=sum(1 for p in pts if 4*(p[0]**2+p[1]**2)<=N*N); cntr=0
    for a in range(-N,N+1):
        for b in range(-N,N+1):
            if gcd(a,b)==1 and 16*(a*a+b*b)<=N*N:
                L=int(N/(4*(a*a+b*b)**.5)+1e-12); cntr+=L*L
    print('N=%d nu=%d int|F|^4=%d  /(N^4 log N)=%.3f  listed quadruples=%d (<= int: %s)  int|F|^4/nu^2=%.3f'%(N,len(pts),I4,I4/(N**4*log(N)),kk*cntr,kk*cntr<=I4,I4/len(pts)**2))
