# Lemma L, Lemma L', small cells: pure integer tests of the statements (with a general mesh g instead of g_D=ceil(D^(1-4eps')),
# because 8 g_D <= D needs D >= 8^30; the proofs use only g <= step <= 2g and 8g <= D, resp. nothing on g for L').
import random, sys
random.seed(20261230)

def grid(N,g,mode):
    # integers 0=t0<...<tk=N with g<=step<=2g
    if mode==0:
        k=N//g; r=N-k*g
        st=[g]*(k-1)+[g+r]
        random.shuffle(st)
    else:
        st=[]; rest=N
        while rest>2*g:
            hi=min(2*g,rest-g)
            s=random.randint(g,hi); st.append(s); rest-=s
        st.append(rest)
    assert all(g<=s<=2*g for s in st), (N,g,st)
    t=[0]
    for s in st: t.append(t[-1]+s)
    assert t[-1]==N
    return t

def testL(trials):
    bad=0; mind=10**9; maxpairs=0
    for _ in range(trials):
        D=random.randint(32,90); g=random.randint(1,D//8)
        t=grid(D,g,random.randint(0,1))
        G=2*D
        def lines():
            a=[random.randint(-5,5)]
            for i in range(random.randint(1,4)): a.append(a[-1]+random.randint(G,G+random.choice([0,1,3,50])))
            return a
        a=lines(); ap=lines()
        cells=[(i,j) for i in range(len(a)-1) for j in range(len(ap)-1) if random.random()<0.6]
        if not cells: continue
        inL=set(cells)
        import bisect
        def isin(p):
            i=bisect.bisect_right(a,p[0])-1; j=bisect.bisect_right(ap,p[1])-1
            return (i,j) in inL
        # m: often next to a line
        i,j=random.choice(cells)
        def coord(lo,hi):
            r=random.random()
            if r<0.35: return min(hi-1,lo+random.randint(0,D//2+2))
            if r<0.7: return max(lo,hi-1-random.randint(0,D//2+2))
            return random.randint(lo,hi-1)
        m=(coord(a[i],a[i+1]),coord(ap[j],ap[j+1]))
        assert isin(m)
        h=D//2
        w=[]
        for c,al in ((0,a),(1,ap)):
            lo=m[c]-h
            inside=[x for x in al if lo<=x<lo+D]
            assert len(inside)<=1
            if not inside: w.append(lo)
            else:
                x=inside[0]; tj=max(s for s in t[:-1] if s<=x-lo) if x-lo<D else None
                # largest of t_0..t_k with t_j<=x-lo; j<k automatically
                assert max(s for s in t if s<=x-lo)==tj
                w.append(x-tj)
        Q=[(w[0]+u,w[1]+s) for u in range(D) for s in range(D) if isin((w[0]+u,w[1]+s))]
        Qs=set(Q)
        ok = m in Qs
        # union of D-cells
        for p in range(len(t)-1):
            for q in range(len(t)-1):
                vals={ (w[0]+u,w[1]+s) in Qs for u in (t[p],t[p+1]-1) for s in (t[q],t[q+1]-1)}
                full=sum(1 for u in range(t[p],t[p+1]) for s in range(t[q],t[q+1]) if (w[0]+u,w[1]+s) in Qs)
                if full not in (0,(t[p+1]-t[p])*(t[q+1]-t[q])): ok=False
        pairs=[((x,y),(x+dx,y+dy)) for (x,y) in Q for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)) if isin((x+dx,y+dy)) and (x+dx,y+dy) not in Qs]
        if len(pairs)>4*D: ok=False
        maxpairs=max(maxpairs,len(pairs)/(4*D))
        for q,_ in pairs:
            dist=max(abs(m[0]-q[0]),abs(m[1]-q[1]))
            mind=min(mind,dist/D)
            if 4*dist<D: ok=False
        if not ok: bad+=1; print("FAIL L",D,g,t,a,ap,cells,m)
    print("Lemma L: trials",trials,"failures",bad,"min |m-q|/D",mind,"max pairs/(4D)",maxpairs)

def testLp(trials):
    bad=0; worst=0
    for _ in range(trials):
        g=random.randint(1,6); N=random.randint(3*g,14*g)
        t=grid(N,g,random.randint(0,1)); k=len(t)-1
        cells=[(i,j) for i in range(k) for j in range(k) if random.random()<random.choice([0.4,0.7,0.95])]
        if not cells: continue
        cs=set(cells)
        import bisect
        cell=lambda p:(bisect.bisect_right(t,p[0])-1,bisect.bisect_right(t,p[1])-1)
        K=random.randint(1,4)
        chosen=random.sample(cells,min(K,len(cells))); K=len(chosen)
        V=set()
        for (i,j) in chosen:
            for _ in range(random.randint(1,3)):
                V.add((random.randint(t[i],t[i+1]-1),random.randint(t[j],t[j+1]-1)))
        def d1(c,p): # distance of interval cell to coordinate
            return max(0,t[c]-p,p-(t[c+1]-1))
        def distcell(c,p): return max(d1(c[0],p[0]),d1(c[1],p[1]))
        W=[c for c in cells if min(distcell(c,p) for p in V)<=g]
        # components: adjacent = share an edge (contain neighbours q~q')
        comp={}; 
        for c in W:
            if c in comp: continue
            st=[c]; comp[c]=c
            while st:
                x=st.pop()
                for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    y=(x[0]+dx,x[1]+dy)
                    if y in W and y not in comp: comp[y]=c; st.append(y)
        U={}
        for c in W: U.setdefault(comp[c],[]).append(c)
        ok=True
        inside=lambda p: 0<=p[0]<N and 0<=p[1]<N and cell(p) in cs
        for p in V:
            if cell(p) not in W: ok=False
        S=0
        for r,cl in U.items():
            pts=[(x,y) for (i,j) in cl for x in range(t[i],t[i+1]) for y in range(t[j],t[j+1])]
            ps=set(pts)
            xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
            S+=max(max(xs)-min(xs),max(ys)-min(ys))+2
            for (x,y) in pts:
                for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    qq=(x+dx,y+dy)
                    if inside(qq) and qq not in ps:
                        if min(max(abs(qq[0]-p[0]),abs(qq[1]-p[1])) for p in V)<=g: ok=False
        if S>36*K*g: ok=False
        worst=max(worst,S/(36*K*g))
        if not ok: bad+=1; print("FAIL L'",N,g,t,cells,V)
    print("Lemma L': trials",trials,"failures",bad,"max sum/(36Kg)",worst)

def testsmall(trials):
    bad=0; mx=0
    for _ in range(trials):
        D=random.randint(4,30); G=random.randint(2*D,12*D)
        N=random.randint(3*G,8*G)
        t=grid(N,G,random.randint(0,1))
        fine=[0]
        for i in range(len(t)-1):
            L=t[i+1]-t[i]; k=random.randint(-(-L//(4*D)),L//(2*D))
            q,r=divmod(L,k); st=[q+1]*r+[q]*(k-r); random.shuffle(st)
            assert all(2*D<=s<=4*D for s in st),(L,D,st)
            for s in st: fine.append(fine[-1]+s)
        import bisect
        for _ in range(20):
            w=random.randint(-D,N)
            idx={bisect.bisect_right(fine,x)-1 for x in range(w,w+D) if 0<=x<N}
            mx=max(mx,len(idx))
            if len(idx)>2: bad+=1
    print("small cells: failures",bad,"max number of 1-dim. intervals met",mx)
testL(int(sys.argv[1]) if len(sys.argv)>1 else 3000)
testLp(int(sys.argv[2]) if len(sys.argv)>2 else 5000)
testsmall(3000)
