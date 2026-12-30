# Counting inequalities of Lemma 5 and Section 7 (own test): random active sets with parameters small enough to be cheap.
# (i)  sum_P |W_b-W_x| m_b <= 8 D n1 eta Y              (W=e^{-eta T},  eta D(R+2)<=log 2, e^eta-1<=2eta)
# (ii) sum_P (W_b^2-W_x^2) m_b <= 6 D n1 sum_y W_y(..)  (W=min(T+aR,N), aR=2D(R+2))
# (iii) sum_P g m_b <= 6 D n1 Psi, sum_P |d_tau g| m_b <= v eta 6 D n1 Psi   (F logistic, eta(D(R+2)+1)<=1)
import numpy as np, heapq, math, itertools
rng=np.random.default_rng(5)
def dist(act,z):
    sh=act.shape; T=np.full(sh,10**9); T[z]=0; h=[(0,z)]
    while h:
        d,x=heapq.heappop(h)
        if d>T[x]: continue
        for a in range(len(sh)):
            for s in (1,-1):
                y=list(x); y[a]+=s; y=tuple(y)
                if not(0<=y[a]<sh[a]): continue
                nd=d+int(act[y])
                if nd<T[y]: T[y]=nd; heapq.heappush(h,(nd,y))
    return T
worst=[0,0,0,0]; cnt=0
for trial in range(400):
    D=int(rng.integers(1,3)); n=60 if D==1 else 24; R=int(rng.integers(1,4)); sh=(n,)*D
    n1=(2*R+5)**D
    p=rng.choice([.3,.7,1.]); act=rng.random(sh)<p
    # active points only inside, so that m_b is complete
    I=np.indices(sh); inside=np.all((I>=R+2)&(I<n-R-2),axis=0); act&=inside
    z=tuple(int(k) for k in rng.integers(R+2,n-R-2,size=D)); T=dist(act,z)
    w=rng.random(sh)**rng.choice([1,8,60])               # q^2+p^2, also very concentrated
    m=np.zeros(sh)
    for v in itertools.product(range(-R-2,R+3),repeat=D):
        m+=np.roll(w,v,axis=tuple(range(D)))              # exact for inside points
    eta1=math.log(2)/(D*(R+2))*rng.uniform(.2,1); eta1=min(eta1,1.)
    eta3=1/(D*(R+2)+1)*rng.uniform(.2,1); aR=2*D*(R+2); N=aR+int(rng.integers(0,8))
    W1=np.exp(-eta1*T); W2=np.minimum(T+aR,N).astype(float)
    F=lambda s:1/(1+np.exp(-eta3*s)); dF=lambda s:eta3*F(s)*(1-F(s)); y0=rng.uniform(0,10); zt=T-y0; v=1.
    s1=s2=s3=s4=0.
    for a in range(D):
        for s in (1,-1):
            Tb=np.roll(T,-s,axis=a); mb=np.roll(m,-s,axis=a); ab=np.roll(act,-s,axis=a)
            ok=np.ones(sh,bool); idx=[slice(None)]*D; idx[a]=(-1 if s==1 else 0); ok[tuple(idx)]=False
            P=(Tb==T+1)&ok; assert np.all(ab[P])
            s1+=np.sum((np.abs(np.roll(W1,-s,axis=a)-W1)*mb)[P]); s2+=np.sum(((np.roll(W2,-s,axis=a)**2-W2**2)*mb)[P])
            s3+=np.sum(((F(np.roll(zt,-s,axis=a))-F(zt))*mb)[P]); s4+=np.sum((v*np.abs(dF(np.roll(zt,-s,axis=a))-dF(zt))*mb)[P])
    q=[s1/(8*D*n1*eta1*np.sum(W1*w)), s2/(6*D*n1*np.sum(W2*w)), s3/(6*D*n1*np.sum(dF(zt)*w)), s4/(v*eta3*6*D*n1*np.sum(dF(zt)*w))]
    worst=[max(a,b) for a,b in zip(worst,q)]; cnt+=1
print('trials',cnt,'largest quotients left/right (must be <=1):',['%.3f'%x for x in worst])
