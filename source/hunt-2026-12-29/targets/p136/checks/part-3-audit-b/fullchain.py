#!/usr/bin/env python3
"""Audit B, item (f): the chain of 15.10 on the full space H = V_1 + V_2 with the TRUE harmonics of the text and constant amplitudes
   W_k = w/g (permanent), w, w, -w/2, -w/2 (k^A,k^B,k^P,k^M),  length = int sqrt(1/4+2(Vmax-V))|dx|,  x = v(z,y(z))+Q(z).
At the corners y is restricted to the box |y-y(g_i)|_inf <= R; Q is completely free.  A further flat direction (a mistake in the set-up of
15.5/15.6), or an escape in the Q directions, would be found by the minimization.  Newton method, block tridiagonal Cholesky, random starts."""
import numpy as np, time, sys
from scipy.linalg import cholesky, solve_triangular
from model import Sys
from chain import theta, Chain
class Full:
    def __init__(s,m,w,g,i0,i1,h=.25,R=.5):
        S=Sys(m); s.m,s.w,s.R=m,w,R; s.edges=list(range(i0,i1+1)); s.n=int(np.ceil(2*np.pi*2**m/h)); s.h=2*np.pi*2**m/s.n; s.K=s.n*len(s.edges)
        Kp=np.zeros((len(S.per),S.dim))
        for r,k in enumerate(S.per):
            for a,c in k.items(): Kp[r,a]=c
        ev,U=np.linalg.eigh(Kp.T@Kp); nul=(2*(m+1)+4)+(m+2); assert ev[nul-1]<1e-9<ev[nul]; V2=U[:,nul:]
        rows=[]; c=[]
        for j in range(m+1):
            for X,t in (('A',1.),('B',1.),('P',-.5),('M',-.5)):
                r=np.zeros(S.dim)
                for a,q in S.tent[j][X].items(): r[a]=q
                rows.append(r); c.append(t)
        Kt=np.array(rows); B1=S.B1                                # rows v(1,0), v(0,e_i)
        s.c=np.concatenate([np.full(len(Kp),1/g),c])*w             # amplitudes
        full=np.vstack([Kp,Kt]); s.Pz=full@B1[0]; s.Pu=np.hstack([full@B1[1:].T,full@V2]); assert np.abs(s.Pz[:len(Kp)]).max()<1e-9 and np.abs(s.Pu[:len(Kp),:m+1]).max()<1e-9
        # quasi-Newton matrix: permanent part with cos(k.Q) replaced by 1 (majorant), tent part exact; gradient and values are exact
        s.np=len(Kp); s.Hp=(s.Pu[:s.np].T*s.c[:s.np])@s.Pu[:s.np]; s.Pt=s.Pu[s.np:]
        s.d=s.Pu.shape[1]; G=np.zeros((s.d+1,s.d+1)); G[:m+2,:m+2]=B1@B1.T; G[m+2:,m+2:]=np.eye(V2.shape[1]); s.G=G
        s.th=[theta(i*2.0**-m,m) for i in s.edges]; s.v=[np.concatenate([[1],t,np.zeros(V2.shape[1])]) for t in s.th]
        s.p=[G@v/(2*np.sqrt(v@G@v)) for v in s.v]; s.pc=np.repeat(np.array(s.p),s.n,axis=0); s.zm=(np.arange(s.K)+.5)*s.h
        s.poly=np.zeros((s.K+1,s.d))
        for e,t in enumerate(s.th): s.poly[e*s.n+1:(e+1)*s.n+1,:m+1]=s.poly[e*s.n,:m+1]+np.outer(np.arange(1,s.n+1)*s.h,t)
        s.cor=np.array([e*s.n for e in range(1,len(s.edges))]); s.gain=np.array([s.p[e-1][1:]-s.p[e][1:] for e in range(1,len(s.edges))])
    def F(s,y,order=2):
        d=np.diff(y,axis=0); ym=.5*(y[1:]+y[:-1]); ph=ym@s.Pu.T+np.outer(s.zm,s.Pz); U=((1-np.cos(ph))@s.c)     # = Vmax-V
        if (.25+2*U).min()<=0: return np.inf
        S=np.sqrt(.25+2*U); X=np.empty((s.K,s.d+1)); X[:,0]=s.h; X[:,1:]=d; XG=X@s.G; N2=(XG*X).sum(1); N=np.sqrt(N2); pn=(s.pc*X).sum(1)
        ex=2*U/(S+.5)*N+(N2/4-pn*pn)/(N/2+pn); xi=y[s.cor]-s.poly[s.cor]; f=ex.sum()+(s.gain*xi).sum()
        if order==0: return f
        Sm=((np.sin(ph)*s.c)@s.Pu)/S[:,None]; Nd=XG[:,1:]/N[:,None]; gm=.5*Sm*N[:,None]; gd=S[:,None]*Nd-s.pc[:,1:]
        g=np.zeros_like(y); g[1:]+=gm+gd; g[:-1]+=gm-gd; g[s.cor]+=s.gain
        if order==1: return f,g,ex,xi
        s._st=((np.cos(ph)*s.c)[:,s.np:],S,N,Sm,Nd); return f,g
    def blocks(s,k):
        C,S,N,Sm,Nd=(q[k] for q in s._st); Uyy=s.Hp+(s.Pt.T*C)@s.Pt; Smm=Uyy/S-np.outer(Sm,Sm)/S; Hmm=Smm*N; Hmd=np.outer(Sm,Nd); Hdd=S*(s.G[1:,1:]-np.outer(Nd,Nd))/N; Hs=.5*(Hmd+Hmd.T)
        return .25*Hmm-Hs+Hdd,.25*Hmm+Hs+Hdd,.25*Hmm+.5*(Hmd-Hmd.T)-Hdd
    def step(s,g,lam,fixed):
        """solve (H+lam diag) st = -g by block Cholesky; returns None if not positive definite"""
        K=s.K; LL0,RR,LR=s.blocks(0); prev=RR; Ls=[];Ws=[];rs=[]; carry=None
        for k in range(1,K):
            LL,RRn,LRn=s.blocks(k); D=prev+LL; r=-g[k].copy(); fx=fixed.get(k)
            O=LRn                                                     # coupling node k -> node k+1
            if fx is not None:
                D=D.copy(); D[fx]=0; D[:,fx]=0; D[fx,fx]=1; r[fx]=0; O=O.copy(); O[fx]=0
            if fixed.get(k+1) is not None: O=O.copy(); O[:,fixed[k+1]]=0
            dg=np.arange(s.d); D[dg,dg]+=lam*np.abs(D[dg,dg])
            if carry is not None: W=Ws[-1]; D=D-W.T@W; r=r-W.T@rs[-1]
            try: L=cholesky(D,lower=True,check_finite=False)
            except np.linalg.LinAlgError: return None
            Ls.append(L); rs.append(solve_triangular(L,r,lower=True,check_finite=False)); Ws.append(solve_triangular(L,O,lower=True,check_finite=False)); carry=1; prev=RRn
        st=np.zeros_like(g); nx=None
        for q in range(len(Ls)-1,-1,-1):
            r=rs[q] if nx is None else rs[q]-Ws[q]@nx
            nx=solve_triangular(Ls[q],r,lower=True,trans='T',check_finite=False); st[q+1]=nx
        return st
    def minimize(s,y,maxit=400,verbose=False):
        lam=1e-3; f,g=s.F(y); M=s.m+1; L,H=s.poly[s.cor][:,:M]-s.R,s.poly[s.cor][:,:M]+s.R
        for it in range(maxit):
            yc,gc=y[s.cor][:,:M],g[s.cor][:,:M]; act=((yc<=L+1e-13)&(gc>0))|((yc>=H-1e-13)&(gc<0)); fixed={int(k):np.nonzero(a)[0] for k,a in zip(s.cor,act) if a.any()}
            while True:
                st=s.step(g,lam,fixed)
                if st is not None: break
                lam=max(4*lam,1e-6)
            t=1.0; ok=False
            while t>1e-9:
                yn=y+t*st; q=yn[s.cor]; q[:,:M]=np.clip(q[:,:M],L,H); yn[s.cor]=q; fn=s.F(yn,0)
                if fn<f-1e-14*abs(f): ok=True; break
                t/=3
            if not ok:
                if np.abs(st).max()<1e-8 or lam>1e6: break
                lam=max(10*lam,1e-6); continue
            df=f-fn; y=yn; f,g=s.F(y); lam=lam/5 if t==1 else lam; lam=0 if lam<1e-10 else lam
            if verbose: print("   it %d F=%.8f df=%.1e t=%.2g lam=%.1e |st|=%.1e"%(it,f,df,t,lam,np.abs(st).max()),flush=True)
            if df<1e-12*max(1,abs(f)) and np.abs(st).max()<1e-6: break
        return f,y
def run(m,w,g,starts,R=.5,i0=0,i1=None,seed=0,qs=.2,verbose=False):
    i1=2**(m-1) if i1 is None else i1; rng=np.random.default_rng(seed); c=Full(m,w,g,i0,i1,R=R); t0=time.time(); M=m+1
    red=Chain(m,w,i0,i1,h=.25,R=R); fr,yr=red.minimize(red.poly.copy()); xr=yr[red.cor]-red.poly[red.cor]
    print("m=%d w=%g g=%g edges %d..%d dim H=%d nodes %d; reduced model on V_1: F=%.6f max|xi|=%.4f"%(m,w,g,i0,i1,c.d+1,c.K,fr,np.abs(xr).max()),flush=True)
    for a in range(starts):
        y=c.poly.copy(); k=np.arange(c.K+1)
        if a:
            for kc in c.cor:
                x=np.zeros(c.d); x[:M]=np.sign(rng.uniform(-1,1,M))*R if a%2 else rng.uniform(-R,R,M); q=rng.normal(size=c.d-M); x[M:]=qs*q/np.linalg.norm(q)
                y+=np.maximum(0,1-np.abs(k-kc)*c.h/(w**-.5/R*2))[:,None]*x
        f0=c.F(y,0); f,y=c.minimize(y,verbose=verbose); _,g1,ex,xi=c.F(y,1); mx=np.abs(xi[:,:M]).max(1)
        print("  start %d: F0=%.4f -> F=%.8f  max|y(xi)|=%.4f, on the boundary: %d, max|Q| on the chain %.4f, max|Q(xi)| %.4f, %.0fs"%(a,f0,f,mx.max(),(mx>=R-1e-12).sum(),np.linalg.norm(y[:,M:],axis=1).max(),np.linalg.norm(xi[:,M:],axis=1).max(),time.time()-t0),flush=True)
if __name__=="__main__":
    # stiffness of the permanent part: smallest eigenvalue of sum_per W_k k k^T is about 0.0084 w/g for m=3.  The proof needs it much larger than w.
    for g in (1e-6,1e-5,1e-4,1e-3): run(3,1.0,g,3)
    run(3,.04,1e-6,3)
    run(4,1.0,1e-6,3)
    # soft permanent part (hypothesis lambda_* >> w violated): one start, 60 steps, only to see that the picture is lost (see soft_runs.py)
    Full.minimize.__defaults__=(60,False)
    for g in (1e-2,1e-1): run(3,1.0,g,1)
