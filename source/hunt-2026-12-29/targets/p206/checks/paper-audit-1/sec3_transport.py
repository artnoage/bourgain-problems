"""Lemma 3.2 / 3.3 by exact ranks modulo a prime (roots of unity of order 3P in F_q)."""
import random, sys
def isprime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1; r=0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def field(order):
    q=(1<<30)//order*order+1
    while not isprime(q): q-=order
    # element of exact order
    fac=[p for p in range(2,order+1) if order%p==0 and isprime(p)]
    g=2
    while True:
        z=pow(g,(q-1)//order,q)
        if all(pow(z,order//p,q)!=1 for p in fac): return q,z
        g+=1
def rank(rows,q):
    rows=[r[:] for r in rows]; rk=0; n=len(rows[0]) if rows else 0
    for c in range(n):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]%q),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]; inv=pow(rows[rk][c],q-2,q); rows[rk]=[x*inv%q for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]:
                f=rows[i][c]; rows[i]=[(x-f*y)%q for x,y in zip(rows[i],rows[rk])]
        rk+=1
    return rk
def nullspace(rows,n,q):
    rows=[r[:] for r in rows]; rk=0; piv=[]
    for c in range(n):
        p=next((i for i in range(rk,len(rows)) if rows[i][c]%q),None)
        if p is None: continue
        rows[rk],rows[p]=rows[p],rows[rk]; inv=pow(rows[rk][c],q-2,q); rows[rk]=[x*inv%q for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]:
                f=rows[i][c]; rows[i]=[(x-f*y)%q for x,y in zip(rows[i],rows[rk])]
        piv.append(c); rk+=1
    free=[c for c in range(n) if c not in piv]; out=[]
    for f in free:
        v=[0]*n; v[f]=1
        for i,c in enumerate(piv): v[c]=(-rows[i][f])%q
        out.append(v)
    return out
def test(P,s,J,rng):
    q,z=field(3*P)             # z = e(1/(3P));  e(j/P)=z^{3j},  e((g+1/3)/P)=z^{3g+1}
    J=sorted(J); g=rng.sample(range(P),2*s-len(J)); Z=[3*j for j in J]+[3*a+1 for a in g]
    B0=[];B1=[]
    for x in range(P):
        a=pow(z,(-3*x*s)%(3*P),q); b=pow(z,(-6*x*s)%(3*P),q)
        for zz in Z:
            a=a*(pow(z,3*x,q)-pow(z,zz,q))%q; b=b*(pow(z,6*x%(3*P),q)-pow(z,2*zz%(3*P),q))%q
        B0.append(a);B1.append(b)
    assert [x for x in range(P) if B0[x]==0]==J and [x for x in range(P) if B1[x]==0]==J
    Jc=[x for x in range(P) if x not in J]; n=len(Jc)
    ch=lambda r:[pow(z,(-3*r*x)%(3*P),q) for x in Jc]
    A0=nullspace([ch(r) for r in range(-s,s+1)],n,q); A1=nullspace([ch(2*r) for r in range(-s,s+1)],n,q)
    M=[[a*B0[x]%q for a,x in zip(v,Jc)] for v in A0]+[[a*B1[x]%q for a,x in zip(v,Jc)] for v in A1]
    assert all(sum(r)%q==0 for r in M)          # M is contained in the space of mean zero
    rk=rank(M,q)
    # Lemma 3.3: the 4s+1 characters |r|<=2s independent on J^c
    rk3=rank([ch(r) for r in range(-2*s,2*s+1)],q)
    return rk==n-1, rk3==4*s+1
if __name__=='__main__':
    rng=random.Random(5)
    for P,ss in ((9,(1,)),(27,(1,2,3,4)),(81,(1,5,13)),(25,(2,4)),(35,(3,5)),(49,(8,))):
        for s in ss:
            assert 6*s+1<=P
            res=[]
            Js=[[],list(range(2*s)),[ (P//3)*i%P for i in range(3)][:2*s] if P%3==0 else [0]]+[rng.sample(range(P),rng.randint(0,2*s)) for _ in range(8 if P<81 else 3)]
            for J in Js: res.append(test(P,s,sorted(set(J)),rng))
            print(P,s,len(res),'Lemma 3.2 (rank = |J^c|-1):',all(a for a,b in res),' Lemma 3.3:',all(b for a,b in res))
