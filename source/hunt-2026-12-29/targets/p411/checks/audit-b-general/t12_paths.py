# check: M_j(u;w)=sum over closed paths; M_j''(0) = - sum_m K_{j,m} int u'^2 u^{m-2}, K_{j,m} = sum_paths (1/2) sum_{i,k}(s_i-s_k)^2
import numpy as np, itertools
rng=np.random.default_rng(5)
K=2; c={k:complex(rng.normal(),rng.normal())/k for k in range(1,K+1)}
N=64; x=np.arange(N)/N
u=lambda x: sum(2*(ck*np.exp(2j*np.pi*k*x)).real for k,ck in c.items())
up=lambda x: sum(2*(2j*np.pi*k*ck*np.exp(2j*np.pi*k*x)).real for k,ck in c.items())
def paths(j):
    for st in itertools.product((-1,0,1),repeat=j):
        if sum(st)==0: yield st
def Kjm(j):
    out={}; cnt={}
    for st in paths(j):
        s=0; h=[]
        for a in st:
            if a==0: h.append(s)
            s+=a
        m=len(h); h=np.array(h,float)
        cnt[m]=cnt.get(m,0)+1
        out[m]=out.get(m,0)+(m*np.sum(h**2)-np.sum(h)**2 if m else 0)
    return cnt,out
def M(j,om):
    S=j//2+1; n=np.arange(-S,S+1); tot=0
    for x0 in x:
        h=np.diag(u(x0+n*om)).astype(np.longdouble)+np.diag(np.ones(2*S),1)+np.diag(np.ones(2*S),-1)
        w=np.zeros(2*S+1,dtype=np.longdouble); w[S]=1
        for _ in range(j): w=h@w
        tot+=w[S]
    return tot/N
e=2e-3
for j in range(3,9):
    cnt,Kj=Kjm(j)
    m0=sum(cnt[m]*np.mean(u(x)**m) for m in cnt)
    m2=-sum(Kj[m]*np.mean(up(x)**2*u(x)**(m-2)) for m in Kj if m>=2)
    d2=2*(16*(M(j,e)-M(j,0))-(M(j,2*e)-M(j,0)))/(12*e**2)
    print(j,'order0 %.10g %.10g'%(M(j,0),m0),' second derivative %.8g %.8g'%(d2,m2),' K:',{m:int(Kj[m]) for m in sorted(Kj)})
