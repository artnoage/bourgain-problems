# Exact tests for Section 2 of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md: odd points, brackets, (2.4), folded index, Lemma 2.1 with the symmetry S.
# Gaussian rationals are represented by pairs of Fractions. Variables: q_j = sqrt2 x_j, so u_j = -i x_j, u_{-j} = i x_j.
import random, itertools
from fractions import Fraction as Fr
from collections import defaultdict
from math import factorial

class G:                                   # Gaussian rational
    __slots__=('a','b')
    def __init__(s,a=0,b=0): s.a=Fr(a); s.b=Fr(b)
    def __add__(s,o): o=o if isinstance(o,G) else G(o); return G(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return G(-s.a,-s.b)
    def __sub__(s,o): return s+(-(o if isinstance(o,G) else G(o)))
    def __mul__(s,o): o=o if isinstance(o,G) else G(o); return G(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def conj(s): return G(s.a,-s.b)
    def __eq__(s,o): o=o if isinstance(o,G) else G(o); return s.a==o.a and s.b==o.b
    def __repr__(s): return f'({s.a}+{s.b}i)'
I=G(0,1)

def key(plus,minus): return (tuple(sorted(plus)),tuple(sorted(minus)))
def S(l): return key([-n for n in l[0]],[-n for n in l[1]])
def bar(l): return (l[1],l[0])
def ok(l): return len(l[0])==len(l[1]) and sum(l[0])==sum(l[1])

def monomials(N,half):
    out=[]
    for p in itertools.combinations_with_replacement(range(-N,N+1),half):
        for m in itertools.combinations_with_replacement(range(-N,N+1),half):
            if sum(p)==sum(m): out.append(key(p,m))
    return out

def rand_ham(N,half,cnt,rng,sym=True,real=True):
    M=monomials(N,half); H=defaultdict(G)
    for _ in range(cnt):
        l=rng.choice(M); c=G(rng.randint(-5,5),rng.randint(-5,5))
        orb=[(l,c)]
        if real: orb+= [(bar(x),y.conj()) for x,y in orb]
        if sym: orb+= [(S(x),y) for x,y in orb]
        for x,y in orb: H[x]=H[x]+y
    return dict(H)

def ev(H,u,ub):
    s=G()
    for (p,m),c in H.items():
        t=c
        for n in p: t=t*u[n]
        for n in m: t=t*ub[n]
        s=s+t
    return s

def d(H,n,sign):                            # derivative with respect to u_n (sign=+1) or conj u_n (sign=-1)
    out=defaultdict(G)
    for (p,m),c in H.items():
        L=list(p if sign>0 else m); k=L.count(n)
        if k:
            L.remove(n); l=(tuple(L),m) if sign>0 else (p,tuple(L))
            out[l]=out[l]+c*k
    return dict(out)

def bracket(A,B,N):
    out=defaultdict(G)
    for n in range(-N,N+1):
        for sg in (1,-1):
            a=d(A,n,sg); b=d(B,n,-sg)
            for (p,m),c in a.items():
                for (p2,m2),c2 in b.items():
                    l=key(p+p2,m+m2); out[l]=out[l]+(-I)*c*c2*sg
    return {l:c for l,c in out.items() if not c==0}

def restrict(H):                             # polynomial in x_j, conj x_j (u_j=-i x_j, u_{-j}= i x_j, u_0=0)
    out=defaultdict(G)
    for (p,m),c in H.items():
        if 0 in p or 0 in m: continue
        t=c
        for n in p: t=t*(-I if n>0 else I)
        for n in m: t=t*(I if n>0 else -I)
        l=key([abs(n) for n in p],[abs(n) for n in m]); out[l]=out[l]+t
    return {l:c for l,c in out.items() if not c==0}

def bracket_q(A,B,N):                        # bracket in the variables q_j = sqrt2 x_j : d/dq = (1/sqrt2) d/dx
    out=defaultdict(G)
    for n in range(1,N+1):
        for sg in (1,-1):
            a=d(A,n,sg); b=d(B,n,-sg)
            for (p,m),c in a.items():
                for (p2,m2),c2 in b.items():
                    l=key(p+p2,m+m2); out[l]=out[l]+(-I)*c*c2*sg*Fr(1,2)
    return {l:c for l,c in out.items() if not c==0}

rng=random.Random(5)
N=4; tests=0
for t in range(60):
    A=rand_ham(N,rng.choice([2,3]),6,rng); B=rand_ham(N,rng.choice([2,3]),6,rng)
    x={j:G(rng.randint(-3,3),rng.randint(-3,3)) for j in range(1,N+1)}
    u={0:G()}; 
    for j in x: u[j]=-I*x[j]; u[-j]=I*x[j]
    ub={n:u[n].conj() for n in u}
    for n in range(-N,N+1):
        assert ev(d(B,-n,-1),u,ub)==-ev(d(B,n,-1),u,ub)                  # tangent to the odd points
    # (2.4): i q_j' = d F_odd / d conj q_j,  q_j = sqrt2 i u_j = sqrt2 x_j ; x_j' = i u_j'
    Bo=restrict(B)
    for j in range(1,N+1):
        lhs=I*ev(d(B,j,-1),u,ub)                                       # i x_j' = i * (i u_j') = i dB/d conj u_j
        rhs=ev(d(Bo,j,-1),x,{k:x[k].conj() for k in x})*Fr(1,2)        # (1/sqrt2) dF/d conj q_j = 1/2 dF/d conj x_j
        assert lhs==rhs
    C=bracket(A,B,N)
    assert all(ok(l) for l in C) and all(C.get(S(l),G())==C[l] for l in C)   # (2.5) and S are inherited
    assert restrict(C)==bracket_q(restrict(A),restrict(B),N); tests+=1
print('brackets of S-invariant functions restricted to odd points: ',tests,'pairs, all identities exact')

# without the symmetry S of F the statement must fail (control)
fail=0
for t in range(20):
    A=rand_ham(N,2,6,rng,sym=False); B=rand_ham(N,2,6,rng,sym=False)
    if restrict(bracket(A,B,N))!=bracket_q(restrict(A),restrict(B),N): fail+=1
print('control without S-invariance: the identity fails in',fail,'of 20 cases')

# folded index: X^lambda at odd points is (unimodular) * exp(i kappa.theta) * product of |x|
cnt=0
for half in (2,3):
    for l in monomials(4,half):
        if 0 in l[0] or 0 in l[1]: continue
        kap=[0]*5
        for n in l[1]: kap[abs(n)]+=1
        for n in l[0]: kap[abs(n)]-=1
        assert sum(kap)==0
        D=sum(n*n for n in l[1])-sum(n*n for n in l[0]); assert D==sum(j*j*kap[j] for j in range(5))
        r=restrict({l:G(1)}); (ll,c),=r.items()
        isact=(ll[0]==ll[1]); assert isact==(not any(kap)); cnt+=1
print('folded index: ',cnt,'monomials checked')
