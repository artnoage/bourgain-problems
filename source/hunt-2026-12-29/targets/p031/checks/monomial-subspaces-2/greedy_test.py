# second derivation of (6.1): greedy maximal sigma, bound |sigma| >= N_0/(1+2l/theta), and ||P_B restricted to l_oo^sigma|| <= 1/2
import numpy as np, itertools, math
rng=np.random.default_rng(12)
def subgroup(ns,gens):
    z=(0,)*len(ns); S={z}; fr=[z]
    while fr:
        nw=[]
        for x in fr:
            for g in gens:
                y=tuple((a+b)%n for a,b,n in zip(x,g,ns))
                if y not in S: S.add(y); nw.append(y)
        fr=nw
    return S
def annih(ns,gens,els):
    L=math.lcm(*ns); w=[L//n for n in ns]
    return [g for g in els if all(sum(a*b*c for a,b,c in zip(g,h,w))%L==0 for h in gens)]
cnt=0; worst=1e9; mxn=0; bad=0
while cnt<150:
    r=int(rng.integers(1,4)); ns=[int(rng.choice([2,3,4,6,8,9,12,16,24,30])) for _ in range(r)]
    if r==1: ns=[int(rng.integers(60,1200))]
    N=int(np.prod(ns)); 
    if N<40 or N>1300: continue
    l=int(rng.integers(1,4)); th=2.0**(-l-1)
    els=list(itertools.product(*[range(n) for n in ns])); idx={e:i for i,e in enumerate(els)}
    data=[];ok=True
    for i in range(l):
        for tr in range(60):
            gens=[els[int(rng.integers(0,N))] for _ in range(int(rng.integers(1,3)))]
            S=subgroup(ns,gens)
            if N//len(S)>=1/th: break
        else: ok=False; break
        x=els[int(rng.integers(0,N))]; data.append((gens,S,x))
    if not ok: continue
    # labels of cosets of K_i^perp
    labs=[]
    for gens,S,x in data:
        H=annih(ns,gens,els); assert len(H)*len(S)==N
        lab=-np.ones(N,dtype=int);c=0
        for g in range(N):
            if lab[g]<0:
                for h in H: lab[idx[tuple((a+b)%n for a,b,n in zip(els[g],h,ns))]]=c
                c+=1
        labs.append((lab,np.zeros(c,dtype=int),int(math.floor(th*len(H)+1e-9)),len(H)))
    sig=[]
    for g in rng.permutation(N):
        if all(cn[lab[g]]<t for lab,cn,t,_ in labs):
            sig.append(int(g))
            for lab,cn,t,_ in labs: cn[lab[g]]+=1
    lb=N/(1+2*l/th)
    if len(sig)<lb-1e-9: bad+=1
    worst=min(worst,len(sig)/lb)
    # norm of P_B on l_oo^sigma
    B=set()
    for gens,S,x in data: B|=set(tuple((a+b)%n for a,b,n in zip(x,y,ns)) for y in S)
    E=np.array(els); w=E/np.array(ns); F=np.exp(2j*np.pi*(w@E.T)); ids=[idx[b] for b in B]
    PB=(F[ids].T@F[ids].conj())/N
    v=np.abs(PB[:,sig]).sum(axis=1).max(); mxn=max(mxn,v)
    if v>0.5+1e-9: bad+=1
    qmin=min(N//len(S) for _,S,_ in data)
    if len(B)>l*N/qmin+1e-9: bad+=1
    cnt+=1
print("random cases:",cnt,"; min |sigma| / (N_0/(1+2l/theta)) =",round(worst,3),"; max ||P_B|sigma|| =",round(mxn,4),"; violations:",bad)
