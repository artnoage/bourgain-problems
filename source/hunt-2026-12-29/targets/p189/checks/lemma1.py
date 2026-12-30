"""Exact check of Lemma 1 of the note: identity (2.2), (2.10), (2.11), antisymmetry, norms (2.4),(2.6),(2.9).
Polynomials are dictionaries {(alpha,beta): coeff} with sorted index tuples (multisets of mode indices).
Derivatives along the true flow of (1.1) on a larger lattice are computed from u' directly (no time stepping)."""
import numpy as np, itertools, sys
from collections import defaultdict
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)

def run(p,K,r,lam,B=2.0,halo=6,seed=None,W=1.0,thr=0.0):
    rng = np.random.default_rng(seed)
    R=(2*K+2)*r; n=2*R+1; b=0
    X=np.arange(-R-halo,R+halo+1); N=len(X); off=R+halo   # position x -> index x+off
    V=rng.uniform(-B,B,size=N)*W
    H=np.diag(V)+np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1)
    box=np.arange(-R,R+1)+off
    Hb=H[np.ix_(box,box)]
    E,Phi=np.linalg.eigh(Hb)      # Phi[x,i]
    phi=Phi
    # centres = smallest argmax
    cent=np.array([ -R+int(np.argmax(np.round(np.abs(phi[:,i]),13))) for i in range(n)])
    theta=max([abs(phi[x,i]) for i in range(n) for x in range(n) if abs((x-R)-cent[i])>=r]+[0.0])
    u=(rng.normal(size=N)+1j*rng.normal(size=N)); u/=np.linalg.norm(u); u*=1.3
    # the outermost sites of the big lattice behave as Dirichlet ends (finite lattice); exact dynamics there
    du=-1j*(H@u+lam*np.abs(u)**(2*p)*u)
    ub=u[box]; dub=du[box]
    a=phi.T@ub; da=phi.T@dub
    right=np.array([i for i in range(n) if cent[i]>b]); left=np.array([i for i in range(n) if cent[i]<=b])
    # N_b and derivative
    dN=2*np.real(np.sum(np.conj(u[off+R+1:])*du[off+R+1:]))+2*np.real(np.sum(np.conj(a[right])*da[right]))
    uR=phi[:,right]@a[right]; uL=ub-uR
    J=2*lam*np.sum(np.abs(ub)**(2*p)*np.imag(np.conj(uR)*ub))
    E0=2*np.imag(np.conj(u[off+R+1])*uL[-1])+2*np.imag(u[off-R-1]*np.conj(uR[0]))
    err22=abs(dN-(J+E0))
    # e_i
    e=phi[-1,:]*u[off+R+1]+phi[0,:]*u[off-R-1]
    g=np.array([np.sum(phi[:,i]*np.abs(ub)**(2*p)*ub) for i in range(n)])
    err21=np.max(np.abs(1j*da-(E*a+lam*g+e)))
    # polynomials
    def key(al,be): return (tuple(sorted(al)),tuple(sorted(be)))
    def Nj(j): return [i for i in range(n) if abs(cent[i]-b)<2*j*r]
    def polyJ1():
        S=Nj(1); P=defaultdict(complex)
        SR=[i for i in S if cent[i]>b]; SL=[i for i in S if cent[i]<=b]
        for x in range(n):
            f=phi[x]
            for al in itertools.product(S,repeat=p):
                ca=np.prod(f[list(al)])
                for be in itertools.product(S,repeat=p):
                    cb=ca*np.prod(f[list(be)])
                    for iR in SR:
                        for iL in SL:
                            c=-1j*lam*cb*f[iR]*f[iL]
                            P[key(al+(iL,),be+(iR,))]+=c
                            P[key(al+(iR,),be+(iL,))]-=c
        return P
    def polyg(i,S):
        P=defaultdict(complex)
        T=np.zeros((len(S),)*(2*p+1))
        for x in range(n):
            f=phi[x][S]
            t=f*phi[x][i]
            for _ in range(2*p): t=np.multiply.outer(t,f)
            T+=t
        for idx in itertools.product(range(len(S)),repeat=2*p+1):
            al=tuple(S[k] for k in idx[:p+1]); be=tuple(S[k] for k in idx[p+1:])
            P[key(al,be)]+=T[idx]
        return P
    def ev(P):
        s=0
        for (al,be),c in P.items(): s+=c*np.prod(a[list(al)])*np.prod(np.conj(a[list(be)]))
        return s
    def norm(P): return sum(abs(c) for c in P.values())
    def swap(P): return {(be,al):c for (al,be),c in P.items()}
    def dera(P,i):
        Q=defaultdict(complex)
        for (al,be),c in P.items():
            k=al.count(i)
            if k:
                l=list(al); l.remove(i); Q[(tuple(l),be)]+=k*c
        return Q
    def derb(P,i):
        Q=defaultdict(complex)
        for (al,be),c in P.items():
            k=be.count(i)
            if k:
                l=list(be); l.remove(i); Q[(al,tuple(l))]+=k*c
        return Q
    def mul(P,Q,out,c0):
        for (al,be),c in P.items():
            for (al2,be2),c2 in Q.items():
                out[key(al+al2,be+be2)]+=c0*c*c2
    res={}
    Jj=polyJ1(); J1=ev(Jj)
    normJ=[norm(Jj)]; normU=[]
    kappa=np.inf
    sumdU=0; sumF=0; sumB=0; antisym=0; resid=0
    Us=[]
    for j in range(1,K+1):
        # antisymmetry
        sw=swap(Jj); antisym=max(antisym,max([abs(Jj.get(k,0)+sw.get(k,0)) for k in set(Jj)|set(sw)]+[0]))
        resid=max([resid]+[abs(c) for (al,be),c in Jj.items() if al==be])
        U={}
        for (al,be),c in Jj.items():
            if al==be: continue
            f=sum(E[list(al)])-sum(E[list(be)])
            kappa=min(kappa,abs(f)); U[(al,be)]=-1j*c/f
        normU.append(norm(U)); Us.append(U)
        sw=swap(U); symU=max([abs(U.get(k,0)-sw.get(k,0)) for k in set(U)|set(sw)]+[0])
        # derivative of U along the flow
        dU=0; F=0; Bj=0; Jn=defaultdict(complex)
        S=Nj(j); S1=Nj(j+1)
        for i in S:
            Da=dera(U,i); Db=derb(U,i)
            if not Da and not Db: continue
            gi=polyg(i,S1); gb=swap(gi)
            va=ev(Da); vb=ev(Db)
            dU+=va*da[i]+vb*np.conj(da[i])
            gj=ev(gi)
            F+=-1j*lam*(va*(g[i]-gj)-vb*np.conj(g[i]-gj))
            Bj+=-1j*(va*e[i]-vb*np.conj(e[i]))
            mul(Da,gi,Jn,-1j*lam); mul(Db,gb,Jn,1j*lam)
        lhs=dU; rhs=-ev(Jj)+ev(Jn)+F+Bj
        res['err210_%d'%j]=abs(lhs-rhs)/max(1e-300,abs(lhs))
        sumdU+=dU; sumF+=F; sumB+=Bj
        Jj=Jn; normJ.append(norm(Jj))
        res['symU_%d'%j]=symU
    lhs=dN+sumdU; rhs=ev(Jj)+(J-J1)+sumF+sumB+E0
    res.update(dict(n=n,theta=theta,kappa=kappa,err21=err21,err22=err22,err211=abs(lhs-rhs),size=abs(lhs),antisym=antisym,resonant=resid))
    # norm bounds
    if not np.isfinite(kappa):
        res['note']='J1=0 (no pair right/left in N_1)'; return res
    Gam=2*(p*K+1)*abs(lam)*n**(p+1)/kappa
    res['normJ/bound']=[normJ[j]/(2*abs(lam)*n**(p+2)*Gam**j) for j in range(len(normJ))]
    res['normU/bound']=[normU[j]/(n*Gam**(j+1)) for j in range(len(normU))]
    res['J-J1/bound']=abs(J-J1)/(4*(p+1)*abs(lam)*n**(p+3)*theta)
    res['N1']=len(Nj(1)); res['N2']=len(Nj(2))
    return res

if __name__=="__main__":
    for seed in range(int(sys.argv[2]) if len(sys.argv)>2 else 4):
        for (p,K,r) in [(1,1,1),(1,2,1),(2,1,1),(1,1,2)]:
            try:
                out=run(p,K,r,lam=0.7,seed=seed)
            except MemoryError:
                print('mem',p,K,r); continue
            print((p,K,r,seed),{k:(float('%.3g'%v) if isinstance(v,(float,np.floating)) else ([float('%.3g'%w) for w in v] if isinstance(v,list) else v)) for k,v in out.items()})
