# (G1)-(G5) checked by brute force for L=100..103, K=20 and all 16 shapes
import itertools
def nb(x): return [(x[0]+1,x[1]),(x[0]-1,x[1]),(x[0],x[1]+1),(x[0],x[1]-1)]
corners=[(1,1),(1,-1),(-1,1),(-1,-1)]
def refl(p,t): return (p[0]*t[0],p[1]*t[1])
for L in (100,101,102,103):
  K=20
  B=[(a,b) for a in range(-L,L+1) for b in range(-L,L+1)]
  inf=lambda x:max(abs(x[0]),abs(x[1])); one=lambda x,y:abs(x[0]-y[0])+abs(x[1]-y[1])
  maxbd=maxcol=0
  for ks in itertools.product((K,K+1),repeat=4):
    k=dict(zip(corners,ks))
    U={x for x in B if all(t[0]*x[0]+t[1]*x[1]<=2*L-k[t] for t in corners)}
    bd={x for x in U if any(y not in U for y in nb(x))}; Uo=U-bd
    # G4
    assert Uo=={x for x in B if inf(x)<=L-1 and all(t[0]*x[0]+t[1]*x[1]<=2*L-k[t]-1 for t in corners)}
    for x in Uo:
      for j in (0,1):
        if x[j]:
          y=list(x); y[j]-=1 if x[j]>0 else -1; assert tuple(y) in Uo
    bd1={x for x in Uo if any(y in bd for y in nb(x))}
    fr={};ai=set()
    for t in corners:
      kk=k[t]; fr[t]=[refl((L-i,L-kk+i),t) for i in range(kk+1)]; a=[refl((L-i-1,L-kk+i),t) for i in range(kk)]
      assert set(fr[t])<=bd and set(a)<=Uo; ai|=set(a)
      for i in range(kk):
        assert {y for y in nb(a[i]) if y in bd}=={fr[t][i],fr[t][i+1]}
        assert sum(y in Uo for y in nb(a[i]))==2
      if kk==K:
        V=U-set(fr[t]); k2=dict(k); k2[t]=K+1
        assert V=={x for x in B if all(s[0]*x[0]+s[1]*x[1]<=2*L-k2[s] for s in corners)}
        f2=[refl((L-i,L-K-1+i),t) for i in range(K+2)]
        assert f2==[refl((L,L-K-1),t)]+a+[refl((L-K-1,L),t)]
    for s,t in itertools.combinations(corners,2):
      assert min(one(x,y) for x in fr[s] for y in fr[t])>=L
    side=bd-set().union(*map(set,fr.values()))
    zm=set()
    for z in side:
      assert inf(z)==L
      w=[y for y in nb(z) if inf(y)==L-1]; assert len(w)==1 and w[0] in Uo and [y for y in nb(w[0]) if y in bd]==[z]
      zm.add(w[0])
    assert bd1==ai|zm
    col=set()
    for x in bd:
      for dx in range(-2,3):
        for dy in range(-2+abs(dx),3-abs(dx)):
          y=(x[0]+dx,x[1]+dy)
          if y in Uo: col.add(y)
    assert max(L-inf(x) for x in bd|col)<=12
    maxbd=max(maxbd,len(bd)); maxcol=max(maxcol,len(col))
    assert len(bd)<=8*L and len(col)<=200*L and len(U)<=5*L*L
    for z in bd: # neighbours in U of a boundary site lie in bd u bd1
      assert all((y in bd or y in bd1) for y in nb(z) if y in U)
  print('L',L,'ok; max|bd|/L',maxbd/L,' max|col|/L',maxcol/L)
