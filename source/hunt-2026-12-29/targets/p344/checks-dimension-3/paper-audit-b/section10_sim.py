# Simulation of Section 10 with free parameters b (for b_alpha), e1 (alpha^-eps1), e2 (alpha^-eps2), m0 (alpha^-C10).
# Checks: (10.4), Lemma 10.1, F^{st,iota,r}=F^{st,iota,I}+F^{ch,iota,r} and monotonicity, number of blocks,
# side events (halving, number of proper ones), decomposition (10.6) for every r, mass of Ti.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
INF=99
def labels(kind,n):
    L1=np.array([[1.0,0.1],[0.2,1.0],[-0.9,0.3]])   # minors {1,2},{2,3} not small
    if kind=='lattice': 
        m=int(np.sqrt(n)); th=np.array([(a,c) for a in range(m) for c in range(m)],float)/m
    elif kind=='cantor':
        th=np.zeros((n,2)); 
        for k in range(1,9): th+=rng.choice([0,1],p=[.8,.2],size=(n,2))*2.0**-k
        th=np.unique(th,axis=0)
    elif kind=='line':
        d=np.array([np.cos(.7),np.sin(.7)]); th=np.outer(np.arange(n)/n,d)*0.7
    elif kind=='mixed':
        th=np.vstack([rng.random((n//2,2)), 0.3+rng.random((n//4,2))*2.0**-5, np.outer(rng.random(n//4),[1,.15])*0.8])
    g=th@L1.T*0.3+0.01
    w=rng.pareto(1.0,size=len(g))+0.05
    if kind=='lattice': w[:]=1
    return g,w/w.sum()
def dirs(j,kap,num=24):
    out=[np.eye(3)[j]]
    while len(out)<num:
        v=rng.normal(size=3); v*=kap*rng.random()**(1/3)/np.linalg.norm(v); out.append(np.eye(3)[j]+v)
    return out
def maxslab(p,w,r):
    o=np.argsort(p); q=p[o]; c=np.concatenate([[0],np.cumsum(w[o])])
    hi=np.searchsorted(q,q+2*r,side='right'); lo=np.arange(len(q))
    m=c[hi]-c[lo]; k=int(np.argmax(m)); return m[k],o[k:hi[k]]
def run(kind,n,ls,b,e1,e2,m0,l0,kap=0.03):
    g,w=labels(kind,n); N=len(w)
    S=list(range(-ls,1))          # exponents of r: 2^k
    rij={}
    for i in (0,2):
        for j in range(3):
            if j==i: continue
            D=dirs(j,kap); P=[g@d for d in D]
            R=np.full(N,INF); alive=np.ones(N,bool); nsl=0
            for k in S:
                if k>l0: break
                r=2.0**k
                while alive.any():
                    idx=np.where(alive)[0]
                    best=max(((maxslab(p[idx],w[idx],r),q) for q,p in enumerate(P)),key=lambda t:t[0][0])
                    (m,sel),q=best
                    if m<b: break
                    R[idx[sel]]=k; alive[idx[sel]]=False; nsl+=1
                # (10.4) at this scale
                idx=np.where(R>k)[0]
                for k2 in S:
                    if k2>k or len(idx)==0: continue
                    assert max(maxslab(p[idx],w[idx],2.0**k2)[0] for p in P)<b
            assert nsl<=1/b+1e-9
            rij[i,j]=R
    rep=[]
    cube=lambda k: np.floor(g/2.0**k).astype(int)
    # blocks of the first kind
    low=[k for k in S if k<=l0]
    def Ch1(i,a,c):
        J=[j for j in range(3) if j!=i]; return ((rij[i,J[0]]>a)&(rij[i,J[0]]<=c))|((rij[i,J[1]]>a)&(rij[i,J[1]]<=c))
    blocks=[]; a=low[0]
    while a<=l0:
        c=a
        while c+1<=l0 and all(w[Ch1(i,a,c+1)].sum()<=e1 for i in (0,2)): c+=1
        blocks.append((a,c)); a=c+1
    assert len(blocks)<=8/e1+1
    for i in (0,2):
        j,k_=[q for q in range(3) if q!=i]; A,B=rij[i,j],rij[i,k_]
        cover=np.zeros(N,int)
        for (a,c) in blocks:
            Ch=Ch1(i,a,c); cover+=Ch
            pr=[None]*3
            for r in range(a,c+1):
                st1=A>r; st2=(A<=r)&(B>r)
                I1=A>c; I2=(A<=a)&(B>c)
                f1=Ch&(A>r)&(A<=c); f2a=Ch&(A<=r); f2b=Ch&(np.maximum(A,B)<=r)
                assert (st1==(I1|f1)).all() and not (I1&f1).any()
                assert (st2==(I2|(f2a&~f2b))).all() and not (I2&(f2a&~f2b)).any() and (f2b<=f2a).all()
                cur=[f1,f2a,f2b]
                if pr[0] is not None:
                    assert (cur[0]<=pr[0]).all() and (pr[1]<=cur[1]).all() and (pr[2]<=cur[2]).all()
                pr=cur
        assert cover.max()<=2
    # doubly heavy
    dh={}
    for i in (0,2):
        j,k_=[q for q in range(3) if q!=i]
        for r in S: dh[i,r]=(np.maximum(rij[i,j],rij[i,k_])<=r) if r<=l0 else np.ones(N,bool)
        ncub=[len(np.unique(cube(r)[dh[i,r]],axis=0)) for r in S if r<=l0]
        rep.append(max(ncub)*b*b)
    # selected children, M_r, side events
    def key(k): 
        c=cube(k); return [tuple(t) for t in c]
    keys={r:key(r) for r in S}
    side={}; M={}; ch={}
    for i in (0,2):
        for r in S:
            d={}
            for t in np.where(dh[i,r])[0]: d[keys[r][t]]=d.get(keys[r][t],0)+w[t]
            M[i,r]=np.array([d.get(keys[r][t],0) if dh[i,r][t] else np.nan for t in range(N)])
        for r in S[1:]:
            best={}
            d={}
            for t in np.where(dh[i,r-1])[0]:
                d.setdefault(keys[r][t],{}); q=keys[r-1][t]; d[keys[r][t]][q]=d[keys[r][t]].get(q,0)+w[t]
            for Q,v in d.items(): best[Q]=max(v.items(),key=lambda u:u[1])[0]
            for t in range(N):                      # cubes without mass of dh(r/2): fix the first subcube
                if keys[r][t] not in best: best[keys[r][t]]=tuple(2*q for q in keys[r][t])
            ch[i,r]=best
            se=np.array([dh[i,r-1][t] and keys[r-1][t]!=best[keys[r][t]] for t in range(N)])
            side[i,r]=se
            if se.any(): assert (M[i,r-1][se]<=0.5*M[i,r][se]+1e-12).all()
    proper={(i,r):side[i,r]&(np.nan_to_num(M[i,r-1])>=m0) for i in (0,2) for r in S[1:]}
    for i in (0,2):
        cnt=sum(proper[i,r].astype(int) for r in S[1:]); assert cnt.max()<=np.log2(1/m0)+1
    def Ps(i,a,c): 
        z=np.zeros(N,bool)
        for r in range(a+1,c+1): z|=proper[i,r]
        return z
    def Ch2(i,a,c):
        j,k_=[q for q in range(3) if q!=i]; m=np.maximum(rij[i,j],rij[i,k_])
        return (m>a)&(m<=c) if c<=l0 else np.zeros(N,bool)
    bl2=[]; a=S[0]
    while a<=S[-1]:
        c=a
        while c+1<=S[-1] and (c+1<=l0)==(a<=l0) and all(w[Ps(i,a,c+1)].sum()<=e2 and w[Ch2(i,a,c+1)].sum()<=e2 for i in (0,2)): c+=1
        bl2.append((a,c)); a=c+1
    bound=2*(np.log2(1/m0)+1)/e2+2/e2+2
    assert len(bl2)<=bound
    timax=0
    for i in (0,2):
        j,k_=[q for q in range(3) if q!=i]; A,B=rij[i,j],rij[i,k_]
        for (a,c) in bl2:
            # Q -> Q0
            def desc(Q):
                for r in range(c,a,-1): Q=ch[i,r].get(Q) or tuple(2*q for q in Q)
                return Q
            Qs=set(keys[c]); D0={Q:desc(Q) for Q in Qs}
            assert len(set(D0.values()))==len(Qs)
            inmain=np.array([dh[i,a][t] and keys[a][t]==D0[keys[c][t]] for t in range(N)])
            rest=dh[i,a]&~inmain
            psb=Ps(i,a,c); ti=dh[i,a]&(np.nan_to_num(M[i,a],nan=9)<m0)
            assert ((rest&~psb)<=ti).all()
            ncub=len(np.unique(cube(a)[dh[i,a]],axis=0)) if dh[i,a].any() else 0
            assert w[ti].sum()<=ncub*m0+1e-12; timax=max(timax,w[ti].sum())
            for r in range(a,c+1):
                chr_=Ch2(i,a,c)&(np.maximum(A,B)<=r)
                st1=(A>r) if r<=l0 else np.zeros(N,bool); st2=((A<=r)&(B>r)) if r<=l0 else np.zeros(N,bool)
                tot=inmain.astype(int)+rest+chr_+st1+st2
                assert (tot==1).all(),(i,a,c,r)
    print(f"{kind:8s} N={N} s/8=2^-{ls} b={b} e1={e1} e2={e2} m0={m0}: blocks 1st kind {len(blocks)} (<= {8/e1+1:.0f}), 2nd kind {len(bl2)} (<= {bound:.0f}); max_r #cubes(dh)*b^2 = {max(rep):.3f}; largest mass of Ti {timax:.4f}; doubly heavy mass at r0: {w[dh[0,l0]].sum():.2f},{w[dh[2,l0]].sum():.2f}")
for kind,n in [('lattice',900),('cantor',1200),('line',500),('mixed',1200)]:
    for b,e1,e2,m0 in [(0.1,0.1,0.1,1e-3),(0.03,0.05,0.05,1e-4),(0.3,0.2,0.02,1e-2)]:
        run(kind,n,9,b,e1,e2,m0,-3)
