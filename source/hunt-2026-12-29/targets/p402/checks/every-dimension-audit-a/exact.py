# Exact (rational) sanity checks of the algebraic identities used in Sections 2, 4, 5 and 9.1. Not a proof of anything in the text.
from fractions import Fraction as Fr
import random, itertools
random.seed(20261230)
def rnd(): return Fr(random.randint(-9,9),random.randint(1,7))
def vec(d):
    while True:
        v=[rnd() for _ in range(d)]
        if any(v): return v
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def sc(c,a): return [c*x for x in a]
def mv(M,v): return [dot(r,v) for r in M]
def mm(A,B):
    Bt=list(zip(*B)); return [[dot(r,c) for c in Bt] for r in A]
def I(d): return [[Fr(int(i==j)) for j in range(d)] for i in range(d)]
def T(M): return [list(c) for c in zip(*M)]
def ms(c,M): return [[c*x for x in r] for r in M]
def ma(A,B): return [[x+y for x,y in zip(r,s)] for r,s in zip(A,B)]
def R(v):
    n=dot(v,v); d=len(v)
    return [[Fr(int(i==j))-2*v[i]*v[j]/n for j in range(d)] for i in range(d)]
def K(v):
    n=dot(v,v); d=len(v)
    return [[n*Fr(int(i==j))-2*v[i]*v[j] for j in range(d)] for i in range(d)]
def J(v): return sc(1/dot(v,v),v)
def Jp(v): return ms(1/dot(v,v),R(v))
def det(M):
    M=[r[:] for r in M]; n=len(M); s=Fr(1)
    for i in range(n):
        p=next((k for k in range(i,n) if M[k][i]!=0),None)
        if p is None: return Fr(0)
        if p!=i: M[i],M[p]=M[p],M[i]; s=-s
        s*=M[i][i]
        for k in range(i+1,n):
            f=M[k][i]/M[i][i]
            if f: M[k]=[x-f*y for x,y in zip(M[k],M[i])]
    return s
def rank(M):
    M=[r[:] for r in M]; r=0; n=len(M[0])
    for c in range(n):
        p=next((k for k in range(r,len(M)) if M[k][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for k in range(r+1,len(M)):
            f=M[k][c]/M[r][c]
            if f: M[k]=[x-f*y for x,y in zip(M[k],M[r])]
        r+=1
    return r
class G:
    def __init__(s,p,lam,O,q): s.p,s.l,s.O,s.q=p,lam,O,q
    def __call__(s,x): return add(s.p,sc(s.l,mv(s.O,J(sub(x,s.q)))))
    def D(s,x): return ms(s.l,mm(s.O,Jp(sub(x,s.q))))
    def inv(s): return G(s.q,s.l,T(s.O),s.p)
    def mul(s,t):
        w=sub(t.p,s.q); n=dot(w,w)
        return G(s(t.p), s.l*t.l/n, mm(mm(s.O,R(w)),t.O), t.inv()(s.q))
def randG(d,k=2):
    O=I(d)
    for _ in range(random.randint(0,k)): O=mm(O,R(vec(d)))
    return G(vec(d),Fr(random.randint(1,9),random.randint(1,9)),O,vec(d))
for d in (2,3,4,5):
    for _ in range(15):
        g=randG(d); h=randG(d); x=vec(d); y=vec(d)
        a=g.inv()(g(x)); assert a==x
        lhs=dot(sub(g(x),g(y)),sub(g(x),g(y)))
        rhs=g.l**2*dot(sub(x,y),sub(x,y))/(dot(sub(x,g.q),sub(x,g.q))*dot(sub(y,g.q),sub(y,g.q))); assert lhs==rhs
        gh=g.mul(h); assert gh(x)==g(h(x))
        # K versus J'
        v=vec(d); n=dot(v,v); assert ms(1/n**2,K(v))==Jp(v)
        # a'(p_b) b'(p_a') = lam_a O_a J'(p_b-q_a) lam_b O_b J'(p_a'-q_b)
        a2=randG(d); L=mm(g.D(h.p),h.D(a2.p)); Rr=ms(g.l*h.l,mm(g.O,mm(Jp(sub(h.p,g.q)),mm(h.O,Jp(sub(a2.p,h.q)))))); assert L==Rr
    # J' is the derivative of J: exact check through  |J(x)-J(y)|^2 and first-order identity J(x+u)-J(x) = |x|^-2|x+u|^-2 (|x|^2 u - (2<x,u>+|u|^2) x)
    x=vec(d);u=vec(d); xu=add(x,u)
    assert sub(J(xu),J(x))==sc(1/(dot(x,x)*dot(xu,xu)),sub(sc(dot(x,x),u),sc(2*dot(x,u)+dot(u,u),x)))
print('identities (2.1), inverse, composition, K, product of two derivatives: ok for d=2..5')
# Lemma 5: rank of the span of R_{v'} O R_v
for d in (2,3,4):
    for t in range(6):
        O=I(d)
        for _ in range(t%4): O=mm(O,R(vec(d)))
        rows=[]
        for _ in range(4*d*d):
            M=mm(R(vec(d)),mm(O,R(vec(d)))); rows.append([x for r in M for x in r])
        print('d',d,'det O',det(O),'rank of span{R O R}',rank(rows),'of',d*d)
# box identity: alternating sum of det(X+sum Z_i^{e_i}) = polarised form of Y_i=Z_i^1-Z_i^0
def pol(Ms):
    d=len(Ms); s=Fr(0)
    for S in itertools.product((0,1),repeat=d):
        A=[[Fr(0)]*d for _ in range(d)]
        for i in range(d):
            if S[i]: A=ma(A,Ms[i])
        s+=(-1)**(d-sum(S))*det(A)
    return s
for d in (2,3,4):
    for _ in range(4):
        X=[vec(d) for _ in range(d)]; Z=[[[vec(d) for _ in range(d)] for e in (0,1)] for i in range(d)]
        s=Fr(0)
        for e in itertools.product((0,1),repeat=d):
            A=X
            for i in range(d): A=ma(A,Z[i][e[i]])
            s+=(-1)**(d-sum(e))*det(A)
        Y=[ma(Z[i][1],ms(Fr(-1),Z[i][0])) for i in range(d)]
        assert s==pol(Y)
    f=1
    for i in range(1,d+1): f*=i
    assert pol([I(d)]*d)==f
print('box identity (5.2) and polarisation of det (value d! at (I,...,I)): ok for d=2,3,4')
# gradient of the phase in 9.1
for d in (2,3,4):
    for _ in range(10):
        x,y,z=vec(d),vec(d),vec(d)
        if x==y or x==z: continue
        g=sub(J(sub(x,z)),J(sub(x,y))); assert dot(g,g)==dot(sub(y,z),sub(y,z))/(dot(sub(x,y),sub(x,y))*dot(sub(x,z),sub(x,z)))
print('|J(x-y\')-J(x-y)| = |y-y\'|/(|x-y||x-y\'|): ok')
# exponents of Section 5
for k in range(1,60):
    e4=1/(6*k+Fr(3,4)); assert Fr(1,3)-2*k*e4==e4/4 and e4<=Fr(2,3)
for d in range(3,12):
    for eps in (Fr(1,10),Fr(1,1000)):
        for k1 in (Fr(1,2),Fr(1,97)):
            eb=eps/(8*d*d); e2=eps*k1/(16*d*d); th=eps*k1/(2**(d+3)*d*d)
            assert eb<eps/(d*d)<1 and e2<eps and eb*k1<eps and th<eps*k1
            assert e2-eps*k1/(d*d) < -eps*k1/(2*d*d) and eps*k1/(2*d*d)/2**d>th
print('exponent arithmetic of Section 5: ok')
