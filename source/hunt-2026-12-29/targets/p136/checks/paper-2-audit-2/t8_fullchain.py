"""Toy model of the whole chain in the FULL space H of Section 4 (all regular, weak and switch modes, all permanent harmonics, all tent harmonics):
   H = |p|^2/2 - G(x) = 1/8,  G = sum_k c_k (1-cos k.x),  c_k = Wp (permanent), mu (k^A,k^B), -mu/2 (k^P,k^M)   (coefficients independent of p).
   Minimise the action over all curves with end points c_0, c_{N+1}; start = polygon.   EVIDENCE ONLY."""
import numpy as np, sys, time
from fractions import Fraction as Fr
exec(open('t1_finite.py').read().split('# (C2)')[0].replace('print(','(lambda *a,**k:None)('))
import inspect
def build(m):
    reg=[n for n in range(44) if n not in weak and n not in sw]
    modes=[44*j+n for j in range(m+1) for n in range(44) if n not in sw]+[44*m+n for n in sw]
    idx={n:i for i,n in enumerate(modes)}; nA=len(modes)
    def vec(k,sh=0):
        v=np.zeros(nA)
        for n,c in k.items(): v[idx[n+44*sh]]+=c
        return v
    per=set(); 
    for j in range(m):
        for k in K0:
            kk=tuple(sorted((n+44*j,c) for n,c in k.items()))
            nn=tuple((n,-c) for n,c in kk)
            if nn not in per: per.add(kk)
    P=[vec(dict(k)) for k in per]
    P+=[vec(L1,j) for j in range(m+1)]+[vec(L2,j-1) for j in range(1,m+1)]+[vec(L3,j-1) for j in range(1,m+1)]+[vec(S0,m),vec(S1,m)]
    tent=[(vec(KA,j),vec(KB,j),vec(KP,j),vec(KM,j)) for j in range(m+1)]
    Nn=[]
    for j in range(m+1):
        r=np.zeros(nA); w=np.zeros(nA)
        for n in range(44):
            if n in sw: continue
            (w if n in weak else r)[idx[44*j+n]]=1
        Nn+=[r,w]
    s=np.zeros(nA); 
    for n in sw: s[idx[44*m+n]]=1
    a=np.array(modes,float); Nn+=[s,(a%2),a/44/m,(a/44/m)**2]
    Q,_=np.linalg.qr(np.array(Nn).T); U,S,Vt=np.linalg.svd(np.eye(nA)-Q@Q.T); E=U[:,S>0.5]
    al,be,ga,ze=[dict(pat[q]) for q in 'abgz']
    def v(z,y):
        y=list(y)+[0.]; out=np.zeros(nA)
        for j in range(m+1):
            A_=y[j+1]-y[j]; B_=y[j+1]+y[j]-2.0**-j*z
            for pt,co in ((al,A_),(be,B_),(ga,y[j+1]),(ze,2.0**-j*z)): out+=co*vec(pt,j)
        return out
    return modes,idx,E,np.array(P),tent,v

def prep(m,Wp,mu):
    modes,idx,E,P,tent,v=build(m)
    K=[];c=[]
    for k in P: K.append(k@E); c.append(Wp)
    for A_,B_,P_,M_ in tent:
        for k,co in ((A_,mu),(B_,mu),(P_,-mu/2),(M_,-mu/2)): K.append(k@E); c.append(co)
    return modes,idx,E,np.array(K),np.array(c),v,len(P)

def act(X,h,K,c,hess):
    D=np.diff(X,axis=0); mid=.5*(X[1:]+X[:-1]); ph=mid@K.T
    G=(1-np.cos(ph))@c; S=(D**2).sum()/(2*h)+h*(G+.125).sum()
    gm=(np.sin(ph)*c)@K; g=np.zeros_like(X); g[1:]+=D/h+.5*h*gm; g[:-1]+=-D/h+.5*h*gm
    H=None
    if hess:
        w=np.cos(ph)*c; H=np.empty((len(mid),K.shape[1],K.shape[1]))
        for n in range(len(mid)): H[n]=(K.T*w[n])@K
    return S,g[1:-1],G,H

def newton(X,h,K,c,maxit=60,tol=1e-8,verbose=True):
    from scipy.linalg import cho_factor,cho_solve,cholesky,solve_triangular
    n,d=X.shape; nn=n-2; I=np.eye(d); shift=1e-2
    S,g,G,H=act(X,h,K,c,True)
    for it in range(maxit):
        gn=np.abs(g).max()
        if verbose: print('    it %d S=%.8f |g|=%.2e shift=%.1e'%(it,S,gn,shift),flush=True)
        if gn<tol: break
        while True:
            try:
                Ls=[];Bs=[];ys=[];prev=None
                for k in range(nn):
                    Dk=(2/h+shift)*I+.25*h*(H[k]+H[k+1]); r=-g[k]
                    if k>0:
                        Of=-I/h+.25*h*H[k]                      # coupling k-1,k
                        W=solve_triangular(Ls[-1],Of,lower=True,check_finite=False)
                        Dk=Dk-W.T@W; r=r-W.T@ys[-1]; Bs.append(W)
                    L=np.linalg.cholesky(Dk); Ls.append(L); ys.append(solve_triangular(L,r,lower=True,check_finite=False))
                s=np.empty((nn,d)); x=solve_triangular(Ls[-1].T,ys[-1],lower=False,check_finite=False); s[-1]=x
                for k in range(nn-2,-1,-1):
                    x=solve_triangular(Ls[k].T,ys[k]-Bs[k]@x,lower=False,check_finite=False); s[k]=x
                ok=True
            except np.linalg.LinAlgError: ok=False
            if ok:
                sm=np.linalg.norm(s,axis=1).max()
                if sm>.7: s*=.7/sm
                Y=X.copy(); Y[1:-1]+=s; S1,g1,G1,_=act(Y,h,K,c,False)
                if S1<=S+1e-12*abs(S): break
            shift=max(5*shift,1e-10)
            if shift>1e6: return X,S,gn,False
        X=Y; S,g,G,H=act(X,h,K,c,True); shift=max(shift/8,1e-13)
    return X,S,gn,gn<tol*100

def run(m,Wp,mu,h=1.0):
    modes,idx,E,K,c,v,nper=prep(m,Wp,mu); d=E.shape[1]
    N=2**(m-1); Vs=[]
    for i in range(N+1):
        t=[Fr(i,2**m)]
        for j in range(m): t.append(min(t[-1],Fr(1,2**j)-t[-1]))
        Vs.append(v(1.0,[float(x) for x in t]))
    V=np.array(Vs)@E; assert np.allclose(V@E.T,np.array(Vs))
    B1=np.array([v(1.0,[0]*(m+1))]+[v(0.0,[float(i==l) for i in range(m+1)]) for l in range(m+1)])@E   # basis of V_1 (z,y)
    Gr=np.linalg.inv(B1@B1.T); co=lambda X:(X@B1.T)@Gr
    ev=np.linalg.eigvalsh((K[:nper].T@K[:nper])); print('m=%d dim H=%d, permanent %d, zero modes of the permanent part %d (=dim V_1=%d), next eigenvalue %.4f'%(m,d,nper,(ev<1e-8).sum(),m+2,ev[ev>1e-8][0]))
    C=[np.zeros(d)]
    for i in range(N+1): C.append(C[-1]+2*np.pi*2**m*V[i])
    pts=[C[0][None]]
    for e in range(N+1):
        L=np.linalg.norm(C[e+1]-C[e]); k=int(round(L/(.5*h))); pts.append(C[e]+(C[e+1]-C[e])*(np.arange(1,k+1)[:,None]/k))
    X=np.concatenate(pts); t0=time.time(); X,S,gn,ok=newton(X,h,K,c)
    q=co(X); z=q[:,0]; Qn=np.linalg.norm(X-q@B1,axis=1); ys=[]
    for e in range(1,N+1):
        zc=co(C[e])[0]; k=min(max(np.searchsorted(z,zc),1),len(z)-1); w=(zc-z[k-1])/(z[k]-z[k-1])
        qq=q[k-1]+w*(q[k]-q[k-1])-co(C[e]); ys.append(np.abs(qq[1:]).max())
    p=np.diff(X,axis=0)/h; G=act(X,h,K,c,False)[2]; en=.5*(p**2).sum(1)-G; p38=(p@E.T)[:,idx[38]]
    # p from the discrete momentum
    print('  RESULT m=%d Wp=%g mu=%g sqrt(mu)2^m=%.2f N=%d pts=%d conv=%s |g|=%.1e max|y(xi_i)|=%.3f max|Q|=%.4f z monotone=%s E in [%.4f,%.4f] |p-p_0|=%.4f |p-p_N|=%.4f J38: %.4f -> %.4f rho_N=%.4f (%.0fs)'%(
       m,Wp,mu,mu**.5*2**m,N,len(X),ok,gn,max(ys),Qn.max(),bool((np.diff(z)>0).all()),en.min(),en.max(),
       np.linalg.norm(p[0]-.5*V[0]/np.linalg.norm(V[0])),np.linalg.norm(p[-1]-.5*V[N]/np.linalg.norm(V[N])),p38[0],p38[-1],.5/np.linalg.norm(V[N]),time.time()-t0),flush=True)

if __name__=='__main__':
    m=int(sys.argv[1]); 
    for a in sys.argv[2:]:
        Wp,mu=map(float,a.split(',')); run(m,Wp,mu)
