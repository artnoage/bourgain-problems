# Checks (11.4): D_l = J M + J W J^*, W=(I-w H)^{-1} w = w + w H w + w H W H w, w=D_m-M, H=N(I-MN)^{-1}, N=T_l-T_m,
# (I-wH)^{-1}=(I-MN)(I+D_l N), and the corridor identity D[b]-D[b']=R[b]^*(1_K b)R[b'], b'=1_{K^c} b.
# Small torus, random symmetric b, M = translation invariant part of D_m (any such M is allowed in the identity). Not used in the proof.
import numpy as np
rng=np.random.default_rng(3); n=5; d=2; V=n*n; q=0.8
idx=lambda x,y:(x%n)*n+(y%n)
G=np.zeros((V*d,V))
for x in range(n):
    for y in range(n):
        G[2*idx(x,y)+0,idx(x+1,y)]+=1;G[2*idx(x,y)+0,idx(x,y)]-=1
        G[2*idx(x,y)+1,idx(x,y+1)]+=1;G[2*idx(x,y)+1,idx(x,y)]-=1
Lap=G.T@G; w,U=np.linalg.eigh(Lap)
def T(L): 
    f=np.where(w>1e-9,(1-np.exp(-L*L*w))/np.where(w>1e-9,w,1),0); return G@U@np.diag(f)@U.T@G.T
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
I=np.eye(V*d); Tm,Tl=T(1.0),T(2.0); N=Tl-Tm; b=rb()
R=lambda b,T:np.linalg.inv(I-T@b); D=lambda b,T:b@R(b,T)
Dm,Dl=D(b,Tm),D(b,Tl)
M=sum(shift(a,c)@Dm@shift(a,c).T for a in range(n) for c in range(n))/V
W=Dm-M; J=np.linalg.inv(I-M@N); H=N@J; cW=np.linalg.inv(I-W@H)@W
e=lambda A,B:np.abs(A-B).max()
print('D_l = JM+J W J*          ',e(Dl,J@M+J@cW@J.T))
print('cubic form of W          ',e(cW,W+W@H@W+W@H@cW@H@W))
print('(I-wH)^-1                ',e(np.linalg.inv(I-W@H),(I-M@N)@(I+Dl@N)))
K=np.zeros(V*d); 
for x in range(n):
    for y in range(n):
        if x==0 or y==0: K[2*idx(x,y):2*idx(x,y)+2]=1
bp=np.diag(1-K)@b
print('corridor identity        ',e(D(b,Tl)-D(bp,Tl),R(b,Tl).T@np.diag(K)@b@R(bp,Tl)))
