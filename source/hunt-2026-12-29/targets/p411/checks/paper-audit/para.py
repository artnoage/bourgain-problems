# pure geometry in Step 3 of Lemma 7.1: strip between two convex graphs; parallelogram with 4 vertices in the strip
# claim: one of the two upper sides (a-b, b-d) lies in the strip
import numpy as np
rng=np.random.default_rng(7)
def conv(rng):
    k=6; s=rng.normal(size=k)*2; c=rng.normal(size=k)*0.3
    return lambda x: np.max(s[:,None]*np.atleast_1d(x)[None,:]+c[:,None],axis=0)
viol=0; tot=0; near=0
for t in range(200000):
    f=conv(rng); g=conv(rng); th=rng.uniform(0,0.4)
    # Theta_-=f , Theta_+ = max(f,g)+th  (convex, >= f)
    lo=f; hi=lambda x: np.maximum(f(x),g(x))+th
    x=np.sort(rng.uniform(-1,1,2)); a1=rng.uniform(0,2); 
    # vertices: P, P+v, P+w, P+v+w with v1,w1>0
    p=np.array([rng.uniform(-1,0),0.]); v=np.array([rng.uniform(0.01,.7),0.]); w=np.array([rng.uniform(0.01,.7),0.])
    p[1]=rng.uniform(lo(p[0])[0],hi(p[0])[0])
    q=p[0]+v[0]; v[1]=rng.uniform(lo(q)[0],hi(q)[0])-p[1]
    q=p[0]+w[0]; w[1]=rng.uniform(lo(q)[0],hi(q)[0])-p[1]
    d=p+v+w
    if not (lo(d[0])[0]<=d[1]<=hi(d[0])[0]): continue
    tot+=1
    # b = the one of p+v,p+w not below line p-d
    b=p+v if (v[1]*(v[0]+w[0])-v[0]*(v[1]+w[1]))>=0 else p+w
    s=np.linspace(0,1,201)
    def out(A,B):
        X=A[0]+s*(B[0]-A[0]);Y=A[1]+s*(B[1]-A[1])
        return (Y>hi(X)+1e-12).any() or (Y<lo(X)-1e-12).any()
    if out(p,b) and out(b,d): viol+=1
print("parallelograms",tot,"violations",viol)
