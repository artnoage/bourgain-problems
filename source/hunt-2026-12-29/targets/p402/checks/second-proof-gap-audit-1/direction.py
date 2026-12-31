# Monte Carlo for the direction lemma (Lemma 4.3) - "evidence", not proof.
# Schottky groups given by letters z -> q - c/(z-p); discs |z-p|<=r, |z-q|<=r with r^2=|c|.
# random reduced words of a fixed length with (approximate) Patterson-Sullivan weights through a Markov chain with weights |g'|^delta at the disc centres
import numpy as np, math, sys
rng=np.random.default_rng(7)
def group(name):
    if name=='right-angle':       # all generators have p,q on the real line and turn it by a right angle
        cen=[(-5.,-3.),(-1.,1.),(3.,5.)]; c=[0.6j]*3
    elif name=='real':
        cen=[(-5.,-3.),(-1.,1.),(3.,5.)]; c=[0.6]*3
    elif name=='mixed':           # two real letters, one right-angle letter
        cen=[(-5.,-3.),(-1.,1.),(3.,5.)]; c=[0.6,0.6,0.6j]
    elif name=='two circles':     # letters on R (real), letters on iR (mapping iR to iR), one letter from iR to R
        cen=[(-5.,-2.),(2.,5.),(-5j,-2j),(2j,5j),(8.,8j)]; c=[0.9,0.9,-0.9,-0.9,0.9]
    elif name=='loxodromic':
        cen=[(-5.,-3.),(-1.,1.),(3.,5.)]; c=[0.6*np.exp(0.7j),0.6*np.exp(1.9j),0.6*np.exp(2.6j)]
    P=[];Q=[];C=[];inv=[]
    m=len(cen)
    for k,(p,q) in enumerate(cen):
        P+= [p]; Q+=[q]; C+=[c[k]]; inv+=[k+m]
    for k,(p,q) in enumerate(cen):
        P+= [q]; Q+=[p]; C+=[c[k]]; inv+=[k]
    return np.array(P,complex),np.array(Q,complex),np.array(C,complex),np.array(inv)
def delta_of(P,Q,C,inv):
    n=len(P)
    def rad(s):
        M=np.zeros((n,n))
        for i in range(n):
            for j in range(n):
                if inv[i]!=j: M[i,j]=abs(C[i]/(Q[j]-P[i])**2)**s
        return max(abs(np.linalg.eigvals(M)))
    lo,hi=0.,2.
    for _ in range(60):
        mid=(lo+hi)/2
        if rad(mid)>1: lo=mid
        else: hi=mid
    return lo
def sample(P,Q,C,inv,s,L,N):
    n=len(P)
    M=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            if inv[i]!=j: M[i,j]=abs(C[i]/(Q[j]-P[i])**2)**s
    w,V=np.linalg.eig(M); h=np.abs(np.real(V[:,np.argmax(np.real(w))]))
    T=M*h[None,:]/ (M@h)[:,None]
    pi=np.ones(n)/n
    for _ in range(500): pi=pi@T
    cum=np.cumsum(T,axis=1)
    W=np.zeros((N,L),int); W[:,0]=rng.choice(n,N,p=pi/pi.sum())
    for k in range(1,L):
        u=rng.random(N); W[:,k]=(u[:,None]>cum[W[:,k-1]]).sum(1).clip(0,n-1)
    return W
def point(P,Q,C,W):   # limit points approximated by words of length L applied to the centre of the last disc
    z=Q[W[:,-1]].copy()
    for k in range(W.shape[1]-2,-1,-1):
        z=Q[W[:,k]]-C[W[:,k]]/(z-P[W[:,k]])
    return z
def angle_mod(a):      # distance of a to pi/2 mod pi
    x=np.mod(a-math.pi/2,math.pi); return np.minimum(x,math.pi-x)
N=250000
for name in ['real','right-angle','mixed','two circles','loxodromic']:
    P,Q,C,inv=group(name); s=delta_of(P,Q,C,inv)
    out=[]
    for n in [6,12]:
        W=sample(P,Q,C,inv,s,n+12,N)           # y = g z : first n letters = g, the other 12 letters = z
        z=point(P,Q,C,W[:,n:])
        # ztilde: independent word that may follow g: keep only those compatible
        W2=sample(P,Q,C,inv,s,12,N); ok=(inv[W[:,n-1]]!=W2[:,0])&(W2[:,0]!=W[:,n]); zt=point(P,Q,C,W2)
        X=point(P,Q,C,sample(P,Q,C,inv,s,12,N)); X1=point(P,Q,C,sample(P,Q,C,inv,s,12,N))
        th=np.angle(z-zt); a=z.copy(); b=zt.copy()
        for k in range(n-1,-1,-1):
            g=W[:,k]; th=th+np.angle(C[g])-np.angle((a-P[g]))-np.angle((b-P[g]))
            a=Q[g]-C[g]/(a-P[g]); b=Q[g]-C[g]/(b-P[g])
        y=a
        ok&=(np.abs(y-X)>0.3)&(np.abs(y-X1)>0.3)&(np.abs(X-X1)>1e-9)
        S=np.angle(X-X1)+th-np.angle(y-X)-np.angle(y-X1)
        D=angle_mod(S[ok])
        out.append((n,ok.sum(),[float((D<10.0**(-k)).mean()) for k in range(1,6)]))
    print(name,flush=True,*[],end="") if False else print(name,'delta=%.3f'%s)
    for o in out: print('   n=%d samples=%d  P(dist(S,pi/2)<10^-k), k=1..5:'%(o[0],o[1]),['%.2e'%v for v in o[2]])
