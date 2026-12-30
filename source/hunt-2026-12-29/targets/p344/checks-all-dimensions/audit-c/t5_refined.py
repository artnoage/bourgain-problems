# n=2 (d=1, p_c=6), b=2: test of (3.1): R_p(j)= int |G|^6 S^{-(6-p)} / (sum |G_tau|_p^2)^{p/2}, S^2=sum |G_tau|^2*w_tau, wave packet families
# G_tau(x,t)=e^{i(c x+c^2 t)} g_tau(2^{-j}(x+2tc),2^{-2j}t), g_tau(y,s)=sum_m c_m phi(y-m1,s-m2), phi gaussian exp(-(y^2+s^2)*pi)
import numpy as np, sys
from multiprocessing import Pool
rng=np.random.default_rng(7)
h=0.125; Y=12.0; ny=int(2*Y/h)
yy=(np.arange(ny)-ny//2)*h
Yg,Sg=np.meshgrid(yy,yy,indexing='ij')
w0=(1+np.abs(Yg)+np.abs(Sg))**-3.0           # N_0=n+1=3
W0=np.fft.rfft2(np.fft.ifftshift(w0))*h*h
def make(kind,ntau,rng):
    gs=[]
    for a in range(ntau):
        g=np.zeros((ny,ny),complex)
        if kind=='bush': L=[(0.,0.,1.)]
        elif kind=='onetube': L=[(0.,0.,1.)] if a==0 else []
        elif kind=='random': L=[(rng.uniform(-2,2),rng.uniform(-1,1),np.exp(2j*np.pi*rng.random())) for _ in range(3)]
        elif kind=='sparse': L=[(rng.uniform(-3,3),rng.uniform(-2,2),np.exp(2j*np.pi*rng.random()))] if rng.random()<.5 else []
        elif kind=='grid': L=[(float(m1),float(m2),1.) for m1 in range(-3,4) for m2 in range(-1,2)]
        elif kind=='amp': L=[(rng.uniform(-1,1),rng.uniform(-1,1),np.exp(3*rng.normal())) for _ in range(2)]
        elif kind=='twobush': L=[(0.,0.,1.),(1.0+0.0*a,0.5,1.)]
        for (u,v,c) in L: g+=c*np.exp(-np.pi*((Yg-u)**2+(Sg-v)**2))
        gs.append(g)
    return gs
def run(kind,j,seed):
    rng=np.random.default_rng(seed); nt=2**j; gs=make(kind,nt,rng); c=(np.arange(nt)+.5)/nt
    q2=[np.fft.irfft2(np.fft.rfft2(np.fft.ifftshift(np.abs(g)**2))*W0,s=(ny,ny)) for g in gs]; q2=[np.maximum(np.fft.fftshift(q),0) for q in q2]
    # physical grid: |t|<=4*2^{2j}, |x|<= 6*2^j+2|t| ; steps 1.0 in x and t for small j (frequencies<=1), t step 1
    T=3.0*4**j; dt=1.0 if j<=3 else 1.0; dx=1.0
    ts=np.arange(-T,T,dt)
    x=np.arange(-2*T-8*2**j,8*2**j+2*T,dx)
    ps=[2.0,3.0,4.0,5.0,6.0]
    I=np.zeros(len(ps)); nm=np.zeros((nt,len(ps)))
    for t in ts:
        G=np.zeros(len(x),complex); S2=np.zeros(len(x))
        s=t/4**j
        si=s/h+ny//2; s0=int(np.floor(si)); fs=si-s0
        if s0<1 or s0>=ny-2: continue
        for a in range(nt):
            y=(x+2*t*c[a])/2**j; yi=y/h+ny//2; i0=np.floor(yi).astype(int); ok=(i0>=1)&(i0<ny-2)
            fy=(yi-i0)[ok]; i0=i0[ok]
            def itp(A): return (1-fs)*((1-fy)*A[i0,s0]+fy*A[i0+1,s0])+fs*((1-fy)*A[i0,s0+1]+fy*A[i0+1,s0+1])
            gv=itp(gs[a]); G[ok]+=gv*np.exp(1j*(c[a]*x[ok]+c[a]**2*t)); S2[ok]+=itp(q2[a])
            for k,p in enumerate(ps): nm[a,k]+=np.sum(np.abs(gv)**p)*dx*dt
        A=np.abs(G); good=S2>1e-14*max(1e-300,S2.max())
        for k,p in enumerate(ps): I[k]+=np.sum(A[good]**6*S2[good]**(-(6-p)/2))*dx*dt
    R=[I[k]/np.sum(nm[:,k]**(2/p))**(p/2) for k,p in enumerate(ps)]
    return kind,j,seed,R
if __name__=='__main__':
    jobs=[(k,j,s) for j in (1,2,3,4,5) for k in ('onetube','bush','twobush','grid') for s in (0,)]+[(k,j,s) for j in (1,2,3,4,5) for k in ('random','sparse','amp') for s in (1,2,3)]
    jobs.sort(key=lambda a:-a[1])
    with Pool(8) as P: res=P.starmap(run,jobs,chunksize=1)
    from collections import defaultdict
    D=defaultdict(dict)
    for k,j,s,R in res:
        o=D[k].get(j); D[k][j]=R if o is None else [max(a,b) for a,b in zip(o,R)]
    for k in D:
        for i,p in enumerate((2,3,4,5,6)): print(f"{k:8s} p={p}: "+" ".join(f"j={j}:{D[k][j][i]:.4f}" for j in sorted(D[k])))
