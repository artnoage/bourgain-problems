# (1) min |sum k_i E_i| over 0<|k|_1<=m, |x_i|<=R/2, D=2, m=2,3,4 ; (2) joint smallness of alpha_k at the sites of Z against the product of the one-site probabilities
import numpy as np, math, sys, time
from multiprocessing import Pool
def lattice(R):
    pts=[(x,y) for x in range(-R,R+1) for y in range(-R,R+1)]; idx={p:i for i,p in enumerate(pts)}; n=len(pts); D=np.zeros((n,n))
    for p in pts:
        for q in ((p[0]+1,p[1]),(p[0],p[1]+1)):
            if q in idx: D[idx[p],idx[q]]=D[idx[q],idx[p]]=1
    return pts,idx,D
def law(rng,n,name,W):
    if name=='uniform': return rng.uniform(-W,W,n)
    if name=='cauchy': return W*np.tan(np.pi*(rng.random(n)-.5))
    return 2*W*((2*rng.integers(0,2,(n,45))*3.0**(-np.arange(1,46))).sum(1)-.5)
def mins(args):
    R,name,seed,W=args; rng=np.random.default_rng(seed); pts,idx,D=lattice(R); n=len(pts); V=law(rng,n,name,W); e,P=np.linalg.eigh(D+np.diag(V))
    c=[pts[a] for a in np.argmax(abs(P),axis=0)]; E=np.array([e[i] for i in range(n) if max(map(abs,c[i]))<=R//2]); q=len(E)
    # signed list a = +-E_i, index i ; sums of at most 4 signed terms, excluding combinations that cancel identically
    S1=np.concatenate([E,-E]); I1=np.concatenate([np.arange(q)]*2); sg=np.concatenate([np.ones(q),-np.ones(q)]).astype(int)
    m1=abs(E).min(); a,b=np.triu_indices(2*q); ok=~((I1[a]==I1[b])&(sg[a]!=sg[b])); a,b=a[ok],b[ok]; S2=S1[a]+S1[b]; m2=min(m1,abs(S2).min())
    # m=3: S2 + S1 ; nearest neighbours in the sorted list S2, exclude cancellation -> combination of order 1 (already counted)
    o=np.argsort(S2); s=S2[o]; m3=m2
    for t,i,g in zip(S1,I1,sg):
        k=np.searchsorted(s,-t); w=np.arange(max(0,k-12),min(len(s),k+12)); r=abs(s[w]+t); m3=min(m3,r.min()) if len(w) else m3
    # m=4: differences of pair sums: neighbours in the sorted list of S2 (S2 is symmetric under sign), identical multisets excluded
    A,B=a[o],b[o]; K=np.stack([np.minimum(A,B),np.maximum(A,B)],1); m4=m3
    for h in (1,2,3,4,5,6):
        d=s[h:]-s[:-h]; same=np.all(K[h:]==K[:-h],axis=1)
        # exclude combinations with total cancellation (k=0)
        near=np.where((d<1e-3)&~same)[0]
        for u in near:
            k=np.zeros(q)
            for v,sn in ((A[u+h],1),(B[u+h],1),(A[u],-1),(B[u],-1)): k[I1[v]]+=sn*sg[v]
            if k.any(): m4=min(m4,abs(k@E))
    return q,m2,m3,m4
def joint(args):
    seed,cnt,W=args; rng=np.random.default_rng(seed); R=6; pts,idx,D=lattice(R); n=len(pts); Z=[idx[(5,-5)],idx[(5,5)],idx[(-5,0)]]; out=[]
    while len(out)<cnt:
        V=rng.uniform(-W,W,n); e,P=np.linalg.eigh(D+np.diag(V)); c=np.argmax(abs(P),axis=0); mid=[i for i in range(n) if max(map(abs,pts[c[i]]))<=1]
        if len(mid)<2: continue
        i,j=rng.choice(mid,2,replace=False); f,g=P[Z,i]**2,P[Z,j]**2; out.append(abs(f-g)/np.maximum(f,g))
    return np.array(out)
if __name__=='__main__':
    with Pool(8) as P:
        for name in ('uniform','cauchy','cantor'):
            for R in (4,6,8,12):
                M=np.array(P.map(mins,[(R,name,s,3.) for s in range(48)])); q=M[:,0]; N=(2*R+1)**2
                print('%-7s R=%2d N=%4d N\'=%5.1f  median min|f_k|: m=2 %.1e m=3 %.1e m=4 %.1e ; median of log(1/min)/(m log N\'): %.2f %.2f %.2f ; smallest value found %.1e'%((name,R,N,q.mean())+tuple(np.median(M[:,a]) for a in (1,2,3))+tuple(np.median(np.log(1/M[:,a])/(a+1)/np.log(q)) for a in (1,2,3))+(M[:,1:].min(),)),flush=True)
        J=np.concatenate(P.map(joint,[(s,6000,3.) for s in range(8)]))
        for d in (.3,.2,.1,.05):
            B=J<=d; p=B.mean(0); print('joint smallness |alpha_k(z)|<=%.2f max phi^2, k=(1,-1), %d samples: one site %s ; pairs joint/product %s ; triple joint %.2e product %.2e'%(d,len(J),' '.join('%.4f'%x for x in p),' '.join('%.2f'%((B[:,a]&B[:,b]).mean()/(p[a]*p[b])) for a,b in ((0,1),(0,2),(1,2))),B.all(1).mean(),p.prod()))
