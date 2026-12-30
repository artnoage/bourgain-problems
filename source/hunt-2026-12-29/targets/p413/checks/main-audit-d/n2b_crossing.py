# As n2_crossing.py, but in the regime of the lemma: C13*q/eta0 << |E| (far flat modes nearly decoupled).
import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, sys
from multiprocessing import Pool
sys.argv=['x']
src=open('n2_crossing.py').read().split("def run(")[0]
exec(src)
def job(arg):
    a2,a3,lam,phi,p,L,fdict,K0,eta0,E=arg
    out=[]
    v,n,N,h,t,Rm,W=setup(a2,a3,lam,phi,p,L,fdict)
    e,psi=np.linalg.eigh(h(t)); a=n[np.argmax(np.abs(psi),axis=0)]
    I=np.eye(N); Hs=lambda s: np.kron(h(t+s/2),I)+np.kron(I,h(phi+t+s/2))
    B=np.kron(psi,Rm@psi)
    far=[i*N+i for i in range(N) if abs(a[i]-p/2)>K0]; fs=set(far); core=[k for k in range(N*N) if k not in fs]
    H0W=B.T@(Hs(0.)+W)@B; ec,Uc=np.linalg.eigh(H0W[np.ix_(core,core)]); s1=np.abs(ec)<=eta0; r=int(s1.sum())
    Bf=B[:,far]; Ball=np.hstack([Bf,B[:,core]@Uc[:,~s1],B[:,core]@Uc[:,s1]]); nf=len(far); m=N*N-r
    g=np.array([psi[:,i]@((h(t+5e-5)-h(t-5e-5))/1e-4)@psi[:,i] for i in range(N) if abs(a[i]-p/2)>K0])
    q=np.linalg.norm(W@Bf,2)
    base=Ball.T@W@Ball
    vals=lambda s:(np.repeat(np.diag(h(t+s/2)-h(t)),N)+np.tile(np.diag(h(phi+t+s/2)-h(phi+t)),N))
    T0=Ball.T@(Hs(0.)+W)@Ball
    T=lambda s: T0+Ball.T@(vals(s)[:,None]*Ball)-E*np.eye(N*N)
    def Shat(s,Ts=None):
        Th=(T(s) if Ts is None else Ts)[:m,:m]; D=Th[:nf,:nf]; X=Th[:nf,nf:]; return D-X@np.linalg.solve(Th[nf:,nf:],X.T)
    s0=1e-3; C13=np.linalg.norm(Shat(s0)-(s0*np.diag(g)-E*np.eye(nf)),2)/(q+s0**2)*eta0
    ust=np.sqrt(eta0*abs(E)/(52*C13))
    out.append(f"--- a2={a2} a3={a3} lam={lam} phi={phi} p={p} box={N}^2 f={fdict} K0={K0}: far {nf}, r={r}, near flat {N-nf}, q={q:.1e}, C13={C13:.2f}, C13 q/eta0={C13*q/eta0:.1e}, E={E:.0e}, slopes>0:{(g>0).sum()} <0:{(g<0).sum()} min|g|={np.abs(g).min():.3f}, u_*={ust:.2e}, |E|/(u_* min|g|)={abs(E)/ust/np.abs(g).min():.2f}")
    for sgn in (1,-1):
        ss=np.sort(sgn*np.geomspace(ust*1e-3,ust,400)); nT=[];nTh=[];M=[];sm=[]
        for s in ss:
            Ts=T(s); w=np.linalg.eigvalsh(Ts); nT.append((w<0).sum()); nTh.append((np.linalg.eigvalsh(Ts[:m,:m])<0).sum()); sm.append(np.abs(w).min())
            M.append(np.sort(np.sign(E)*np.linalg.eigvalsh(Shat(s,Ts)/s)))
        nT=np.array(nT); nTh=np.array(nTh); M=np.array(M)
        d=np.diff(M,axis=0)/np.diff(ss)[:,None]; low=abs(E)/(2*np.maximum(ss[1:]**2,ss[:-1]**2))
        inter=((nTh<=nT)&(nT<=nTh+r)).all()
        out.append(f"    side {sgn:+d}: min_(s,j) [d/ds eig_j(sgn(E) Shat/s)]/(|E|/2s^2) = {(d/low[:,None]).min():.3f} (needs >=1); interlacing {bool(inter)}; zeros of g {np.abs(np.diff(nTh)).sum()} (n_- monotone: {bool((np.diff(nTh)>=0).all() or (np.diff(nTh)<=0).all())}), net change of n_-(T) {abs(int(nT[-1])-int(nT[0]))}, sign changes of f {np.abs(np.diff(nT)).sum()}; min sigma_min(T) on grid {min(sm):.1e}")
    return "\n".join(out)
if __name__=="__main__":
    cases=[]
    for E in (1e-4,-1e-4,1e-6,-1e-6):
        cases.append((0.8,0.0,60.,0.37,0,9,{0:0.6,1:0.3,-1:0.2},4,0.02,E))
        cases.append((0.8,0.3,60.,0.11,1,9,{0:-0.4,1:0.7,-1:0.7},4.6,0.02,E))
        cases.append((0.0,0.0,40.,0.3,0,9,{0:0.9},3,0.02,E))
        cases.append((0.0,0.4,40.,0.0,2,9,{0:0.0,2:-1.3,-2:0.4},5,0.02,E))
    with Pool(8) as P:
        for o in P.imap(job,cases): print(o,flush=True)
