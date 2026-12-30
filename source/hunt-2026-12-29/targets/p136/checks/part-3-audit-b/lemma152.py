#!/usr/bin/env python3
"""Audit B: pointwise test of Lemma 15.2 / (15.30) / (15.32) with the TRUE harmonics in high precision (mpmath).
Free parameters eps, g, rho, omega_f (the asymptotic regime of the text is not reachable for small m, therefore all
remainders are compared with their explicit form, not with powers of Lambda_*)."""
import sys, random
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np
from model import Sys, kind, D0
mp.mp.dps=110

def run(m,eps,g,rho,omf,i,npts,seed,verbose=True):
    random.seed(seed); rng=np.random.default_rng(seed)
    S=Sys(m); n=S.dim; eps,g,rho,omf=map(mp.mpf,(eps,g,rho,omf)); En=mp.mpf(1)/8
    rj=[max(mp.mpf(2)**-j,rho) for j in range(m+1)]
    J0=[(g if kind(q)=='w' else 1)*rj[q//D0] for q in S.E]
    th=S.theta(Fr(i,2**m)); vF=S.v(Fr(1),th[:m+1]); v=[mp.mpf(t.numerator)/t.denominator for t in vF]
    be=[abs(Fr(1,2**j)-2*th[j]) for j in range(m+1)]
    sig=['A' if th[j]<=Fr(1,2**(j+1)) else 'B' for j in range(m+1)]; oth=['B' if s=='A' else 'A' for s in sig]
    slow=[mp.mpf(b.numerator)/b.denominator<omf for b in be]
    gk={'A':mp.mpf(1),'B':mp.mpf(1),'P':-mp.mpf(1)/2,'M':-mp.mpf(1)/2}      # = -g_k
    # high precision orthonormal basis of N (for the projection onto H)
    rows=[]
    for j in range(m+1):
        rows.append([mp.mpf(1) if q//D0==j and kind(q)=='r' else mp.mpf(0) for q in S.E])
        rows.append([mp.mpf(1) if q//D0==j and kind(q)=='w' else mp.mpf(0) for q in S.E])
    rows+= [[mp.mpf(1) if kind(q)=='s' else mp.mpf(0) for q in S.E],[mp.mpf(q%2) for q in S.E],[mp.mpf(q) for q in S.E],[mp.mpf(q*q) for q in S.E]]
    ON=[]
    for r in rows:
        for _ in range(2):
            for b in ON:
                c=mp.fdot(r,b); r=[x-c*y for x,y in zip(r,b)]
        nr=mp.sqrt(mp.fdot(r,r)); ON.append([x/nr for x in r])
    def PH(x):
        for b in ON:
            c=mp.fdot(x,b); x=[a-c*y for a,y in zip(x,b)]
        return x
    def coef(k,c0,p):
        r=c0*eps**2
        for a,c in k.items():
            f=J0[a]+p[a]; r*= f if abs(c)==2 else mp.sqrt(f)
        return r
    def addgrad(k,wk,p,fac,out):       # fac * grad w_k(p)
        for a,c in k.items(): out[a]+=fac*wk*mp.mpf(abs(c))/2/(J0[a]+p[a])
    inh=[(k,mp.mpf(1)) for k in S.per]                               # harmonics occurring in h_i
    osc=[]
    for j in range(m+1):
        inh.append((S.tent[j][sig[j]],mp.mpf(1)))
        for X in (oth[j],'P','M'):
            (inh if slow[j] else osc).append((S.tent[j][X],gk[X]))
    # p_i: grad h_i(p)=mu v, h_i(p)=E  (fixed point iteration)
    v2=mp.fdot(v,v); mu=mp.mpf(1)/2/mp.sqrt(v2); p=[mu*x for x in v]
    for it in range(60):
        gr=[mp.mpf(0)]*n; pot=mp.mpf(0)
        for k,c in inh:
            wk=coef(k,c,p); pot+=wk; addgrad(k,wk,p,mp.mpf(1),gr)
        gr=PH(gr)
        # p = mu v - gr ,  |p|^2/2 + pot = E  -> solve for mu
        vg=mp.fdot(v,gr); gg=mp.fdot(gr,gr)
        disc=vg*vg-v2*(gg-2*(En-pot)); munew=(vg+mp.sqrt(disc))/v2
        pn=[munew*x-y for x,y in zip(v,gr)]
        err=max(abs(a-b) for a,b in zip(pn,p)); p=pn; mu=munew
        if err<mp.mpf(10)**(-mp.mp.dps+12): break
    # corrector amplitudes
    cor=[]
    for k,c in osc:
        kv=mp.fsum(cc*v[a] for a,cc in k.items()); wk=coef(k,c,p); cor.append((k,wk/(mu*kv),wk,c))
    wj=[eps**2*g**2*r**3 for r in rj]; w=eps**2*g**2*rho**3
    Kper=S.per
    Wk=[None]*len(Kper)
    for r,k in enumerate(Kper):
        q=eps**2
        for a,c in k.items(): q*=J0[a]**(mp.mpf(abs(c))/2)
        Wk[r]=q
    # scaled quadratic form S/eps^2 in double precision for its smallest eigenvalue on V_2
    Kd=np.zeros((len(Kper),n))
    for r,k in enumerate(Kper):
        for a,c in k.items(): Kd[r,a]=c
    Wd=np.array([float(q/eps**2) for q in Wk]); G=(Kd*Wd[:,None]).T@Kd; ev,U=np.linalg.eigh(G); nul=(2*(m+1)+4)+(m+2)
    lam=mp.mpf(float(ev[nul]))*eps**2
    V2=U[:,nul:]                                                    # orthonormal basis of V_2 (double precision)
    gradchi_sup2=mp.fsum((sum(abs(q[1]) for q in cor if min(q[0])//42==j)*mp.sqrt(10))**2 for j in range(m+1))
    worst={'rem':mp.mpf(0),'slow':mp.mpf(0),'low':mp.mpf(10)**9}
    for t in range(npts):
        # test point x = s v_i + v(0,y) + Q
        s=mp.mpf(random.uniform(0,2*np.pi*2**m)); mode=t%4
        ysz=[0.0,0.05,0.5,3.0][mode]
        y=[mp.mpf(random.uniform(-ysz,ysz)) for _ in range(m+1)]
        vy=S.v(mp.mpf(0),y); vy=[mp.mpf(q) for q in vy]
        qs=10.0**random.uniform(-12,-0.61)
        if t%3==0:   Qv=V2@rng.normal(size=V2.shape[1])
        elif t%3==1: Qv=V2[:,0]*rng.choice([-1,1])                  # softest direction
        else:                                                      # push the phases of k^P,k^M of a slow level
            j=random.randrange(m+1); d=np.zeros(n)
            for X,sg in (('P',1),('M',-1)):
                for a,c in S.tent[j][X].items(): d[a]+=sg*c
            Qv=V2@(V2.T@d)*rng.choice([-1,1])
        Qv=Qv/np.linalg.norm(Qv)*qs
        Q=[mp.mpf(float(q)) for q in Qv]; Q=PH(Q)
        # remove the V_1 component exactly (V1 basis: orthogonalize in mp)
        x=[s*a+b+c for a,b,c in zip(v,vy,Q)]
        phase=lambda k: mp.fsum(c*x[a] for a,c in k.items())
        # hat p
        gc=[mp.mpf(0)]*n
        for k,am,wk,c in cor:
            cs=mp.cos(phase(k))
            for a,cc in k.items(): gc[a]-=am*cc*cs
        hp=[a+b for a,b in zip(p,gc)]
        H=mp.fdot(hp,hp)/2
        for k,c in inh: H+=coef(k,c,hp)*mp.cos(phase(k))
        for k,am,wk,c in cor: H+=coef(k,c,hp)*mp.cos(phase(k))
        Gi=En-H
        # main terms
        main=mp.mpf(0); SQ=mp.mpf(0)
        for r,k in enumerate(Kper):
            ph=mp.fsum(c*Q[a] for a,c in k.items())                  # k.x = k.Q (15.16)
            ph2=phase(k); assert abs(mp.sin((ph-ph2)/2))<mp.mpf(10)**-12
            main+=coef(k,mp.mpf(1),p)*(1-mp.cos(ph2)); SQ+=Wk[r]*ph2**2 if abs(ph2)<1 else Wk[r]*ph**2
        om=[]; lin=mp.mpf(0)
        for j in range(m+1):
            A=phase(S.tent[j]['A']); B=phase(S.tent[j]['B'])
            if slow[j]:
                T=mp.fsum(coef(S.tent[j][X],gk[X],p)*(1-mp.cos(phase(S.tent[j][X]))) for X in 'ABPM')
                o=(1-mp.cos(A))*(1-mp.cos(B)); om.append(o)
                Qj=mp.sqrt(mp.fsum(Q[a]**2 for a in range(n) if S.E[a]//D0==j))
                mism=max(abs(coef(S.tent[j][X],gk[X],p)/(gk[X]*wj[j])-1) for X in 'ABPM')
                bound=wj[j]*(2*mp.sqrt(10)*Qj*2+6*mism)
                if bound>0: worst['slow']=max(worst['slow'],abs(T-wj[j]*o)/bound)
                lin+=bound
            else:
                T=coef(S.tent[j][sig[j]],mp.mpf(1),p)*(1-mp.cos(phase(S.tent[j][sig[j]]))); om.append(1-mp.cos(phase(S.tent[j][sig[j]])))
            main+=T
        # explicit remainder: second order in grad chi + first order * (sum of tent coefficients)/(g rho)
        ng=mp.sqrt(mp.fdot(gc,gc))
        rem=ng**2+ng*3/(g*rho)*mp.fsum(abs(q[2]) for q in cor)+ng*3/(g*rho)*mp.fsum(coef(k,abs(c),p)*(1-mp.cos(phase(k))) for k,c in inh)
        worst['rem']=max(worst['rem'],abs(Gi-main)/rem if rem>0 else abs(Gi-main)*mp.mpf(10)**(mp.mp.dps-20))
        lowmain=SQ+w*mp.fsum(om)
        # lower bound of (a): G >= c2*[SQ + w sum om] - e',  e' = remainder + absorbed linear terms
        eprime=rem+mp.fsum(6*wj[j]*max([abs(coef(S.tent[j][X],gk[X],p)/(gk[X]*wj[j])-1) for X in 'ABPM']) for j in range(m+1) if slow[j])+ (m+1)*(8*max(wj))**2*10/lam
        ratio=(Gi+eprime)/lowmain if lowmain>0 else mp.mpf(1)
        worst['low']=min(worst['low'],ratio)
    if verbose:
        print("m=%d i=%d eps=%s g=%s rho=%s omf=%s: slow levels %s, beta/omf %s"%(m,i,mp.nstr(eps,3),mp.nstr(g,3),mp.nstr(rho,3),mp.nstr(omf,3),[j for j in range(m+1) if slow[j]],[round(float(b)/float(omf),2) for b in be]))
        print("   mu|v|-1/2 = %s   |p_i-mu v| = %s   w=%s  lam_min(S)=%s"%(mp.nstr(mu*mp.sqrt(v2)-mp.mpf(1)/2,3),mp.nstr(mp.sqrt(mp.fsum((a-mu*b)**2 for a,b in zip(p,v))),3),mp.nstr(w,3),mp.nstr(lam,3)))
        print("   max |G-main|/explicit remainder = %s ; max |T_ij - w_j omega_ij|/(explicit bound), slow = %s ; min (G+e')/[SQ+w sum om] = %s"%tuple(mp.nstr(worst[k],4) for k in ('rem','slow','low')))
    return worst
if __name__=="__main__":
    npts=int(sys.argv[1]) if len(sys.argv)>1 else 24
    for (m,eps,g,rho,omf,i) in [(3,'1e-12','1e-2','0.25','0.3',1),(3,'1e-12','1e-2','0.25','0.3',3),(3,'1e-12','1e-3','0.125','1e-9',2),
                                (5,'1e-15','1e-3','0.125','0.07',5),(5,'1e-15','1e-3','0.125','0.07',11),(5,'1e-15','1e-3','0.125','0.07',16),
                                (6,'1e-20','1e-4','0.0625','0.04',13),(6,'1e-20','1e-4','0.0625','0.04',0),(6,'1e-20','1e-4','0.0625','0.04',32)]:
        run(m,eps,g,rho,omf,i,npts,seed=17*m+i)
