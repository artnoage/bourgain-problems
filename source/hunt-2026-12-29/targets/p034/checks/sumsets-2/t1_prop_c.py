# Exact tests of Proposition C (integers and Fractions only, except the comparison with logs which has a wide margin).
import itertools, random, math, sys
from fractions import Fraction
random.seed(20261231)

class Grp:
    # finite direct sum: moduli tuple, 0 = infinite cyclic
    def __init__(s, mod): s.mod=mod; s.r=len(mod); s.zero=(0,)*s.r
    def red(s,x): return tuple((a%m if m else a) for a,m in zip(x,s.mod))
    def add(s,x,y): return s.red(tuple(a+b for a,b in zip(x,y)))
    def neg(s,x): return s.red(tuple(-a for a in x))
    def mul(s,k,x): return s.red(tuple(k*a for a in x))

def quasi_independent(G,Q):
    # all 3^|Q| sums with coefficients in {-1,0,1}; relation = nonzero coefficient vector with sum 0
    Q=list(Q)
    sums={G.zero:1}
    for b in Q:
        new={}
        for x,c in sums.items():
            for k in(-1,0,1):
                y=G.add(x,G.mul(k,b)); new[y]=new.get(y,0)+c
        sums=new
    return sums[G.zero]==1

def qi_family(G,T):
    fam=[()]; best=0
    allq=[()]
    for t in range(len(T)):
        allq += [Q+(t,) for Q in allq if quasi_independent(G,[T[i] for i in Q+(t,)])]
    return allq

def layers(G,T,m):
    T0=set([G.zero])|set(T)|set(G.neg(t) for t in T)
    L=[{G.zero}]
    for j in range(m):
        L.append({G.add(x,t) for x in L[-1] for t in T0})
    return L

def reps(G,elts,m):
    # all sums a_t t, sum |a_t| <= m, over t in elts
    cur={0:{G.zero}}
    for t in elts:
        new={}
        for w,X in cur.items():
            for a in range(-(m-w),m-w+1):
                S=new.setdefault(w+abs(a),set())
                at=G.mul(a,t)
                S.update(G.add(x,at) for x in X)
        cur=new
    return set().union(*cur.values())

cnt=0; maxratio=0; worst_c0=0
def test(G,T):
    global cnt,maxratio,worst_c0
    T=list(dict.fromkeys(T))
    fam=qi_family(G,T); q=max(len(Q) for Q in fam)
    if q==0: return
    M=min(4*q+3, 12 if q<=3 else 9)
    L=layers(G,T,M)
    sz=[len(x) for x in L]
    # (a) for every m
    for m in range(0,M+1):
        assert sz[m]<=sz[m//2]*sz[min(q,M)], (T,m)
    # the claim inside (a): every element of mT_0 has a representation with quasi-independent support and weight <= m
    maximal=[Q for Q in fam]
    for m in (1,2,3,q,q+1,min(2*q+1,M)):
        U=set()
        for Q in maximal:
            U|=reps(G,[T[i] for i in Q],m)
        assert U==L[m],(T,m)
    assert 2**q<=sz[q]<=(2*q+1)**q
    for u in range(1,M//q+1):
        k=0
        while 2**k<u:k+=1
        assert sz[u*q]<=sz[q]**(1+k)
    # (b): with S'=jT_0,S=(j+1)T_0: properties and (d) for these sets with the exact c
    for j in range(M):
        Sp,S=L[j],L[j+1]
        assert Sp<=S and all(G.add(x,t) in S for x in Sp for t in T)
        # (d): |qT_0| <= (|S|/|S'|)^{2q} |S'|
        assert Fraction(sz[q])<=Fraction(sz[j+1],sz[j])**(2*q)*sz[j]
    worst_c0=max(worst_c0, sz[q]**(1/q))
    cnt+=1

groups=[((0,),12),((0,),40),((0,0),4),((0,0,0),2),((7,),6),((30,),29),((2,2,2,2),1),((3,3,3),2),((4,0),3),((2,6),5)]
for mod,B in groups:
    G=Grp(mod)
    for it in range(60):
        n=random.randint(1,6)
        T=[G.red(tuple(random.randint(-B,B) for _ in mod)) for _ in range(n)]
        test(G,T)
print("Prop C (a),(d), claim on supports, bullets: sets tested",cnt,"largest |qT0|^(1/q)",round(worst_c0,3))

# (c): the map Z^r -> Z
def phi(x,R): return sum(a*R**i for i,a in enumerate(x))
c2=0
Z=Grp((0,))
for it in range(200):
    r=random.choice([2,3]); G=Grp((0,)*r)
    T=[tuple(random.randint(-3,3) for _ in range(r)) for _ in range(random.randint(1,6))]
    T=list(dict.fromkeys(T))
    fam=qi_family(G,T); q=max(map(len,fam))
    if q==0: continue
    Sig={G.zero}
    for t in T: Sig={G.add(x,G.mul(k,t)) for x in Sig for k in(-1,0,1)}
    qT=layers(G,T,q)[q]
    B=max(abs(a) for x in Sig|qT for a in x); R=4*B+1
    img=[(phi(t,R),) for t in T]
    fam2=qi_family(Z,img)
    assert set(fam)==set(fam2)
    assert len(layers(Z,img,q)[q])==len(qT)
    assert len({phi(x,R) for x in Sig|qT})==len(Sig|qT)
    c2+=1
print("Prop C (c): sets tested",c2)

# constants in the last lines of the proof of (d) and in line 62: exact grid c=i/1000
for i in range(1,501):
    c=Fraction(i,1000); u=-((-1000)//i)
    assert c*u<=Fraction(3,2) and Fraction(2)/c<=2*u and (1/(1-c))**(2*u)<=64 and 64<=(2*u)**3
    assert (1/(1-c))**2<=(2/c)**2
print("constants of (d) ok on a grid")
# (b): e^{cuq}<=... gives u<=C' log(2/c)/c ; check that with C'=lam*(3+log2 C')/log 2 all u larger violate cu<(2+log2 u)lam
for C0 in (2,3,5,12,100,1e6):
    lam=math.log(C0); Cp=1.0
    for _ in range(200): Cp=max(1.0,lam*(3+math.log2(Cp))/math.log(2)*1.0000001)
    for i in range(1,1000):
        c=i/1000; u0=Cp/c*math.log(2/c)
        for f in (1,1.5,3,10,1e3,1e6):
            u=u0*f
            assert c*u>=(2+math.log2(u))*lam-1e-9,(C0,c,f)
print("(b): choice of C' ok, e.g. C0=11.09 -> done")
