import numpy as np, time
from lemma4_num import eig,minG,minf
rng=np.random.default_rng(7)
n=1000
for W in [0.05,0.3,1,2,4,8]:
    t=time.time(); G=[];gap=[]
    for s in range(3):
        V=rng.uniform(0,W,n); E,U=eig(V); g,q=minG(U); G.append(g); gap.append(np.diff(E).min())
    print('n=1000 W=%g: min over all quadruples of max_y|gradient| = %s ; min gap = %s (%.0fs)'%(W,['%.2e'%x for x in G],['%.1e'%x for x in gap],time.time()-t),flush=True)
print('lower tail of min|l.E|, |l|=4, m=3,4')
for n,S in [(100,20000),(200,6000),(400,1500)]:
    for W in [0.05,1,4]:
        t=time.time(); F=[]
        for s in range(S):
            V=rng.uniform(0,W,n); E=np.linalg.eigvalsh(np.diag(V)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)) if n<=100 else eig(V)[0]
            F.append(minf(E)[0])
        F=np.sort(F); qs=[0.01,0.03,0.1,0.3]
        x=[F[int(q*S)] for q in qs]
        print('n=%d W=%g: quantiles '%(n,W)+', '.join('P(min<=%.2e)=%.2f'%(a,q) for a,q in zip(x,qs))+' ; q/(n^4 eta/(W+4)) = '+', '.join('%.3f'%(q*(W+4)/(n**4*a)) for a,q in zip(x,qs))+' (%.0fs)'%(time.time()-t),flush=True)
