# Sharp combinatorial test of the covering inequality |m-n| <= g + S + D in the proof of Lemma 2Z:
# for each configuration the minimal free length g of an admissible walk m -> m_* (stop at n) is computed with Dijkstra.
import random, heapq
random.seed(2)
d=lambda p,q:max(abs(p[0]-q[0]),abs(p[1]-q[1]))
viol=0; tot=0; best=10**9; cfg=0; crossings_checked=0
for trial in range(250):
    L1,L2=random.randint(14,34),random.randint(3,9)
    pts=[(i,j) for i in range(L1) for j in range(L2)]
    if random.random()<.5:
        a=random.randint(3,L1-6); b=random.randint(1,L2-1); pts=[p for p in pts if not(a<=p[0]<a+4 and p[1]>=b)]
    P=set(pts); D=random.randint(1,3); ell=D+random.randint(1,4)
    V=[random.choice(pts) for _ in range(random.randint(1,3))]
    W=set(p for p in pts if min(d(p,v) for v in V)<=ell)
    comp={}; comps=[]
    for p in W:
        if p in comp: continue
        st=[p]; comp[p]=len(comps); c=[p]
        while st:
            u=st.pop()
            for e in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(u[0]+e[0],u[1]+e[1])
                if q in W and q not in comp: comp[q]=len(comps); st.append(q); c.append(q)
        comps.append(c)
    S=sum(max(max(p[0] for p in c)-min(p[0] for p in c),max(p[1] for p in c)-min(p[1] for p in c))+2 for c in comps)
    bd=[set() for _ in comps]
    for i,c in enumerate(comps):
        for p in c:
            for e in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(p[0]+e[0],p[1]+e[1])
                if q in P and comp.get(q,-1)!=i: bd[i].add(q)
    distV={p:min(d(p,v) for v in V) for p in pts}
    # checks of hypothesis (ii)
    assert all(distV[q]>ell for b in bd for q in b)
    cfg+=1
    for n in random.sample(pts,min(6,len(pts))):
        for m in random.sample(pts,min(6,len(pts))):
            # Dijkstra from m; a point p stops the walk if n in Q(p) possible (|p-n|<D) for free points, or n in the same U_i for points near V
            D0={m:0}; h=[(0,m)]; done=set(); g=None
            while h:
                c,p=heapq.heappop(h)
                if p in done: continue
                done.add(p)
                if distV[p]<D:
                    if comp.get(n,-1)==comp[p]: g=c; break
                    for q in bd[comp[p]]:
                        if q not in D0 or c<D0[q]: D0[q]=c; heapq.heappush(h,(c,q))
                else:
                    if d(p,n)<D: g=c; break
                    for x in range(p[0]-D,p[0]+D+1):
                        for y in range(p[1]-D,p[1]+D+1):
                            q=(x,y)
                            if q in P and q!=p:
                                c2=c+d(p,q)
                                if q not in D0 or c2<D0[q]: D0[q]=c2; heapq.heappush(h,(c2,q))
            if g is None: continue
            tot+=1; sl=g+S+D-d(m,n); best=min(best,sl)
            if sl<0: viol+=1
print("configurations %d, pairs %d, violations %d, smallest slack g+S+D-|m-n| = %d"%(cfg,tot,viol,best))
