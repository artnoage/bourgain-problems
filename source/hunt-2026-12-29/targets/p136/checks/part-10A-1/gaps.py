"""Finite gap potentials of period 1, mean value 0, with given actions I_1..I_N (gaps 1..N open).
Own code of the audit.  Everything is computed on the gaps (Gauss-Chebyshev), no integral over a band.
T = prod (l-tau_j).  P/T = 1+sum x_j/(l-tau_j),  Q/T = l+c+sum y_j/(l-tau_j),  p/T = sum z_j/(l-tau_j).
On G_k:  psi_k = (l-l0)^(-1/2) prod_{j!=k} (1-gam_j^2/(4(l-tau_j)^2))^(-1/2) > 0,  d alpha_k = arcsine measure (mass pi).
w/sqrt(l-l0) = 1 + (1/pi) sum int_{G_k} v/sqrt(s-l0) ds/(s-l);  E/sqrt(l-l0) = l+l0/2 + (1/pi) sum int eta/sqrt(s-l0) ds/(s-l).
"""
import numpy as np
PI=np.pi

class Curve:
    def __init__(s,l0,tau,gam,q=24):
        s.l0=l0; s.tau=np.asarray(tau,float); s.gam=np.asarray(gam,float); s.N=N=len(s.tau); s.q=q
        th=(np.arange(q)+0.5)*PI/q; s.th=th; ct=np.cos(th); st=np.sin(th); s.ct=ct; s.st=st
        s.off=0.5*s.gam[:,None]*ct[None,:]                       # l - tau_k
        L=s.L=s.tau[:,None]+s.off
        D=L[:,:,None]-s.tau[None,None,:]                          # l - tau_j
        for k in range(N): D[k,:,k]=1.0
        s.D=D
        r=1-(s.gam[None,None,:]/(2*D))**2
        for k in range(N): r[k,:,k]=1.0
        s.psi=np.exp(-0.5*np.log(r).sum(2))/np.sqrt(L-l0)
        # matrix  A_kj: mean over alpha_k (weight pi/q) of psi*(off/(l-tau_j)) (j!=k), psi (j=k)
        C=s.off[:,:,None]/D
        for k in range(N): C[k,:,k]=1.0
        s.C=C
        s.A=(s.psi[:,:,None]*C).mean(1)
        s.x=np.linalg.solve(s.A,-(s.psi*s.off).mean(1))
        sumb=l0+2*s.tau.sum()
        s.c=-0.5*sumb+s.tau.sum()                                  # Q = l^{N+1}+(c-sum tau)l^N.., = -sum(b)/2
        s.y=np.linalg.solve(s.A,-(s.psi*s.off*(L+s.c)).mean(1))
        # v and eta on the gaps: v' = -(1/2) [off*P/T] psi / sqrt(..);  d l = -gam/2 sin th d th ; sqrt(..)=gam/2 sin th
        a =s.psi*(s.off+(C*s.x[None,None,:]).sum(2))
        b =s.psi*(s.off*(L+s.c)+(C*s.y[None,None,:]).sum(2))
        s.v=s._int(0.5*a); s.eta=s._int(1.5*b)
        s.I=2*(s.off*a).mean(1)/2                                  # (1/pi) int off*[..]psi d alpha
        rt=np.sqrt(L-l0); s.rt=rt
        s.wk=(1+s._cauchy(s.v/rt))/(1/rt).mean(1)
        s.ek=(L.mean(1)+l0/2+s._cauchy(s.eta/rt))/(1/rt).mean(1)
        s.mean=s.x.sum()+l0/2                                      # =0 iff mean value 0
    def _int(s,a):
        """primitive in theta, dv/dth = +a(th) with v(th=0)=0=v(pi) (d l=-gam/2 sin th dth, v'=-a/(gam/2 sin th))"""
        q=s.q; m=np.arange(1,q)
        c=(2.0/q)*a@np.cos(np.outer(s.th,m))                       # a = sum c_m cos(m th), c_0=0
        return (c/m)@np.sin(np.outer(m,s.th))
    def _cauchy(s,f):
        """mean over the arcsine law of G_k of (1/pi) sum_{j!=k} int_{G_j} f ds/(s-l)"""
        N,q=s.N,s.q
        W=0.5*s.gam[:,None]*s.st[None,:]*(PI/q)*f                   # ds weights
        out=np.zeros(N)
        for k in range(N):
            for j in range(N):
                if j!=k: out[k]+=(W[j][None,:]/(s.L[j][None,:]-s.L[k][:,None])).sum(1).mean()
        return out/PI
    def eval_ratio(s,l,co,poly):
        """value at points l (array) of  (poly + sum co_j/(l-tau_j))"""
        return poly+(co[None,:]/(l[:,None]-s.tau[None,:])).sum(1)
    def zeros(s):
        """mu_k: zero of off*(P/T) in G_k ; bisection"""
        N=s.N; mu=np.zeros(N)
        def g(k,o):
            d=s.tau[k]+o-s.tau; d[k]=1.0
            t=o/d; t[k]=1.0
            return o+(s.x*t).sum()
        for k in range(N):
            a,b=-0.5*s.gam[k],0.5*s.gam[k]
            fa=g(k,a)
            for _ in range(200):
                c=0.5*(a+b); fc=g(k,c)
                if fa*fc<=0: b=c
                else: a,fa=c,fc
                if b-a<1e-17*max(1,abs(s.gam[k])): break
            mu[k]=0.5*(a+b)
        s.muo=mu; return mu          # offset mu_k - tau_k
    def second(s):
        """rho_k, matrix X_{k,n} = i*wdot(mu_k) for h=e_n, M = -D^2H* = 48 X^T diag(-rho) X"""
        N=s.N; mo=s.zeros(); rho=np.zeros(N); X=np.zeros((N,N))
        # z for h=e_n:  int psi[z_k+off sum..] d alpha = -(pi/2) h_k  -> A z = -h/2
        Z=np.linalg.solve(s.A,-0.5*np.eye(N))
        for k in range(N):
            o=mo[k]; l=s.tau[k]+o; d=l-s.tau; d[k]=1.0; t=o/d; t[k]=1.0
            # off*P/T at mu_k = 0; derivative of off*P/T
            dt=(1/d-o/d**2); dt[k]=0.0
            dP=1+(s.x*dt).sum()
            Qv=o*(l+s.c)+(s.y*t).sum()
            rho[k]=Qv/dP
            r=1-(s.gam/(2*d))**2; r[k]=1.0
            psi=np.exp(-0.5*np.log(r).sum())/np.sqrt(l-s.l0)
            X[k]=(t@Z)*psi/np.sqrt((0.5*s.gam[k])**2-o**2)
        s.rho=rho; s.X=X
        return 48*X.T@((-rho)[:,None]*X)

def solve(I,q=24,x0=None,tol=1e-13,verbose=False,maxit=40):
    """Newton for (l0,tau,gam) with w_k=pi k, mean 0, I_k given."""
    I=np.asarray(I,float); N=len(I); n=np.arange(1,N+1)
    if x0 is None:
        x0=np.concatenate([[0.0],(PI*n)**2,np.sqrt(8*PI*n*I)])
    def res(x):
        c=Curve(x[0],x[1:N+1],x[N+1:],q)
        return np.concatenate([[c.mean],(c.wk-PI*n)*2*PI*n,(c.I-I)*8*PI*n/np.maximum(x[N+1:],1e-300)/2]),c
    x=x0.copy()
    f,c=res(x)
    for it in range(maxit):
        J=np.zeros((2*N+1,2*N+1))
        for i in range(2*N+1):
            h=1e-6*max(1.0,abs(x[i])) if i<=N else 1e-6*abs(x[i])
            xp=x.copy(); xm=x.copy(); xp[i]+=h; xm[i]-=h
            J[:,i]=(res(xp)[0]-res(xm)[0])/(2*h)
        dx=np.linalg.solve(J,-f)
        s=1.0
        while True:
            xn=x+s*dx
            ok=np.all(xn[N+1:]>0)
            if ok:
                ed=np.concatenate([[xn[0]],np.column_stack([xn[1:N+1]-xn[N+1:]/2,xn[1:N+1]+xn[N+1:]/2]).ravel()])
                ok=np.all(np.diff(ed)>0)
            if ok: break
            s*=0.5
            if s<1e-6: raise RuntimeError("step")
        x=xn; f,c=res(x)
        if verbose: print(it,s,np.abs(f).max())
        if np.abs(f).max()<tol*max(1,(PI*N)**2): break
    return x,c,np.abs(f).max()
