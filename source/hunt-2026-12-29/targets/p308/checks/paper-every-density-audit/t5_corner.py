# Lemma 9 - Lemma 11: number r(Theta) of small eigenvalues of  M = q^* (1+Theta Theta^*)^{-1} q   (= max dim of W in (4.1))
# before and after the cut of one front.  The proof gives r + r' <= K+3 (one front removed): r'-2-1 <= K - r.
import numpy as np
rng=np.random.default_rng(5)
def geo(K,ns):
    # sites near the corner: side1 (ns), front x_0..x_K, side2 (ns); new boundary: side1, a_0..a_{K-1}, side2
    old=[('s1',i) for i in range(ns)]+[('x',i) for i in range(K+1)]+[('s2',i) for i in range(ns)]
    new=[('s1',i) for i in range(ns)]+[('a',i) for i in range(K)]+[('s2',i) for i in range(ns)]
    return old,new
def adj(p,q,K):
    if p[0]=='x' and q[0]=='a': return q[1] in (p[1],p[1]-1)
    if q[0]=='x' and p[0]=='a': return p[1] in (q[1],q[1]-1)
    if {p,q}=={('s1',0),('x',0)} or {p,q}=={('s2',0),('x',K)}: return True
    if p[0]==q[0] and p[0] in('s1','s2') and abs(p[1]-q[1])==1: return True
    return False
def count(Th,front_index,tol):
    n=Th.shape[0]; k=len(front_index)-1; q=np.zeros((n,k))
    for i in range(k): q[front_index[i],i]+=1; q[front_index[i+1],i]+=1
    M=q.T@np.linalg.solve(np.eye(n)+Th@Th.conj().T,q); return int((np.linalg.eigvalsh((M+M.conj().T)/2)<tol).sum())
def cut(Th,K,ns,vf):
    old,new=geo(K,ns); fo=[i for i,p in enumerate(old) if p[0]=='x']
    A=np.array([[1.0 if adj(p,q,K) else 0 for q in [old[i] for i in fo]] for p in new])
    # Theta between new boundary (side sites) and front, and on the side sites
    pos={p:i for i,p in enumerate(old)}; n=len(new); T1=np.zeros((n,len(fo)),complex); T2=np.zeros((n,n),complex)
    for i,p in enumerate(new):
        if p in pos:
            T1[i]=Th[pos[p],fo]
            for j,q in enumerate(new):
                if q in pos: T2[i,j]=Th[pos[p],pos[q]]
    W=np.diag(vf)-Th[np.ix_(fo,fo)]; C=A-T1
    return T2+C@np.linalg.solve(W,C.T)
best={}
for K in (5,8,12,20):
    ns=3; old,new=geo(K,ns); n=len(old); fo=[i for i,p in enumerate(old) if p[0]=='x']; fn=[i for i,p in enumerate(new) if p[0]=='a']; fn=[fn[0]-1]+fn+[fn[-1]+1]
    mx=0; rec=None; q=np.zeros((n,K)); 
    for i in range(K): q[fo[i],i]=q[fo[i+1],i]=1
    for trial in range(4000 if K<20 else 1500):
        # Theta = huge on a random subspace, moderate/small on the rest
        mode=trial%4; R=10.0**rng.uniform(4,7)
        d=rng.integers(0,K+1)
        if mode==0: Vv=q@rng.normal(size=(K,d))
        elif mode==1: Vv=np.hstack([q[:,:d],np.eye(n)[:,[fo[0]-1,fo[-1]+1]]])
        elif mode==2: Vv=np.hstack([q@rng.normal(size=(K,d)),rng.normal(size=(n,rng.integers(0,3)))])
        else: Vv=np.hstack([q[:,rng.permutation(K)[:d]],np.eye(n)[:,rng.permutation(n)[:rng.integers(0,4)]]])
        Th=np.zeros((n,n),complex)
        if Vv.shape[1]:
            Qo,_=np.linalg.qr(Vv); Th=Th+Qo@np.diag(R*rng.choice([-1,1],Qo.shape[1]))@Qo.T
        B=rng.normal(size=(n,n))*10.0**rng.uniform(-6,0); Th=Th+(B+B.T)+1j*(B@B.T)*rng.random()
        Tp=cut(Th,K,ns,rng.uniform(-5,5,size=K+1)); tol=1e-4
        r,rp=count(Th,fo,tol),count(Tp,fn,tol)
        if r+rp>mx: mx=r+rp; rec=(r,rp,mode)
    print('K',K,'max of r+r\' found:',mx,'at',rec,' bound K+3 =',K+3,'; closed twice would need',(K-6)+(K-5))
# the example in the text: huge on pairs and on the two side neighbours, ~0 on the alternating vector
K,ns=20,3; old,new=geo(K,ns); n=len(old); fo=[i for i,p in enumerate(old) if p[0]=='x']; q=np.zeros((n,K+2))
for i in range(K): q[fo[i],i]=q[fo[i+1],i]=1
q[fo[0]-1,K]=1; q[fo[-1]+1,K+1]=1; Qo,_=np.linalg.qr(q); Th=(1e6*Qo@Qo.T).astype(complex)
Tp=cut(Th,K,ns,rng.uniform(-5,5,size=K+1)); fn=[i for i,p in enumerate(new) if p[0]=='a']; fn=[fn[0]-1]+fn+[fn[-1]+1]
print('example of the text: r=',count(Th,fo,1e-4),'of',K,'; after the cut r\'=',count(Tp,fn,1e-4),'of',K+1)
