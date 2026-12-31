# Lemma 6.2: numerical sanity check of (a) and of the iterated estimate used in (b) (r^r <= e^r r!)
import random, math
from fractions import Fraction as F
import numpy as np
from t_bracket_lib import *
random.seed(5); np.random.seed(5)
def evalD(maj,R,Y):
    # D = sum R_n d/dy_n of polynomial maj at points Y (array pts x d)
    s=np.zeros(len(Y))
    for e,c in maj.items():
        for n in range(len(R)):
            if e[n]>0:
                t=np.full(len(Y),float(c)*e[n]*float(R[n]))
                for l in range(len(R)):
                    p=e[l]-(1 if l==n else 0)
                    if p>0: t*=Y[:,l]**p
                s+=t
    return s
def pts(R,zeta,delta,M=4000):
    d=len(R); W=np.random.dirichlet([0.5]*(d+1),size=M)[:,:d]
    # include vertices/faces
    ext=[]
    for v in range(d+1):
        w=np.zeros(d); 
        if v<d: w[v]=1
        ext.append(w)
    G=np.random.dirichlet([0.7]*d,size=M)   # on the outer face
    W=np.vstack([W,G,np.array(ext)])
    base=sum(float(zeta[n])/float(R[n]) for n in range(d))
    free=1-delta-base
    if free<0: return None
    return np.array([[float(zeta[n])+W[i,n]*free*float(R[n]) for n in range(d)] for i in range(len(W))])
worst=0; worstit={}
tests=0
for trial in range(400):
    d=random.choice([1,2,2,3]); jap=[random.choice([1,2,5]) for _ in range(d)]
    R=[F(random.choice([1,2,3,5]),random.choice([1,2,4])) for _ in range(d)]
    zeta=[];xi=[];q=[]
    for n in range(d):
        if random.random()<0.6:
            z=R[n]*F(1,random.choice([20,50])); zeta.append(z); xi.append(z*z/4/jap[n]); q.append(random.choice([F(1,4),F(1,16)]))
        else: zeta.append(F(0)); xi.append(F(0)); q.append(F(1))
    G=rnd_series(d,random.choice([1,2,3]),3); Fs=rnd_series(d,random.choice([1,2]),3)
    dp=random.choice([0,0.1,0.25]); delta=random.choice([0.1,0.2,0.25])
    norm=lambda P,dl,til: max(evalD(maj(P,q,jap,nu,til,d),R,pts(R,zeta,dl)).max() for nu in range(d))
    nF=norm(Fs,dp,True); nG=norm(G,dp,False); chi=max(float(1/q[n]/R[n]**2) for n in range(d))*nF
    if nG==0 or nF==0: continue
    B=frame_to_u(Fs,xi,d); cur=frame_to_u(G,xi,d)
    for r in range(1,4):
        cur=bracket(cur,B,d)
        if not cur or len(cur)>1500: break
        P=u_to_frame(cur,xi,d)
        lhs=norm(P,dp+delta,False)
        bound=(2*chi*r/delta)**r*nG
        worstit[r]=max(worstit.get(r,0),lhs/bound); tests+=1
print('tests',tests,'worst ratio LHS/bound per r:',worstit)
