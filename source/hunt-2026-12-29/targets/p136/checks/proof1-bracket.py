# brute force check of Lemma 3.2: explicit families for {F,G}, coefficient bounds 2ij and 2(i+j)/sigma-type formula, Gamma=1, random complex rational coefficients
import sympy as sp, itertools, random
from sympy import Rational as Q
Gam=1; idx=list(range(-Gam,Gam+1))
v={n:sp.Symbol('v%s'%str(n).replace('-','m')) for n in idx}; b={n:sp.Symbol('b%s'%str(n).replace('-','m')) for n in idx}
Js={n:sp.Symbol('J%s'%str(n).replace('-','m')) for n in idx}
toV={Js[n]:v[n]*b[n] for n in idx}
def mono(n,m):
    r=sp.Integer(1)
    for a in n: r*=v[a]
    for a in m: r*=b[a]
    return r
def kk(n,m): return {l:n.count(l)-m.count(l) for l in idx}
def fam(j,rnd):
    out={}
    for n in itertools.product(idx,repeat=j):
        for m in itertools.product(idx,repeat=j):
            if sum(n)==sum(m):
                c=Q(rnd.randint(-5,5),7)+sp.I*Q(rnd.randint(-5,5),7)
                out[(n,m)]=c*(1+sum(Q(rnd.randint(-2,2),3)*Js[l] for l in idx))
    return out
def func(f): return sum(c.subs(toV)*mono(n,m) for (n,m),c in f.items())
def PB(F,H): return sum(-sp.I*(sp.diff(F,v[l])*sp.diff(H,b[l])-sp.diff(F,b[l])*sp.diff(H,v[l])) for l in idx)
rnd=random.Random(5)
i,j=2,2
f,g=fam(i,rnd),fam(j,rnd)
S1={};S2={};cnt={}
for (n,m),c in f.items():
    for (n2,m2),d in g.items():
        for p in range(i):
            for q in range(j):
                if n[p]==m2[q]:
                    key=(n[:p]+n[p+1:]+n2, m+m2[:q]+m2[q+1:]); S1[key]=S1.get(key,0)-sp.I*c*d; cnt[key]=cnt.get(key,0)+1
                if m[p]==n2[q]:
                    key=(n+n2[:q]+n2[q+1:], m[:p]+m[p+1:]+m2); S1[key]=S1.get(key,0)+sp.I*c*d; cnt[key]=cnt.get(key,0)+1
        k1,k2=kk(n,m),kk(n2,m2)
        S2[(n+n2,m+m2)]=-sp.I*c*sum(k1[l]*sp.diff(d,Js[l]) for l in idx)+sp.I*d*sum(k2[l]*sp.diff(c,Js[l]) for l in idx)
print('max number of contributions per output coefficient:',max(cnt.values()),' bound 2ij =',2*i*j)
F,Gf=func(f),func(g)
pt={**{v[l]:Q(rnd.randint(-9,9),5)+sp.I*Q(rnd.randint(-9,9),5) for l in idx},**{b[l]:Q(rnd.randint(-9,9),5)+sp.I*Q(rnd.randint(-9,9),5) for l in idx}}
lhs=sp.expand(PB(F,Gf).subs(pt)); rhs=sp.expand((func(S1)+func(S2)).subs(pt))
print('bracket identity at a random rational point:', sp.simplify(lhs-rhs)==0)
assert all(sum(n)==sum(m) for (n,m) in S1)
