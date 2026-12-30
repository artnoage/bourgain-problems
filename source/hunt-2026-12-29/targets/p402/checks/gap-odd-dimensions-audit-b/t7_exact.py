# Exact rational arithmetic (fractions.Fraction): identities used in Section 4, d=5 and d=7, orientation reversing maps included.
from fractions import Fraction as Fr
import random, sys
random.seed(20261230)
def rv(n,k=6): return [Fr(random.randint(-9,9),random.randint(1,k)) for _ in range(n)]
def nz(n):
    while True:
        v=rv(n)
        if any(v): return v
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def sc(t,a): return [t*x for x in a]
def J(v): n=dot(v,v); return [x/n for x in v]
def eye(n): return [[Fr(int(i==j)) for j in range(n)] for i in range(n)]
def refl(v):
    n=dot(v,v); return [[Fr(int(i==j))-2*v[i]*v[j]/n for j in range(len(v))] for i in range(len(v))]
def mm(A,B): Bt=list(zip(*B)); return [[dot(r,c) for c in Bt] for r in A]
def mv(A,v): return [dot(r,v) for r in A]
def tr(A): return [list(r) for r in zip(*A)]
def rank(rows):
    M=[list(r) for r in rows]; rk=0; n=len(M[0])
    for c in range(n):
        piv=next((i for i in range(rk,len(M)) if M[i][c]!=0),None)
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]; p=M[rk][c]; M[rk]=[x/p for x in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][c]!=0:
                f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[rk])]
        rk+=1
        if rk==len(M): break
    return rk
def same(A,B): ra,rb=rank(A),rank(B); return ra==rb==rank(A+B)
def randO(d,s):   # product of k reflections, determinant (-1)^k = s
    k=random.choice([2,4]) if s>0 else random.choice([1,3])
    O=eye(d)
    for _ in range(k): O=mm(O,refl(nz(d)))
    return O
class Mob:
    def __init__(s,p,q,l,O): s.p,s.q,s.l,s.O=p,q,l,O; s.d=len(p)
    def __call__(s,x): return add(s.p,sc(s.l,mv(s.O,J(sub(x,s.q)))))
    def inv(s): return Mob(s.q,s.p,s.l,tr(s.O))
    def lift(s):
        d=s.d
        def T(b):
            M=eye(d+2)
            for i in range(d): M[i][d+1]=b[i]; M[d][i]=2*b[i]
            M[d][d+1]=dot(b,b); return M
        Jm=eye(d+2); Jm[d][d]=Jm[d+1][d+1]=Fr(0); Jm[d][d+1]=Jm[d+1][d]=Fr(1)
        S=[[Fr(0)]*(d+2) for _ in range(d+2)]
        for i in range(d):
            for j in range(d): S[i][j]=s.O[i][j]
        S[d][d]=s.l; S[d+1][d+1]=1/s.l
        return mm(T(s.p),mm(S,mm(Jm,T(sc(-1,s.q)))))
def mul(g,h):
    e=sub(h.p,g.q); return Mob(g(h.p),h.inv()(g.q),g.l*h.l/dot(e,e),mm(g.O,mm(refl(e),h.O)))
def v(x): return list(x)+[dot(x,x),Fr(1)]
def D(x,h): return list(h)+[2*dot(x,h),Fr(0)]
def F(x,U): return [v(x)]+[D(x,u) for u in U]
def B(a,b): d=len(a)-2; return a[d]*b[d+1]+a[d+1]*b[d]-2*dot(a[:d],b[:d])
def basis(k,d):
    while True:
        U=[rv(d) for _ in range(k)]
        if rank(U)==k: return U
def orthc(U):     # basis of orthogonal complement (Gram-Schmidt over Q)
    d=len(U[0]); G=[]; 
    for u in U:
        w=u
        for g in G: w=sub(w,sc(dot(w,g)/dot(g,g),g))
        G.append(w)
    k=len(G); out=[]
    for i in range(d):
        w=[Fr(int(i==j)) for j in range(d)]
        for g in G+out: w=sub(w,sc(dot(w,g)/dot(g,g),g))
        if any(w): out.append(w)
    assert len(out)==d-k; return out
def diru(L,x):    # kernel of B(v(x),.) in L, as subspace U of R^d with F(x,U)
    f=[B(v(x),l) for l in L]; i0=next(i for i in range(len(L)) if f[i]!=0)
    K=[sub(L[i],sc(f[i]/f[i0],L[i0])) for i in range(len(L)) if i!=i0]
    U=[]
    for k in K:
        w=sub(k,sc(k[-1],v(x))); assert w[-1]==0
        h=w[:-2]; assert w[-2]==2*dot(x,h); U.append(h)
    U=[u for u in U if any(u)]
    # basis
    Bs=[]
    for u in U:
        if rank(Bs+[u])>len(Bs): Bs.append(u)
    return Bs
cnt={}
def ck(name,ok):
    c=cnt.setdefault(name,[0,0]); c[0]+=1; c[1]+=0 if ok else 1
def gen(d): return Mob(rv(d),rv(d),Fr(random.randint(1,9),random.randint(1,9)),randO(d,random.choice([-1,1])))
for d,rep in ((5,60),(7,25)):
    p=(d-1)//2
    for it in range(rep):
        try:
            W=[gen(d) for _ in range(4)]; Nh=basis(p,d); x=rv(d)
            l=[None]; g=W[0]; l.append(g)
            for h in W[1:]: g=mul(g,h); l.append(g)
            xs=[None]*5; xs[4]=x
            for i in range(3,0,-1): xs[i]=W[i](xs[i+1])
            y=[None]+[l[i].q for i in range(1,5)]
            N=[None]+[[mv(tr(l[i].O),n) for n in Nh] for i in range(1,5)]
            L=[None]+[F(y[i],N[i])+[v(xs[i])] for i in range(1,5)]
            for i in range(1,4):
                e=W[i]; E=e.lift()
                ck(f'd={d} (4.4) e~L_(i+1)=L_i',same([mv(E,w) for w in L[i+1]],L[i]))
                # L general with v(y_{i+1}) in L: the SAME orthogonal matrix maps dir(L,y_{i+1})->dir(e~L,y_i) and N_{i+1}->N_i
                U=basis(p,d); LL=F(y[i+1],U)+[v(rv(d))]
                Q=mm(e.O,refl(sub(y[i+1],e.q)))
                ck(f'd={d} (4.4) dir transported by O_eR',same([mv(Q,u) for u in diru(LL,y[i+1])],diru([mv(E,w) for w in LL],y[i])))
                ck(f'd={d} (4.4) O_eR N_(i+1)=N_i',same([mv(Q,u) for u in N[i+1]],N[i]))
            for i in range(1,5): ck(f'd={d} Lemma 3(a) dir(L_i,x_i)=R_(x_i-y_i)N_i',same(diru(L[i],xs[i]),[mv(refl(sub(xs[i],y[i])),n) for n in N[i]]))
            # second derivation I: g~F(q_g,U)=Ro+D_(p_g)O_gU
            g=l[4]; o=[Fr(0)]*(d+2); o[d]=Fr(1)
            ck(f'd={d} I',same([mv(g.lift(),w) for w in F(g.q,Nh)],[o]+[D(g.p,mv(g.O,n)) for n in Nh]))
            # (4.7)=(4.8), (4.9)
            Y,Y2,X=rv(d),rv(d),rv(d); z=J(sub(X,Y)); z2=J(sub(Y2,Y)); eh=sub(z,z2)
            ck(f'd={d} (1.6)(iv)',mm(refl(sub(X,Y2)),refl(sub(X,Y)))==mm(refl(sub(Y2,Y)),refl(eh)))
            lhs=sc(dot(z,z),v(X)); rhs=add(add(sc(dot(z2,z2),v(Y2)),sc(dot(z,z)-dot(z2,z2),v(Y))),D(Y,eh))
            ck(f'd={d} (4.9)',lhs==rhs)
            # second derivation II: isometries iota, iota'
            A0,B0=basis(p,d),basis(p,d); D2=dot(sub(Y,Y2),sub(Y,Y2))
            s=dot(sub(X,Y2),sub(X,Y2))/D2; s2=dot(sub(X,Y),sub(X,Y))/D2
            xi=sub(sub(v(X),sc(s,v(Y))),sc(s2,v(Y2)))
            ip=lambda a,b:-B(a,b)/2
            ck(f'd={d} II xi in H^perp',B(xi,v(Y))==0 and B(xi,v(Y2))==0)
            ck(f'd={d} II |xi|^2=ss`D^2',ip(xi,xi)==s*s2*D2)
            prj=lambda w: sub(sub(w,sc(B(w,v(Y2))/D2,v(Y))),sc(B(w,v(Y))/D2,v(Y2)))
            A=[prj(D(Y,u)) for u in A0]; A2=[prj(D(Y2,u)) for u in B0]
            ck(f'd={d} II F(y,N)=Rv(y)+A',same([v(Y)]+A,F(Y,A0)) and same([v(Y2)]+A2,F(Y2,B0)))
            io=lambda a: add(a,sc(2*ip(a,xi)/(s2*D2),v(Y))); io2=lambda a: add(a,sc(2*ip(a,xi)/(s*D2),v(Y2)))
            Rxi=lambda a: sub(a,sc(2*ip(a,xi)/ip(xi,xi),xi))
            for a in A: ck(f'd={d} II iota(a)-iota`(R_xi a) in Rv(x)',sub(io(a),io2(Rxi(a)))==sc(2*ip(a,xi)/ip(xi,xi),v(X)))
            LA=F(Y,A0)+[v(X)]; LB=F(Y2,B0)+[v(X)]
            ck(f'd={d} II F(x,dir(L,x))=Rv(x)+iota(A)',same([v(X)]+[io(a) for a in A],F(X,diru(LA,X))) and same([v(X)]+[io2(a) for a in A2],F(X,diru(LB,X))))
            ck(f'd={d} II iota isometry',all(ip(io(a),io(b))==ip(a,b) for a in A for b in A))
            # equality case: N' := R_(y'-y)N (g=0).  Then R_e N = N_2=N iff e in N or N^perp: x on L_* or Sigma_*
            Np=orthc(A0); w=[Fr(0)]*d
            for u in A0: w=add(w,sc(Fr(random.randint(-5,5)),u))
            if any(w):
                XX=add(Y,J(add(z2,w))); N2=[mv(refl(sub(Y2,Y)),u) for u in A0]
                ck(f'd={d} g=0: x on L_* => (4.7) with equality',same([mv(refl(sub(XX,Y)),u) for u in A0],[mv(refl(sub(XX,Y2)),u) for u in N2]) and rank(F(Y,A0)+[v(Y2)]+[v(XX)])==p+2)
            w=[Fr(0)]*d
            for u in Np: w=add(w,sc(Fr(random.randint(-5,5)),u))
            if any(w):
                XX=add(Y,J(add(z2,w)))
                ck(f'd={d} g=0: x on Sigma_* => (4.7) with equality',same([mv(refl(sub(XX,Y)),u) for u in A0],[mv(refl(sub(XX,Y2)),u) for u in N2]) and rank(F(Y,Np)+[v(Y2)]+[v(XX)])==p+3)
            # normal type: L0=F(y,N)+Rv(x), Sigma0=F(y,N^perp)+Rv(x): intersection has dimension exactly 2, sum is everything
            S0=F(Y,Np)+[v(X)]; ck(f'd={d} dim(L0+Sigma0)=d+2 (so dim intersection=2)',rank(LA)==p+2 and rank(S0)==p+3 and rank(LA+S0)==d+2)
            ck(f'd={d} D_yN + Sigma0 = R^(d+2)',rank(S0+[D(Y,u) for u in A0])==d+2)
            # products (1.5)
            g1,g2=W[0],W[1]; g12=mul(g1,g2); pt=rv(d); ck(f'd={d} (1.5) composition',g12(pt)==g1(g2(pt)))
            ck(f'd={d} lift preserves B and is multiplicative up to sign',all(B(mv(g1.lift(),v(pt)),mv(g1.lift(),v(X)))==B(v(pt),v(X)) for _ in [0]) and (lambda P,Q2: P==Q2 or P==[[-t for t in r] for r in Q2])(mm(g1.lift(),g2.lift()),g12.lift()))
        except (ZeroDivisionError,StopIteration): continue
bad=0
for k,(a,b) in cnt.items(): print(f"{k:70s} exact tests {a:4d}  failures {b}"); bad+=b
print('TOTAL failures',bad)
