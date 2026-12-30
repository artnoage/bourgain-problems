"""
Attempts to break the estimates inside Lemma B.4 (all in dimension 1, r=1,2; the constants of the
proof depend on the dimension only through Gaussian comparisons, so a failure would show up here too).

T1: ratio ||V(2t)-V(t)||_2^2 / Upsilon(t),  V = sqrt(Phi)(1,(u_i^{i sigma})),
    Upsilon(t) = t int d(t) dx + int_{t/2}^{4t} int d ,   d = Phi sum |d_x log u_i|^2.
T2: total: int |V(2^k t)-V(t)|^2 dx dt/t <= C k^2 D, and the space increments <= C log^2(2R1) D.
T3: pointwise: if u_i(2^k t,x) > C1 2^{N1 k} u_i(t,x) then G^2 <= C sqrt(q_k), q_k = Phi(2^k t)/Phi(t) >= 2.
T4: quadratic form Q(xi) >= c|xi|^2 - C xi_{i0}^2 for a in (1/2,1): minimal C for c = a(1-a)/4.
Data: superpositions of very narrow and very wide Gaussians with random (log-uniform) widths/heights/positions,
so that many scales are present and u_1/u_2 varies over many orders of magnitude.
"""
import numpy as np
rng=np.random.default_rng(3)
L=2.0**14
# non-uniform handling: use exact Gaussians sums: u(t,x)=sum c_k h_{t+s_k}(x-y_k) (1D heat kernel)
def make(nb,lo=-14,hi=14):
    s=2.0**rng.uniform(lo,hi,nb)           # initial variances ~ times
    y=np.sign(rng.normal(size=nb))*2.0**rng.uniform(lo/2,hi/2,nb)
    c=2.0**rng.uniform(-20,20,nb)
    return s,y,c
def ev(g,t,x):
    s,y,c=g
    T=t+s
    z=x[:,None]-y[None,:]
    e=-(z**2)/(4*T)+np.log(c)-0.5*np.log(4*np.pi*T)
    m=e.max(axis=1,keepdims=True); w=np.exp(e-m); S=w.sum(axis=1)
    logu=m[:,0]+np.log(S)
    dlog=(w*(-z/(2*T))).sum(axis=1)/S
    return logu,dlog
def grid():
    p=2.0**np.linspace(-12,13,6000)
    return np.concatenate([-p[::-1],p])
X=grid(); W=np.gradient(X)
def fields(gs,a,t):
    lu=[];dl=[]
    for g in gs:
        l,d=ev(g,t,X); lu.append(l); dl.append(d)
    lu=np.array(lu); dl=np.array(dl)
    lPhi=a*lu.sum(axis=0)
    return lu,dl,lPhi
def dens(gs,a,t):
    lu,dl,lP=fields(gs,a,t)
    return np.exp(lP)*(dl**2).sum(axis=0)
def Vdiff2(A,B):
    # |V(A)-V(B)|^2 = |sqrtPhiA - sqrtPhiB|^2 + sum_i int_0^1 |sqrtPhiA e^{i s la}-sqrtPhiB e^{i s lb}|^2 ds
    lua,_,lPa=A; lub,_,lPb=B
    pa=np.exp(lPa/2); pb=np.exp(lPb/2)
    res=(pa-pb)**2
    for i in range(lua.shape[0]):
        d=lua[i]-lub[i]
        si=np.where(np.abs(d)<1e-6,1-d**2/6,np.sin(d)/np.where(d==0,1,d))
        res=res+pa**2+pb**2-2*pa*pb*si
    return res
worst1=0; worst3=0; worst2=0
for trial in range(150):
    r=rng.integers(1,3); p=rng.uniform(2.05,3.95); q=p/2; a=q/r
    gs=[make(rng.integers(1,9)) for _ in range(r)]
    # normalise u_i to comparable size
    ts=2.0**np.arange(-16,17,0.5)
    F=[fields(gs,a,t) for t in ts]
    sc=max(f[2].max() for f in F)
    F=[(f[0],f[1],f[2]-sc) for f in F]
    D=[(np.exp(f[2])*(f[1]**2).sum(axis=0)*W).sum() for f in F]   # int d dx at time t
    D=np.array(D)
    lt=np.log(ts); 
    def intd(t1,t2):
        m=(ts>=t1*0.999)&(ts<=t2*1.001)
        return np.trapezoid(D[m]*ts[m],lt[m])
    tot=np.trapezoid(D*ts,lt)
    for k in range(4,len(ts)-6):
        t=ts[k]
        up=t*D[k]+intd(t/2,4*t)
        num=(Vdiff2(F[k+2],F[k])*W).sum()
        if up>1e-10*tot: worst1=max(worst1,num/up)
    # T3
    N1=3.5
    for k in range(0,len(ts)-2,3):
        for kk in range(1,12):
            if k+2*kk>=len(ts): break
            A=F[k];B=F[k+2*kk]
            bad=np.zeros(len(X),bool)
            for i in range(r):
                # dimension 1: N1 replaced by the exact analogue 1/a_min+(1/2)(r-1)*1 -> use 2+0.5(r-1)
                n1=2+0.5*(r-1)
                bad|=(B[0][i]-A[0][i])>np.log(4)+n1*kk*np.log(2)
            if bad.any():
                lq=(B[2]-A[2])[bad]; G2=ts[k]*(A[1]**2).sum(axis=0)[bad]
                assert (lq>=np.log(2)*0.999).all(), 'q_k<2'
                worst3=max(worst3,(G2/np.exp(lq/2)).max())
print('T1 sup ||V(2t)-V(t)||^2/Upsilon(t) over all trials and times: %.3f'%worst1)
print('T3 sup G^2/sqrt(q_k) on the failure set of the growth bound: %.3f'%worst3)
# T4
for a in (0.51,0.75,0.9,0.99,0.999):
    c=a*(1-a)/4
    th=np.linspace(0,np.pi,200001); x1=np.cos(th);x2=np.sin(th)
    Q=a*(x1**2+x2**2)-a**2*(x1+x2)**2
    m=x2**2>1e-14
    C=np.max((c-Q)[m]/x2[m]**2)
    print('T4 a=%.3f (p=%.3f): with c=a(1-a)/4=%.5f minimal C=%.2f'%(a,4*a,c,C))
