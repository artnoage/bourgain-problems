#!/usr/bin/env python3
"""Audit B, item (f): the chain of 15.10 in the reduced model on V_1 (Q=0, equal constant amplitudes):
   length = int sqrt(1/4+2wU)|dx|,  U=sum_j (1-cos a_j)(1-cos b_j),  x=v(z,y(z)) written as a graph over z.
F_* - const = sum_i (p_{i-1}-p_i).v(0,xi_i) + sum_i excess_i,  p_i=v_i/(2|v_i|), xi_i in the box |y|_inf<=R  (R plays the role of 1/10).
Damped Newton method (banded Cholesky) with an active set for the box constraints; many random starts with xi_i on the boundary of the box.
Question 1: is the constrained minimum in the interior (Step 1)?  Question 2: is it the same for all starts?
Question 3: when does it break (2^-m not << w^(1/2))?"""
import numpy as np, sys, time
from scipy.linalg import cholesky_banded, cho_solve_banded
def theta(x,m):
    t=[x]
    for j in range(m): t.append(min(t[-1],2.0**-j-t[-1]))
    return np.array(t)
def metric(m):
    n=m+2; M=np.zeros((n,n))
    for j in range(m+1):
        yj=np.zeros(n); yj[1+j]=1; y1=np.zeros(n)
        if j<m: y1[2+j]=1
        z=np.zeros(n); z[0]=2.0**-j
        for c in (y1-yj,y1+yj-z,y1,z): M+=10*np.outer(c,c)
    return M
class Chain:
    def __init__(s,m,w,i0,i1,h=.2,R=.5,wj=None):
        """edges i0..i1, corners i0+1..i1; ends fixed at the lattice points"""
        s.m,s.w,s.R=m,w,R; s.M=m+1; s.edges=list(range(i0,i1+1)); s.n=int(np.ceil(2*np.pi*2**m/h)); s.h=2*np.pi*2**m/s.n
        s.G=metric(m); s.th=[theta(i*2.0**-m,m) for i in s.edges]
        s.v=[np.concatenate([[1],t]) for t in s.th]; s.nrm=[np.sqrt(v@s.G@v) for v in s.v]; s.p=[s.G@v/(2*l) for v,l in zip(s.v,s.nrm)]
        s.K=s.n*len(s.edges); s.pc=np.repeat(np.array(s.p),s.n,axis=0)
        s.zm=(np.arange(s.K)+.5)*s.h                                    # z measured from g_{i0}: phases are 2pi-periodic there
        s.poly=np.vstack([np.zeros(m+1)]+[np.outer(np.arange(1,s.n+1)*s.h,t) for t in s.th])
        for e in range(1,len(s.edges)): s.poly[e*s.n+1:(e+1)*s.n+1]+=s.poly[e*s.n]
        s.cor=[e*s.n for e in range(1,len(s.edges))]
        A=np.zeros((m+1,m+1)); B=np.zeros((m+1,m+1)); s.dz=2.0**-np.arange(m+1)
        for j in range(m+1):
            A[j,j]-=1; B[j,j]+=1
            if j<m: A[j,j+1]+=1; B[j,j+1]+=1
        s.A,s.B=A,B; s.wj=np.ones(m+1) if wj is None else wj
        s.gain=np.array([s.p[e-1][1:]-s.p[e][1:] for e in range(1,len(s.edges))])
    def F(s,y,order=2):
        w=s.w; d=np.diff(y,axis=0); ym=.5*(y[1:]+y[:-1]); a=ym@s.A.T; b=ym@s.B.T-s.zm[:,None]*s.dz
        ca,sa,cb,sb=np.cos(a),np.sin(a),np.cos(b),np.sin(b); U=((1-ca)*(1-cb))@s.wj; S=np.sqrt(.25+2*w*U)
        X=np.empty((s.K,s.M+1)); X[:,0]=s.h; X[:,1:]=d; XG=X@s.G; N2=(XG*X).sum(1); N=np.sqrt(N2); pn=(s.pc*X).sum(1)
        ex=2*w*U/(S+.5)*N+(N2/4-pn*pn)/(N/2+pn)
        xi=np.array([y[c]-s.poly[c] for c in s.cor]).reshape(-1,s.M)
        f=ex.sum()+(s.gain*xi).sum()
        if order==0: return f
        Ua=(sa*(1-cb))*s.wj; Ub=((1-ca)*sb)*s.wj; Uy=Ua@s.A+Ub@s.B; Sm=w*Uy/S[:,None]
        Nd=XG[:,1:]/N[:,None]; gm=.5*Sm*N[:,None]; gd=S[:,None]*Nd-s.pc[:,1:]
        g=np.zeros_like(y); g[1:]+=gm+gd; g[:-1]+=gm-gd
        for c,q in zip(s.cor,s.gain): g[c]+=q
        if order==1: return f,g,ex,xi
        Uaa=ca*(1-cb)*s.wj; Uab=sa*sb*s.wj; Ubb=(1-ca)*cb*s.wj
        A,B=s.A,s.B
        Uyy=np.einsum('kj,ja,jb->kab',Uaa,A,A,optimize=True)+np.einsum('kj,ja,jb->kab',Ubb,B,B,optimize=True)
        T=np.einsum('kj,ja,jb->kab',Uab,A,B,optimize=True); Uyy+=T+T.transpose(0,2,1)
        Smm=w*Uyy/S[:,None,None]-np.einsum('ka,kb->kab',Sm,Sm)/S[:,None,None]
        Ndd=(s.G[None,1:,1:]-np.einsum('ka,kb->kab',Nd,Nd))/N[:,None,None]
        Hmm=Smm*N[:,None,None]; Hmd=np.einsum('ka,kb->kab',Sm,Nd); Hdd=S[:,None,None]*Ndd; Hs=.5*(Hmd+Hmd.transpose(0,2,1))
        LL=.25*Hmm-Hs+Hdd; RR=.25*Hmm+Hs+Hdd; LR=.25*Hmm+.5*(Hmd-Hmd.transpose(0,2,1))-Hdd
        Dg=np.zeros((s.K+1,s.M,s.M)); Dg[:-1]+=LL; Dg[1:]+=RR
        return f,g,Dg,LR
    def banded(s,Dg,LR,fixed):
        M=s.M; n=(s.K-1)*M; ab=np.zeros((2*M,n)); D=Dg[1:-1]; O=LR[1:-1]      # interior nodes; LR[k][a,b]: node k (a), node k+1 (b)
        for a in range(M):
            for b in range(M):
                if a>=b: ab[a-b,b::M]=D[:,a,b]
                ab[M+b-a,a:n-M:M]=O[:,a,b]                                 # row (k+1,b), column (k,a)
        if len(fixed):
            for q in fixed:
                ab[1:,q]=0; ab[0,q]=1
                for r in range(1,min(2*M,q+1)): ab[r,q-r]=0
        return ab
    def minimize(s,y,maxit=400,verbose=False):
        lam=1e-3; f,g,D,O=s.F(y); lo=[]; cors=np.array(s.cor,int)
        def bnd(): 
            return s.poly[cors]-s.R,s.poly[cors]+s.R
        L,H=bnd()
        for it in range(maxit):
            yc=y[cors]; gc=g[cors]; act=((yc<=L+1e-13)&(gc>0))|((yc>=H-1e-13)&(gc<0))
            fixed=[(cors[e]-1)*s.M+a for e,a in zip(*np.nonzero(act))]
            rhs=-g[1:-1].ravel().copy(); rhs[fixed]=0; ab=s.banded(D,O,fixed); dg=ab[0].copy()
            while True:
                ab[0]=dg+lam*np.abs(dg)
                try: cb=cholesky_banded(ab,lower=True,check_finite=False); break
                except np.linalg.LinAlgError: lam=max(4*lam,1e-8)
            st=cho_solve_banded((cb,True),rhs,check_finite=False).reshape(-1,s.M)
            t=1.0; ok=False
            while t>1e-10:
                yn=y.copy(); yn[1:-1]+=t*st; yn[cors]=np.clip(yn[cors],L,H); fn=s.F(yn,0)
                if fn<f-1e-14*abs(f): ok=True; break
                t/=3
            if not ok:
                if lam>1e6 or np.abs(rhs).max()<1e-9: break
                lam=max(10*lam,1e-8); 
                if np.abs(st).max()<1e-10: break
                continue
            df=f-fn; y=yn; f,g,D,O=s.F(y); lam=lam/5 if t==1 else lam
            if lam<1e-10: lam=0
            if verbose: print(it,f,df,t,lam,len(fixed),flush=True)
            if df<1e-13*max(1,abs(f)) and np.abs(st).max()<1e-7: break
        return f,y
    def start(s,xi,tap,noise=0,rng=None):
        y=s.poly.copy(); k=np.arange(s.K+1)
        for c,x in zip(s.cor,xi): y+=np.maximum(0,1-np.abs(k-c)*s.h/tap)[:,None]*x
        if noise:
            q=rng.normal(size=(s.K//200+2,s.M))*noise; kk=np.linspace(0,1,len(q)); q=np.array([np.interp(k/s.K,kk,q[:,a]) for a in range(s.M)]).T
            env=np.minimum(1,np.min([np.abs(k-c) for c in [0]+s.cor+[s.K]],axis=0)*s.h/20); y+=q*env[:,None]
        return y
def run(m,w,i0,i1,R,starts,seed=0,h=.2,noise=0,wj=None):
    rng=np.random.default_rng(seed); c=Chain(m,w,i0,i1,h=h,R=R,wj=wj); t0=time.time(); res=[]
    print("m=%d w^.5=%.3g edges %d..%d R=%.2g 2^-m/w^.5=%.3g crossing scale %.3g unknowns %d"%(m,w**.5,i0,i1,R,2.0**-m/w**.5,(2.0**-m/w**.5)**.5,c.K*c.M),flush=True)
    for st in range(starts):
        if st==0: xi=np.zeros((len(c.cor),c.M))
        else:
            xi=rng.uniform(-R,R,(len(c.cor),c.M)); 
            if st%2: xi=np.sign(xi)*R
        y=c.start(xi,w**-.5/R*rng.choice([1,3]),noise if st else 0,rng); f0=c.F(y,0); f,y=c.minimize(y); _,g,ex,x=c.F(y,1)
        E=ex.reshape(len(c.edges),-1).sum(1); mx=np.abs(x).max(1)
        res.append((f,x)); print("  start %d: F0=%.5f -> F=%.8f  max|xi|_inf=%.4f (corner %d), corners on the boundary: %d, max excess per edge %.4f, grad %.1e, %.0fs"%(st,f0,f,mx.max(),c.edges[0]+1+mx.argmax(),(mx>=R-1e-12).sum(),E.max(),np.abs(g[1:-1][np.setdiff1d(np.arange(c.K-1),np.array(c.cor)-1)]).max(),time.time()-t0),flush=True)
    d=max(np.abs(x-res[0][1]).max() for f,x in res); print("  spread of the minimizers (xi): %.2e;  F spread %.2e"%(d,max(f for f,_ in res)-min(f for f,_ in res)))
    return c,res
if __name__=="__main__":
    run(3,1.0,0,4,.5,6)
    run(4,1.0,0,8,.5,6)
