# Lemma 6, Steps 1 and 2: blocks, (4.3), (4.4), unitarity of the local cosine basis, supports, "at most two blocks".
import numpy as np, math, sys
rng=np.random.default_rng(1)

def s_smooth(x):
    # odd C^infty transition from -1 to 1 on [-1,1]
    x=np.asarray(x,dtype=float)
    def g(y): 
        out=np.zeros_like(y); p=y>0; out[p]=np.exp(-1.0/y[p]); return out
    a=g((1+x)/2); b=g((1-x)/2)
    return (a-b)/(a+b)
def r(x): return np.sin(np.pi/4*(1+s_smooth(x)))

def omega(x,k): return 2*np.sqrt(np.maximum(x*(k-x)/k,0))
def tau(x,k): return math.sqrt(k)*np.arcsin(np.sqrt(np.clip(np.asarray(x,dtype=float)/k,0,1)))
def om_tau(t,k): return math.sqrt(k)*np.sin(2*np.asarray(t,dtype=float)/math.sqrt(k))

def blocks(k,q,a):
    N=(k-a)//q+1
    nu=np.arange(N); tn=tau(a+q*nu,k)
    T=math.pi/2*math.sqrt(k)
    good=[]
    for i in range(0,int(math.floor(T))):
        if i+1<=T and min(om_tau(i,k),om_tau(i+1,k))>=16*q: good.append(i)
    # consecutive?
    assert all(good[j+1]==good[j]+1 for j in range(len(good)-1))
    starts=[];isgood=[];iot=[]
    j=0
    gs=set(good)
    while j<N:
        i=int(math.floor(tn[j]))
        if i in gs:
            e=j
            while e<N and math.floor(tn[e])==i: e+=1
            starts.append(j);isgood.append(True);iot.append(i); j=e
        else:
            starts.append(j);isgood.append(False);iot.append(-1); j+=1
    starts.append(N)
    return N,np.array(starts),np.array(isgood),np.array(iot),good

def build(starts,isgood):
    R=len(isgood); m=np.diff(starts); N=starts[-1]
    eta=np.zeros(R+1,dtype=int) # eta[rho], rho=0..R (0 and R are the ends)
    for p in range(1,R):
        if isgood[p-1] and isgood[p]: eta[p]=min(m[p-1],m[p])//2
    def rr(x,e): 
        return r(x/e) if e>=1 else (x>0).astype(float)
    nu=np.arange(N)
    rows=[]; B=np.zeros((R,N))
    for p in range(R):
        k0=starts[p]-0.5;k1=starts[p+1]-0.5
        b=rr(nu-k0,eta[p])*rr(k1-nu,eta[p+1]); B[p]=b
        for l in range(m[p]):
            rows.append(math.sqrt(2/m[p])*b*np.cos(np.pi*(l+0.5)*(nu-k0)/m[p]))
    return np.array(rows),B,eta,m

if __name__=="__main__":
    # 1. random block sizes and random "good" flags
    worst=0
    for trial in range(300):
        R=rng.integers(1,12); m=rng.integers(1,40,size=R); starts=np.concatenate([[0],np.cumsum(m)])
        isgood=rng.random(R)<0.7
        U,B,eta,mm=build(starts,isgood)
        worst=max(worst,np.abs(U@U.T-np.eye(len(U))).max(),np.abs(U.T@U-np.eye(len(U))).max())
        assert ((np.abs(B)>0).sum(axis=0)<=2).all()
        assert ((np.abs(B)>0).sum(axis=1)<=2*mm).all()
    print("random block sizes: max |UU^T-1|, |U^TU-1| =",worst)
    # 2. blocks for real k,q,a : (4.3),(4.4)
    cnt=0; mx_first=0; worst18=0; minmid=10**9; ngood0=0; mxsp=0
    for trial in range(4000):
        k=int(np.exp(rng.uniform(0,np.log(2e6)))); q=int(np.exp(rng.uniform(0,np.log(max(2,2*math.sqrt(k)))))); a=int(rng.integers(0,q)); 
        if a>k: continue
        if (k-a)//q>200000: continue
        N,starts,isg,iot,good=blocks(k,q,a)
        m=np.diff(starts); cnt+=1
        T=math.pi/2*math.sqrt(k)
        if good:
            # every good iota must give a non-empty block
            gi=[p for p in range(len(isg)) if isg[p]]
            assert len(gi)==len(good)
            for p in gi:
                i=iot[p]; wi=min(om_tau(i,k),om_tau(i+1,k))
                assert wi/q-1-1e-9<=m[p]<=wi/q+3+1e-9
                minmid=min(minmid,m[p])
            assert m[gi[0]]<=21 and m[gi[-1]]<=21
            mx_first=max(mx_first,m[gi[0]],m[gi[-1]])
            i1,i2=good[0],good[-1]
            g=np.concatenate([np.linspace(0,i1,2000),np.linspace(i2+1,T,2000)])
            worst18=max(worst18,om_tau(g,k).max()/q)
            assert i1>=1 and i2+2<=T
        else:
            ngood0+=1
            worst18=max(worst18,math.sqrt(k)/q if True else 0) if math.sqrt(k)/q<=18 else 1e9
    print("tested",cnt,"triples; without good numbers:",ngood0,"; min size of a good block",minmid,"; max size of first/last good block",mx_first,"; max omega/q outside",worst18)
