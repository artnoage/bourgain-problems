# Monte Carlo of the procedure of Section 4 in D=2.  Small box, Z = 3 sites.
# Test 1: the law of V_{z_n} given the past is rho (uniform): KS of V_{z_n}, pair correlations of (V_{z_1},V_{z_2},V_{z_3}), and KS conditional on features of the past.
# Test 2 (negative control): a choice of the site that looks at V_z.
import numpy as np, math, sys, time
from multiprocessing import Pool
from scipy import stats
R=5; W=6.
pts=[(x,y) for x in range(-R,R+1) for y in range(-R,R+1)]; idx={p:i for i,p in enumerate(pts)}; n=len(pts)
D=np.zeros((n,n))
for p in pts:
    for q in ((p[0]+1,p[1]),(p[0],p[1]+1)):
        if q in idx: D[idx[p],idx[q]]=D[idx[q],idx[p]]=1
Z=[(-3,0),(3,1),(0,4)]; Zi=[idx[z] for z in Z]; nbs={i:[j for j in range(n) if D[i,j]] for i in Zi}
dist=lambda a,b:max(abs(a[0]-b[0]),abs(a[1]-b[1]))
def eig(keep,V):
    keep=np.array(keep); A=D[np.ix_(keep,keep)].copy(); A[np.arange(len(keep)),np.arange(len(keep))]=V[keep]; e,P=np.linalg.eigh(A); Q=np.zeros((n,len(keep))); Q[keep]=P; return e,Q
def run(args):
    seed,cheat,cnt=args; rng=np.random.default_rng(seed); out=[]
    for _ in range(cnt):
        V=rng.uniform(-W,W,n); jj=np.sort(rng.choice(n-3,3,replace=False)); kk=np.array([1,-2,1])
        U=list(Zi); e0=None; rec=[]; order=[]
        for step in range(3):
            keep=[i for i in range(n) if i not in U]; e,Q=eig(keep,V)
            if e0 is None: e0=e[jj]
            j=[int(np.argmin(abs(e-x))) for x in e0]
            b=np.array([[Q[nbs[z],a].sum() for a in j] for z in U])            # beta_j^{(n)}(z)
            score=(abs(kk)*b**2).max(1)
            if cheat:                                                          # choice that looks at V_z: size of the eigenfunction itself, |k_j| beta^2/(tau_j-V_z)^2 with tau from the ball of radius 1
                sc=[]
                for a,z in enumerate(U):
                    ball=[i for i in range(n) if i!=z and dist(pts[i],pts[z])<=1 and i not in U]; eb,Qb=eig(ball,V); g=Qb[nbs[z]].sum(0)
                    sc.append(max(abs(kk[c])*b[a,c]**2/(e[j[c]]+(g**2/(eb-e[j[c]])).sum()-V[z])**2 for c in range(3)))
                score=np.array(sc)
            a=int(np.argmax(score)); z=U[a]; rec+=[V[z],math.log(score[a]+1e-300)]; order.append(Zi.index(z)); U.remove(z)
        out.append(rec+order)
    return np.array(out)
if __name__=='__main__':
    with Pool(8) as P:
        for cheat in (0,1):
            t=time.time(); M=np.concatenate(P.map(run,[(1000*cheat+s,cheat,1500) for s in range(16)])); print('cheating choice' if cheat else 'procedure of the text',len(M),'runs [%.0fs]'%(time.time()-t))
            v=M[:,[0,2,4]]; L=M[:,[1,3,5]]; o=M[:,6:]
            for a in range(3): print('   V_{z_%d}: KS p-value against uniform %.3f'%(a+1,stats.kstest(v[:,a]/W,'uniform',args=(-1,2)).pvalue))
            for a,b in ((0,1),(0,2),(1,2)): print('   Spearman(V_{z_%d},V_{z_%d}) p=%.3f   Spearman(|V|,|V|) p=%.3f'%(a+1,b+1,stats.spearmanr(v[:,a],v[:,b]).pvalue,stats.spearmanr(abs(v[:,a]),abs(v[:,b])).pvalue))
            # conditional laws: past feature = log b_n, identity of z_n, V_{z_{n-1}}
            for a in range(3):
                q=np.quantile(L[:,a],[1/3,2/3]); ps=[stats.kstest(v[s,a]/W,'uniform',args=(-1,2)).pvalue for s in (L[:,a]<q[0],(L[:,a]>=q[0])&(L[:,a]<q[1]),L[:,a]>=q[1])]
                pz=[stats.kstest(v[o[:,a]==c,a]/W,'uniform',args=(-1,2)).pvalue for c in range(3)]
                print('   given terciles of log b_%d: p = %s ; given z_%d: p = %s'%(a+1,' '.join('%.3f'%x for x in ps),a+1,' '.join('%.3f'%x for x in pz)))
            # does the order really depend on the past? frequency table of z_2 given sign of V_{z_1} and z_1
            tab=np.array([[np.sum((o[:,0]==0)&(v[:,0]*s>0)&(o[:,1]==c)) for c in (1,2)] for s in (-1,1)]); print('   orders used:',sorted({tuple(int(y) for y in x) for x in o}),' z_2 given (z_1=first, sign V_{z_1}):',tab.tolist(),'chi2 p=%.3f'%stats.chi2_contingency(tab)[1])
