# Same exact test (full rank mod p => full rank in characteristic 0) for the examples named in the text:
# products, a one-dimensional critical set, a degenerate minimum.  All series are computed modulo a prime p = 1 mod 8,
# so that i and sqrt(i) exist mod p.  Unknown u(w)=c1 w+..., solved from F(cos u, cos w)=0 coefficient by coefficient.
import sys
def isprime(n):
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
p=(1<<61)+1
while not(p%8==1 and isprime(p)): p+=2
g=2
while pow(g,(p-1)//2,p)==1: g+=1
z8=pow(g,(p-1)//8,p); I=z8*z8%p; assert (I*I+1)%p==0
inv=lambda a: pow(a,-1,p)
N=50
def mul(a,b):
    c=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(N-i): c[i+j]=(c[i+j]+x*b[j])%p
    return c
fact=[1]
for i in range(1,N+2): fact.append(fact[-1]*i%p)
C=[0]*N
for i in range(0,N,2): C[i]=(1 if (i//2)%2==0 else p-1)*inv(fact[i])%p
def one_minus_cos(U):   # 1-cos U
    U2=mul(U,U); pw=[1]+[0]*(N-1); s=[0]*N; k=1
    while 2*k<N+2:
        pw=mul(pw,U2); co=inv(fact[2*k]); co=co if k%2==1 else p-co
        s=[(x+co*y)%p for x,y in zip(s,pw)]; k+=1
    return s
def solve(rhs,c1):     # 1-cos U = rhs(w)= r2 w^2+..., c1^2/2=r2
    assert (c1*c1-2*rhs[2])%p==0 and rhs[0]==0 and rhs[1]==0
    U=[0]*N; U[1]=c1; ic=inv(c1)
    for m in range(2,N-2):
        s=one_minus_cos(U); U[m]=(U[m]+(rhs[m+1]-s[m+1])*ic)%p
    s=one_minus_cos(U); assert all((s[i]-rhs[i])%p==0 for i in range(N-1))
    return U[:N-2]
def rank(rows):
    M=[r[:] for r in rows]; rk=0
    for c in range(len(M[0])):
        q=next((i for i in range(rk,len(M)) if M[i][c]%p),None)
        if q is None: continue
        M[rk],M[q]=M[q],M[rk]; iv=inv(M[rk][c]); M[rk]=[x*iv%p for x in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][c]: 
                f=M[i][c]; M[i]=[(x-f*y)%p for x,y in zip(M[i],M[rk])]
        rk+=1
    return rk
def test(name,U,dmax=5):
    m=len(U); U=U+[0]*(N-m); out=[]
    P=[[1]+[0]*(N-1)]
    for j in range(dmax): P.append(mul(P[-1],U))
    for d in range(1,dmax+1):
        rows=[([0]*i+P[j])[:m] for i in range(d+1) for j in range(d+1-i)]
        out.append((d,rank(rows),len(rows)))
    print(name,"(degree, rank, monomials):",out)
S=[(-x)%p for x in C]; S[0]=(S[0]+1)%p          # 1-cos w
def series_inv(a):
    b=[0]*N; ia=inv(a[0]); b[0]=ia
    for n in range(1,N): b[n]=(-ia*sum(a[k]*b[n-k] for k in range(1,n+1)))%p
    return b
# degenerate minimum (1-cos u)^2+(1-cos w)^2=0:  1-cos u = i (1-cos w), u = sqrt(i) w
test("degenerate minimum (1-cos u)^2+(1-cos w)^2 at 0", solve([I*x%p for x in S],z8))
# product cos u cos w at its maximum 1: cos u = sec w : 1-cos u = 1-sec w
sec=series_inv(C); r=[(-x)%p for x in sec]; r[0]=(r[0]+1)%p
test("product cos u cos w (= sin sin shifted) at the maximum 1", solve(r,I))
# product (2+cos u)(2+cos w)=9 at the maximum: 1-cos u = 3-9/(2+cos w)
q=C[:]; q[0]=(q[0]+2)%p; q=series_inv(q); r=[(-9*x)%p for x in q]; r[0]=(r[0]+3)%p
test("product (2+cos u)(2+cos w) at the maximum 9", solve(r,I))
# minimum of 2-cos u-cos w (nondegenerate) and its square (one more multiplicity, same branch)
test("nondegenerate minimum 2-cos u-cos w at 0", solve([(-x)%p for x in S],I))
# product at level 0 : cos u cos w=0 contains the lines u=pi/2: exceptional, nothing to test
# control: saddle of cos u + cos w at level 0: 1-cos u = 1-cos w: the line u=w
test("control: line u=w", solve(S,1))
