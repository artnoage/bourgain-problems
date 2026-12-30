"""follow the flow of 8.4 for q = 3 (r = 14), J = {} ; if the path ends at a wall b_j = 0, go on in the stratum W_{j} (b_j kept at a tiny value), etc."""
import numpy as np, sys, time, pickle
from flow2 import *
from flow import B
def split(d):
    nm=[k for k in d['v'] if k[0] in 'abch']; NM=[k for k in d['v'] if k[0] in 'ABCG']
    return nm,np.array([d['v'][k] for k in nm]),NM,np.array([d['v'][k] for k in NM])
def flow_target(G,Gi,v,names,J,eps=None):
    """returns function tau -> values, for x with values v (x^2 = 1 after normalisation); J list of indices j with (x,b_j) ~ 0 kept"""
    n=len(names); cx=Gi@v; 
    bj=[names.index('b%d'%j) for j in J]
    # split off span(b_j): x = xb + xV
    if bj:
        Gb=G[np.ix_(bj,bj)]; cb=np.zeros(n); cb[bj]=np.linalg.solve(Gb,v[bj]); vb=G@cb
        def proj(S): c=np.zeros(n); c[names.index(S)]=1; c[bj]-=np.linalg.solve(Gb,G[bj,names.index(S)]); return c
    else:
        cb=np.zeros(n); vb=np.zeros(n)
        def proj(S): c=np.zeros(n); c[names.index(S)]=1; return c
    xV=cx-cb; vV=v-vb; nV=(xV@G@xV)**.5; xV=xV/nV; vV=vV/nV
    Sig=[S for S in names if S[0] in 'ac' or (S[0]=='h' and int(S[1]) not in J)]
    if not Sig: Sig=['h1']
    Cs=np.array([proj(S) for S in Sig]); GS=Cs@G@Cs.T; w,U=np.linalg.eigh(GS)
    keep=abs(w)>1e-9
    assert np.all(Cs@(G@xV)>0),('positivity',Sig,Cs@(G@xV))
    # radical of W0 not in kernel of G?
    rad=[U[:,i]@Cs for i in range(len(w)) if not keep[i]]; rad=[r for r in rad if np.linalg.norm(G@r)>1e-8]
    if rad:
        n0=rad[0]; s=n0@G@xV
        return lambda tau:(np.exp(tau)*vV-np.sinh(tau)/s*(G@n0))*nV+vb,'deg'
    Q=U[:,keep]; cW=Cs.T@(Q@np.diag(1/w[keep])@Q.T@(Cs@(G@xV))); vW=G@cW; vP=vV-vW; q=cW@G@cW
    if (w[keep]>0).any():
        rho=np.arccosh(q**.5); return lambda tau:(np.cosh(rho+tau)/np.cosh(rho)*vW+np.sinh(rho+tau)/np.sinh(rho)*vP)*nV+vb,'lor'
    rho=np.arcsinh((-q)**.5); return lambda tau:(np.sinh(rho+tau)/np.sinh(rho)*vW+np.cosh(rho+tau)/np.cosh(rho)*vP)*nV+vb,'neg'
def gaps(d):
    n=len(d['L']); g={}
    for k in range(n):
        p=d['L'][k]+d['L'][(k+1)%n]; t=d['ph'][k][0]; key={'se':'se','es':'se'}.get(p,p+'_'+t); g[key]=min(g.get(key,9),d['len'][k])
    return g
def follow(C,J,taumax=6.,maxsteps=120):
    d=info(C); 
    if d is None: return None
    nm,v,NM,V_=split(d); pats=pattern(nm,v)
    if not pats or pats[0][0]>1e-6: return dict(end='no pattern')
    M=pats[0][1]; G=gramm(nm,M); Gi=np.linalg.pinv(G,rcond=1e-9); V0=v@Gi@v
    v=v/V0**.5; Vp=V_/np.linalg.norm(V_)
    tgt,kind=flow_target(G,Gi,v,nm,J); tau=0; dt=0.01; Vs=[V0]; ref=(d['ph'],d['th']); steps=0
    def F(C,ref):
        d=info(C,ref)
        if d is None: return None
        nm2,a,NM2,b=split(d)
        if nm2!=nm: return None
        s=a@Gi@a
        if not s>0: return None
        return np.concatenate([a/s**.5,b/np.linalg.norm(b)]),s,d
    cur=F(C,ref); end='max'
    while tau<taumax and steps<maxsteps:
        steps+=1; h=1e-6; J_=np.zeros((len(cur[0]),15)); bad=False
        for i in range(15):
            a=F(C@expH(B[i],h),ref); b=F(C@expH(B[i],-h),ref)
            if a is None or b is None: bad=True; break
            J_[:,i]=(a[0]-b[0])/(2*h)
        if bad: end='jac'; break
        Ji=np.linalg.pinv(J_,rcond=1e-4); ok=False
        while dt>1e-7:
            T=np.concatenate([tgt(tau+dt),Vp]); C1=C; good=False; r2=ref
            for it in range(8):
                f=F(C1,r2)
                if f is None: break
                R=T-f[0]; r2=(f[2]['ph'],f[2]['th'])
                if abs(R).max()<1e-8: good=True; break
                dx=Ji@R
                if np.linalg.norm(dx)>0.3: break
                C1=C1@expH(np.tensordot(dx,B,1),1.0)
            if good: ok=True; break
            dt/=3
        if not ok: end='stop'; break
        C=C1; cur=f; ref=(f[2]['ph'],f[2]['th']); tau+=dt; dt=min(dt*1.6,.15); Vs.append(f[1])
        g=gaps(f[2]); 
        if g.get('se',9)<1e-6: end='FOLD'; break
        bmin=min((f[2]['v'][k]/f[1]**.5,k) for k in nm if k[0]=='b' and int(k[1]) not in J)  if len(J)<2 else (9,'')
        if bmin[0]<2e-3: end='WALL '+bmin[1]; break
    d=cur[2]; nr=min([s for t,s in d['nonreal']]+[9])
    vv={k:x/cur[1]**.5 for k,x in d['v'].items() if k in nm}
    return dict(end=end,kind=kind,tau=tau,V0=V0,Vmax=max(Vs),V=Vs[-1],gaps={k:float('%.1e'%x) for k,x in gaps(d).items()},vals={k:round(float(x),4) for k,x in vv.items()},steps=steps,nonreal=nr,C=C)
def run(seed):
    t0=time.time(); rng=np.random.default_rng(4000+seed)
    while True:
        C=norm1(haar(rng)); cr=crit(C)
        if any(c[1] is None for c in cr) or sum(c[3] for c in cr)!=14: continue
        d=info(C)
        if d is not None and d['clo']<1e-6: break
    J=[]; out=[]
    for rnd in range(4):
        try: r=follow(C,J)
        except AssertionError as e: out.append(('assert',str(e)[:150])); break
        if r is None: out.append('None'); break
        out.append((list(J),{k:x for k,x in r.items() if k!='C'}))
        if r['end'].startswith('WALL'): J=sorted(J+[int(r['end'][-1])]); C=r['C']; continue
        break
    return seed,out,time.time()-t0
if __name__=='__main__':
    with Pool(8) as p:
        for s,o,t in p.imap_unordered(run,range(int(sys.argv[1]))):
            print('start',s,'time %.0f'%t)
            for x in o:
                if isinstance(x,tuple) and isinstance(x[1],dict): J,r=x; print('    J=',J,r['end'],r.get('kind'),'tau %.3f V0 %.0f Vmax %.0f'%(r.get('tau',0),r.get('V0',0),r.get('Vmax',0)),'gaps',r.get('gaps'),'vals',r.get('vals'),'steps',r.get('steps'),'nonreal %.1e'%r.get('nonreal',0))
                else: print('    ',x)
            sys.stdout.flush()
