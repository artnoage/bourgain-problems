# exact check of the bracket conventions and of the homological equations in E_G, G=2
import sympy as sp, itertools, random
G=2
idx=list(range(-G,G+1))
v={n:sp.Symbol(f"v{n}".replace('-','m')) for n in idx}
b={n:sp.Symbol(f"b{n}".replace('-','m')) for n in idx}   # b = conj v, independent symbols
lam,eps=sp.symbols('lam eps',positive=True)
def PB(F,H):
    return sp.expand(-sp.I*sum(sp.diff(F,v[l])*sp.diff(H,b[l])-sp.diff(F,b[l])*sp.diff(H,v[l]) for l in idx))
def mono(n,m):
    r=sp.Integer(1)
    for a in n: r*=v[a]
    for a in m: r*=b[a]
    return r
def k(n,m):
    d={l:0 for l in idx}
    for a in n: d[a]+=1
    for a in m: d[a]-=1
    return d
J={l:v[l]*b[l] for l in idx}
L=sum(J.values()); J2=sum(J[l]**2 for l in idx); h0=sum(l*l*J[l] for l in idx)
quart=sum(mono((a,c),(d,e)) for a in idx for c in idx for d in idx for e in idx if a+c==d+e)
res=sum(mono((a,c),(d,e)) for a in idx for c in idx for d in idx for e in idx if a+c==d+e and a*a+c*c==d*d+e*e)
print("resonant quartic = 2L^2-|J|^2:", sp.expand(res-(2*L**2-J2))==0)
h2=eps**2*lam*(L**2-J2/2)
trip=[(n,m) for n in itertools.product(idx,repeat=3) for m in itertools.product(idx,repeat=3) if sum(n)==sum(m)]
random.seed(1)
for (n,m) in random.sample(trip,25):
    kk=k(n,m); M=mono(n,m); Om=sum(a*a for a in n)-sum(a*a for a in m)
    assert sp.expand(PB(h0,M)-sp.I*Om*M)==0
    for l in idx: assert sp.expand(PB(J[l],M)-sp.I*kk[l]*M)==0
    kJ=sum(kk[l]*J[l] for l in idx)
    assert sp.expand(PB(h2,M)+sp.I*lam*eps**2*kJ*M)==0
print("{h0,m}=i Omega m, {J_l,m}=i k_l m, {h2,m}=-i lam eps^2 (k.J) m : ok")
# homological equation with a rational coefficient
n,m=(2,0,-1),(1,1,-1)
n,m=(2,-1,-1),(-2,1,1)
kk=k(n,m); M=mono(n,m); kJ=sum(kk[l]*J[l] for l in idx)
P=(1+J[0]**2+3*J[1])*M
chi=P/(sp.I*lam*eps**2*kJ)
print("homological eq {h2,chi}=-P:", sp.simplify(PB(h2,sp.together(chi))+P)==0, "Omega=",sum(a*a for a in n)-sum(a*a for a in m))
