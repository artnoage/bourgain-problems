# Numerical sanity checks for NOTE-GAP-ABOVE-OBSTRUCTION.md (no part of the proofs)
import numpy as np, itertools
rng=np.random.default_rng(7)
def setup(d):
    G=np.zeros((d+2,d+2)); G[:d,:d]=-2*np.eye(d); G[d,d+1]=G[d+1,d]=1
    return G
v=lambda x: np.concatenate([x,[x@x,1.0]])
Dx=lambda x,h: np.concatenate([h,[2*x@h,0.0]])
J=lambda z: z/(z@z)
def orth(A,tol=1e-9):
    U,S,Vt=np.linalg.svd(np.atleast_2d(A)); r=(S>tol*max(S[0],1e-300)).sum(); return Vt[:r]
def Bperp(B,G):
    U,S,Vt=np.linalg.svd(B@G); return Vt[len(B):]
def lie_dim(gens,n):
    M=np.zeros((0,n*n)); els=[]
    def add(X):
        nonlocal M
        x=X.flatten()/np.linalg.norm(X)
        for _ in range(2):
            if M.shape[0]: x=x-M.T@(M@x)
        if np.linalg.norm(x)>1e-7:
            M=np.vstack([M,x/np.linalg.norm(x)]); els.append(M[-1].reshape(n,n)); return True
        return False
    for g in gens: add(g)
    i=0
    while i<len(els):
        for j in range(i+1):
            C=els[i]@els[j]-els[j]@els[i]
            if np.linalg.norm(C)>1e-9: add(C)
        i+=1
    return len(els)
for d in (5,7,8,10):
    G=setup(d); n=d+2; p=-(-(d-1)//3)
    end=lambda a,b: np.outer(a,G@b)-np.outer(b,G@a)
    K=lambda a,b,c,e: (a@G@c)*(b@G@e)-(a@G@e)*(b@G@c)
    a,b,c,e=[rng.normal(size=d) for _ in range(4)]
    assert lie_dim([end(v(a),v(b)),end(v(c),v(e))],n)==6
    t=rng.uniform(0,6.28,4); P=[np.r_[np.cos(s),np.sin(s),np.zeros(d-2)] for s in t]
    assert lie_dim([end(v(P[0]),v(P[1])),end(v(P[2]),v(P[3]))],n)==3
    x,y,yb=[rng.normal(size=d) for _ in range(3)]
    L=lambda A,Bb,x: np.array([K(A,Bb,v(x),Dx(x,k)) for k in np.eye(d)])
    assert np.linalg.norm(L(v(y),v(yb),x)-2*((y-x)@(y-x))*((yb-x)@(yb-x))*(J(y-x)-J(yb-x)))<1e-8
    O,_=np.linalg.qr(rng.normal(size=(d,d))); pp,q=rng.normal(size=d),rng.normal(size=d); lam=0.3
    gam=lambda x: pp+lam*O@J(x-q)
    X=rng.normal(size=(60,d)); XX=np.array([v(z) for z in X]); YY=np.array([((z-q)@(z-q))/lam*v(gam(z)) for z in X])
    T=np.linalg.lstsq(XX,YY,rcond=None)[0].T
    assert np.linalg.norm(T.T@G@T-G)<1e-6
    Rv=lambda w: np.eye(d)-2*np.outer(w,w)/(w@w)
    gp=lam/((x-q)@(x-q)); o=O@Rv(x-q)
    assert np.linalg.norm(L(T@v(y),T@v(yb),gam(x))-gp*o@L(v(y),v(yb),x))<1e-6
    # Lemma 1.1(d): dim L_x(V)=a p+dim E for B spanned by p+2 points, x in B
    pts=rng.normal(size=(p+2,d)); B=np.array([v(z) for z in pts]); x=pts[0]
    Bp=Bperp(B,G); assert len(Bp)==d-p
    for a in (0,1):
        for ee in range(0,min(d-p,p+2)+1):
            E=rng.normal(size=(ee,len(Bp)))@Bp if ee else np.zeros((0,n))
            vecs=[]
            if a: vecs+=[L(B[i],B[j],x) for i in range(p+2) for j in range(i)]
            vecs+=[L(b0,e0,x) for b0 in B for e0 in E]
            vecs+=[L(Bp[i],Bp[j],x) for i in range(len(Bp)) for j in range(i)]
            r=np.linalg.matrix_rank(np.array(vecs),tol=1e-8)
            assert r==a*p+ee,(d,a,ee,r)
    # sharpness of Lemma 1.4: for d'=3p+2 there are B,B1,E2 with L^2B _|_ L^2B1 and E2 _|_ B,B1
    dd=3*p+2; H=np.diag([1.0]+[-1.0]*(dd+1)); I=np.eye(dd+2)
    B0=np.vstack([I[0],I[1:p+2]]); B1=np.vstack([I[0],I[p+2:2*p+3]]); E2=I[2*p+3:3*p+4]
    KH=lambda a,b,c,e: (a@H@c)*(b@H@e)-(a@H@e)*(b@H@c)
    m=max(abs(KH(B0[i],B0[j],B1[k],B1[l])) for i in range(p+2) for j in range(i) for k in range(p+2) for l in range(k))
    assert m==0 and len(E2)==p+1 and abs(E2@H@B0.T).max()==0 and abs(E2@H@B1.T).max()==0
    m=max(abs(KH(b,e,b1,e1)) for b in B0 for e in B1[1:] for b1 in B0 for e1 in E2); assert m==0
    print("d=%d p=%d ok"%(d,p))
# order of the constants (3.2)
order="w c0 c1 cC c2 c2' s2' b2' s2 c1' s1' b1' s1 bl bC b b0".split()
pos={k:i for i,k in enumerate(order)}
used=[("w","b0","3.6"),("w","c0","6.4 masses"),("w","c1","6.1"),("w","c2","6.1"),("w","c1'","L5.3 values"),("w","c2'","L5.3 values"),
 ("s1","b0","L<=K/100, (Z1)"),("bl","bC","3.4"),
 ("c1","s1","fam F1"),("s1","b","fam F1"),("c2","s2","fam F2"),("s2","b","fam F2"),
 ("c1'","s1'","aux"),("s1'","b1'","aux"),("c2'","s2'","aux"),("s2'","b2'","aux"),
 ("c1","c1'","L5.3"),("c2","c2'","L5.3"),("b1'","s1","S5 step 1"),("b2'","s2","S5 step 1"),
 ("s1'","b0","S5 step 2"),("s2'","b0","S5 step 2"),("b1'","b0","S5 step 2"),("b2'","b0","S5 step 2"),
 ("c2","s1","(6.2) for F2 / 7"),("c1","cC","(6.4)"),("bC","b","(6.4)"),("bl","b","(6.2),(6.3)"),("bC","b0","(Z3)"),
 ("c0","c1","(6.6)"),("c0","cC","(Z3)"),("c0","b0","(Z2)"),("c0","s1","(Z2)"),("b","b0","(6.6) widths, T3"),
 ("cC","c2","values of f_t"),("s2","s1","7: 2 l2 | s1"),("s1","bl","7.1"),("s2","bl","7.1"),("s1'","s1","l1' | s1"),("s2'","s2","l2' | s2")]
for a,b,w in used: assert pos[a]<pos[b],(a,b,w)
print("order of constants ok:",len(used),"relations")
# identity before (3.9): kappa(v(y0)^v(yj), Ad(m)(v(x)^v(xb))) = 2|..|^2 lam^-1 (<zj-z0, ze-zb> + O(lam))
import mpmath as mp, random
mp.mp.dps=60; random.seed(3)
for d in (5,7,8,10):
    vec=lambda: mp.matrix([mp.mpf(random.gauss(0,1)) for _ in range(d)])
    dot=lambda a,b: mp.fsum(a[i]*b[i] for i in range(d))
    JJ=lambda z: z/dot(z,z)
    vv=lambda x: mp.matrix(list(x)+[dot(x,x),1])
    BB=lambda a,b: a[d]*b[d+1]+a[d+1]*b[d]-2*mp.fsum(a[i]*b[i] for i in range(d))
    kap=lambda a,b,c,e: BB(a,c)*BB(b,e)-BB(a,e)*BB(b,c)
    Q,_=mp.qr(mp.matrix(np.random.default_rng(d).normal(size=(d,d)).tolist()))
    p,q,y0,yj,x,xb=[vec() for _ in range(6)]; nn=lambda w: dot(w,w)
    for lam in (mp.mpf(10)**(-6),mp.mpf(10)**(-10)):
        m=lambda x: p+lam*(Q*JJ(x-q)); mt=lambda x: vv(m(x))*(nn(x-q)/lam)
        lhs=kap(vv(y0),vv(yj),mt(x),mt(xb))*lam
        rhs=2*nn(x-q)*nn(xb-q)*nn(y0-p)*nn(yj-p)*dot(JJ(yj-p)-JJ(y0-p),Q*JJ(x-q)-Q*JJ(xb-q))
        assert abs(lhs-rhs)<1e4*lam*(1+abs(rhs)),(d,lam,lhs,rhs)
print("identity before (3.9) ok")
