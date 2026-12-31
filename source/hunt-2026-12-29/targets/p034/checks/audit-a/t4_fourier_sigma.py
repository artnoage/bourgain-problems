# Lemma 5 for the true measure sigma: Monte Carlo of E[y^b prod psi(S_x)^{(+-)}] for |I|=1,2,3 and several b,
# j=2 (petals = points) and j=3 (petals = pairs, partially shared), compared with (delta1, d'^{-1/2}).
import numpy as np, math
rng=np.random.default_rng(5)
def psi(s): return s/np.maximum(1,np.abs(s))
def mc(Ps,eps,signs,b,ny,n=400000,reps=5):
    vals=[]
    d=len(Ps[0])
    for _ in range(reps):
        y=np.exp(2j*np.pi*rng.random((n,ny)))
        F=np.ones(n,complex)
        for P,e,s in zip(Ps,eps,signs):
            S=np.zeros(n,complex)
            for p,ep in zip(P,e): S+=ep*np.prod(y[:,list(p)],axis=1)
            S/=math.sqrt(d); f=psi(S); F*= f if s>0 else f.conj()
        for v,bv in b.items(): F*=y[:,v]**bv
        vals.append(F.mean())
    vals=np.array(vals); return vals.mean(), vals.std()/math.sqrt(reps)
def cxx(Ps,eps):
    d=len(Ps[0]); k=len(Ps); c=np.zeros((k,k),complex)
    for i in range(k):
        di=dict(zip(Ps[i],eps[i]))
        for l in range(k):
            dl=dict(zip(Ps[l],eps[l])); c[i,l]=sum(di[p]*np.conj(dl[p]) for p in di if p in dl)/d
    return c
# kappa=E min(|g|,|g|^2), |g|^2 ~ Exp(1)
t=np.linspace(0,60,6000001); kap=np.trapezoid(np.minimum(t,np.sqrt(t))*np.exp(-t),t) if hasattr(np,'trapezoid') else np.trapz(np.minimum(t,np.sqrt(t))*np.exp(-t),t)
print("kappa=%.5f"%kap)
for j in (2,3):
    for d in (4,16,64):
        ny=d*(j-1)
        base=[tuple(range(i*(j-1),(i+1)*(j-1))) for i in range(d)]
        for k in (1,2,3):
            best={}
            for trial in range(3):
                Ps=[list(base) for _ in range(k)]
                eps=[np.exp(2j*np.pi*rng.random(d)) for _ in range(k)]
                c=cxx(Ps,eps); d1=max([abs(c[i,l]) for i in range(k) for l in range(k) if i!=l] or [0])
                signs=[1,-1,1][:k]
                tests={'b=0':{}, 'b=-1_p':{v:-1 for v in base[0]}, 'b=1pt':{0:-1}, 'b=p-q':{**{v:1 for v in base[0]},**{v:-1 for v in base[1]}}, 'b=2p-q':{**{v:-2 for v in base[0]},**{v:1 for v in base[1]}}}
                for name,b in tests.items():
                    m,s=mc(Ps,eps,signs,b,ny,n=100000 if d==64 else 200000,reps=3)
                    r=abs(m)/(d1+d**-.5)
                    if name not in best or r>best[name][0]: best[name]=(r,abs(m),s,d1)
            print("j=%d d'=%2d |I|=%d : "%(j,d,k)+"  ".join("%s |E|=%.4f(+-%.4f)"%(nm,v[1],v[2]) for nm,v in best.items())+"  [2|I|/sqrt(d')=%.3f]"%(2*k/math.sqrt(d)))
