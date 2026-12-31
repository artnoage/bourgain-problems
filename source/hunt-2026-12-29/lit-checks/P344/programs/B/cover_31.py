# Lemma 3.1 in models (phi=|xi|^2/2, so velocity = centre): labels = hyperplanes, one per terminal cube; count labels M(v), greedy cover at the cubes' own width.
import numpy as np, math, sys
rng=np.random.default_rng(5)
def run(d,k,model):
    n=2**k; g=(np.arange(n)+.5)/n-.5
    C=np.stack(np.meshgrid(*[g]*d,indexing='ij'),-1).reshape(-1,d); s=1/n; C1=1+math.sqrt(d)
    if model=='parallel':                      # hyperplanes x_1=const, one per column
        lab=((C[:,0]+.5)*n).astype(int); N=np.zeros((n,d)); N[:,0]=1; b=g.copy()
    elif model=='random':                      # M random hyperplanes; keep only cubes covered by one of them
        m=n; N=rng.normal(size=(m,d)); N/=np.linalg.norm(N,axis=1)[:,None]; b=rng.uniform(-.4,.4,m)
    elif model=='pencil':                      # hyperplanes through a common point (many labels in the cube at the centre)
        m=n; N=rng.normal(size=(m,d)); N/=np.linalg.norm(N,axis=1)[:,None]; b=np.zeros(m)
    elif model=='two directions':
        m=n; N=np.zeros((m,d)); N[:m//2,0]=1; N[m//2:,1]=1; b=np.concatenate([g[::2],g[::2]])
    if model!='parallel':
        D=np.abs(C@N.T-b)                      # cubes x labels
        ok=D<=C1*s; keep=ok.any(1); C=C[keep]; ok=ok[keep]
        pr=rng.random(ok.shape)*ok; lab=pr.argmax(1)     # random admissible label
        for i in range(len(C)): assert ok[i,lab[i]]
    M=len(np.unique(lab)); used=np.unique(lab); worst=0; rec=[]
    ids={}
    for j in range(0,k+1):
        q=2.0**-j; idx=np.floor((C+.5)/q).astype(int); key=np.ravel_multi_index(idx.T,(2**j,)*d)
        uk,inv=np.unique(key,return_inverse=True)
        pairs=np.unique(inv.astype(np.int64)*10**7+lab); Mv=np.bincount((pairs//10**7).astype(int),minlength=len(uk))
        cv=(np.stack(np.unravel_index(uk,(2**j,)*d),-1)+.5)*q-.5
        for v in range(len(uk)): ids.setdefault(j,[]).append((cv[v],Mv[v]))
    # contains all labels below: check L_v superset
    for m0 in [2**e for e in range(0,int(math.log2(M))+1)]:
        vs=[(c,2.0**-j) for j in ids for (c,mv) in ids[j] if mv>=m0]
        if not vs: continue
        P=np.array([c for c,_ in vs]); w=np.array([x for _,x in vs])
        if len(P)>6000: sel=rng.choice(len(P),6000,replace=False); P=P[sel]; w=w[sel]
        cov=np.abs(P@N[used].T-b[used])<=C1*w[:,None]
        minL=cov.sum(1).min()
        left=np.ones(len(P),bool); cnt=0
        while left.any():
            h=cov[left].sum(0).argmax(); left&=~cov[:,h]; cnt+=1
        bound=M/m0*math.log(2*M/m0); worst=max(worst,cnt/bound); rec.append((m0,len(vs),cnt,round(bound,1),int(minL)))
        assert minL>=m0, 'a cube has fewer covering labels than M(v)'
    print(f'd={d} k={k} {model}: M={M}, max (greedy cover)/((M/m)log(2M/m)) = {worst:.2f};  (m, #cubes, greedy, bound, min |L_v|):',rec[:3],'...',rec[-2:])
for d,k in((2,6),(2,7),(3,4)):
    for mod in('parallel','random','pencil','two directions'): run(d,k,mod)
