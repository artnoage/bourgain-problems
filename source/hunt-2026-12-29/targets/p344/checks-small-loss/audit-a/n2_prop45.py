# Simulation of the construction in Prop. 4.5 with random/adversarial heights obeying only what Lemmas 4.2(i), 4.3(b),(d), 4.4 give.
import random, math, sys
def seq(p,eta,C0):
    w=[p]
    while w[-1]>0:
        g=w[-1]; step=max(C0, C0*math.floor(eta*(p-g)/C0+1e-12)); w.append(max(0,g-step))
    return w
def run(J,C0,eta,rho0,k0,err,d,rng,mode):
    S={J}; seqs={J:seq(J,eta,C0)}
    G=sorted(set(seqs[J]))
    def choose(G,fixed,lower):
        # heights from the top to the bottom. fixed: dict level->height for levels >= z ; lower: dict of lower bounds for old levels
        k={}
        lowenv=-1e18
        for y in reversed(G):
            if y in fixed: k[y]=fixed[y]; continue
            up=min([k[z]+d*(z-y) for z in k]+[k0*(1+err)])
            lo=max([k[z]-err*k0 for z in k])
            if y in lower: lo=max(lo,lower[y]-err*k0)
            # consistency with the Lipschitz bound 4.3(d) for the old levels below y
            for x in lower:
                if x<y: lo=max(lo,lower[x]-err*k0-d*(y-x))
            assert lo<=up+1e-6,(lo,up)
            lo=min(lo,up)
            m=mode if mode!='mix' else rng.choice(['lazy','jumpy','unif','geo'])
            if m=='lazy': v=lo if rng.random()<0.9 else rng.uniform(lo,up)
            elif m=='jumpy': v=lo if rng.random()<0.7 else up
            elif m=='geo':
                base=max(k.values()); t=max(2.05*base, rho0*k0*1.01)
                v=min(max(t,lo),up) if rng.random()<0.4 else lo
            else: v=rng.uniform(lo,up)
            if y==0: v=max(v,min(up,k0*(1-err)))
            k[y]=v
        return k
    k=choose(G,{J:0.0},{})
    steps=0; hist=[]
    while True:
        def pplus(y): return min(p for p in S if p>y)
        def zz(y):
            return min(w for w in seqs[pplus(y)] if w>y)
        jumps=[(zz(y),y) for y in G if y<J and k[y]>max(2*k[zz(y)],rho0*k0)]
        if not jumps: break
        z,y=max(jumps,key=lambda t:t[0])   # z as large as possible
        p=pplus(y)
        assert z-y>C0, "short jump"        # (1)
        assert z<p, "z equals special point"
        if hist:
            zp,yp,Gp,kp=hist[-1]
            assert z<zp                     # (3)
            if z>yp:                        # case (S)
                assert p==zp and z-y<=eta*(zp-z)+1e-9 and z-y<=eta*(zp-yp)+1e-9
                typ='S'
            else:                           # case (D)
                assert k[z]>=max(2*kp[zp],rho0*k0)-10*err*k0-1e-6
                typ='D'
        else: typ='0'
        hist.append((z,y,list(G),dict(k)))
        S.add(z); seqs[z]=seq(z,eta,C0)
        Gn=sorted(set(G)|set(seqs[z]))
        assert all(x<z for x in set(Gn)-set(G))
        fixed={x:k[x] for x in G if x>=z}
        lower={x:k[x] for x in G if x<z}
        k=choose(Gn,fixed,lower); G=Gn; steps+=1
        if steps>5000: raise Exception('too many steps')
    # Lemma 4.6 for the final tree
    R0=4*C0/eta
    smax=math.log(2)/math.log(1+eta/2)+3
    rho1=2**(smax)*rho0
    for y in G:
        if y>=J: continue
        r=min(p for p in S if p>y)-y
        if r>=R0:
            for i,w in enumerate(G):
                if y<=w<=y+r/2:
                    wp=G[i+1]
                    assert wp-w<=eta*r+1e-9
                    if k[y]>=rho1*k0: assert k[w]>=0.5*rho0*k0-1e-6
    return steps,len(S),len(G)
rng=random.Random(1)
best={}
for trial in range(6000):
    C0=rng.choice([1,2,4]); J=C0*rng.choice([50,200,1000,3000]); d=rng.choice([3,4,6])
    eta=rng.choice([0.05,0.1,0.24]); rho0=rng.choice([0.05,0.1,0.24])
    k0=rng.uniform(0.2,1.0)*d*J*0.5
    if 0.5*rho0*k0/d<=C0+1: continue
    err=rho0/60
    mode=rng.choice(['lazy','jumpy','unif','geo','mix'])
    r=run(J,C0,eta,rho0,k0,err,d,rng,mode)
    key=(eta,rho0)
    b=best.get(key,(0,))
    if r[0]>b[0]: best[key]=(r[0],r[1],r[2],J,C0,mode)
for k in sorted(best): 
    eta,rho0=k; J=best[k][3]
    print(k,best[k],"bound C*(2+log_{1/eta}J) ~", round((2+math.log(1/rho0)/math.log(5/3)+2)*(2+math.log(J)/math.log(1/eta)),1))
print("all assertions passed")
