# floating point tests of (L1)-(L5)
import numpy as np
rng=np.random.default_rng(1)
def rs(n,k): 
    q,_=np.linalg.qr(rng.standard_normal((n,k))); return q
def P(Q): return Q@Q.T
def nn(A): return np.linalg.norm(A,2)
def excess(A,B): return nn((np.eye(A.shape[0])-P(B))@A)    # smallest eps with A subset^eps B
worst=0
for _ in range(3000):
    n=rng.integers(3,9); k=rng.integers(1,n); 
    A=rs(n,k); B=np.linalg.qr(A+rng.choice([1e-3,1e-1,1,10])*rng.standard_normal((n,k)))[0]
    d=nn(P(A)-P(B)); assert abs(d-excess(A,B))<1e-9 and abs(d-excess(B,A))<1e-9
    # L2
    S,S2=A,B; e1=d
    T=(np.eye(n)-P(B))@A; U,s,Vt=np.linalg.svd(T); al=A@Vt[0]
    S1proj=P(A)-np.outer(al,al)
    e2=10**rng.uniform(-6,0)
    # x near both: sample from near-intersection
    M=np.vstack([np.eye(n)-P(A),np.eye(n)-P(B)])
    Us,ss,Vs=np.linalg.svd(M); x=sum(rng.standard_normal()*Vs[i]/(ss[i]+1e-9) for i in range(n)); x/=np.linalg.norm(x); x*=10**rng.uniform(-2,2)
    eps2=max(np.linalg.norm((np.eye(n)-P(A))@x),np.linalg.norm((np.eye(n)-P(B))@x))
    lhs=np.linalg.norm(x-S1proj@x); 
    if e1>1e-7: worst=max(worst,lhs/(3*eps2/e1+1e-12))
print("L2: max ratio lhs/(3 eps2/eps1) =",worst)
# L3
w3=0
for _ in range(3000):
    n=rng.integers(3,9); k=rng.integers(1,n-1); F=rs(n,k); PF=P(F)
    x=rng.standard_normal(n); y=F@rng.standard_normal(k)+rng.standard_normal()*x+10**rng.uniform(-6,0)*rng.standard_normal(n)
    c1=np.linalg.norm(y-PF@y); Fx=np.linalg.qr(np.column_stack([F,x]))[0]; Fy=np.linalg.qr(np.column_stack([F,y]))[0]
    e=np.linalg.norm(y-P(Fx)@y)
    if e<c1: w3=max(w3,nn(P(Fx)-P(Fy))/(e/c1))
print("L3: max ratio",w3)
# L5: minimal eps over random and optimised S
def Fx(x,U):
    d=len(x); v=np.concatenate([x,[x@x,1.0]]); cols=[v]+[np.concatenate([u,[2*x@u,0]]) for u in U.T]
    return np.linalg.qr(np.array(cols).T)[0]
best=1e9
for _ in range(20000):
    d=int(rng.choice([2,4,6])); x=rng.uniform(-1,1,d); k=rng.integers(0,d+1); q=np.linalg.qr(rng.standard_normal((d,d)))[0]
    A=Fx(x,q[:,:k]); B=Fx(x,q[:,k:]); 
    # candidate S: dominant d-dim subspace of the sum of projections
    w,V=np.linalg.eigh(P(A)+P(B)); S=V[:,-d:]
    best=min(best,max(excess(A,S),excess(B,S)))
print("L5: smallest eps found for |x|<=sqrt(d):",best)
