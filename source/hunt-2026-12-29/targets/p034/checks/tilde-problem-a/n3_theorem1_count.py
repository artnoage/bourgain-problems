"""Counting in the proof of Theorem 1, exact integers.  For random sets Lambda' in F_p^M all subspaces are enumerated.
(i)  own version: f(m)=max{|Lambda' cap U|: dim U=m} satisfies f(m+1) <= (p+1) f(m);
(ii) text (a): W minimal with |Lambda' cap W|>D dim W  =>  |Lambda' cap V_psi| <= (p^2+p+1) D (m-1) for all psi;
(iii) text (b): |S| <= |Psi| ((p^2+p+1) D m + |Phi| + 1), S=((-Lambda u 0)+Psi) cap W minus 0;
(iv) own version of (b): W with |Lambda' cap W|=f(m):  |S| <= |Psi| ((p+1) f(m)+|Phi|+1)."""
import itertools, random
random.seed(3)
def space(p,M):
    V=list(itertools.product(range(p),repeat=M)); ix={v:i for i,v in enumerate(V)}
    add=[[ix[tuple((a+b)%p for a,b in zip(u,v))] for v in V] for u in V]
    mul=[[ix[tuple(c*a%p for a in v)] for v in V] for c in range(p)]
    lev=[{frozenset([0])}]
    for d in range(M):
        nxt=set()
        for U in lev[-1]:
            seen=set(U)
            for v in range(len(V)):
                if v in seen: continue
                W=set()
                for c in range(p):
                    w=mul[c][v]; W.update(add[w][u] for u in U)
                seen|=W; nxt.add(frozenset(W))
        lev.append(nxt)
    return V,add,mul,lev
for p,M,trials in ((2,4,120),(2,5,40),(3,3,80),(5,2,40),(3,4,3)):
    V,add,mul,lev=space(p,M); N=p**M
    gauss=[len(l) for l in lev]; r1=r2=r3=r4=0; cnt=0
    for _ in range(trials):
        dens=random.uniform(.03,.95); Lam={v for v in range(N) if random.random()<dens}
        if random.random()<.4 and M>1:            # structured: heavy on a random subspace
            U=random.choice(sorted(map(sorted,lev[random.randint(1,M-1)]))); Lam|={u for u in U if random.random()<.8}
        Phi=set(random.sample(sorted(Lam),min(len(Lam),random.randint(0,3)))); Lp=Lam-Phi-{0}
        if not Lp: continue
        cU=[{U:len(Lp&U) for U in l} for l in lev]; f=[max(c.values()) for c in cU]
        for m in range(1,M): r1=max(r1,f[m+1]/((p+1)*f[m])) if f[m] else r1
        Psi=set(random.sample(range(N),random.randint(1,3)))
        R={mul[p-1][l] for l in Lam}|{0}
        def S(W): return ({add[r][s] for r in R for s in Psi}&W)-{0}
        def Vpsi(W,s): 
            out=set()
            for c in range(p): out|={add[mul[c][s]][w] for w in W}
            return out
        for m in range(1,M+1):
            W=max(cU[m],key=cU[m].get); r4=max(r4,len(S(W))/(len(Psi)*((p+1)*f[m]+len(Phi)+1)))
        top=max(f[m]/m for m in range(1,M+1))
        for D in {p-1,p-1+.5,(p-1+top)/2,top-1e-9}:
            if D<p-1: continue
            ms=[m for m in range(1,M+1) if f[m]>D*m]
            if not ms: continue
            m=ms[0]; assert m>=2
            for W in [U for U,c in cU[m].items() if c>D*m][:6]:
                cnt+=1
                for s in range(N): r2=max(r2,len(Lp&Vpsi(W,s))/((p*p+p+1)*D*(m-1)))
                r3=max(r3,len(S(W))/(len(Psi)*((p*p+p+1)*D*m+len(Phi)+1)))
    print(f"p={p} M={M} (subspaces per dimension {gauss}): max f(m+1)/((p+1)f(m))={r1:.3f}; {cnt} minimal W: (a) {r2:.3f}, (b) {r3:.3f}; own (b) {r4:.3f}   [all must be <= 1]")
