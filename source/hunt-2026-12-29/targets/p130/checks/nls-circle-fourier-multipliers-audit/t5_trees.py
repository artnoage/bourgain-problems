"""
Test 5.  Step 0 of Proposition 3.5 with the changes of A.2.

Random trees T: root = monomial of P (4 or 6 letters, (2.2), no simple pair), all other vertices are
four-wave monomials with k != 0 (vertices of F_(1)).  Every edge joins c with conj(c).
For the divisors we use the worst case over all V with sup|V_n| <= v and lower bound delta in (A.1):
     |D(lambda_v)| >= max(delta, |D0(lambda_v)| - 4 v) =: Dlow.
Check:   V_l(lambda(T)) <= max(8, 4 delta/c1) R^4 prod_v (Dlow/delta),  l=1,2,   all factors >= 1.
Also Lemma 3.4 itself with the new notions good (Dlow >= c1 w1) / bad (four letters >= w1/2):
 (a) V_1(lambda(T)) <= 2R^2 V_1(lambda_v)=2R^2 (no simple pairs in P) or a good non-root vertex with w1(k_v) >= <i>.
"""
import random, sys, time
from collections import Counter
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
NT=int(sys.argv[1]) if len(sys.argv)>1 else 200000
br=lambda n:max(1,abs(n))
def fourwave_with(c):
    """monomial with k!=0 containing the letter c=(n,s); returns the three other letters"""
    n,s=c
    while True:
        scale=random.choice((1,2,3,5,10,30,100,abs(n)+1,2*abs(n)+2,abs(n)//2+1))
        g=random.randint(-scale,scale); 
        scale=random.choice((1,2,3,5,10,30,100,abs(n)+1,2*abs(n)+2,abs(n)//2+1))
        h=random.randint(-scale,scale)
        if g==0 or h==0: continue
        # n + (n+g+h) = (n+g)+(n+h)
        return [(n+g+h,s),(n+g,-s),(n+h,-s)]
def rootmono():
    while True:
        r=random.choice((4,4,6,6,8))
        sc=random.choice((1,3,10,100,1000,10000))
        ls=[]
        for i in range(r-1):
            z=random.choice((1,3,sc,sc))
            ls.append((random.randint(-z,z),1 if i<r//2 else -1))
        mom=sum(s*n for n,s in ls)
        ls.append((mom,-1))
        cnt=Counter(ls)
        ok=all(not(cnt[(n,1)]==1 and cnt[(n,-1)]==1) for n in {n for n,s in ls})
        if ok: return ls
def info(letters):
    cnt=Counter(letters)
    modes={n for n,s in letters}
    k={n:cnt[(n,-1)]-cnt[(n,1)] for n in modes}
    sp=sorted([n for n in modes if cnt[(n,1)]==1 and cnt[(n,-1)]==1],key=lambda n:-br(n))
    return cnt,k,sp
def V(letters,l):
    cnt,k,sp=info(letters)
    if not sp: return 1.0
    rem=set(sp[:l])
    v=max([1]+[br(n) for n,s in letters if n not in rem])
    return max(1.0,br(sp[0])/v)
t0=time.time()
worst={1:0,2:0}; nbig=0; stats=Counter()
params=[]
for e in (2.0,2.5,3.0):
    c2=e*2**(-e-(e-2)/2)
    for v in (0.0,0.49,5.0,100.0):
        for dl in (2.0,0.1,1e-3):
            c1=min(1/8,c2/32, dl*c2/(128*v) if v>0 else 1)
            params.append((e,v,dl,c1,max(8,4*dl/c1)))
for t in range(NT):
    root=rootmono()
    verts=[root]; leaves=[(x,0) for x in root]
    n=random.choice((1,1,2,2,3,4,5,6))
    for i in range(n):
        # prefer to attach at large leaves (so that chains of large modes occur)
        if random.random()<.6: idx=max(range(len(leaves)),key=lambda q:(br(leaves[q][0][0]),random.random()))
        else: idx=random.randrange(len(leaves))
        (c,vi)=leaves.pop(idx)
        cb=(c[0],-c[1])
        o=fourwave_with(cb)
        verts.append([cb]+o)
        leaves+= [(x,len(verts)-1) for x in o]
        # occasionally close with letters producing simple pairs: handled by chance and by second scheme below
    # second scheme: "undo" vertex: attach to a leaf a vertex which reproduces conjugates of other leaves
    if random.random()<.5 and len(leaves)>=3:
        for _ in range(10):
            a=random.sample(range(len(leaves)),1)[0]
            c=leaves[a][0]; cb=(c[0],-c[1])
            # want o to contain conj of another leaf b
            b=random.randrange(len(leaves))
            if b==a: continue
            bb=(leaves[b][0][0],-leaves[b][0][1])
            # vertex {cb,bb,x,y}
            if cb[1]==bb[1]:
                tot=cb[0]+bb[0]; z=random.randint(-3,3)
                x=(cb[0]+z,-cb[1]); y=(tot-cb[0]-z,-cb[1])
            else:
                dif=cb[0]-bb[0]
                if dif==0: continue
                q=random.choice((random.randint(-5,5),leaves[random.randrange(len(leaves))][0][0]))
                # cb + x = bb + y (signs): x has sign cb, y has sign bb ; cb0 + x = bb0 + y
                x=(q,cb[1]); y=(q+dif,bb[1])
            nv=[cb,bb,x,y]
            _,k,_=info(nv)
            if any(k.values()):
                leaves.pop(a); verts.append(nv); leaves+=[(z_,len(verts)-1) for z_ in nv[1:]]
                break
    lam=[x for x,_ in leaves]
    # consistency (2.2)
    assert sum(s for n_,s in lam)==0 and sum(s*n_ for n_,s in lam)==0
    R=sum(len(v) for v in verts)
    assert R==len(lam)+2*(len(verts)-1)
    V1=V(lam,1); V2=V(lam,2)
    if V1>1: stats['V1>1']+=1
    if V2>8*R**4: stats['V2>8R^4']+=1
    w1s=[]; D0s={}
    vinfo=[]
    for vv in verts[1:]:
        _,k,_=info(vv)
        w1=max(br(n_) for n_,c in k.items() if c)
        small=min(br(n_) for n_,s in vv)
        vinfo.append((k,w1,small))
    cnt,k,sp=info(lam)
    i=br(sp[0]) if sp else None
    for (e,v,dl,c1,C) in random.sample(params,3):
        prod=1.0; goods=[]
        for (kk,w1,small) in vinfo:
            D0=abs(sum(c*float(abs(n_))**e for n_,c in kk.items()))
            Dl=max(dl,D0-4*v); prod*=Dl/dl
            good=Dl>=c1*w1; bad=small>=w1/2
            assert good or bad
            if good: goods.append(w1)
        for l,VV in ((1,V1),(2,V2)):
            q=VV/(C*R**4*prod); worst[l]=max(worst[l],q)
            assert q<=1,(verts,e,v,dl)
        if V1>2*R*R:
            stats['V1>2R^2']+=1
            assert any(w>=i for w in goods),(verts,lam,e,v,dl)
        if V2>8*R**4:
            assert any(w>=i/2 for w in goods) or (len(sp)>1 and i<=2*br(sp[1]) and any(w>=br(sp[1])/2 for w in goods)),(verts,lam)
print("trees",NT,"stats",dict(stats),"max V_l/(C R^4 prod |D|/d):",worst,"time",round(time.time()-t0,1))
