# Numerical tests for Section 2 (Lemma 2.1, 2.2, display (2.5)-(2.7)).
import numpy as np
rng=np.random.default_rng(20261230)
rs=1/2560
Lm=400                     # truncation of the matrix (l,l'<=Lm)
def Wmat(v,Lm):
    # v: array v[1..], v[0]=0 ; W_{jl}=v_{(j+l)/2}-v_{|j-l|/2}
    n=np.arange(1,Lm+1)
    J,L=np.meshgrid(n,n,indexing='ij')
    s=J+L; d=np.abs(J-L)
    ev=(s%2==0)
    W=np.zeros((Lm,Lm),dtype=v.dtype)
    W[ev]=v[(s//2)[ev]]-v[(d//2)[ev]]
    return W
def fixpoint(W,j,it=60):
    Lm=W.shape[0]; l=np.arange(1,Lm+1)
    Lam=complex(j*j); eta=np.zeros(Lm,dtype=complex)
    idx=j-1
    for _ in range(it):
        e=eta.copy(); e[idx]=0
        s=W@e                      # sum over l'!=j
        Ln=j*j+W[idx,idx]+s[idx]
        with np.errstate(divide='ignore',invalid='ignore'):
            en=-(W[:,idx]+s)/(l*l-Lam)
        en[idx]=0
        done=abs(Ln-Lam)+np.abs(en-eta).sum()
        Lam,eta=Ln,en
        if done<1e-17: break
    eta=eta.copy(); eta[idx]=1
    return Lam,eta
def dLam(eta):
    # dLambda/dv_i = c^2 [ sum_{l+l'=2i} eta_l eta_l' - 2 sum_l eta_l eta_{l+2i} ],  i=1..Lm
    Lm=len(eta); c2=1/np.sum(eta**2)
    conv=np.convolve(eta,eta)      # index m: l+l' = m+2
    corr=np.correlate(np.conj(np.conj(eta)),np.conj(eta),mode='full') # sum eta_{l+k} conj(conj(eta_l))
    mid=Lm-1
    out=np.zeros(Lm+1,dtype=complex)
    for i in range(1,Lm+1):
        a=conv[2*i-2] if 2*i-2<len(conv) else 0
        b=corr[mid+2*i] if mid+2*i<len(corr) else 0
        out[i]=c2*(a-2*b)
    return out
def patterns(rho,cplx=True):
    n=np.arange(0,Lm+1)
    P={}
    P['const']=np.full(Lm+1,rho,dtype=complex)
    P['minusconst']=np.full(Lm+1,-rho,dtype=complex)
    P['alt']=(rho*(-1.0)**n).astype(complex)
    for q in range(6): P['randsign%d'%q]=(rho*rng.choice([-1.,1.],Lm+1)).astype(complex)
    for q in range(6): P['unif%d'%q]=(rho*rng.uniform(-1,1,Lm+1)).astype(complex)
    if cplx:
        for q in range(6): P['cphase%d'%q]=rho*np.exp(2j*np.pi*rng.uniform(0,1,Lm+1))
        P['i']=np.full(Lm+1,1j*rho)
        P['chirp']=rho*np.exp(1j*0.1*n*n)
    for k in P: P[k][0]=0
    return P
if __name__=="__main__":
    js=[1,2,3,4,5,7,10,20,50,100,150]
    print("== Lemma 2.1(a): |Lambda_j-j^2|<=4|v|, |eta_jl|<=5|v|/|j^2-l^2|, |v|=4r_*")
    mx1=mx2=0; mxsum=0
    for name,v in patterns(4*rs).items():
        W=Wmat(v,Lm)
        for j in js:
            Lam,eta=fixpoint(W,j)
            l=np.arange(1,Lm+1); d=np.abs(l*l-j*j).astype(float); d[j-1]=1
            r1=abs(Lam-j*j)/(4*rs); e=np.abs(eta)*d; e[j-1]=0; r2=e.max()/(4*rs)
            # residual of the eigenvalue equation
            res=np.abs(l*l*eta+W@eta-Lam*eta).max()
            assert res<1e-9*max(1,j*j), (name,j,res)
            mx1=max(mx1,r1); mx2=max(mx2,r2); es=np.abs(eta); es[j-1]=0; mxsum=max(mxsum,es.sum()/(4*rs))
    print("  max |Lam-j^2|/|v| = %.4f (<=4),  max |eta||j^2-l^2|/|v| = %.4f (<=5), max sum|eta|/|v| = %.4f (<=10)"%(mx1,mx2,mxsum))
    print("== Lemma 2.1(c): S_j=sum_i |dLambda_j/dv_i-delta_ij| <=1/16 for |v|<=2r_*")
    mx=0; arg=None
    for name,v in patterns(2*rs).items():
        W=Wmat(v,Lm)
        for j in js:
            Lam,eta=fixpoint(W,j)
            g=dLam(eta); g[j]-=1
            S=np.abs(g[1:]).sum()
            if S>mx: mx=S; arg=(name,j)
    print("  max S_j = %.6f  (1/16=%.6f) at %s ; S/|v| = %.3f"%(mx,1/16,arg,mx/(2*rs)))
    # finite difference control of the derivative formula
    v=patterns(2*rs)['cphase0']; j=5; h=1e-6
    W=Wmat(v,Lm); Lam,eta=fixpoint(W,j); g=dLam(eta)
    for i in [1,2,4,5,6,9,30]:
        vp=v.copy(); vp[i]+=h; vm=v.copy(); vm[i]-=h
        Lp,_=fixpoint(Wmat(vp,Lm),j); Lq,_=fixpoint(Wmat(vm,Lm),j)
        print("   i=%d  FD %.8f%+.8fi   formula %.8f%+.8fi"%(i,((Lp-Lq)/(2*h)).real,((Lp-Lq)/(2*h)).imag,g[i].real,g[i].imag))
