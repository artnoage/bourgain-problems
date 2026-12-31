"""Lemma 3.1 of [P] for finite families of strand points and ARBITRARY B_k subset F_k (random, empty, full)."""
import numpy as np
rng=np.random.default_rng(3)
fails=dict.fromkeys(['lip','dmon','sT','part','c','d','e','delta>=s'],0); maxlev=0
for trial in range(400):
    n=rng.integers(5,120); h1=1e-3; lb=h1/rng.choice([4,50]); eps=rng.choice([.5,.1,.02])
    X=rng.random((n,2))*rng.choice([.01,.1,1]); last=rng.random(n)<.3
    D=np.where(last,0,h1/2*2.0**rng.integers(0,8,n)); T=np.where(last,lb,2*D*2.0**rng.integers(0,6,n))
    dist=np.hypot(X[:,None,0]-X[None,:,0],X[:,None,1]-X[None,:,1]); Z=rng.random((40,2))*1.2; dz=np.hypot(Z[:,None,0]-X[None,:,0],Z[:,None,1]-X[None,:,1])
    dd=np.vstack([dist,dz]); allp=np.vstack([X,Z]); pd=np.hypot(allp[:,None,0]-allp[None,:,0],allp[:,None,1]-allp[None,:,1])
    Rem=np.ones(n,bool); B=[]; F=[]; d=[]; s=[]; TT=[]; Bm=np.zeros(n,bool)
    while Rem.any():
        dk=np.maximum(dd[:,Bm],D[Bm]).min(1) if Bm.any() else np.full(len(dd),np.inf)
        Tk=np.maximum(T[Rem]-dd[:,Rem],0).max(1); sk=np.minimum(dk,Tk); Fk=Rem&(T>=eps*sk[:n]-1e-15)
        d.append(dk); s.append(sk); TT.append(Tk); F.append(Fk)
        mode=rng.integers(4); b=Fk&(rng.random(n)<[0,1,.5,.1][mode]); B.append(b); Bm=Bm|b; Rem=Rem&~Fk
        for g in (dk,Tk,sk):
            if np.isfinite(g).all() and (np.abs(g[:,None]-g[None,:])>pd+1e-12).any(): fails['lip']+=1
        k=len(s)-1
        if k and (d[k]>d[k-1]+1e-15).any(): fails['dmon']+=1
        if k and ((sk>Tk+1e-15).any() or (Tk>eps*s[k-1]+1e-15).any()): fails['sT']+=1
        if k and (np.minimum(d[k],s[k-1])<sk-1e-15).any(): fails['delta>=s']+=1
        if len(s)>200: raise SystemExit('no end')
    maxlev=max(maxlev,len(F))
    if not (sum(f.astype(int) for f in F)==1).all(): fails['part']+=1
    for k,f in enumerate(F):
        for p in np.flatnonzero(f):
            if eps*s[k][p]>T[p]+1e-15 or any(not(s[j][p]>T[p]/eps-1e-12 and d[j][p]>=s[j][p]) for j in range(k)): fails['c']+=1
            if not s[k][p]>0: fails['e']+=1
            for j in range(k-1):
                if (B[j]&(np.maximum(dist[p],D)<=T[p]/eps*(1-1e-12))).any(): fails['d']+=1
print('levels <=',maxlev,fails)
