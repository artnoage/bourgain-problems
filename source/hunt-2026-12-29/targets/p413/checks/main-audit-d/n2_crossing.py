# Toy model of the crossing: full finite square box, exact splitting F = F_f + F_1 + F_2 as in 9.3-9.6 / 21.2.
# Checks: monotonicity of sgn(E) s^{-1} Shat(s), interlacing with defect r, (8.1), no non-real zeros (via counting), sigma_min.
import numpy as np, itertools
np.set_printoptions(linewidth=160,precision=3)
om=(np.sqrt(5)-1)/2
def vfun(a2,a3):
    xs=np.linspace(0,1,20001); f=lambda x: np.sin(2*np.pi*x)+a2*np.sin(4*np.pi*x)+a3*np.sin(6*np.pi*x)
    A=np.max(np.abs(f(xs))); return lambda x: f(x)/A
def setup(a2,a3,lam,phi,p,L,fdict):
    v=vfun(a2,a3); lo=(p//2)-L; hi=p-lo; n=np.arange(lo,hi+1); N=len(n)
    J=(np.eye(N,k=1)+np.eye(N,k=-1))/lam
    h=lambda x: np.diag(v(x+n*om))+J
    t=(-phi-p*om)/2
    Rm=np.zeros((N,N)); idx={int(m):i for i,m in enumerate(n)}
    for i,nn in enumerate(n): Rm[i,idx[int(p-nn)]]=(-1.)**int(nn)
    W=np.zeros((N,N))
    for i,a in enumerate(n):
        for j,b in enumerate(n):
            W[i,j]=fdict.get(int(a-b),0.)
    return v,n,N,h,t,Rm,np.diag(W.ravel())
def run(a2,a3,lam,phi,p,L,fdict,K0,eta0,Es,verbose=True):
    v,n,N,h,t,Rm,W=setup(a2,a3,lam,phi,p,L,fdict)
    e,psi=np.linalg.eigh(h(t)); a=n[np.argmax(np.abs(psi),axis=0)]
    I=np.eye(N)
    Hs=lambda s: np.kron(h(t+s/2),I)+np.kron(I,h(phi+t+s/2))
    Rpsi=Rm@psi
    B=np.kron(psi,Rpsi)                       # columns Psi_{ij} index i*N+j
    flat=[i*N+i for i in range(N)]
    far=[i*N+i for i in range(N) if abs(a[i]-p/2)>K0]
    core=[k for k in range(N*N) if k not in set(far)]
    H0W=B.T@(Hs(0.)+W)@B
    Ac=H0W[np.ix_(core,core)]
    ec,Uc=np.linalg.eigh(Ac)
    s1=np.abs(ec)<=eta0; r=int(s1.sum())
    Bf=B[:,far]; B1=B[:,core]@Uc[:,s1]; B2=B[:,core]@Uc[:,~s1]
    Bh=np.hstack([Bf,B2]); nf=len(far)
    g=np.array([psi[:,i]@((h(t+5e-5)-h(t-5e-5))/1e-4)@psi[:,i] for i in range(N) if abs(a[i]-p/2)>K0])
    q=np.linalg.norm(W@Bf,2)
    print(f"--- a2={a2} a3={a3} lam={lam} phi={phi} p={p} box={N}^2 f={fdict}: far flat modes {nf}, r=dim F_1={r}, #near flat={N-nf}, q={q:.1e}, slopes>0:{(g>0).sum()} <0:{(g<0).sum()} min|g|={np.abs(g).min():.3f}")
    Ball=np.hstack([Bh,B1])
    for E in Es:
        T=lambda s: Ball.T@(Hs(s)+W)@Ball-E*np.eye(N*N)
        m=N*N-r
        def Shat(s):
            Th=T(s)[:m,:m]; D=Th[:nf,:nf]; X=Th[:nf,nf:]; BB=Th[nf:,nf:]
            return D-X@np.linalg.solve(BB,X.T)
        # ustar from observed constant: ||R(s)||<= C13/eta0 (q+s^2)
        s0=1e-3; RR=Shat(s0)-(s0*np.diag(g)-E*np.eye(nf)); C13=np.linalg.norm(RR,2)/(q+s0**2)*eta0
        ust=np.sqrt(eta0*abs(E)/(52*max(C13,1e-9)))
        # zeros of g in (0,ust] and [-ust,0) from eigenvalue branches; count for f by inertia changes on a fine grid
        def grid(sgn): return sgn*np.concatenate([np.geomspace(ust*1e-4,ust,1500)])
        ok_mon=True; maxdef=0; minmineig=[]
        for sgn in (1,-1):
            ss=np.sort(grid(sgn)); nT=[];nTh=[];eigM=[]
            for s in ss:
                Ts=T(s); wT=np.linalg.eigvalsh(Ts); nT.append((wT<0).sum()); nTh.append((np.linalg.eigvalsh(Ts[:m,:m])<0).sum())
                eigM.append(np.sign(E)*np.linalg.eigvalsh(Shat(s)/s)[::int(np.sign(E))] if E<0 else np.linalg.eigvalsh(Shat(s)/s))
                minmineig.append(np.abs(wT).min())
            nT=np.array(nT); nTh=np.array(nTh); eigM=np.array(eigM)
            d=np.diff(eigM,axis=0)/np.diff(ss)[:,None]; low=np.abs(E)/(2*ss[1:]**2)
            ok_mon&=bool((d>=0.9*low[:,None]).all())
            inter=bool(((nTh<=nT)&(nT<=nTh+r)).all())
            zg=np.abs(np.diff(nTh)).sum(); zf_low=np.abs(np.diff(nT)).sum()
            print(f"   E={E:.0e} side {sgn:+d}: u_*={ust:.2e}; monotone {ok_mon}; interlacing 0<=n_T-n_That<=r {inter}; zeros of g on the side {zg}, sign changes of f {zf_low}; monotone n_That {bool((np.diff(nTh)>=0).all() or (np.diff(nTh)<=0).all())}")
        mm=np.array(minmineig); print(f"   min over grid sigma_min(T)={mm.min():.1e}, median {np.median(mm):.1e}")
run(0.8,0.0,20.,0.37,0,9,{0:0.6,1:0.3,-1:0.2},2,0.01,[1e-5,-1e-5,1e-7])
run(0.8,0.3,10.,0.11,1,9,{0:-0.4,1:0.7,-1:0.7},2,0.01,[1e-5,-1e-6])
run(0.0,0.0,12.,0.3,0,9,{0:0.9},2,0.01,[1e-5,-1e-5])
