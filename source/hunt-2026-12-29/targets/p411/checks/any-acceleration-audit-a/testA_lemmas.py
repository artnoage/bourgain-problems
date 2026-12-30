import numpy as np, itertools
rng=np.random.default_rng(5)
om=(np.sqrt(5)-1)/2
def tables(v,x,e,M):
    """log-scaled products: LN[a][b]=log||M_[a,b]||, rows/cols log norms. indices shifted by M"""
    n=2*M+1
    vals=e-v(x+np.arange(-M,M+1)*om)
    LN=np.full((n+1,n+1),np.nan);R=LN.copy();C=LN.copy();P=LN.copy()
    for a in range(n):
        m=np.eye(2);s=0.0
        for b in range(a,n):
            m=np.array([[vals[b]*m[0,0]-m[1,0],vals[b]*m[0,1]-m[1,1]],[m[0,0],m[0,1]]])
            f=np.abs(m).max();m/=f;s+=np.log(f)
            LN[a,b]=s+np.log(np.linalg.norm(m,2))
            R[a,b]=s+np.log(np.hypot(m[0,0],m[0,1]))
            C[a,b]=s+np.log(np.hypot(m[0,0],m[1,0]))
            P[a,b]=s+np.log(abs(m[0,0])+1e-300)
    return LN,R,C,P
def losses(T,L,n):
    a=np.arange(n)[:,None];b=np.arange(n)[None,:]
    return (b-a+1)*L-T[:n,:n]
def greedy(loss,T,n):
    """max number of disjoint intervals of loss>=T"""
    cnt=0;start=0;b=0;ends=[]
    while b<n:
        if np.nanmax(np.where(np.arange(n)>=start,np.where(np.arange(n)<=b,loss[:,b],-np.inf),-np.inf))>=T:
            cnt+=1;ends.append(b);start=b+1
        b+=1
    return cnt,ends
def box(v,x,M):
    n=np.arange(-M,M+1)
    return np.diag(v(x+n*om))+np.diag(np.ones(2*M),1)+np.diag(np.ones(2*M),-1)
def lyap(v,e,y=0.0,n=1500,ph=24):
    s=0
    for x in (np.arange(ph)+0.37)/ph:
        u=np.array([1.0,0.3],complex);l=0
        for k in range(n):
            u=np.array([(e-v(x+k*om+1j*y))*u[0]-u[1],u[0]]);f=np.abs(u).max();u/=f;l+=np.log(f)
        s+=l/n
    return s/ph
print("Lemma 3.3: number of disjoint intervals with loss >= T")
for name,v,J in (("AMO lam=2.5",lambda x:5*np.cos(2*np.pi*x),1),
               ("2cos-type 4cos2+5cos4",lambda x:4*np.cos(2*np.pi*x)+5*np.cos(4*np.pi*x),2),
               ("6cos4pi x (accel 2)",lambda x:6*np.cos(4*np.pi*x),2)):
    M=60
    hist={}
    for trial in range(6):
        x=rng.random()
        if trial%2==1:
            k=rng.integers(5,30); x=(-k*om/2+1e-9)%1 # reflection resonance for even v
        ev=np.linalg.eigvalsh(box(v,x,M))
        for e in rng.choice(ev,6,replace=False):
            L=lyap(v,e)
            LN,R,C,P=tables(v,x,e,M)
            lo=losses(LN,L,2*M+1)
            for T in (8,12,16):
                c,_=greedy(lo,T,2*M+1);hist.setdefault(T,{}).setdefault(c,0);hist[T][c]+=1
    print(name,"2J=",2*J,"counts {T:{number:frequency}}",hist)
