# Exact rational arithmetic: identities used in Section 5 (own script, not derived from check_even.py)
import random
from fractions import Fraction as F
random.seed(12345)
def rq(k=6): return F(random.randint(-k,k), random.randint(1,k))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def sc(s,a): return [s*x for x in a]
def mv(M,a): return [dot(r,a) for r in M]
def mm(A,B): 
    Bt=list(zip(*B)); return [[dot(r,c) for c in Bt] for r in A]
def I(n): return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def rank(rows):
    M=[list(r) for r in rows]; rk=0
    if not M: return 0
    n=len(M[0])
    for c in range(n):
        piv=None
        for r in range(rk,len(M)):
            if M[r][c]!=0: piv=r;break
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]
        for r in range(rk+1,len(M)):
            if M[r][c]!=0:
                f=M[r][c]/M[rk][c]; M[r]=[x-f*y for x,y in zip(M[r],M[rk])]
        rk+=1
    return rk
def same(A,B): 
    ra,rb=rank(A),rank(B); return ra==rb==rank(A+B)
def subset(A,B): return rank(B)==rank(A+B)
def Rf(v):  # reflection
    n=len(v); q=dot(v,v); return [[F(int(i==j))-2*v[i]*v[j]/q for j in range(n)] for i in range(n)]
def J(v): return sc(1/dot(v,v),v)
def V(x): return list(x)+[dot(x,x),F(1)]
def D(x,h): return list(h)+[2*dot(x,h),F(0)]
def o(d): return [F(0)]*d+[F(1),F(0)]
def randO(d,k=4):
    M=I(d)
    for _ in range(k):
        v=[rq() for _ in range(d)]
        if dot(v,v)==0: continue
        M=mm(M,Rf(v))
    return M
class G:  # g(x)=p+lam*O*J(x-q)
    def __init__(s,d): s.p=[rq() for _ in range(d)]; s.q=[rq() for _ in range(d)]; s.l=F(random.randint(1,5),random.randint(1,9)); s.O=randO(d)
    def __call__(s,x): return add(s.p,sc(s.l,mv(s.O,J(sub(x,s.q)))))
def frO(g,y): return mm(g.O,Rf(sub(y,g.q)))   # o(g,y)
def S(y,x,U): return [V(y)]+[D(y,u) for u in U]+[V(x)]
def orthc(U,d): # basis of the orthogonal complement (exact)
    M=[list(u) for u in U]; piv=[]; rk=0
    for c in range(d):
        p=None
        for r in range(rk,len(M)):
            if M[r][c]!=0: p=r;break
        if p is None: continue
        M[rk],M[p]=M[p],M[rk]; f=M[rk][c]; M[rk]=[x/f for x in M[rk]]
        for r in range(len(M)):
            if r!=rk and M[r][c]!=0:
                f=M[r][c]; M[r]=[x-f*y for x,y in zip(M[r],M[rk])]
        piv.append(c); rk+=1
    free=[c for c in range(d) if c not in piv]; out=[]
    for c in free:
        v=[F(0)]*d; v[c]=F(1)
        for r,pc in enumerate(piv): v[pc]=-M[r][c]
        out.append(v)
    return out
def compose_data(g1,g2):
    # g=g1 g2: q_g=g2^{-1}(q_1), p_g=g1(p_2). g(x)=p+lam O J(x-q)
    pass
cnt=0
for d,p in ((4,1),(6,2),(8,3)):
  for trial in range(12):
    x,y,y2,x2=[[rq() for _ in range(d)] for _ in range(4)]
    # reflections
    A=mm(Rf(sub(x,y2)),Rf(sub(x,y))); z=J(sub(x,y)); z2=J(sub(y2,y)); e=sub(z,z2)
    assert A==mm(Rf(sub(y2,y)),Rf(e))
    # (1.5)
    lhs=sc(dot(z,z),V(x)); rhs=add(add(sc(dot(z2,z2),V(y2)),sc(dot(z,z)-dot(z2,z2),V(y))),D(y,e)); assert lhs==rhs
    # D3 (1.6)(iii)
    assert sc(dot(z,z),V(x))==add(add(sc(dot(z,z),V(y)),D(y,z)),o(d))
    for j in (p,p+1,p+2):
        U=[[rq() for _ in range(d)] for _ in range(j)]
        if rank(U)<j: continue
        # (1.2)
        R=Rf(sub(x,y)); RU=[mv(R,u) for u in U]
        assert same(S(y,x,U),S(x,y,RU))
        g=G(d); 
        gy,gx=g(y),g(x); 
        # matrix of g~ : V(x)-> |g'|^{-1} V(gx); test equality of spheres pointwise: image of S(y,x;U) = S(gy,gx; o(g,y)U)
        # choose points of the sphere: points y+..: use inversion param: J(pt-y) in z+span U
        T=S(gy,gx,[mv(frO(g,y),u) for u in U])
        for _ in range(3):
            c=[rq() for _ in range(j)]; zz=z
            for ci,u in zip(c,U): zz=add(zz,sc(ci,u))
            if dot(zz,zz)==0: continue
            pt=add(y,J(zz)); assert subset([V(pt)],S(y,x,U)); assert subset([V(g(pt))],T)
        # two maps, transport (4.3): U_i^x = O_g R_{x'-q}R_{x'-y'} U'
        assert [mv(frO(g,x),mv(Rf(sub(x,y)),u)) for u in U]==[mv(g.O,mv(Rf(sub(x,g.q)),mv(Rf(sub(x,y)),u))) for u in U]
        assert [mv(Rf(sub(gx,gy)),mv(frO(g,y),u)) for u in U]==[mv(frO(g,x),mv(Rf(sub(x,y)),u)) for u in U]
    # chord identity of 5.1(b), 5.9, 5.10
    zz=x2; za=J(sub(y,zz)); zb=J(sub(y2,zz)); a=sub(za,zb)
    assert D(zz,a)==sub(sc(dot(za,za),sub(V(y),V(zz))),sc(dot(zb,zb),sub(V(y2),V(zz))))
    # 5.1(i): affine (j-1)-plane z0+U0 -> S1 of dimension j+1
    for j in range(1,p+1):
        U0=[[rq() for _ in range(d)] for _ in range(j-1)]; z0=[rq() for _ in range(d)]
        S1=[V(zz),add(D(zz,z0),o(d))]+[D(zz,u) for u in U0]
        zz1=z0
        for u in U0: zz1=add(zz1,sc(rq(),u))
        if dot(zz1,zz1)!=0:
            assert rank(S1)==j+1 and subset([V(add(zz,J(zz1)))],S1)
    # Lemma 1.2 exact cases: N of dim p+1, e in N  => x in F(y,N)+R v(y'), =S(y,x;N), y' in it; N'=R_{y'-y}N works
    N=[[rq() for _ in range(d)] for _ in range(p+1)]
    if rank(N)==p+1:
        for NN in (N,orthc(N,d)):
            ee=[F(0)]*d
            for u in NN: ee=add(ee,sc(rq(),u))
            if dot(ee,ee)==0: continue
            zx=add(z2,ee)
            if dot(zx,zx)==0: continue
            xx=add(y,J(zx)); N2=[mv(Rf(sub(y2,y)),u) for u in N]
            assert same([mv(Rf(sub(xx,y)),u) for u in N],[mv(Rf(sub(xx,y2)),u) for u in N2])
            Sig=[V(y)]+[D(y,u) for u in NN]+[V(y2)]
            assert rank(Sig)==p+3 and subset([V(xx)],Sig) and same(Sig,S(y,xx,NN)) and subset([V(y2)],S(y,xx,NN))
    cnt+=1
print('exact identities verified, trials:',cnt)
