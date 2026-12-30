import random, math, cmath, itertools
from ukjm import Alg
random.seed(5)
def rpoly(al,nt,kmax,mmax,pos=False,mmin=0,scale=1.0):
    F={}
    for _ in range(nt):
        k=tuple(random.randint(-kmax,kmax) for _ in range(al.N)); m=tuple(random.randint(0,mmax) for _ in range(al.N))
        if (k,m)==(al.z0,al.z0) or sum(m)<mmin: continue
        c=random.random()*scale if pos else scale*complex(random.gauss(0,1),random.gauss(0,1))
        F[(k,m)]=c
    return F
# 1. rules (4.1),(4.2),(4.11) against evaluation
al=Alg([0.7,0.31])
for t in range(20):
    F=rpoly(al,4,3,2); G=rpoly(al,4,3,2)
    z=[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(2)]; zb=[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(2)]
    e1=al.ev(al.mul(F,G),z,zb)-al.ev(F,z,zb)*al.ev(G,z,zb)
    h=1e-6; mx=0
    for (j,sg) in al.letters:
        zp=list(z); zm=list(z); bp=list(zb); bm=list(zb)
        if sg==1: zp[j]+=h; zm[j]-=h
        else: bp[j]+=h; bm[j]-=h
        fd=(al.ev(F,zp,bp)-al.ev(F,zm,bm))/(2*h); mx=max(mx,abs(fd-al.ev(al.d((j,sg),F),z,zb))/(1+abs(fd)))
    assert abs(e1)<1e-8*(1+abs(al.ev(F,z,zb)*al.ev(G,z,zb))) and mx<1e-6,(e1,mx)
print("rules (4.1),(4.2) ok")
# {<w,J>,U_k J^m}= i (k.w) U_k J^m
w=[1.3,2.7]; LJ={((0,0),(1,0)):w[0],((0,0),(0,1)):w[1]}
G={((2,-1),(1,1)):1.0}; B=al.br(LJ,G); print("homological:",B," expected i*(2*1.3-2.7)=",1j*(2*1.3-2.7))
# 2. Lemma 4.2(a),(b)
worst={}
for trial in range(400):
    N=random.choice([1,2,2,3]); A=[10**random.uniform(-3,0.3) for _ in range(N)]; al=Alg(A)
    F=rpoly(al,random.randint(1,4),2,2 if N<3 else 1); G=rpoly(al,random.randint(1,4),2,2 if N<3 else 1)
    if not F or not G: continue
    b=al.maj(al.br(F,G)); bp=al.brp(al.maj(F),al.maj(G))
    for q,c in b.items(): assert c<=bp.get(q,0)*(1+1e-9)+1e-300,(q,c,bp.get(q))
    rho=10**random.uniform(-2,0.5); x=random.choice([0.5,0.25,0.9,0.1]); xi=[10**random.uniform(-2,0) for _ in range(N)]
    for s in (1.0,0.5,0.1,0.01):
        lhs=al.qn(bp,rho*x,s,xi); rhs=2*(1/(x*(1-x)))**s*al.qn(F,rho,s,xi)*al.qn(G,rho,s,xi)
        r=lhs/rhs if rhs>0 else 0
        worst[s]=max(worst.get(s,0),r); assert r<=1+1e-9,(r,s)
print("Lemma 4.2: max lhs/rhs for s:",worst)
# 3. Lemma 4.3 with general constant 2(8e)^s
w2=0
for trial in range(60):
    N=random.choice([1,2]); al=Alg([10**random.uniform(-2,0) for _ in range(N)])
    F=rpoly(al,2,2,1,pos=True); G=rpoly(al,2,2,1,pos=True)
    if not F or not G: continue
    rho=10**random.uniform(-1,0.3); L=G
    for l in range(1,4):
        L=al.brp(L,F)
        for s in (1.0,0.3,0.01):
            C=2*(8*math.e)**s
            r=al.qn(al.scale(1/math.factorial(l),L),rho/2,s)/((C*al.qn(F,rho,s))**l*al.qn(G,rho,s)); w2=max(w2,r)
            assert r<=1
print("Lemma 4.3: max ratio",w2, " 2(8e)^{1/100}=",2*(8*math.e)**0.01)
# 4. Lemma 4.1(d): |X_G|_1<=rho f^{1/s} on T_rho ; ||DX_G||<=f^{1/s} on T_{rho/2}
r1=r2=0
for trial in range(200):
    N=random.choice([1,2]); al=Alg([10**random.uniform(-2,0.2) for _ in range(N)]); G=rpoly(al,3,2,1)
    if not G: continue
    rho=10**random.uniform(-1,0.5)
    for s in (1.0,0.5):
        f=al.qn(G,rho,s)
        for rr,which in ((rho,1),(rho/2,2)):
            th=[random.uniform(0,2*math.pi) for _ in range(N)]
            h=[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(2*N)]; n=sum(map(abs,h)); h=[x/n*rr*0.999 for x in h]
            z=[al.A[j]*cmath.exp(-1j*th[j])+h[2*j] for j in range(N)]; zb=[al.A[j]*cmath.exp(1j*th[j])+h[2*j+1] for j in range(N)]
            if which==1:
                v=sum((b[0]+1)*abs(al.ev(al.d(b,G),z,zb)) for b in al.letters); r1=max(r1,v/(rho*f**(1/s)))
            else:
                v=max(sum((b[0]+1)*abs(al.ev(al.d(b,al.d(a,G)),z,zb)) for b in al.letters) for a in al.letters); r2=max(r2,v/f**(1/s))
print("Lemma 4.1(d) ratios (must be <=1): %.4f %.4f"%(r1,r2)); assert r1<=1 and r2<=1
