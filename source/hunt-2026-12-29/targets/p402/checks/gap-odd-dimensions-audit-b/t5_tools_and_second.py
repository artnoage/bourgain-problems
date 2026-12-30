from mob import *
from scipy.linalg import expm
def ball(d,r=1.0):
    v=rng.normal(size=d); return r*rng.uniform()**(1/d)*v/np.linalg.norm(v)
def far(d,c,*pts):
    while True:
        x=ball(d)
        if all(np.linalg.norm(x-q)>=c for q in pts): return x
def pert(A,eps):
    n=A.shape[0]; X=rng.normal(size=(n,n)); S=X-X.T; S*=eps/np.linalg.norm(S,2); return expm(S)@A
st={}
def up(k,v): st[k]=max(st.get(k,-1e9),float(v))
def Gmat(d):
    G=np.zeros((d+2,d+2)); G[:d,:d]=-2*np.eye(d); G[d,d+1]=1; G[d+1,d]=1; return G
for d in (5,7):
  p=(d-1)//2; c1=0.3; G=Gmat(d)
  for it in range(8000):
    eps=10**rng.uniform(-9,-3)
    # Lemma 1 (l=p and l=p-1): x with J(x-q) within w of an affine l-plane => dist(v(x),S)<=Cw
    q=ball(d); l=p-(it%2); U=randO(d)[:,:l]; x=far(d,c1,q); z=J(x-q); w=eps
    off=rng.normal(size=d); off*=w/np.linalg.norm(off); z0=z-U@(U.T@z)+U@rng.normal(size=l)-off
    S=orth(np.column_stack([F(q,U),D(q,z0)+np.eye(d+2)[d]])); assert S.shape[1]==l+2
    up(f'd={d} Lemma 1: dist(v(x),S)/w',distv(vv(x),S)/w)
    # (1.7)(ii)
    k=p+2; A=orth(rng.normal(size=(d+2,k))); e1=10**rng.uniform(-3,0); B=pert(A,e1); dd=dist_sub(A,B)
    U_,s,Vt=np.linalg.svd((np.eye(d+2)-B@B.T)@A); S1=A@perp(Vt[0].reshape(-1,1))
    om=S1@rng.normal(size=k-1)+eps*rng.normal(size=d+2)+A@Vt[0]*eps*rng.normal()/dd
    e2=max(distv(om,A),distv(om,B)); up(f'd={d} (1.7)(ii): dist(w,S_1)*eps1/(3 eps2)',distv(om,S1)*dd/(3*e2))
    # Lemma 3(b): perturb L keeping v(x) approx
    y=far(d,c1,x); U=randO(d)[:,:p]; L=Fplus(y,U,x)
    x2=x+eps*ball(d); y2=y+eps*ball(d); L2=Fplus(y2,pert(U,eps),x2)
    up(f'd={d} Lemma 3(b): d(dir,dir)/(d(L,L1)+|x-x1|)',dist_sub(dirL(L,x)[0],dirL(L2,x2)[0])/(dist_sub(L,L2)+np.linalg.norm(x-x2)))
    # Lemma 3(e)
    y3=y+eps*ball(d); U3=pert(U,eps); up(f'd={d} Lemma 3(e)',dist_sub(L,Fplus(y3,U3,x))/(np.linalg.norm(y-y3)+dist_sub(U,U3)))
    # Lemma 3(d): 3 points
    x4=None
    qq=y; 
    a=L@rng.normal(size=p+2)   # find isotropic vector of L: use the sphere: x4 = q + J(z+u)
    zz=J(x-qq)+U@rng.normal(size=p)*0.5; x4=qq+J(zz)
    if np.linalg.norm(x4-qq)>c1:
        Lp=pert(L,eps); # need v(q) in L: replace
        Lp=orth(np.column_stack([vv(qq),(Lp-np.outer(vv(qq),vv(qq)@Lp)/np.dot(vv(qq),vv(qq)))[:,:p+1]])) if False else L
        ex=max(distv(vv(x+eps*ball(d)),L),1e-300)
        xp=x+eps*ball(d); x4p=x4+eps*ball(d); ee=max(distv(vv(xp),L),distv(vv(x4p),L))
        v=J(xp-qq)-J(x4p-qq); Ud=dirL(L,qq)[0]; up(f'd={d} Lemma 3(d): dist(J-J,U)/eps',np.linalg.norm(v-Ud@(Ud.T@v))/ee)
    # slabs of (4.2)
    W=randO(d)[:,:p+1]; W2=pert(W,10**rng.uniform(-3,0)); s0=dist_sub(W,W2)
    PW2=np.eye(d)-W2@W2.T; U_,s,Vt=np.linalg.svd(PW2@W); al=W@Vt[0]; E=W@perp(Vt[0].reshape(-1,1))
    # vector z-z1 with |P_{W^perp}|,|P_{W2^perp}|<=h : worst vectors from the generalized problem
    M_=np.vstack([(np.eye(d)-W@W.T),PW2]); U_,s,Vt=np.linalg.svd(M_); vmin=Vt[-(p+1)] if s[-(p+1)]>1e-14 else Vt[-1]
    hh=max(np.linalg.norm((np.eye(d)-W@W.T)@vmin),np.linalg.norm(PW2@vmin))
    up(f'd={d} (4.2) slabs: dist(v,W cap alpha^perp)*s0/h',np.linalg.norm(vmin-E@(E.T@vmin))*s0/hh)
    # ---- second derivation of (4.8),(4.9) with the form B:  v(x)=s v(y)+s' v(y')+xi,  A' = R_xi A
    y=ball(d); yp=far(d,1e-2,y); x=far(d,c1,y,yp); N=randO(d)[:,:p]; Np=randO(d)[:,:p]
    DD=np.dot(y-yp,y-yp); s_=np.dot(x-yp,x-yp)/DD; sp=np.dot(x-y,x-y)/DD; xi=vv(x)-s_*vv(y)-sp*vv(yp)
    up(f'd={d} 2nd: xi orthogonal to v(y),v(y1)',max(abs(xi@G@vv(y)),abs(xi@G@vv(yp)))/np.linalg.norm(xi))
    up(f'd={d} 2nd: |xi|_B^2=|x-y|^2|x-y1|^2/D^2',abs(-0.5*xi@G@xi/(np.dot(x-y,x-y)*np.dot(x-yp,x-yp)/DD)-1))
    # E = H^perp, orthonormal basis for -B/2: images of e_j under h -> D_y h + c(h) v(y)
    Eb=np.array([D(y,h)-2*np.dot(y-yp,h)/DD*vv(y) for h in np.eye(d)]).T
    up(f'd={d} 2nd: E-basis orthonormal for -B/2 and orthogonal to v(y1)',max(np.abs(-0.5*Eb.T@G@Eb-np.eye(d)).max(),np.abs(Eb.T@G@vv(yp)).max()))
    A=N                                             # F(y,N)=Rv(y)+Eb N
    # F(y',N') = R v(y') + Eb A2, A2 := coordinates
    Cc=np.array([D(yp,h) for h in Np.T]).T; A2=np.array([-0.5*Eb.T@G@Cc[:,j] for j in range(p)]).T
    up(f'd={d} 2nd: A2 = R_(y1-y) N1',dist_sub(orth(A2),orth(Rv(yp-y)@Np)))
    xic=-0.5*Eb.T@G@xi
    zz=J(x-y); z2=J(yp-y); eh=(zz-z2); up(f'd={d} 2nd: xi parallel to e-hat',np.linalg.norm(xic/np.linalg.norm(xic)-np.sign(xic@eh)*eh/np.linalg.norm(eh)))
    lhs=dist_sub(dirL(Fplus(y,N,x),x)[0],dirL(Fplus(yp,Np,x),x)[0]); rhs=dist_sub(orth(Rv(xic)@A),orth(A2))
    up(f'd={d} 2nd: d(dir(L,x),dir(L1,x)) = d(R_xi A,A1)',abs(lhs-rhs))
    # second proof of (4.4): direction of the image plane under l_i
for k in st: print(f"{k:70s} max {st[k]:.4g}")
