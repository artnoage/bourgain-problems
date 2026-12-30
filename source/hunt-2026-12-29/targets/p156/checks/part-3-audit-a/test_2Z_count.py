# Lemma 2Z (walk) and Lemma 3Z (Schur complement) on explicit finite matrices; evidence only.
import numpy as np, itertools, math
rng=np.random.default_rng(1)
def lattice_op(pts,diag):
    idx={p:i for i,p in enumerate(pts)}; n=len(pts); H=np.zeros((n,n))
    for p,i in idx.items():
        H[i,i]=diag[p]
        for d in ((1,0),(0,1)):
            q=(p[0]+d[0],p[1]+d[1])
            if q in idx: H[i,idx[q]]=H[idx[q],i]=1
    return H,idx
dist=lambda p,q:max(abs(p[0]-q[0]),abs(p[1]-q[1]))
bad=0;tot=0;minslack=1e9; cross=0; used=0; usedV=0; far=0
for trial in range(60):
    lam=10.0**rng.integers(3,7)
    L1,L2=int(rng.integers(30,60)),int(rng.integers(4,9))
    # Lambda: long box with some rectangular pieces removed
    pts=[(i,j) for i in range(L1) for j in range(L2)]
    if rng.random()<.5:
        a=int(rng.integers(5,L1-10)); b=int(rng.integers(1,L2-1)); pts=[p for p in pts if not(a<=p[0]<a+5 and p[1]>=b)]
    pts=[p for p in pts]
    # diagonal lambda*(v-e): nonresonant |.|>=1/2, resonant sites V: tiny
    diag={p:lam*(rng.uniform(.5,1)*rng.choice([-1,1])) for p in pts}
    nv=int(rng.integers(0,4)); V=[pts[k] for k in rng.choice(len(pts),nv,replace=False)] if nv else []
    for p in V: diag[p]=lam*rng.uniform(-1,1)*10.0**(-rng.integers(0,12))
    H,idx=lattice_op(pts,diag); G=np.linalg.inv(H)
    logl=lambda t: math.log(t)/math.log(lam)
    D=1; ell=int(rng.integers(3,8))
    gp=min(1.0,1-logl(8.0))       # 4*|diag|^{-1}<=8/lam=lam^{-gp}
    # U_i: connected components of {dist(.,V)<=ell}
    W=set(p for p in pts if any(dist(p,v)<=ell for v in V)); comps=[]; seen=set()
    for p in W:
        if p in seen: continue
        st=[p];seen.add(p);c=[]
        while st:
            u=st.pop();c.append(u)
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(u[0]+d[0],u[1]+d[1])
                if q in W and q not in seen: seen.add(q);st.append(q)
        comps.append(c)
    h=max(1.0,logl(np.linalg.norm(G,2)))
    S=0
    for c in comps:
        HU=H[np.ix_([idx[p] for p in c],[idx[p] for p in c])]
        h=max(h,logl(4*len(c)*np.linalg.norm(np.linalg.inv(HU),2)))
        S+=max(max(p[0] for p in c)-min(p[0] for p in c),max(p[1] for p in c)-min(p[1] for p in c))+2
    th=h/(ell-D)
    if th>=gp: continue
    used+=1; usedV+=(nv>0)
    for p in pts:
        for q in pts:
            g=abs(G[idx[p],idx[q]]); tot+=1
            if g==0 or g<1e-280: continue
            sl=(-(gp-th)*dist(p,q)+S+D+2*h)-logl(g)
            minslack=min(minslack,sl)
            if sl<-1e-9 and g>1e-13*np.abs(G).max(): bad+=1
print("operators used:",used,"with V nonempty:",usedV)
print("Lemma 2Z: %d pairs, %d violations, min slack (exponent of lambda) %.3f"%(tot,bad,minslack))
# Lemma 3Z
bad=0;tot=0
for trial in range(4000):
    n=int(rng.integers(2,12)); pts=[]; p=(0,0); S=set([p])
    while len(S)<n:
        q=list(S)[rng.integers(len(S))]; d=((1,0),(-1,0),(0,1),(0,-1))[rng.integers(4)]; S.add((q[0]+d[0],q[1]+d[1]))
    pts=sorted(S); lam=10.0**rng.uniform(.5,4); Cv=1.0;e0=2.0
    diag={p:lam*rng.uniform(-1,1)*10.0**(-rng.integers(0,6)) for p in pts}
    H,idx=lattice_op(pts,diag); k=int(rng.integers(1,n+1)); Vs=sorted(rng.choice(n,k,replace=False)); R=[i for i in range(n) if i not in Vs]
    Del=H-np.diag(np.diag(H))
    HR=H[np.ix_(R,R)]
    if len(R): 
        GR=np.linalg.inv(HR); g=max(1,np.linalg.norm(GR,2)); Sm=H[np.ix_(Vs,Vs)]-Del[np.ix_(Vs,R)]@GR@Del[np.ix_(R,Vs)]; dR=np.linalg.det(HR)
    else: g=1; Sm=H; dR=1
    G=np.linalg.inv(H); ng=np.linalg.norm(G,2); phi=np.linalg.det(Sm); s0=lam*(Cv+e0)+4+16*g; tot+=1
    if abs(np.linalg.det(H)-dR*phi)>1e-6*(abs(dR*phi)+1e-9*np.prod(np.linalg.norm(H,axis=0))): bad+=1
    if np.linalg.norm(Sm,2)>s0*(1+1e-9): bad+=1
    if abs(phi)<ng**(-k)*(1-1e-6): bad+=1
    if ng>=50*g*g and abs(phi)>50*g*g*k*s0**(k-1)/ng*(1+1e-6): bad+=1
print("Lemma 3Z: %d matrices, %d violations"%(tot,bad))
