"""Exact check of (G1)-(G5) of 2.1 for all 16 shapes (K=20, L=100,101,103)."""
import itertools
K=20
def nb(p): x,y=p; return [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
cs=[(1,1),(1,-1),(-1,1),(-1,-1)]
def shape(L,ks):
    return {(x,y) for x in range(-L,L+1) for y in range(-L,L+1) if all(c[0]*x+c[1]*y<=2*L-k for c,k in zip(cs,ks))}
sup=lambda p:max(abs(p[0]),abs(p[1]))
for L in (100,101,103):
    for ks in itertools.product((K,K+1),repeat=4):
        V=shape(L,ks); Z={p for p in V if any(q not in V for q in nb(p))}; V0=V-Z
        fronts={}
        for c,k in zip(cs,ks):
            r=lambda p:(c[0]*p[0],c[1]*p[1])
            xs=[r((L-i,L-k+i)) for i in range(k+1)]; as_=[r((L-i-1,L-k+i)) for i in range(k)]
            assert set(xs)<=Z
            for i,a in enumerate(as_):
                assert a in V0 and {q for q in nb(a) if q in Z}=={xs[i],xs[i+1]} and all(q in V0 for q in nb(a) if q not in Z)
            fronts[c]=(xs,as_)
        for c,d in itertools.combinations(cs,2):
            assert min(abs(p[0]-q[0])+abs(p[1]-q[1]) for p in fronts[c][0] for q in fronts[d][0])>=L
        F=set().union(*[set(f[0]) for f in fronts.values()]); side=Z-F; ns=set()
        for z in side:
            assert sup(z)==L
            n=[q for q in nb(z) if sup(q)==L-1]
            assert len(n)==1 and n[0] in V0 and [q for q in nb(n[0]) if q in Z]==[z]
            ns.add(n[0])
        Z1={p for p in V0 if any(q in Z for q in nb(p))}
        assert Z1==ns|set().union(*[set(f[1]) for f in fronts.values()])
        # Y: l1-distance <= 2 to Z
        Y={p for p in V0 if any((p[0]+i,p[1]+j) in Z for i in range(-2,3) for j in range(-2,3) if abs(i)+abs(j)<=2)}
        assert max(L-sup(p) for p in Z|Y)<=12 and len(Z)<=8*L and len(Y)<=200*L and len(V)<=5*L*L
        assert V0=={p for p in V if sup(p)<=L-1 and all(c[0]*p[0]+c[1]*p[1]<=2*L-k-1 for c,k in zip(cs,ks))}
        for x,y in V0:
            if x: assert (x-(1 if x>0 else -1),y) in V0
            if y: assert (x,y-(1 if y>0 else -1)) in V0
        for t,(c,k) in enumerate(zip(cs,ks)):
            if k==K:
                k2=list(ks); k2[t]=K+1
                W=shape(L,k2); assert V-set(fronts[c][0])==W
                xs,as_=fronts[c]
                new=[(c[0]*(L-i),c[1]*(L-K-1+i)) for i in range(K+2)]
                assert new==[(xs[0][0],xs[0][1]-c[1])]+as_+[(xs[-1][0]-c[0],xs[-1][1])]
    print("L=%d: (G1)-(G5) hold for all 16 shapes"%L)
