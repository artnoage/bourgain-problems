# Lemma 3.2: for J in Z/P, |J|<=2s, s=floor(P/16): the space V={A0 B0 + A1 B1} contains all phi with phi|_J=0, sum phi=0.
# exact linear algebra modulo a prime ell = 1 mod P with P-th (and 12P-th) roots of unity in F_ell.
import random, sys
def find_prime(m, start):
    k=start//m+1
    def isp(n):
        if n<2: return False
        for p in (2,3,5,7,11,13,17,19,23,29,31,37):
            if n%p==0: return n==p
        d=n-1;s=0
        while d%2==0: d//=2;s+=1
        for a in (2,3,5,7,11,13,17,19,23,29,31,37):
            x=pow(a,d,n)
            if x in(1,n-1): continue
            for _ in range(s-1):
                x=x*x%n
                if x==n-1: break
            else: return False
        return True
    while not isp(k*m+1): k+=1
    return k*m+1
def root(m,ell):
    # element of exact order m
    fac=[];x=m;p=2
    while p*p<=x:
        if x%p==0:
            fac.append(p)
            while x%p==0:x//=p
        p+=1
    if x>1: fac.append(x)
    while True:
        g=random.randrange(2,ell); h=pow(g,(ell-1)//m,ell)
        if all(pow(h,m//p,ell)!=1 for p in fac): return h
def rank_mod(M,ell):
    M=[r[:] for r in M]; rk=0; rows=len(M); cols=len(M[0])
    for c in range(cols):
        piv=None
        for r in range(rk,rows):
            if M[r][c]%ell: piv=r;break
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]; inv=pow(M[rk][c],-1,ell); Rk=[v*inv%ell for v in M[rk]]; M[rk]=Rk
        for r in range(rk+1,rows):
            f=M[r][c]
            if f: 
                Mr=M[r]; M[r]=[(a-f*b)%ell for a,b in zip(Mr,Rk)]
        rk+=1
    return rk
random.seed(5)
def nullspace(M,cols,ell):
    # basis of {v: M v=0}
    M=[r[:] for r in M]; piv=[]; rk=0
    for c in range(cols):
        p=None
        for r in range(rk,len(M)):
            if M[r][c]%ell: p=r;break
        if p is None: continue
        M[rk],M[p]=M[p],M[rk]; inv=pow(M[rk][c],-1,ell); M[rk]=[v*inv%ell for v in M[rk]]
        for r in range(len(M)):
            if r!=rk and M[r][c]:
                f=M[r][c]; M[r]=[(a-f*b)%ell for a,b in zip(M[r],M[rk])]
        piv.append(c); rk+=1
        if rk==len(M): break
    free=[c for c in range(cols) if c not in piv]; B=[]
    for fcol in free:
        v=[0]*cols; v[fcol]=1
        for i,c in enumerate(piv): v[c]=(-M[i][fcol])%ell
        B.append(v)
    return B
def test(P,J,ell,z6P,s):
    # z = primitive 6P-th root => e(x) for x in (1/6P)Z ; half-frequencies need e(x/2): use 12P-th root w
    w=z6P # order 12P: w = e(1/(12P))
    e=lambda num: pow(w,num%(12*P),ell)   # e(num/(12P))
    J=sorted(J); g=[x for x in range(P)]; random.shuffle(g); g=g[:2*s-len(J)]
    z=[12*f for f in J]+[12*x+4 for x in g]   # in units 1/(12P): f/P -> 12f ; (g+1/3)/P -> 12g+4
    # up to unit constants (factor -i each): B0=prod (e((x-z)/2)-e(-(x-z)/2)), B1=prod(e(x-z)-e(-(x-z)))
    B0=[];B1=[]
    for j in range(P):
        x=12*j; b0=1;b1=1
        for zi in z:
            d=(x-zi); assert d%2==0
            b0=b0*(e(d//2)-e(-(d//2)))%ell; b1=b1*(e(d)-e(-d))%ell
        B0.append(b0);B1.append(b1)
    Jset=set(J); Jc=[j for j in range(P) if j not in Jset]
    assert all((B0[j]==0)==(j in Jset) and (B1[j]==0)==(j in Jset) for j in range(P))
    # spectrum of B0,B1
    inv=pow(P,-1,ell)
    h0=[sum(B0[j]*e(-12*r*j) for j in range(P))*inv%ell for r in range(P)]; h1=[sum(B1[j]*e(-12*r*j) for j in range(P))*inv%ell for r in range(P)]
    assert all(h0[r]==0 for r in range(P) if min(r,P-r)>s); ev={(2*r)%P for r in range(-s,s+1)}; assert all(h1[r]==0 for r in range(P) if r not in ev)
    n=len(Jc)
    A0=nullspace([[e(-12*r*j) for j in Jc] for r in range(-s,s+1)],n,ell); A1=nullspace([[e(-24*r*j) for j in Jc] for r in range(-s,s+1)],n,ell)
    gens=[[a*B0[j]%ell for a,j in zip(v,Jc)] for v in A0]+[[a*B1[j]%ell for a,j in zip(v,Jc)] for v in A1]
    rk=rank_mod(gens,ell); sums={sum(v)%ell for v in gens}
    return n,rk,sums=={0}
for P in (27,81,):
    s=P//16; ell=find_prime(12*P,10**9); w=root(12*P,ell)
    tests=[list(range(k)) for k in range(0,2*s+1)]+[random.sample(range(P),k) for k in range(0,2*s+1) for _ in range(3)]+[[0,1,P-1][:min(3,2*s)]]
    ok=True
    for J in tests:
        n,rk,sz=test(P,J,ell,w,s); ok&=(rk==n-1 and sz)
    print(P,s,len(tests),"all: rank = |J^c|-1 and every element of V has sum 0:",ok); sys.stdout.flush()
P=243;s=P//16;ell=find_prime(12*P,10**9);w=root(12*P,ell)
for J in ([],list(range(2*s)),random.sample(range(P),2*s)):
    n,rk,sz=test(P,J,ell,w,s); print(P,s,len(J),n,rk,sz)
