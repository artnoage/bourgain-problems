"""check5: Section 4.
(a) Lemma 4.1: words, thin 1D spectrum, and the resulting gap of the 2D periodic operator at E (direct Bloch computation);
(b) five-colour bound of Lemma 4.3, Step 3: max_i ||1_{C_i}psi||^2 <= 247/248;
(c) Step 4 on an example: a point of the zero set of det(diag V-Z~) with all five colour values in a set with many gaps."""
import numpy as np, itertools
rng=np.random.default_rng(4)
# (a) E-A contains [1,3.9]; eps=.5; lambda_0=1/2
eps=.5; lam=np.linspace(.5,2,3001); T=[np.array([[lam*np.exp(j*eps),-np.ones_like(lam)],[np.ones_like(lam),np.zeros_like(lam)]]).transpose(2,0,1) for j in (0,1)]
def tr(word):
    M=np.repeat(np.eye(2)[None],len(lam),0)
    for j in word: M=T[j]@M
    return np.abs(np.trace(M,axis1=1,axis2=2))
words=[w for n in range(1,8) for w in itertools.product((0,1),repeat=n)]; trs=np.array([tr(w) for w in words])
best=trs.max(0); print("(a) min over lambda of max |tr word| (length<=7): %.3f (must be >2)"%best.min())
left=np.ones(len(lam),bool); chosen=[]
while left.any():
    k=np.argmax((np.minimum(trs,2.3)[:,left]>2.15).sum(1)); 
    if (trs[k][left]>2.15).sum()==0: break
    chosen.append(k); left&=~(trs[k]>2.15)
W=[words[k] for k in chosen]; print("    words used:",[''.join(map(str,w)) for w in W]," uncovered fraction %.4f"%left.mean())
for K in (2,3,4):
    p=np.array([j for w in W for _ in range(K) for j in w]); 
    if len(p)%2: p=np.concatenate([p,p])
    P=len(p); d=np.exp(-eps*p/2); S=np.zeros((P,P))
    for i in range(P-1): S[i,i+1]=S[i+1,i]=d[i]*d[i+1]
    S1=S.copy(); S1[0,-1]+=d[0]*d[-1]; S1[-1,0]+=d[0]*d[-1]; S2=S.copy(); S2[0,-1]-=d[0]*d[-1]; S2[-1,0]-=d[0]*d[-1]
    e1=np.linalg.eigvalsh(S1); e2=np.linalg.eigvalsh(S2); lo=np.minimum(e1,e2); hi=np.maximum(e1,e2)
    pos=hi>=.5; lo,hi=np.maximum(lo[pos],.5),hi[pos]; print("    K=%d period %d: |spec S_p in [1/2,2]| = %.2e"%(K,P,(hi-lo).sum()))
    al=np.linspace(0,.36,20001); ex=np.exp(al); dist=np.full(len(al),9.)
    for a,b in zip(lo,hi):
        dd=np.maximum(np.maximum(a*lo[:,None]-ex,ex-b*hi[:,None]),0).min(0); dist=np.minimum(dist,dd)
    i=np.argmax(dist); print("      best alpha=%.4f, distance of e^alpha from spec*spec = %.4f"%(al[i],dist[i]))
    if P<=60:
        al0=al[i]; pts=[(m,n) for m in range(P) for n in range(P) if (m-n)%2==0]; ix={q:k for k,q in enumerate(pts)}; g=9
        for t in range(4):
            th=rng.uniform(0,2*np.pi,2) if t else (0,0); H=np.zeros((len(pts),)*2,complex)
            for (m,n),k in ix.items():
                H[k,k]=-np.exp(al0+eps*p[m]+eps*p[n])
                for a in (1,-1):
                    for b in (1,-1):
                        mm,nn=m+a,n+b; ph=np.exp(1j*(th[0]*(mm//P)+th[1]*(nn//P))); H[k,ix[(mm%P,nn%P)]]+=ph
            g=min(g,np.abs(np.linalg.eigvalsh(H)).min())
        print("      2D periodic operator: dist(E,spec) over 4 Bloch momenta = %.4f (>0)"%g)
# (b)
def cluster(R):
    C=[(a,b) for a in range(-R,R+1) for b in range(-R,R+1) if not(abs(a)==R and abs(b)==R)]; ix={q:k for k,q in enumerate(C)}; n=len(C); A=np.zeros((n,n)); bd=np.zeros(n)
    for q,k in ix.items():
        for r in ((q[0]+1,q[1]),(q[0]-1,q[1]),(q[0],q[1]+1),(q[0],q[1]-1)):
            if r in ix: A[k,ix[r]]=1
            else: bd[k]=1
    col=np.array([(a+2*b)%5 for a,b in C]); return C,A,bd>0,col
mx=0;cnt=0
for R in (2,3,4):
    C,A,bd,col=cluster(R); n=len(C); nb=bd.sum()
    for t in range(1500):
        v=rng.uniform(-4,4,5) if t%3 else rng.choice([-4,4,0.],5); B=rng.normal(size=(nb,nb))*10**rng.uniform(-2,1.5); B=(B+B.T)/2
        M=np.diag(v[col])+A; M[np.ix_(bd,bd)]-=B; ev,U=np.linalg.eigh(M)
        ok=(np.abs(v[None]-ev[:,None]).max(1)<=4)
        if ok.any():
            q=np.stack([(U[col==i]**2).sum(0) for i in range(5)]); mx=max(mx,q[:,ok].max()); cnt+=ok.sum()
print("(b) max colour mass of a kernel vector: %.4f over %d kernels (bound 247/248=%.4f)"%(mx,cnt,247/248))
# (c) A = middle-gap set around v1 (density point), R=4, exterior: random fixed symmetric boundary matrix
def inA(x,v1,rel=.12):
    d=np.abs(x-v1)+1e-300; k=np.ceil(-np.log2(d)); fr=d*2.**k-1; return ~((fr>.3)&(fr<.3+rel))&~((fr>.7)&(fr<.7+rel))
C,A,bd,col=cluster(4); nb=bd.sum(); v1=-2.; found=0; tot=0; tries=[]
for t in range(200):
    B=rng.normal(size=(nb,nb)); B=(B+B.T)/2; M0=A.copy(); M0[np.ix_(bd,bd)]-=B; ev=np.linalg.eigvalsh(M0+v1*np.eye(len(C))); k=np.argmin(np.abs(ev))
    if abs(ev[k])>.2: continue
    tot+=1; vs=v1-ev[k]; r=2*abs(ev[k])+1e-3
    for u in range(4000):
        eta=np.append(rng.uniform(-r/4,r/4,4),0); s=-np.linalg.eigvalsh(M0+np.diag((vs+eta)[col]))[k]; X=vs+eta+s
        if inA(X,v1).all(): found+=1; tries.append(u+1); break
print("(c) zero set meets A^5: %d of %d examples, mean number of trials %.1f"%(found,tot,np.mean(tries)))
