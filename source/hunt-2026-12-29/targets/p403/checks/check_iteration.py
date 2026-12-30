# Checks the iterated identity (11.12) of Section 11, Step 5, with exact expectations: small torus, law = uniform over all
# translates of a few random patterns (translation invariant, finite support). Not used in the proof.
import numpy as np
rng=np.random.default_rng(5); n=4; d=2; V=n*n; q=0.8; npat=3
idx=lambda x,y:(x%n)*n+(y%n)
G=np.zeros((V*d,V))
for x in range(n):
    for y in range(n):
        G[2*idx(x,y)+0,idx(x+1,y)]+=1;G[2*idx(x,y)+0,idx(x,y)]-=1
        G[2*idx(x,y)+1,idx(x,y+1)]+=1;G[2*idx(x,y)+1,idx(x,y)]-=1
Lap=G.T@G; w,U=np.linalg.eigh(Lap)
def T(L):
    f=np.where(w>1e-9,(1-np.exp(-L*L*w))/np.where(w>1e-9,w,1),0); return G@U@np.diag(f)@U.T@G.T
Heat=lambda t:np.kron(U@np.diag(np.exp(-t*w))@U.T,np.eye(d))
def rb():
    b=np.zeros((V*d,V*d))
    for v in range(V):
        A=rng.normal(size=(d,d)); e,O=np.linalg.eigh(A+A.T); b[2*v:2*v+2,2*v:2*v+2]=O@np.diag(q*rng.random(d))@O.T
    return b
def shift(a,c):
    P=np.zeros((V*d,V*d))
    for x in range(n):
        for y in range(n):
            for i in range(d): P[2*idx(x+a,y+c)+i,2*idx(x,y)+i]=1
    return P
Sh=[shift(a,c) for a in range(n) for c in range(n)]
B=[P@b@P.T for b in [rb() for _ in range(npat)] for P in Sh]
I=np.eye(V*d); E=lambda L:sum(L)/len(L)
D=lambda b,T:b@np.linalg.inv(I-T@b)
l=4; ls=[l]
while ls[-1]>0: ls.append(3*ls[-1]//4)
print('scales',ls)
Ts={k:T(2.0**k) for k in ls}; Ds={k:[D(b,Ts[k]) for b in B] for k in ls}; Ms={k:E(Ds[k]) for k in ls}
s=Heat(4.0**l/8)[:,[0]]; t=Heat(4.0**l/8)[:,[7]]
# short heat time as well, so that the test is not dominated by the constant mode
for (s,t,name) in [(s,t,'time L^2/8'),(Heat(0.3)[:,[0]],Heat(0.3)[:,[7]],'time 0.3')]:
    lhs=[(s.T@(Dl-Ms[l])@t).item() for Dl in Ds[l]]
    qs=np.zeros(len(B)); si,ti=s,t
    for a,c in zip(ls[:-1],ls[1:]):
        N=Ts[a]-Ts[c]; J=np.linalg.inv(I-Ms[c]@N); H=N@J
        si,ti=J.T@si,J.T@ti; q_=[]
        for Dj,Dm in zip(Ds[a],Ds[c]):
            W=Dm-Ms[c]; cW=(I-Ms[c]@N)@(I+Dj@N)@W
            q_.append((si.T@(cW-W)@ti).item())
        q_=np.array(q_); qs+=q_-q_.mean()
    rhs=np.array([(si.T@(D0-Ms[0])@ti).item() for D0 in Ds[0]])+qs
    print(name,'max |lhs|',np.abs(lhs).max(),'max |lhs-rhs|',np.abs(np.array(lhs)-rhs).max())
