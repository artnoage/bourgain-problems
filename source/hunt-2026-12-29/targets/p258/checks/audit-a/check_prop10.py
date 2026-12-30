# Proposition 10 with gaps that are chosen AGAINST the energy E0 (greedy contraction of the Dirichlet solution at E0)
import numpy as np
rng=np.random.default_rng(23)
K,m,lam,J,gap=16,2,4.0,40,10
A=K**m; S={K,K**2}
E0=0.5
def block(): 
    v=np.zeros(A)
    for s in S: v[s-1]=lam*rng.choice([-1,1])
    return v
def adversarial_gap(p1,p0,n):
    # feedback: keep r = psi(n+1)/psi(n) at E0 equal to 0.3 (contraction 0.3 per step), V in [-4,4]
    out=[]
    for _ in range(n):
        inv=p0/p1 if abs(p1)>1e-12 else 1e12
        best=None
        for v in np.concatenate([[np.clip(E0-0.3-inv,-4,4)],np.linspace(-4,4,81)]):
            r=(E0-v)-inv
            c=abs(r-0.3) if r>0.24 else 5+abs(r-0.3)
            if best is None or c<best[0]: best=(c,v)
        v=best[1]; out.append(v); p1,p0=(E0-v)*p1-p0,p1
        s=np.hypot(p1,p0); p1/=s;p0/=s
    return np.array(out)
V=[];p1,p0=1.0,0.0;marks=[]
for j in range(J):
    for blk in (block(),None):
        if blk is None: blk=adversarial_gap(p1,p0,gap); marks.append(('gap',len(V)))
        else: marks.append(('block',len(V)))
        for v in blk:
            p1,p0=(E0-v)*p1-p0,p1
            V.append(v)
        s=np.hypot(p1,p0); p1/=s;p0/=s
V=np.array(V); marks.append(('end',len(V)))
NS=200000
k=rng.uniform(np.pi/4,3*np.pi/4,NS); E=2*np.cos(k); w=2*np.sin(k)*(np.pi/2)/NS
E=np.concatenate([[E0],E]); 
p1=np.ones_like(E);p0=np.zeros_like(E);lg=np.zeros_like(E);rec=[]
mk={pos:typ for typ,pos in marks}
for n in range(len(V)):
    if n in mk: rec.append((mk[n],lg.copy()))
    p1,p0=(E-V[n])*p1-p0,p1
    s=np.hypot(p1,p0);p1/=s;p0/=s;lg+=np.log(s)
rec.append(('end',lg.copy()))
gb=np.zeros_like(E);gg=np.zeros_like(E)
for (t,a),(t2,b) in zip(rec[:-1],rec[1:]):
    if t=='block': gb+=b-a
    else: gg+=b-a
print("E0: total log R = %.1f, from blocks %.1f, from adversarial gaps %.1f"%(lg[0],gb[0],gg[0]))
print("other E: mean gain per block %.3f, mean gain per gap %.3f"%(np.sum(gb[1:]*w)/w.sum()/J,np.sum(gg[1:]*w)/w.sum()/J))
d=np.abs(E[1:]-E0)
for eps in (1e-1,1e-2,1e-3,1e-4): print('  |E-E0|<%g: samples %d, min log R %.1f'%(eps,(d<eps).sum(),lg[1:][d<eps].min() if (d<eps).any() else np.nan))
for thr in (0,0.1,0.25,0.5,1.0):
    print("  measure{E in I: log R(N) < %.2f J m} = %.5f"%(thr,w[lg[1:]<thr*J*m].sum()))
# Pointwise inequality of the proof, with c m := 0.8, y0 = c m/4
cm=0.8;y0=cm/4
Gs=np.zeros_like(E);ok=True
for (t,a),(t2,b) in zip(rec[:-1],rec[1:]):
    X=b-a
    neg=np.maximum(-(X+y0),0)
    Gs+=neg
    if t=='block': Gs+=1.25*cm*(X<cm)
print("pointwise bound log R >= J cm - (J+1) y0 - G holds:",bool(np.all(lg>=J*cm-(J+1)*y0-Gs-1e-9)))
