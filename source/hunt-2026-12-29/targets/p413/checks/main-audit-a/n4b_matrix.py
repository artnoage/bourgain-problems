# N4b: Lemma 8.1 for random matrix families. T(u) real symmetric, That(u)=uG-E+R(u) = compression of codimension r.
# measures the sharp constant c in |{|F|<exp(-cK(Xi+n+1))}| = (n+2) rho e^{-K},  n=2r ; also verifies (8.1) by counting zeros.
import numpy as np
rng=np.random.default_rng(11)
rho=1.0; us=1/64
def adapt(fun,a,b,sing,n0=20001):
    g=[np.linspace(a,b,n0)]
    sing=np.asarray(sing)
    if len(sing):
        off=np.concatenate([np.logspace(-13,-2,45),-np.logspace(-13,-2,45)])
        g.append(np.clip((sing[:,None]+off[None,:]).ravel(),a,b))
    g=np.unique(np.concatenate(g)); m=(g[1:]+g[:-1])/2; return m,np.diff(g)
def sharp(lf,wd,Xi,n,Ks=(1,2,3,5,8,12)):
    o=np.argsort(lf); cum=np.cumsum(wd[o]); l=lf[o]; c=0
    for K in Ks:
        i=np.searchsorted(cum,(n+2)*rho*np.exp(-K)); c=max(c,-l[min(i,len(l)-1)]/(K*(Xi+n+1)))
    return c
print('--- explicit family: S1(u)=A0+uA1-sum_a y_a y_a^T/(u g_a-E)')
for P in (10,100,1000,10000):
    for r in (1,2,4):
        cm=0
        for rep in range(40):
            gmin=10.0**(-rng.uniform(0,1.5)); g=rng.uniform(gmin,1,P)
            if rep%3==0: g=np.repeat(rng.uniform(gmin,1,max(1,P//10)),10)[:P]
            E=rng.choice([-1,1])*us*g.min()*10.0**(-rng.uniform(0,3))
            y=rng.normal(size=(P,r))*np.exp(-rng.uniform(0,6,size=(P,1)))
            y*=np.exp(-rng.uniform(0,8))/np.sqrt((y**2).sum())
            A0=rng.normal(size=(r,r)); A0=(A0+A0.T)*np.exp(-rng.uniform(0,20)); A1=rng.normal(size=(r,r)); A1=(A1+A1.T)*np.exp(-rng.uniform(0,3))
            if rep%4==1: A0*=0
            def F(u):
                u=np.asarray(u,dtype=complex); out=np.empty(len(u),complex)
                for s in range(0,len(u),2000):
                    v=u[s:s+2000]; w=1/(v[:,None]*g[None,:]-E)
                    S=A0[None]+v[:,None,None]*A1[None]-np.einsum('ua,ai,aj->uij',w,y,y,optimize=True)
                    out[s:s+2000]=np.linalg.det(S)
                return out
            Mx=np.log(abs(F(0.5*np.exp(2j*np.pi*np.arange(64)/64)))).max()
            u1=np.concatenate([np.linspace(1/32,1/16,20),-np.linspace(1/32,1/16,20)])
            v=np.log(abs(F(u1))).max(); sh=-(Mx+v)/2; Xi=max(1,Mx+sh)
            poles=np.unique(E/g); 
            sel=poles if len(poles)<=300 else rng.choice(poles,300,replace=False)
            m,wd=adapt(F,-1/16,1/16,np.concatenate([sel,[0]]),n0=4001 if P>=1000 else 20001)
            lf=np.log(np.abs(F(m))+1e-300)+sh
            cm=max(cm,sharp(lf,wd,Xi,2*r))
        print('P',P,'r',r,'sharp c =',round(cm,4),flush=True)
print('--- dense family T(u)=T0+uT1+u^2T2, That=uG-E+small R(u)')
for P in (8,30,80):
    for r in (1,2,3):
        cm=0; ok=0; tot=0; wd_def=0
        for rep in range(12):
            g=rng.uniform(.3,1,P); E=rng.choice([-1,1])*us*.2*10.0**(-rng.uniform(0,1.5))
            def sym(n,s): a=rng.normal(size=(n,n)); a=a+a.T; return s*a/np.linalg.norm(a,2)
            R0,R1,R2=sym(P,abs(E)*.2),sym(P,.05),sym(P,.3)
            N=P+r; T0=np.zeros((N,N)); T1=np.zeros((N,N)); T2=np.zeros((N,N))
            T0[r:,r:]=R0-E*np.eye(P); T1[r:,r:]=np.diag(g)+R1; T2[r:,r:]=R2
            Y0=rng.normal(size=(r,P))*np.exp(-rng.uniform(0,6)); Y1=rng.normal(size=(r,P))*.3
            Y0/=max(1,np.linalg.norm(Y0,2)); Y1/=np.linalg.norm(Y1,2)
            T0[:r,r:]=Y0;T0[r:,:r]=Y0.T;T1[:r,r:]=Y1;T1[r:,:r]=Y1.T
            T0[:r,:r]=sym(r,np.exp(-rng.uniform(0,10))); T1[:r,:r]=sym(r,1)
            Tm=lambda u:T0[None]+u[:,None,None]*T1[None]+(u**2)[:,None,None]*T2[None]
            def lF(u):
                u=np.asarray(u); A=Tm(u); return np.linalg.slogdet(A)[1]-np.linalg.slogdet(A[:,r:,r:])[1]
            c=0.5*np.exp(2j*np.pi*np.arange(64)/64)
            Mx=lF(c).max(); u1=np.linspace(1/32,1/16,20); v=max(lF(u1).max(),lF(-u1).max()); sh=-(Mx+v)/2; Xi=max(1,Mx+sh)
            # zeros of det T, det That : polynomial eigenproblem by linearisation
            import scipy.linalg as sl
            def zeros(A0,A1,A2):
                n=len(A0); I=np.eye(n); Z=np.zeros((n,n))
                w=sl.eigvals(np.block([[Z,I],[-A0,-A1]]),np.block([[I,Z],[Z,A2]])); return w
            zg=zeros(T0[r:,r:],T1[r:,r:],T2[r:,r:]); zg=zg[abs(zg)<.2]; assert abs(zg.imag).max()<1e-9
            zf=zeros(T0,T1,T2); zf=zf[abs(zf)<.2]; zfr=np.sort(zf[abs(zf.imag)<1e-10].real); zg=np.sort(zg.real)
            a=np.searchsorted(zfr,zg+1e-12,side='right')-np.arange(1,len(zg)+1); b=np.searchsorted(zfr,zg-1e-12,side='left')-np.arange(len(zg))
            wd_def=min(wd_def,(a-np.maximum.accumulate(b)).min()); assert (abs(zg)<us).all(),(abs(zg).max(),us)
            m,wd=adapt(None,-1/16,1/16,np.concatenate([zfr[abs(zfr)<1/16],[0]]),n0=3001)
            lf=np.concatenate([lF(m[i:i+1000]) for i in range(0,len(m),1000)])+sh
            cm=max(cm,sharp(lf,wd,Xi,2*r))
        print('P',P,'r',r,'worst defect seen',wd_def,'(allowed',-2*r,') sharp c =',round(cm,4),flush=True)
