"""q = 4 (r = 16): the flow of Lemma 8.2 / 8.4 with the rotation-safe period code, for the starts for which flow.py stopped for technical reasons.  auditor's code"""
from flow4 import *
import pickle
from lem82b import recipe
NM8=['a1','b1','c1','h1','a2','b2','c2','h2']
def gen_target(G,Gi,v,Sig,nm):
    cx=Gi@v; Cs=np.array([[1. if n==S else 0. for n in nm] for S in Sig]); GS=Cs@G@Cs.T; w,U=np.linalg.eigh(GS); keep=abs(w)>1e-9; assert np.all(Cs@v>0)
    rad=[U[:,i]@Cs for i in range(len(w)) if not keep[i]]; rad=[r for r in rad if np.linalg.norm(G@r)>1e-8]
    if rad:
        n0=rad[0]; s=n0@v; return (lambda tau: np.exp(tau)*v-np.sinh(tau)/s*(G@n0)),'deg'
    Q=U[:,keep]; cW=Cs.T@(Q@np.diag(1/w[keep])@Q.T@(Cs@v)); vW=G@cW; vP=v-vW; q=cW@G@cW; assert np.linalg.norm(vP)>1e-6
    if (w[keep]>0).any(): rho=np.arccosh(q**.5); return (lambda tau: np.cosh(rho+tau)/np.cosh(rho)*vW+np.sinh(rho+tau)/np.sinh(rho)*vP),'lor'
    rho=np.arcsinh((-q)**.5); return (lambda tau: np.sinh(rho+tau)/np.sinh(rho)*vW+np.cosh(rho+tau)/np.cosh(rho)*vP),'neg'
def run5(a):
    seed,C=a; t0=time.time(); d=info(C); nm,v,NM,V_=split(d); assert nm==NM8,nm
    p=pat8(v); s=p[0][1]; G=np.array(gram(s[0],s[1],s[2],s[3]),float); Gi=np.linalg.pinv(G,rcond=1e-9); V0=v@Gi@v; v=v/V0**.5; Vp=V_/np.linalg.norm(V_)
    kind,res,_=recipe(s)
    if res is not None:
        e2=float(res[0]); e=np.array(res[1],float)/(-e2)**.5; assert (e>=-1e-12).all() or kind.startswith('D'); xe=v@Gi@e; y=v+xe*e; ny=(y@Gi@y)**.5; y=y/ny; rho=np.arcsinh(-xe); tgt=lambda tau: np.cosh(rho+tau)*y+np.sinh(rho+tau)*e
    else:
        Sig=[n for n in nm if n[0]!='h']+[('h%d'%j) for j,mu in ((1,s[1]),(2,s[3])) if mu==0]; tgt,k2=gen_target(G,Gi,v,Sig,nm); kind+=' '+k2
    assert np.allclose(tgt(0),v,atol=1e-7); tau=0; dt=0.01; ref=(d['ph'],d['th']); steps=0; Vm=V0
    def F(C,ref):
        d=info(C,ref)
        if d is None: return None
        n1,a,n2,b=split(d); q=a@Gi@a
        return (np.concatenate([a/q**.5,b/np.linalg.norm(b)]),q,d) if n1==nm and q>0 else None
    cur=F(C,ref); end='max'
    while tau<8 and steps<200 and time.time()-t0<2400:
        steps+=1; h=1e-6; J=np.zeros((len(cur[0]),15)); bad=False
        for i in range(15):
            x1=F(C@expH(B[i],h),ref); x2=F(C@expH(B[i],-h),ref)
            if x1 is None or x2 is None: bad=True; break
            J[:,i]=(x1[0]-x2[0])/(2*h)
        if bad: end='jac'; break
        Ji=np.linalg.pinv(J,rcond=1e-4); ok=False
        while dt>1e-7:
            T=np.concatenate([tgt(tau+dt),Vp]); C1=C; good=False; r2=ref
            for it in range(8):
                f=F(C1,r2)
                if f is None: break
                R=T-f[0]; r2=(f[2]['ph'],f[2]['th'])
                if abs(R).max()<1e-8: good=True; break
                dx=Ji@R
                if not np.isfinite(dx).all() or np.linalg.norm(dx)>.3: break
                C1=C1@expH(np.tensordot(dx,B,1),1.)
            if good: ok=True; break
            dt/=3
        if not ok: end='stop'; break
        C=C1; cur=f; ref=(f[2]['ph'],f[2]['th']); tau+=dt; dt=min(dt*1.6,.15); Vm=max(Vm,f[1])
        if gaps(f[2]).get('se',9)<1e-6: end='FOLD'; break
    g=gaps(cur[2]); 
    if end in('jac','stop') and g.get('se',9)<1e-3: end='FOLD~'
    return dict(seed=seed,kind=kind,end=end,tau=tau,V0=V0,Vmax=Vm,gaps={k:float('%.1e'%x) for k,x in g.items()},minval=float(min(cur[0][:8])),steps=steps,time=time.time()-t0)
if __name__=='__main__':
    Q=pickle.load(open('q4ok.pkl','rb')); jobs=[(i,Q[i]['C']) for i in map(int,sys.argv[1:])]
    with Pool(5) as p:
        for r in p.imap_unordered(run5,jobs): print({k:(float('%.3g'%x) if isinstance(x,float) else x) for k,x in r.items()}); sys.stdout.flush()
