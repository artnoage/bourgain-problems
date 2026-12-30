# Crossing block with a NON reflection symmetric v: (6.7), real zeros, monotonicity, interlacing (6.16)
import numpy as np, sys
np.set_printoptions(linewidth=160,precision=4)
om=(5**.5-1)/2
lam,mu=4.0,0.9
def v(x):  return 2*lam*np.cos(2*np.pi*x)+2*mu*np.sin(4*np.pi*x)
def dv(x): return -4*np.pi*lam*np.sin(2*np.pi*x)+8*np.pi*mu*np.cos(4*np.pi*x)
def run(z,p0,eta,w,k,K0,eta0,d,verbose=True):
    L1=45
    ns=np.arange(-L1,L1+1)
    h=np.diag(v(z+ns*om))+np.diag(np.ones(2*L1),1)+np.diag(np.ones(2*L1),-1)
    e,psi=np.linalg.eigh(h)
    na=ns[np.argmax(np.abs(psi),axis=0)]
    sel=[a for a in range(len(e)) if abs(na[a])<=k]
    A=len(sel); e=e[sel]; psi=psi[:,sel]; na=na[sel]
    # position window for matrix elements
    X=np.arange(-L1+3,L1-2)     # n1 values
    g=np.array([np.sum(dv(z+ns*om)*psi[:,a]**2) for a in range(A)])
    # particle 1: psi_a(n)=psi^z(n) (p'=0), phases t_*=z ; particle 2: phi_a(n)=psi^z(n+p0), phase y_*=z+p0*om
    # matrix elements of V1(s)=v(z+n om+s/2)-v(z+n om) in psi basis; V2(s): v(y_* - s/2+n om)-v(y_*+n om) in phi basis = same sum with n+p0
    def V1(s): 
        return psi.T@((v(z+ns*om+s/2)-v(z+ns*om))[:,None]*psi)
    def V2(s): 
        return psi.T@((v(z+ns*om-s/2)-v(z+ns*om))[:,None]*psi)
    # W(n1,n2)=eta*w(n1+n2); phi_b(n2)=psi_b(n2+p0) -> with m2=n2+p0: W=eta*w(n1+m2-p0)
    W=np.zeros((A*A,A*A))
    B=np.zeros((0,A*A))
    rows=[]
    for dd,val in w.items():
        for i,n1 in enumerate(ns):
            m2=dd-n1+p0
            if abs(m2)<=L1:
                r=np.kron(psi[i],psi[m2+L1])
                W+=eta*val*np.outer(r,r)
    H0=np.array([e[a]-e[b] for a in range(A) for b in range(A)])
    flat=[a*A+a for a in range(A)]
    far=[a*A+a for a in range(A) if abs(na[a])>K0]
    core=[i for i in range(A*A) if i not in set(far)]
    I=np.eye(A)
    def Vs(s): return np.kron(V1(s),I)-np.kron(I,V2(s))
    def T(s): return np.diag(H0)+W+Vs(s)-d*np.eye(A*A)
    # (6.7)
    s=1e-2
    D=Vs(s)[np.ix_(flat,flat)]
    off=np.abs(D-np.diag(np.diag(D))).max(); cub=np.abs(np.diag(D)-s*g).max()/s**3
    q=np.linalg.norm(W[:,far],2)
    Ac=(np.diag(H0)+W)[np.ix_(core,core)]
    ew,ev=np.linalg.eigh(Ac)
    small=np.abs(ew)<=eta0
    r=int(small.sum())
    Q=np.zeros((A*A,A*A-r))
    nf=len(far)
    for j,i in enumerate(far): Q[i,j]=1
    Q[np.ix_(core,range(nf,A*A-r))]=ev[:,~small]
    if verbose:
        print(f"z={z:.4f} p0={p0} labels={A} dim={A*A} offdiag(6.7)={off:.2e} cubic const={cub:.2f} min|g|={np.abs(g).min():.3f} q={q:.2e} r={r} (core flat {A-nf}) far flat={nf}")
    That=lambda s: Q.T@T(s)@Q
    return T,That,g[[a for a in range(A) if abs(na[a])>K0]],r,q,A
def zeros_real(F,grid):
    # number of zeros of det F between consecutive grid points: lower bound by inertia; returns inertia
    return np.array([ (np.linalg.eigvalsh(F(s))<0).sum() for s in grid])
def winding(F,R,m=400):
    th=np.linspace(0,2*np.pi,m+1)
    ph=[]
    for t in th[:-1]:
        sg,ld=np.linalg.slogdet(F(R*np.exp(1j*t)))
        ph.append(np.angle(sg))
    ph=np.array(ph+[ph[0]])
    dph=np.diff(ph); dph=(dph+np.pi)%(2*np.pi)-np.pi
    return dph.sum()/(2*np.pi), np.abs(dph).max()
if __name__=="__main__":
    rng=np.random.default_rng(5)
    for (z,p0) in ((0.1234,0),(0.377,1),(0.7071,0)):
        for w in ({0:1.0},{0:1.0,1:-0.6,-1:0.4,2:0.3}):
            for d in (1e-6,-1e-6):
                eta0=2e-2
                T,Th,g,r,q,A=run(z,p0,0.4,w,9,6,eta0,d)
                sstar=np.sqrt(eta0*abs(d)/50.)
                grid=np.concatenate([-np.geomspace(sstar,1e-10,160),np.geomspace(1e-10,sstar,160)])
                nT=zeros_real(T,grid); nTh=zeros_real(Th,grid)
                neg=slice(0,160); pos=slice(160,320)
                wT,m1=winding(T,sstar); wTh,m2=winding(Th,sstar)
                tot=abs(np.diff(nTh[neg])).sum()+abs(np.diff(nTh[pos])).sum()
                mono_pos=np.all(np.diff(nTh[pos])*np.sign(d)<=0); mono_neg=np.all(np.diff(nTh[neg])*np.sign(d)>=0)
                print(f"   d={d:+.0e} s*={sstar:.2e} zeros of det That in D(0,s*): argument principle {wTh:.3f}, real sign changes {tot}, monotone inertia {mono_pos,mono_neg}; zeros of det T in disc {wT:.3f}; 0<=nT-nTh<=r: {np.all((nT-nTh>=0)&(nT-nTh<=r))} max diff {(nT-nTh).max()}  d/g:",np.sort(d/g)[:3])
