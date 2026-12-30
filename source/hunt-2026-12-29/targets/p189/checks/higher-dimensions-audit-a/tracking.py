# Lemma 4(iv) and the identification e^{(n)}_{j(i)} = E_i^{U_n} in the procedure of Section 4 (D=2, 4 sites, double precision)
import numpy as np, sys, time
from multiprocessing import Pool
R=8; W=8.
pts=[(x,y) for x in range(-R,R+1) for y in range(-R,R+1)]; idx={p:i for i,p in enumerate(pts)}; n=len(pts); D=np.zeros((n,n))
for p in pts:
    for q in ((p[0]+1,p[1]),(p[0],p[1]+1)):
        if q in idx: D[idx[p],idx[q]]=D[idx[q],idx[p]]=1
Z=[idx[(-7,-7)],idx[(7,-7)],idx[(-7,7)],idx[(7,7)]]; dist=lambda a,b:max(abs(a[0]-b[0]),abs(a[1]-b[1]))
nb={z:[j for j in range(n) if D[z,j]] for z in Z}
def eig(keep,V):
    A=D[np.ix_(keep,keep)].copy(); A[np.arange(len(keep)),np.arange(len(keep))]=V[keep]; e,P=np.linalg.eigh(A); Q=np.zeros((n,len(keep))); Q[keep]=P; return e,Q
def run(args):
    seed,cnt=args; rng=np.random.default_rng(seed); out=[]
    for _ in range(cnt):
        V=rng.uniform(-W,W,n); E,P=eig(np.arange(n),V); c=[pts[a] for a in np.argmax(abs(P),axis=0)]
        I=[i for i in range(n) if all(dist(c[i],pts[z])>=5 for z in Z)]
        if len(I)<3: continue
        S=rng.choice(I,3,replace=False); k=rng.choice([-2,-1,1,2],3); U=list(Z); keep=np.array([i for i in range(n) if i not in U]); eZ,QZ=eig(keep,V)
        j0=[int(np.argmin(abs(eZ-E[i]))) for i in S]; gap=min(np.sort(abs(E-E[i]))[1] for i in S)     # gap of H_Lambda at the E_i
        ok=len(set(j0))==3; order=[]; err=0
        for step in range(len(Z)):
            keep=np.array([i for i in range(n) if i not in U]); e,Q=eig(keep,V); j=[int(np.argmin(abs(e-eZ[a]))) for a in j0]
            for a,i in enumerate(S):
                ov=abs(Q[:,j[a]]@P[:,i]); ok&=ov>.7; err=max(err,abs(e[j[a]]-E[i]))
            b=np.array([[Q[nb[z],a].sum() for a in j] for z in U]); s=(abs(k)*b**2).max(1); z=U[int(np.argmax(s))]; order.append(z); U.remove(z)
        out.append((ok,gap,err))
    return out
if __name__=='__main__':
    with Pool(8) as P: M=np.array([x for o in P.map(run,[(s,150) for s in range(16)]) for x in o])
    print('runs',len(M),' identification e_j^{(n)} = E_i^{U_n} correct in all 4 steps: %.4f'%M[:,0].mean())
    for g in (0,1e-3,1e-2,3e-2):
        K=M[M[:,1]>=g]; print('  gap of H_Lambda at E_i, i in S >= %.0e : n=%d  failures %d   median |E_i^U-E_i| %.1e  max %.1e'%(g,len(K),int((1-K[:,0]).sum()),np.median(K[:,2]),K[:,2].max()))
