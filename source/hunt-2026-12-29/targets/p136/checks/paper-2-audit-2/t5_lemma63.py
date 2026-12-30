# Lemma 6.3 (comparison with balls), random data. H(p)=|p|^2/2+h(p), h random trigonometric polynomial with
# |h|+|grad h|+|D^2 h| <= eta (eta plays the role of eps^(3/2)).
# Hypotheses used by the proof: |Delta|<=1e-3, |b-rho v_i|^2<=e, |rho|v_i|-1/2| small.
import numpy as np
rng=np.random.default_rng(12345)
def run(ntr,d,eta,emax,dmax):
    worst_lo=np.inf; worst_up=np.inf; wl=None
    tight=[np.inf,np.inf]
    for tr in range(ntr):
        K=rng.integers(1,6)
        W=rng.normal(size=(K,d)); W/=np.maximum(1,np.linalg.norm(W,axis=1))[:,None]*rng.uniform(0.5,1.0,size=K)[:,None]*1.0
        W/=np.maximum(1,np.linalg.norm(W,axis=1))[:,None]
        c=rng.normal(size=K); c*=eta/(3*np.abs(c).sum()); ph=rng.uniform(0,2*np.pi,K)
        h=lambda p:(c*np.cos(W@p+ph)).sum(); gh=lambda p:-(c*np.sin(W@p+ph))@W
        Hh=lambda p:-(W.T*(c*np.cos(W@p+ph)))@W
        H=lambda p:0.5*p@p+h(p); gH=lambda p:p+gh(p)
        vh=rng.normal(size=d); vh/=np.linalg.norm(vh)
        e=emax*rng.uniform(0,1)
        # choose hat p with gradient b=0.5*vh+pert, |pert|<=sqrt(e), Delta random
        pert=rng.normal(size=d); pert*=np.sqrt(e)*rng.uniform(0,1)/np.linalg.norm(pert)
        Dl=dmax*rng.uniform(-1,1)*10**rng.uniform(-4,0)
        # solve gH(ph_)=b: fixed point
        b=0.5*vh+pert; p=b.copy()
        for _ in range(60): p=b-gh(p)
        # energy level E:=H(p)+Delta plays the role of 1/8 (|E-1/8| is small)
        E=H(p)+Dl
        for _ in range(12):
            typ=rng.integers(0,4)
            if typ==0: v=rng.normal(size=d)
            elif typ==1: v=vh+10**rng.uniform(-4,0)*rng.normal(size=d)
            elif typ==2: v=-vh+10**rng.uniform(-4,0)*rng.normal(size=d)
            else: v=b+10**rng.uniform(-6,-1)*rng.normal(size=d)
            v/=np.linalg.norm(v)
            # maximizer: v=nu gH(q), H(q)=E.  Newton in (q,s), gH(q)=s v
            q=0.5*v; s=0.5
            for _ in range(60):
                F=np.concatenate([gH(q)-s*v,[H(q)-E]])
                J=np.zeros((d+1,d+1)); J[:d,:d]=np.eye(d)+Hh(q); J[:d,d]=-v; J[d,:d]=gH(q)
                st=np.linalg.solve(J,-F); q+=st[:d]; s+=st[d]
                if np.abs(st).max()<1e-15: break
            assert s>0 and abs(H(q)-E)<1e-13
            L=q@v; ex=L-p@v; qi=1-vh@v; Dp=max(Dl,0); Dm=max(-Dl,0)
            lo=0.2*qi+Dp-3*Dm-10*e; up=2*qi+3*Dp+20*e
            if ex-lo<worst_lo: worst_lo=ex-lo; wl=(qi,Dl,e,ex)
            worst_up=min(worst_up,up-ex)
            assert ex>=lo-1e-13 and ex<=up+1e-13,(ex,lo,up,qi,Dl,e)
            # second derivation (without balls): lower  1.9*Delta^+ -2.1*Delta^- + c*|q-p|^2, upper Delta/|b|+|b||v-b/|b||^2/(4*0.49)
            nb=np.linalg.norm(b); up2=Dl/nb+nb**2*0+nb*np.sum((v-b/nb)**2)/(4*0.49)+0
            assert ex<=up2+1e-13,(ex,up2)
            nu=1/np.linalg.norm(gH(q)); lo2=nu*(Dl+0.49*np.sum((q-p)**2)); assert ex>=lo2-1e-13
    print("d=%d eta=%.0e e<=%.0e |Delta|<=%.0e: %d trials ok; smallest slack below %.2e, above %.2e"%(d,eta,emax,dmax,ntr*12,worst_lo,worst_up))
for d in (2,3,6,12):
    for eta in (1e-6,1e-3,1e-2):
        for emax in (0,1e-8,1e-4):
            run(400,d,eta,emax,1e-3)
