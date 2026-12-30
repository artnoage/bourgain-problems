"""Numerical test (i): follow the flow of Section 8.4 of the note on W_0 (= U) and on the strata W_J.
Classes that are kept: existing a_i, c_i and the h_i with i not in J (projected to V_J).  b_j is only used to detect the end of the path.
W_J is approximated by coins with b_j = eps (small, constant).  Own period programs of my first audit are reused (lib, flowlib, flow, flow14, corner).
Final version: critical points polished by Newton's method (polish.py; without this the critical levels have errors up to 1e-5 when many levels are close together, and some paths stop);
W_J is approximated by b_j = EPS (environment variable EPS, default 0.003).
usage: flow3.py seed r number [verbose]; a stage of the path is stopped after TMAX seconds (event TIME)"""
import sys, os, time
OLD=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,OLD); os.chdir(OLD)
import numpy as np
sys.path.insert(1,os.path.dirname(os.path.abspath(__file__))); import polish
from flow14 import *            # follow machinery: BAS, struct, periods, slots, xvec, Qf, rf, app, cn, integers, closest
EPS=float(os.environ.get('EPS','0.003')); TMAX=float(os.environ.get('TMAX','600'))
def geometry(mu,m,nu):
    B=cn.nullspace(cn.relations(mu,m,nu)); assert len(B)==6
    G=np.array([[float(cn.Q(a,b)) for b in B] for a in B]); Bn=np.array([[float(a) for a in b] for b in B]); return G,Bn,np.linalg.inv(G)
def makeflow(mu,m,nu,typ,x0,J):
    """returns (kind, path rho -> 9-vector normalised to x^2 = 1, number of classes, dim V_J)"""
    G,Bn,Gi=geometry(mu,m,nu); ip=lambda a,b:a@G@b; c0=np.linalg.lstsq(Bn.T,x0,rcond=None)[0]; assert np.abs(c0@Bn-x0).max()<1e-3,np.abs(c0@Bn-x0).max()
    cls=lambda i:Gi@Bn[:,i]; b=[cls(3+j) for j in J]
    if J:
        Mb=np.array([[ip(u,v) for v in b] for u in b]); Mi=np.linalg.inv(Mb); assert max(np.linalg.eigvalsh(Mb))<0
        dual=[sum(Mi[i,k]*b[k] for k in range(len(J))) for i in range(len(J))]
        proj=lambda v:v-sum(ip(v,b[k])*dual[k] for k in range(len(J)))
    else: dual=[]; proj=lambda v:v
    v0=proj(c0); nv=np.sqrt(ip(v0,v0)); eps=[ip(c0,bb)/nv for bb in b]; v0=v0/nv
    ids=[i for i in range(4) if typ[i]=='R']+[6+i for i in (0,1) if (i+1) not in J]
    if not ids: ids=[6]
    S=[proj(cls(i)) for i in ids]; assert all(ip(v0,s)>0 for s in S),[ip(v0,s) for s in S]
    U,s,_=np.linalg.svd(np.array(S).T); k=int((s>1e-9).sum()); W=U[:,:k]; GW=W.T@G@W; ev,evec=np.linalg.eigh(GW); n=5-len(J)
    assert 0<k<n+1
    if min(abs(ev))<1e-9:
        n0=W@evec[:,np.argmin(abs(ev))]; a=ip(v0,n0); f=lambda r:np.exp(r)*v0-np.sinh(r)/a*n0; kind='deg'
    else:
        pW=W@np.linalg.solve(GW,W.T@G@v0); pP=v0-pW
        if ev.max()<0: sh=np.sqrt(-ip(pW,pW)); r0=np.arcsinh(sh); u=pW/sh; y=pP/np.cosh(r0); kind='neg'
        else: sh=np.sqrt(-ip(pP,pP)); r0=np.arcsinh(sh); u=pP/sh; y=pW/np.cosh(r0); kind='lor'
        f=lambda r:np.cosh(r0+r)*y+np.sinh(r0+r)*u
    def path(r):
        c=f(r)+sum((e*d for e,d in zip(eps,dual)),np.zeros(6)); c=c/np.sqrt(ip(c,c)); return c@Bn
    hsq=[ip(proj(cls(6+j-1)),proj(cls(6+j-1))) for j in J]
    return kind,path,k,n+1,hsq
def phase_of(cur,w):
    t0=np.angle(w); i=max(range(cur['n']),key=lambda i:-((t0-cur['th'][i])%(2*np.pi)))
    for j in (1,2):
        if i==cur['cl']['b%d'%j][0]: return 'N%d'%j
        if i==cur['pl']['db%d'%j][0]: return 'G%d'%j
    return 'O/D'
def follow2(C,st,xp,sl,J,verbose=False,dr=0.03,rmax=7.0):
    """Newton continuation with x_+ fixed; stops at b_i < EPS (i not in J) or when no step is possible"""
    val=periods(st); pk=[k for k in st['pl']]+['g1','g2']+[k for k in val if k[0]=='F' and k[-1]=='1']; ops=[]; En=[i for i in range(4) if sl[i][0]=='E']
    def ev(C1,prev,ops,tgt):
        s1=struct(C1,prev)
        if s1 is None or s1['n']!=prev['n'] or s1['ij']!=prev['ij']: return None,None,None
        v=periods(s1,prev)
        try: x=xvec(v,sl); q=np.sqrt(Qf(x)); x=x/q; p=np.array([v[k]/q for k in pk])
        except Exception: return None,None,None
        best=None
        for ex in [[]]+[[(k,j)] for k in En for j in (1,2)]:
            y=x
            for o in reversed(ops+ex): y=rf(o[0],o[1],y,sl)
            d=np.abs(y-tgt).max()
            if best is None or d<best[0]-1e-12: best=(d,y,ex)
        return s1,np.concatenate([best[1][:8],p]),ops+best[2]
    _,f0,_=ev(C,st,ops,xp(0.0))
    if f0 is None: return dict(ev='NOSTART',r=0.0,C=C,cur=st,log=[],x=xp(0.0),mn=9.,inN=9.,nst=0,L=closest(st),ph=[(1-abs(w),phase_of(st,w)) for w in st['inner']])
    off=np.concatenate([f0[:8]-xp(0.0)[:8],np.zeros(len(f0)-8)]); plus=f0[8:]; r=0.0; cur=st; fc=f0; Cc=C; log=[]; mn=9.; inN=9.; nst=0; T0=time.time()
    while r<rmax and time.time()-T0<TMAX:
        gap=min((cur['th'][(i+1)%cur['n']]-cur['th'][i])%(2*np.pi) for i in range(cur['n'])); h=min(1e-5,max(2e-3*gap,2e-7)); tol=min(1e-5,max(1e-2*gap,3e-7))
        Jm=np.zeros((len(f0),16)); ok=True; tx=np.concatenate([fc[:8],[0]]); tx[8]=xp(r)[8]
        for k,B in enumerate(BAS):
            f1=None
            for sg in (1,-1):
                s1,f1,o1=ev(Cc@expi(B,sg*h),cur,ops,tx)
                if f1 is not None: f1=sg*(f1-fc)/h; break
            if f1 is None: ok=False; break
            Jm[:,k]=f1
        if not ok: break
        sv=np.linalg.svd(Jm,compute_uv=False); Ji=np.linalg.pinv(Jm,rcond=max(sv[9]/sv[0]*.3,1e-4)); done=False
        while dr>DRMIN:
            x9=xp(r+dr); tgt=np.concatenate([x9[:8],plus])+off; C1=Cc; f=fc; stt=cur; good=False; o1=ops
            for it in range(8):
                dH=Ji@(tgt-f)
                if np.linalg.norm(dH)>0.3: break
                C1=C1@expi(sum(a*b for a,b in zip(dH,BAS)),1.0); stt,f,o1=ev(C1,cur,ops,x9)
                if f is None: break
                if np.abs(tgt-f).max()<tol: good=True; break
            if good and any(app(o1,xp(r+dr),sl)[3+i]<EPS/5 for i in (1,2) if i not in J) and dr>1e-4: dr/=2; continue      # the next stage starts with EPS/5 < b_i < EPS (a smaller b_i cannot be followed in double precision)
            if good: done=True; break
            dr/=2
        if not done: break
        u,_,v=np.linalg.svd(C1); C1=u@v; r+=dr; Cc=C1; cur=stt; fc=f; nst+=1
        if len(o1)>len(ops): log.append((round(r,3),sl[o1[-1][0]],'N%d'%o1[-1][1]))
        ops=o1; xg=app(ops,xp(r),sl); mn=min(mn,min([xg[i] for i in range(4) if sl[i][0]!='E']+[xg[6],xg[7]]))
        for w in cur['inner']:
            if J and phase_of(cur,w) in ['N%d'%j for j in J]: inN=min(inN,1-abs(w))
        if verbose: print("     rho+%.4f"%r,"b (%.4f,%.4f)"%(xg[4],xg[5]),"closest",[(round(float(a),5),b,round(float(c),3)) for a,b,c in closest(cur)],"cond %.1e"%(sv[9]/sv[0]),flush=True)
        hit=[i for i in (1,2) if i not in J and xg[3+i]<EPS]
        if hit: return dict(ev='b%d'%hit[0],r=r,C=Cc,cur=cur,log=log,x=xg,mn=mn,inN=inN,nst=nst)
        dr=min(dr*1.6,0.08)
    xg=app(ops,xp(r),sl); L=closest(cur); g=L[0]; ph=[(1-abs(w),phase_of(cur,w)) for w in cur['inner']]
    if r>=rmax: e='LONG'
    elif time.time()-T0>=TMAX: e='TIME'
    elif [p for p in ph if p[0]<3e-3 and p[1]=='O/D']: e='FOLD(pair)'
    elif g[0]<3e-3 and g[1] in ('se','es') and g[2]<.5: e='FOLD'
    else: e='STOP'
    return dict(ev=e,r=r,C=Cc,cur=cur,log=log,x=xg,mn=mn,inN=inN,nst=nst,L=L,ph=ph)
def prepare(C,prev=None,J=(),pattern=None):
    """pattern: the integers (mu,m,nu) of the previous stage (they are constant along the path); used if they satisfy the relation (the direct determination of mu_j fails when the phase N_j is very short)"""
    st=struct(C,prev)
    if st is None: return None
    val=periods(st); sl=slots(st)
    if sl is None: return None
    x0=xvec(val,sl); x0=x0/np.sqrt(Qf(x0)); b=None
    if pattern is not None:
        mu,m,nu=pattern; nu_=float(nu); r=abs(sum((nu_-mu[j])*(x0[2*j]+x0[2*j+1]+2*x0[4+j]) for j in (0,1))+sum(a*c for a,c in zip(m,x0[:4]))-2*nu_*x0[8])
        if r<3e-4: b=[(r,)+tuple(pattern)]
    if b is None: cl,b=integers(st,val,sl)
    if not b or b[0][0]>3e-4: return None
    assert all(x0[3+j]<2*EPS for j in J),'labels changed'
    return st,sl,b[0][1:],x0
def small(C):
    """smallest absolute value in (M1), (M2), (M4)"""
    mi=lambda I,K:abs(np.linalg.det(C[np.ix_(I,K)])); M1=min(mi(I,I) for I in ((0,2),(0,3),(1,2),(1,3))); M2=min([abs(C[i,j]) for i in (0,1) for j in (2,3)]+[abs(C[j,i]) for i in (0,1) for j in (2,3)]+[mi((0,2),(1,2)),mi((1,2),(0,2)),mi((2,0),(3,0)),mi((3,0),(2,0))])
    return M1,M2
if __name__=="__main__":
    seed,want,num=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); verb=len(sys.argv)>4; rng=np.random.default_rng(seed); k=0
    only=[int(a) for a in os.environ.get('ONLY','').split(',') if a]
    while k<num:
        C=haar(rng); st=struct(C)
        if st is None or st['n']!=want: continue
        pr=prepare(C)
        if pr is None: continue
        k+=1
        if only and k not in only: continue
        J=(); chain=[]; t=time.time()
        while True:
            st,sl,(mu,m,nu),x0=pr; typ=''.join('R' if s[0]!='E' else 'E' for s in sl); q=typ.count('R')
            if q==4: chain.append('q=4'); break
            try: kind,xp,kk,dV,hsq=makeflow(mu,m,nu,typ,x0,J)
            except AssertionError as e: chain.append('ASSERT %s'%(e,)); break
            R=follow2(C,st,xp,sl,J,verb); chain.append("J=%s mu=%s m=%s nu=%s %s flow %s dimW0=%d dimV=%d h_j^2 on V_J %s -> %s at rho+%.3f (%d steps) crossings %s min flat %.4f dist of pairs in N_J %.3g M1,M2 %.3f %.3f"%(J,mu,m,nu,typ,kind,kk,dV,[round(h,3) for h in hsq],R['ev'],R['r'],R['nst'],R['log'],R['mn'],R['inN'],*small(R['C'])))
            if R['ev'][0]=='b':
                C=R['C']; J=tuple(sorted(J+(int(R['ev'][1]),))); pr=prepare(C,R['cur'],J,(mu,m,nu))
                if pr is None: chain.append('prepare failed'); np.save(OLD+'/runs/stop3_%d_%d.npy'%(seed,k),C); break
                continue
            chain[-1]+=" closest %s pairs %s b (%.4f,%.4f)"%([(round(float(a),6),c,round(float(d),3)) for a,c,d in R['L']],[("%.1e"%a,b) for a,b in R['ph']],R['x'][4],R['x'][5])
            if R['ev'] in ('STOP','NOSTART','LONG','TIME'): np.save(OLD+'/runs/stop3_%d_%d.npy'%(seed,k),R['C'])
            break
        print("coin",seed,k,"r",want,"%.0fs"%(time.time()-t)); [print("   ",c) for c in chain]; sys.stdout.flush()
