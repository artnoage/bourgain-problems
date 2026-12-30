#!/usr/bin/env python3
"""Audit B: joint test of Lemmas 15.2 and 15.3, i.e. of the pointwise form of (15.34), (15.35), for the TRUE metric
  L(x,v) = max { p.v : p in H, H(p,x) <= 1/8 },  H with the true harmonics and the true momentum dependent coefficients.
For random x near an edge (|Q|<=1/4) and random unit vectors v (angle phi to v_i from 1e-14 to pi, all directions of H) the maximizer is
computed by the Lagrange equations in 60 digits, and  X=L(x,v)-hat p_i(x).v  is compared with
  lower form  (1-cos phi)+<SQ,Q>+w sum omega   and upper form  sin^2 phi+<SQ,Q>+sum w_j omega_j+sum_slow w_j|Q_j|,   both up to e'."""
import sys, random
from fractions import Fraction as Fr
import mpmath as mp, numpy as np
from model import Sys, kind, D0
mp.mp.dps=60
def run(m,eps,g,rho,omf,i,npts,seed):
    random.seed(seed); rng=np.random.default_rng(seed); M=mp.mpf
    S=Sys(m); n=S.dim; eps,g,rho,omf=map(M,(eps,g,rho,omf)); En=M(1)/8
    rj=[max(M(2)**-j,rho) for j in range(m+1)]; J0=[(g if kind(q)=='w' else 1)*rj[q//D0] for q in S.E]
    th=S.theta(Fr(i,2**m)); v=[M(t.numerator)/t.denominator for t in S.v(Fr(1),th[:m+1])]
    be=[abs(Fr(1,2**j)-2*th[j]) for j in range(m+1)]; sig=['A' if th[j]<=Fr(1,2**(j+1)) else 'B' for j in range(m+1)]
    slow=[M(b.numerator)/b.denominator<omf for b in be]; gk={'A':M(1),'B':M(1),'P':-M(1)/2,'M':-M(1)/2}
    rows=[]
    for j in range(m+1):
        for c in 'rw': rows.append([M(1) if q//D0==j and kind(q)==c else M(0) for q in S.E])
    rows+=[[M(kind(q)=='s') for q in S.E],[M(q%2) for q in S.E],[M(q) for q in S.E],[M(q*q) for q in S.E]]
    ON=[]
    for r in rows:
        for _ in range(2):
            for b in ON: c=mp.fdot(r,b); r=[x-c*y for x,y in zip(r,b)]
        nr=mp.sqrt(mp.fdot(r,r)); ON.append([x/nr for x in r])
    def PH(x):
        for b in ON: c=mp.fdot(x,b); x=[a-c*y for a,y in zip(x,b)]
        return x
    H2=M(1)/2
    def Up(r): return r if H2<=r<=2 else (M(1)/4*(1+mp.exp(-4*(H2-r))) if r<H2 else 4-2*mp.exp(-(r-2)/2))     # truncation (15.10), C^1
    def dUp(r): return M(1) if H2<=r<=2 else (mp.exp(-4*(H2-r)) if r<H2 else mp.exp(-(r-2)/2))
    def coef(k,c0,p):
        r=c0*eps**2
        for a,c in k.items(): f=J0[a]*Up(1+p[a]/J0[a]); r*=f if abs(c)==2 else mp.sqrt(f)
        return r
    allk=[(k,M(1),True) for k in S.per]; osc=[]
    for j in range(m+1):
        for X in 'ABPM':
            inh=slow[j] or X==sig[j]; allk.append((S.tent[j][X],gk[X],inh))
            if not inh: osc.append((S.tent[j][X],gk[X]))
    def pot_grad(p,cs):          # sum c_k w_k(p) cs_k and its projected gradient
        gr=[M(0)]*n; pot=M(0)
        for (k,c,_),z in zip(allk,cs):
            if z==0: continue
            wk=coef(k,c,p)*z; pot+=wk
            for a,cc in k.items(): q=1+p[a]/J0[a]; gr[a]+=wk*abs(cc)/2*dUp(q)/(J0[a]*Up(q))
        return pot,PH(gr)
    def maximizer(u,cs,p):       # grad H = mu u (u unit vector), H=E
        for it in range(200):
            pot,gr=pot_grad(p,cs); ug=mp.fdot(u,gr); gg=mp.fdot(gr,gr); mu=ug+mp.sqrt(ug*ug-gg+2*(En-pot))
            pn=[mu*x-y for x,y in zip(u,gr)]; err=max(abs(a-b) for a,b in zip(pn,p)); p=pn
            if err<M(10)**(-mp.mp.dps+8): return p,mu
        raise RuntimeError("no convergence")
    nv=mp.sqrt(mp.fdot(v,v)); nh=[a/nv for a in v]
    pi,mu=maximizer(nh,[M(1) if inh else M(0) for _,_,inh in allk],[a/2 for a in nh])
    cor=[(k,coef(k,c,pi)/(mu/nv*mp.fsum(cc*v[a] for a,cc in k.items()))) for k,c in osc]
    wj=[eps**2*g**2*r**3 for r in rj]; w=eps**2*g**2*rho**3; Wk=[]
    for k in S.per:
        q=eps**2
        for a,c in k.items(): q*=J0[a]**(M(abs(c))/2)
        Wk.append(q)
    Kd=np.zeros((len(S.per),n))
    for r,k in enumerate(S.per):
        for a,c in k.items(): Kd[r,a]=c
    ev,U=np.linalg.eigh((Kd*np.array([float(q/eps**2) for q in Wk])[:,None]).T@Kd); nul=(2*(m+1)+4)+(m+2); lam=M(float(ev[nul]))*eps**2; V2=U[:,nul:]
    lo=M(10)**9; up=M(0); pos=0
    for t in range(npts):
        s=M(random.uniform(0,2*np.pi*2**m)); ysz=[0.0,1e-6,0.05,0.5][t%4]; y=[M(random.uniform(-ysz,ysz)) for _ in range(m+1)]
        Qv=V2@rng.normal(size=V2.shape[1]) if t%3 else V2[:,0]; Qv=Qv/np.linalg.norm(Qv)*10.0**random.uniform(-14,-0.61)
        Q=PH([M(float(q)) for q in Qv]); x=[s*a+M(b)+c for a,b,c in zip(v,S.v(M(0),y),Q)]
        phk=[mp.fsum(c*x[a] for a,c in k.items()) for k,_,_ in allk]; cs=[mp.cos(q) for q in phk]
        gc=[M(0)]*n
        for k,am in cor:
            z=mp.cos(mp.fsum(c*x[a] for a,c in k.items()))
            for a,cc in k.items(): gc[a]-=am*cc*z
        hp=[a+b for a,b in zip(pi,gc)]
        phi=M(10)**(random.uniform(-14,0) if t%7<2 else random.uniform(-15.5,-9))*mp.pi if t%5 else M(random.uniform(0,np.pi))
        d=PH([M(float(q)) for q in rng.normal(size=n)]) if t%2 else [M(q) for q in S.v(M(0),[M(random.uniform(-1,1)) for _ in range(m+1)])]
        c=mp.fdot(d,nh); d=[a-c*b for a,b in zip(d,nh)]; nd=mp.sqrt(mp.fdot(d,d)); u=[mp.cos(phi)*a+mp.sin(phi)*b/nd for a,b in zip(nh,d)]
        p,_=maximizer(u,cs,[a/2 for a in u]); X=mp.fdot([a-b for a,b in zip(p,hp)],u)
        SQ=mp.fsum(W*q**2 for W,q in zip(Wk,phk[:len(S.per)])) if max(abs(q) for q in phk[:len(S.per)])<1 else mp.fsum(W*mp.fsum(c*Q[a] for a,c in k.items())**2 for W,k in zip(Wk,S.per))
        som=M(0); som2=M(0); lin=M(0); mis=M(0)
        for j in range(m+1):
            A,B=(mp.fsum(c*x[a] for a,c in S.tent[j][Z].items()) for Z in 'AB')
            if slow[j]:
                o=(1-mp.cos(A))*(1-mp.cos(B)); lin+=wj[j]*mp.sqrt(mp.fsum(Q[a]**2 for a in range(n) if S.E[a]//D0==j))
                mis+=6*wj[j]*max(abs(coef(S.tent[j][Z],gk[Z],pi)/(gk[Z]*wj[j])-1) for Z in 'ABPM')
            else: o=1-mp.cos(A if sig[j]=='A' else B)
            som+=o; som2+=wj[j]*o
        ng=mp.sqrt(mp.fdot(gc,gc)); _,gh=pot_grad(hp,cs); r=[a+b-mu*q for a,b,q in zip(hp,gh,nh)]; rr=mp.fdot(r,r)
        e=rr+ng**2+ng*3/(g*rho)*mp.fsum(wj)*8+mis; elow=e+(m+1)*(8*max(wj))**2*10/lam
        ql=(X+10*elow)/((1-mp.cos(phi))+SQ+w*som); lo=min(lo,ql)
        if mp.cos(phi)>=M(1)/2: up=max(up,X/(mp.sin(phi)**2+SQ+som2+4*lin+e))
    print("m=%d i=%d eps=%s g=%s rho=%s omf=%s slow %s w=%s: min (X+10e')/[lower form] = %s,  max X/[upper form] = %s"%(m,i,mp.nstr(eps,2),mp.nstr(g,2),mp.nstr(rho,3),mp.nstr(omf,2),[j for j in range(m+1) if slow[j]],mp.nstr(w,2),mp.nstr(lo,4),mp.nstr(up,4)),flush=True)
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 60
    for (m,eps,g,rho,omf,i) in [(2,'1e-8','1e-2','0.25','0.3',1),(3,'1e-9','1e-2','0.25','0.3',1),(3,'1e-9','1e-2','0.25','0.3',3),(3,'1e-9','1e-3','0.125','1e-7',2),(5,'1e-10','1e-3','0.125','0.07',11)]:
        run(m,eps,g,rho,omf,i,N,seed=31*m+i)
