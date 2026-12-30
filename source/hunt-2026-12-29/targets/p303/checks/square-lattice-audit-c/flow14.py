"""r<16: follow (i) the flow defined in the TEXT (Sigma_- = real spheres and type-H classes only), in flat coordinates, through crossings of non-real pairs with the circle;
records crossings and the wall at which the coin leaves its component."""
import numpy as np, sys, time
from fractions import Fraction as Fr
from flow import *
DRMIN=2e-5
def rf(k_slot,j,x,sl):
    """reflection for the pair in slot index k_slot crossing the circle in the phase N_j (j=1,2), on the 9-vector (a1,c1,a2,c2,b1,b2,z1,z2,t)"""
    x=x.copy(); j0=1 if k_slot<2 else 2; s=x[k_slot]; Z=x[6]+x[7]
    if j==j0: x[k_slot]=-s; x[3+j]+=s
    else: E=Z-s; x[k_slot]=s+2*E; x[3+j]+=E; x[8]+=2*E
    return x
def app(ops,x,sl):
    for k,j in ops: x=rf(k,j,x,sl)
    return x
def textflow(mu,m,nu,typ,x0,rng):
    """returns (kind, path function rho -> 9-vector)"""
    B=cn.nullspace(cn.relations(mu,m,nu)); G=np.array([[float(cn.Q(a,b)) for b in B] for a in B]); Bn=np.array([[float(a) for a in b] for b in B]); Gi=np.linalg.inv(G)
    c0=np.linalg.lstsq(Bn.T,x0,rcond=None)[0]; ids=[i for i in range(4) if typ[i]=='R']+[4,5]+[6+j for j in (0,1) if mu[j]==0]
    S=[Gi@Bn[:,i] for i in ids]; U,s,_=np.linalg.svd(np.array(S).T,full_matrices=True); k=int((s>1e-9).sum()); W=U[:,:k]; GW=W.T@G@W; ev=np.linalg.eigvalsh(GW)
    ip=lambda a,b:a@G@b
    if k==6:
        F=[Bn[:,i] for i in ids]; ws=[('S%d'%i,cn.vec(**{cn.V9[i]:1})) for i in ids]; R=[r for r in cn.rays(B,ws) if cn.Q(r)<0]
        if not R: return None,None
        e=np.array([float(a) for a in R[rng.integers(len(R))]]); e=np.linalg.lstsq(Bn.T,e,rcond=None)[0]; e/=np.sqrt(-ip(e,e)); sh=-ip(c0,e); r0=np.arcsinh(sh); y=(c0-sh*e)/np.cosh(r0)
        return 'full',lambda r:(np.cosh(r0+r)*y+np.sinh(r0+r)*e)@Bn
    if min(abs(ev))<1e-9:
        n0=W@np.linalg.eigh(GW)[1][:,np.argmin(abs(ev))]; a=ip(c0,n0); return 'degenerate',lambda r:(np.exp(r)*c0-np.sinh(r)/a*n0)@Bn
    pW=W@np.linalg.solve(GW,W.T@G@c0); pP=c0-pW
    if ev.max()<0: sh=np.sqrt(-ip(pW,pW)); r0=np.arcsinh(sh); u=pW/sh; y=pP/np.cosh(r0); return 'negdef',lambda r:(np.cosh(r0+r)*y+np.sinh(r0+r)*u)@Bn
    sh=np.sqrt(-ip(pP,pP)); r0=np.arcsinh(sh); u=pP/sh; y=pW/np.cosh(r0); return 'lorentz dim W=%d'%k,lambda r:(np.cosh(r0+r)*y+np.sinh(r0+r)*u)@Bn
def follow(C,xp,sl,verbose=False,dr=0.03,rmax=8.0,tol=1e-5,h=1e-5):
    st=struct(C); val=periods(st); pk=[k for k in st['pl']]+['g1','g2']+[k for k in val if k[0]=='F' and k[-1]=='1']; ops=[]; En=[i for i in range(4) if sl[i][0]=='E']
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
    tg0=xp(0.0); _,f0,_=ev(C,st,ops,tg0); plus=f0[8:]; r=0.0; cur=st; fc=f0; Cc=C; log=[]; hist=[]
    while r<rmax:
        gap=min((cur['th'][(i+1)%cur['n']]-cur['th'][i])%(2*np.pi) for i in range(cur['n'])); h=min(1e-5,max(2e-3*gap,2e-7)); tol=min(1e-5,max(1e-2*gap,3e-7))
        J=np.zeros((len(f0),16)); ok=True; tx=np.concatenate([fc[:8],[0]]); tx[8]=xp(r)[8]
        for k,B in enumerate(BAS):
            f1=None
            for sg in (1,-1):
                s1,f1,o1=ev(Cc@expi(B,sg*h),cur,ops,tx)
                if f1 is not None: f1=sg*(f1-fc)/h; break
            if f1 is None: ok=False; break
            J[:,k]=f1
        if not ok: break
        sv=np.linalg.svd(J,compute_uv=False); Ji=np.linalg.pinv(J,rcond=max(sv[9]/sv[0]*.3,1e-4)); done=False
        while dr>DRMIN:
            x9=xp(r+dr); tgt=np.concatenate([x9[:8],plus]); C1=Cc; f=fc; stt=cur; good=False; o1=ops
            for it in range(8):
                dH=Ji@(tgt-f)
                if np.linalg.norm(dH)>0.3: break
                C1=C1@expi(sum(a*b for a,b in zip(dH,BAS)),1.0); stt,f,o1=ev(C1,cur,ops,x9)
                if f is None: break
                if np.abs(tgt-f).max()<tol: good=True; break
            if good: done=True; break
            dr/=2
        if not done: break
        u,_,v=np.linalg.svd(C1); C1=u@v; r+=dr; Cc=C1; cur=stt; fc=f
        if len(o1)>len(ops): log.append((round(r,4),o1[-1]))
        ops=o1; hist.append((r,closest(cur)))
        if verbose: print("  rho+%.4f"%r,"dr %.4f"%dr,"closest",[(round(float(a),5),b,round(float(c),3)) for a,b,c in closest(cur)],"ops",ops,flush=True)
        dr=min(dr*1.6,0.08)
    return r,Cc,cur,ops,log,hist
if __name__=="__main__":
    seed,want,num=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); verb=len(sys.argv)>4; rng=np.random.default_rng(seed); k=0
    while k<num:
        C=haar(rng); st=struct(C)
        if st is None or st['n']!=want: continue
        val=periods(st); sl=slots(st)
        if sl is None: continue
        k+=1; cl,b=integers(st,val,sl)
        if not b or b[0][0]>1e-4: print("integers failed",cl,b); continue
        _,mu,m,nu=b[0]; typ=''.join('R' if s[0]!='E' else 'E' for s in sl); x0=xvec(val,sl); x0=x0/np.sqrt(Qf(x0)); kind,xp=textflow(mu,m,nu,typ,x0,rng); t=time.time()
        hasflow=bool(flowrays(mu,m,nu,typ)); print("coin",k,"r",st['n'],"word",st['ij'],"mu",mu,"m",m,"nu",nu,typ,"text flow:",kind,"| flow in the refined chamber exists:",hasflow,"start err %.1e"%(np.abs(xp(0.0)-x0).max() if xp else 0),flush=True)
        if xp is None: continue
        r,Cc,cur,ops,log,hist=follow(C,xp,sl,verb); L=closest(cur); x=app(ops,xp(r),sl); g=L[0]
        ph=[]
        for w in cur['inner']:
            t0=np.angle(w); i=max(range(cur['n']),key=lambda i:-((t0-cur['th'][i])%(2*np.pi))); nm='O/D'
            if i in (cur['cl']['b1'][0],cur['cl']['b2'][0]): nm='N'
            elif i in (cur['pl']['db1'][0],cur['pl']['db2'][0]): nm='G'
            ph.append((float(1-abs(w)),nm))
        near=[p for p in ph if p[0]<2e-3 and p[1]=='O/D']
        kindw="FOLD-" if near else "FOLD" if g[0]<2e-3 and g[1] in('se','es') and g[2]<.5 else ("SS-WALL" if g[1]=='ss' and g[0]<2e-3 and min(x[4],x[5])<5e-4 else "STOPPED")
        print("   crossings",log,"b flat (%.3f,%.3f) geometric (%.4f,%.4f)"%(xp(r)[4],xp(r)[5],x[4],x[5]),"closest",[(round(float(a),6),c,round(float(d),3)) for a,c,d in L],"pairs",[("%.1e"%a,b) for a,b in ph],"EXIT rho+%.4f"%r,kindw,"%.0fs"%(time.time()-t),flush=True)
