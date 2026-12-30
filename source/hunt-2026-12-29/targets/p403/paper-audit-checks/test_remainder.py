# Monte Carlo illustration (not proof), d=2, torus Z_N^2, i.i.d. edge conductances in {lam,1} (prob. 1/2 each).
#  (1) Prop. 6.3: E|Y g|^2 <= (n^* E_L(p) n) <= E|Y g|^2/lam for g = n(p) e^{ip.x}, |p|<=1/L, where
#      Y g = K Q (S W S) U (S W S) h, g = S h.   Predicted: E|Y g|^2 = O(L^{-2d}) = O(L^{-4}).
#  (2) Lemma 5.2(b)/Prop. 7.3: N = W Gamma W, Gamma = Pi + Pi D_{2L} Pi, Pi = T_{2L}-T_L; the blocks of
#      S_{L/2}(N-E N)S_{L/2} have order 2, i.e. size L^{-d-d} = L^{-4}.
# usage: python3 test_remainder.py N lam samples seed
import numpy as np, sys, time
import scipy.linalg as sl
N=int(sys.argv[1]); lam=float(sys.argv[2]); ns=int(sys.argv[3]); seed=int(sys.argv[4])
jb=list(range(0,5))+([5] if N>=48 else [])      # scales L = 2^{j/2}
sc={j:2.0**(j/2) for j in range(0,jb[-1]+3)}
base=[sc[j] for j in jb]; allL=[sc[j] for j in sorted(set(jb)|set(j+2 for j in jb))]
dbl={sc[j]:sc[j+2] for j in jb}
n1=N*N
p=2*np.pi*np.fft.fftfreq(N)
P1,P2=np.meshgrid(p,p,indexing='ij')
xi=np.stack([np.exp(1j*P1)-1,np.exp(1j*P2)-1]); n2=(np.abs(xi)**2).sum(0)
Ks=np.zeros((2,2,N,N),complex); m=n2>0
for i in range(2):
    for j in range(2): Ks[i,j][m]=xi[i][m]*np.conj(xi[j][m])/n2[m]
idx=np.arange(N); X1,X2=np.meshgrid(idx,idx,indexing='ij'); X1=X1.ravel(); X2=X2.ravel()
d1=(X1[:,None]-X1[None,:])%N; d2=(X2[:,None]-X2[None,:])%N
def Tsym(L): return Ks*(1-np.exp(-2*L*L*n2))
def matT(L):
    k=np.fft.ifft2(Tsym(L),axes=(-2,-1)).real
    return np.block([[k[i,j][d1,d2] for j in range(2)] for i in range(2)])
def mult(sym,f):      # sym: (2,2,N,N) or (N,N); f: (2*n1, c)
    c=f.shape[1]; F=np.fft.fft2(f.reshape(2,N,N,c),axes=(1,2))
    G=np.einsum('ijab,jabc->iabc',sym,F) if sym.ndim==4 else sym[None,:,:,None]*F
    return np.fft.ifft2(G,axes=(1,2)).reshape(2*n1,c)
def fields(it):
    r=np.random.default_rng(1000*seed+it); a=np.where(r.random((2,N,N))<.5,lam,1.0); return (1-a).reshape(-1)
T={L:matT(L) for L in allL}
def D_of(b,L):
    R=np.linalg.inv(np.eye(2*n1)-T[L]*b[None,:]); return b[:,None]*R
def symbol_of_mean(D):  # translation average of the kernel of D -> symbol (2,2,N,N)
    out=np.zeros((2,2,N,N),complex)
    for i in range(2):
        for j in range(2):
            A=D[i*n1:(i+1)*n1,j*n1:(j+1)*n1]
            k=np.bincount((d1*N+d2).ravel(),weights=A.ravel(),minlength=n1)/n1
            out[i,j]=np.fft.fft2(k.reshape(N,N))
    return out
t0=time.time()
M={L:0 for L in allL}
for it in range(ns):
    b=fields(it)
    for L in allL: M[L]=M[L]+symbol_of_mean(D_of(b,L))/ns
print('means done %.0fs'%(time.time()-t0),flush=True)
ncol=min(n1,256)
Yg={L:{} for L in base}; Nd={L:[] for L in base}; No={L:[] for L in base}; ENs={L:[] for L in base}
for it in range(ns):
    b=fields(it); D={L:D_of(b,L) for L in allL}
    for L in base:
        S=np.exp(-L*L*n2); Sh=np.exp(-L*L*n2/4)
        mu=np.zeros((N,N)); ML=M[L]
        nn=np.zeros((2,N,N),complex); nn[:,m]=xi[:,m]/np.sqrt(n2[m])
        mu=np.einsum('iab,ijab,jab->ab',np.conj(nn),ML,nn).real
        U=Ks/(1-S**2*mu)
        W=lambda f: D[L]@f-mult(ML,f)
        ks=[k for k in range(0,N//2) if 2*np.pi*k/N<=1/L]
        g=[]
        for k in ks:
            e=np.exp(2j*np.pi*k*X1/N); nv=np.array([1.0,0.0]) # p along e1: n(p) is a multiple of e1
            g.append(np.concatenate([nv[0]*e,nv[1]*e]))
        g=np.array(g).T
        Kc=Ks.copy()
        SWS=lambda f: mult(S,W(mult(S,f)))
        # Y g = K Q S W Q H W g , H = S U S
        v=mult(S,W(g)); w=mult(S,mult(U,v)); y=mult(Kc*S,W(w))
        for i,k in enumerate(ks): Yg[L].setdefault(k,[]).append(y[:,i])
        # N
        rr=np.random.default_rng(7*it+1); cols=rr.choice(n1,ncol,replace=False)
        E=np.zeros((2*n1,ncol)); E[cols,np.arange(ncol)]=1
        P=Tsym(dbl[L])-Tsym(L)
        q=W(mult(Sh,E)); r=mult(P,q); r=r+mult(P,D[dbl[L]]@r)
        z=mult(Sh,W(r)).real[:n1]        # (1,1) entries of S_{L/2} N S_{L/2}, columns 'cols'
        rs=int(round(L))
        ii=np.arange(ncol)
        Nd[L].append(z[cols,ii]); No[L].append(z[((X1[cols]+rs)%N)*N+X2[cols],ii])
    print('sample',it,'%.0fs'%(time.time()-t0),flush=True)
print('N=%d lam=%g samples=%d seed=%d'%(N,lam,ns,seed))
for L in base:
    s=[]
    for k in Yg[L]:
        A=np.array(Yg[L][k]);                      # samples x 2n1
        ph=np.exp(2j*np.pi*k*X1/N); B=A.reshape(ns,2,n1)*np.conj(ph)[None,None]
        mean=B.mean(axis=(0,2)); v2=(np.abs(B-mean[None,:,None])**2).sum(1).mean()
        s.append((v2,k))
    v2,k=max(s)
    dg=np.concatenate(Nd[L]); of=np.concatenate(No[L])
    print('L=%.3f  max_{|p|<=1/L} E|Yg|^2=%.3e (k=%d)  *L^4=%.4f | std N(x,x)=%.3e *L^4=%.4f  E N(x,x)*L^4=%.4f  std N(x,x+Le1)*L^4=%.4f'
          %(L,v2,k,v2*L**4,dg.std(),dg.std()*L**4,dg.mean()*L**4,of.std()*L**4))
