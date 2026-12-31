"""Discrete model of S'' (remark at the end of 7.4), exact rational arithmetic.
Pieces: skeletons of Q_1,Q_2,Q_3 on a square grid with step 1/20 (strip width 1/10 = 2 cells).
Checks: gluing, continuity of alpha'(f), local constant 1/2, sup bound, beta' alpha' = id,
d''(p_v,p_w) <= eps*C0*d_G(v,w) for the inner (path) distance.  A test, not a proof."""
from fractions import Fraction as Fr
import itertools, random, heapq, math, sys
H=20; W=2                      # cells per unit, strip width in cells
def piece(n):
    """grid points of Q_n: list of points, strips[j][(s,y)] -> point (s=0 is the glued side), centre p"""
    pts=set(); strips=[]
    if n==1:
        for x in range(0,H+W+1):
            for y in range(W+1): pts.add((x,y))
        strips=[{(s,y):(s,y) for s in range(H+1) for y in range(W+1)}]; p=(H+1,1)
    if n==2:
        for x in range(0,3*H+1):
            for y in range(W+1): pts.add((x,y))
        strips=[{(s,y):(s,y) for s in range(H+1) for y in range(W+1)},
                {(s,y):(3*H-s,y) for s in range(H+1) for y in range(W+1)}]; p=(3*H//2,1)
    if n==3:
        for x in range(-2*H,2*H+1):
            for y in range(W+1): pts.add((x,y))
        for y in range(-2*H,1):
            for x in range(-1,2): pts.add((x,y))
        strips=[{(s,y):(-2*H+s,y) for s in range(H+1) for y in range(W+1)},
                {(s,y):(2*H-s,y) for s in range(H+1) for y in range(W+1)},
                {(s,y):(y-1,-2*H+s) for s in range(H+1) for y in range(W+1)}]; p=(0,1)
    return pts,strips,p
P={n:piece(n) for n in (1,2,3)}
def nb(pts,q):
    for d in ((1,0),(-1,0),(0,1),(0,-1)):
        r=(q[0]+d[0],q[1]+d[1])
        if r in pts: yield r
def inner_diam(n):
    pts,_,p=P[n]; best=0
    for a in pts:
        dist={a:0}; st=[a]
        for u in st:
            for w in nb(pts,u):
                if w not in dist: dist[w]=dist[u]+1; st.append(w)
        assert len(dist)==len(pts); best=max(best,max(dist.values()))
    return Fr(best,H)          # l1 path distance >= Euclidean inner distance
C0=2*max(inner_diam(n) for n in (1,2,3))
def GT(T,rho,z):
    t=len(T); mn=min(rho[x][y] for x in T for y in T if x!=y)
    Lam=max(Fr(1),Fr(2*t)/mn); adj={}
    def e(u,v): adj.setdefault(u,set()).add(v); adj.setdefault(v,set()).add(u)
    for x in T:
        for i in range(t-1): e((x,T[i]),(x,T[i+1]))
    lab={}
    for x in T:
        for y in T: lab[(x,y)]=(x,x,Fr(0))
    for x,y in itertools.combinations(T,2):
        k=math.ceil(Lam*rho[x][y]); prev=(x,y)
        for i in range(1,k):
            v=('m',x,y,i); lab[v]=(x,y,Fr(i,k)); e(prev,v); prev=v
        e(prev,(y,x))
    return adj,Lam,lab,(z,z)
def test(T,rho,f,z):
    adj,Lam,lab,o=GT(T,rho,z)
    diam=max(rho[x][y] for x in T for y in T); eps=1/(Lam*max(Fr(1),diam))
    lip=max(abs(f[x]-f[y])/rho[x][y] for x in T for y in T if x!=y)
    al={v:Lam*(f[a]+c*(f[b]-f[a])) for v,(a,b,c) in lab.items()}
    adj={u:set(v) for u,v in adj.items()}; adj[o].add('r'); al['r']=Fr(0)
    slot={}; edges=set()
    for u in adj:
        assert len(adj[u])<=3
        for j,w in enumerate(sorted(adj[u],key=str)): slot[(u,w)]=j
    val={}; ident={}; slope=Fr(0); sup=Fr(0)
    for v in adj:
        n=len(adj[v]); pts,strips,p=P[n]
        loc={q:al[v] for q in pts}
        for w in adj[v]:
            for (s,y),q in strips[slot[(v,w)]].items():
                loc[q]=al[v]+(al[w]-al[v])*Fr(H-s,2*H)
        assert loc[p]==al[v]
        for q in pts:
            val[(v,q)]=eps*loc[q]; sup=max(sup,abs(eps*loc[q]))
            for r in nb(pts,q): slope=max(slope,abs(eps*(loc[q]-loc[r]))/(eps*Fr(1,H)))
        if v==o:
            for (s,y),q in strips[slot[(o,'r')]].items(): assert loc[q]==0      # alpha'(f)=0 towards the chain
    for v in adj:
        for w in adj[v]:
            if v=='r' or w=='r': continue
            A=P[len(adj[v])][1][slot[(v,w)]]; B=P[len(adj[w])][1][slot[(w,v)]]
            for y in range(W+1): assert val[(v,A[(0,y)])]==val[(w,B[(0,y)])]    # continuity at glued sides
    assert slope<=lip/2 and sup<=lip, (slope,sup,lip)
    F={v:val[(v,P[len(adj[v])][2])] for v in lab}
    for x in T: assert (F[(x,x)]-F[o])/eps/Lam==f[x]                            # beta' alpha' = id
    return slope/lip if lip else Fr(0)
def dist_check(T,rho,z):
    """inner distance of the centres in the model of S_n (unscaled) against C0*d_G"""
    adj,Lam,lab,o=GT(T,rho,z); slot={(u,w):j for u in adj for j,w in enumerate(sorted(adj[u],key=str))}
    glue={}
    for v in adj:
        for w in adj[v]:
            A=P[len(adj[v])][1][slot[(v,w)]]; B=P[len(adj[w])][1][slot[(w,v)]]
            for y in range(W+1): glue.setdefault((v,A[(0,y)]),[]).append((w,B[(0,y)]))
    src=(o,P[len(adj[o])][2]); D={src:0}; hq=[(0,0,src)]; c=1
    while hq:
        d,_,(v,q)=heapq.heappop(hq)
        if D[(v,q)]<d: continue
        for r,l in [((v,r),1) for r in nb(P[len(adj[v])][0],q)]+[(g,0) for g in glue.get((v,q),[])]:
            if d+l<D.get(r,10**9): D[r]=d+l; heapq.heappush(hq,(d+l,c,r)); c+=1
    g={o:0}; st=[o]
    for u in st:
        for w in adj[u]:
            if w not in g: g[w]=g[u]+1; st.append(w)
    return max(Fr(D[(v,P[len(adj[v])][2])],H)/g[v] for v in adj if v!=o)
random.seed(5); N=0; best=Fr(0); worst=Fr(0)
for it in range(60):
    t=random.choice((2,3,3,4)); T=list(range(t))
    rho=[[Fr(0)]*t for _ in T]
    for x,y in itertools.combinations(T,2): rho[x][y]=rho[y][x]=Fr(random.randint(6,12),random.choice((1,1,5)) if t==2 else 6)
    f=[Fr(0)]+[Fr(random.randint(-9,9),3) for _ in range(t-1)]
    best=max(best,test(T,rho,f,0)); N+=1
    if it<6: worst=max(worst,dist_check(T,rho,0))
assert worst<=C0
print("metric spaces:",N,"| C0 =",C0,"| largest local constant / ||f|| =",best,"(<= 1/2) | largest d(p_o,p_v)/d_G =",float(worst))
print("all assertions hold: continuity, sup bound, zero on the strip towards the chain, beta' alpha' = id")
