"""Lemma 4.1(i) of [P] with abstract phases: straight arcs, random stopping trees as phases, arbitrary B_k, K_2=2, eps=1/50 (smallest K_2, largest eps).
Prints sum_k sum_P m(W_P) l(P) / (C_0 sum Lambda|A|). The Lemma says: bounded by an absolute constant."""
import numpy as np, sys
from scipy.spatial import cKDTree
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
K2=2; eps=1/50; cs=eps/(2*K2); cD=1/(100*K2); th0=.01
def run(nA,LM,Lb,C0,mode,par):
    M=2**LM; s=(np.arange(M)+.5)/M; lb=2.0**-Lb; h1=4*lb; Lh=Lb-2; P=[]
    for a in range(nA):
        phi=np.pi*rng.random() if not par else 1e-3*rng.random(); x0=rng.random(2)*(.4 if not par else [.4,.02]); X=x0+s[:,None]*np.array([np.cos(phi),np.sin(phi)])
        # phases: stopping tree; cur = generation where the search for the next top interval begins
        cur=np.zeros(M,int); alive=np.ones(M,bool)
        for ph in range(C0-1):
            top=np.full(M,-1); st=np.full(M,-1); act=alive.copy()
            p1=rng.choice([1,.7,.4]); p2=rng.choice([.05,.2,.5])
            for g in range(0,Lh+1):                     # top interval of generation g?
                key=(s*2**g).astype(int); u=rng.random(2**g)[key]; new=act&(top<0)&(cur<=g)&(u<p1); top[new]=g
            for g in range(1,Lh+2):                     # stop S of generation g (> top), at the latest at Lh+1
                key=(s*2**g).astype(int); u=rng.random(2**g)[key]; new=(top>=0)&(st<0)&(g>top)&((u<p2)|(g==Lh+1)); st[new]=g
            ok=top>=0
            P.append((np.full(ok.sum(),a),np.flatnonzero(ok),X[ok],2.0**-top[ok],2.0**-st[ok],np.full(ok.sum(),phi),np.zeros(ok.sum(),bool)))
            cur=np.where(ok,st,99); alive=ok&(st<=Lh)
        P.append((np.full(M,a),np.arange(M),X,np.full(M,lb),np.zeros(M),np.full(M,phi),np.ones(M,bool)))
    A,S,X,T,D,Ph,La=[np.concatenate(z) for z in zip(*P)]; n=len(A); Rem=np.ones(n,bool); B=np.zeros(n,bool); tot=0; per=[]; lev=0; Lam=np.full(nA,1/nA)
    uX,inv=np.unique(np.c_[A,S],axis=0,return_inverse=True); inv=inv.ravel(); XX=np.zeros((len(uX),2)); XX[inv]=X
    def inf_max(Y,mask):
        out=np.full(len(Y),np.inf)
        for v in np.unique(D[mask]): out=np.minimum(out,np.maximum(cKDTree(X[mask&(D==v)]).query(Y)[0],v))
        return out
    def sup_T(Y,mask):
        out=np.zeros(len(Y))
        for v in np.unique(T[mask]): out=np.maximum(out,v-cKDTree(X[mask&(T==v)]).query(Y)[0])
        return out
    while Rem.any():
        lev+=1; Bk=B.copy(); Rk=Rem.copy()
        sf=lambda Y:np.minimum(inf_max(Y,Bk) if Bk.any() else np.inf,sup_T(Y,Rk))
        sk=sf(XX)[inv]; F=Rem&(T>=eps*sk)
        def sig(Y):
            g=[inf_max(Y,F&(A==a)) if (F&(A==a)).any() else np.full(len(Y),np.inf) for a in range(nA)]; DD=np.full(len(Y),np.inf); ph=[Ph[A==a][0] for a in range(nA)]
            for a in range(nA):
                for b in range(a):
                    t=abs(ph[a]-ph[b]); t=min(t,np.pi-t)
                    if t>=th0: DD=np.minimum(DD,np.maximum(g[a],g[b]))
            return np.minimum(cs*sf(Y),cD*DD)
        used=np.unique(inv[F]); s0=sig(XX[used]); shift=rng.random(2); l=np.zeros(len(used)); cell=np.zeros((len(used),2)); done=np.zeros(len(used),bool); r=np.ceil(np.log2(s0))
        for q in range(4):
            L=2.0**(r-q); c=np.floor((XX[used]-shift)/L[:,None]); m=~done; v=sig((c[m]+.5)*L[m,None]+shift); ok=L[m]*(1+.0036)<=v; i=np.flatnonzero(m)[ok]; l[i]=L[i]; cell[i]=c[i]; done[i]=True
        assert done.all(); assert ((s0>=l)&(s0<=3*l)).all()
        lp=np.zeros(len(uX)); lp[used]=l; ce=np.zeros((len(uX),2)); ce[used]=cell; fi=np.flatnonzero(F); L=lp[inv[fi]]; act=D[fi]<=L; fi=fi[act]; L=L[act]
        Ilen=np.where(La[fi],lb/4,K2*L); Iid=np.floor((S[fi]+.5)/M/Ilen)   # pieces: length lb/4*..., here one fixed subdivision; K_2 l <= |I| < 2K_2 l
        key=np.c_[ce[inv[fi]],np.log2(L),A[fi],Iid,La[fi]]; uq,ix=np.unique(key,axis=0,return_index=True); val=(Lam[A[fi]]*L)[ix].sum(); per.append(round(float(val),2)); tot+=val
        b=F&(rng.random(n)<[0,1,.5,.01][rng.integers(4)]) if mode=='r' else (F if mode=='f' else np.zeros(n,bool)); B|=b; Rem&=~F
    return tot/C0,lev,per
for nA,LM,Lb,C0,mode,par in [(3,15,5,2,'f',0),(3,15,5,3,'r',0),(4,15,6,3,'f',0),(4,15,6,3,'r',0),(4,15,6,3,'e',0),(4,15,6,4,'r',1),(4,15,6,4,'f',1),(3,16,7,4,'r',0),(3,16,7,4,'f',1)]:
    t,l,p=run(nA,LM,Lb,C0,mode,par); print('arcs %d, mesh 2^-%d, l_b 2^-%d, C_0 %d, B: %s, %s: sum/C_0 = %.3f, levels %d, per level %s'%(nA,LM,Lb,C0,{'f':'all','r':'random','e':'empty'}[mode],'nearly parallel' if par else 'random directions',t,l,p),flush=True)
