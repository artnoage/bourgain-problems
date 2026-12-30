# Independent derivation of (3.9),(3.10) with polynomials in E.  F_x=sum l_i psi_i(x)^2 P_i(E), G_x=sum l_i psi_i(x)psi_i(x+1)P_i(E), P_i=P/(E-E_i).
# (A) (E-V_x)F_x = G_x+G_{x-1}+S^0(x)P ;  (B) (E-V_x)(G_{x-1}-G_x)=F_{x-1}-F_{x+1}+(C^0(x-1)-C^0(x))P
import random
from fractions import Fraction as Fr
random.seed(3)
def pmul(p,q):
    r=[Fr(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return r
def padd(p,q,c=1):
    n=max(len(p),len(q)); return [(p[i] if i<len(p) else 0)+c*(q[i] if i<len(q) else 0) for i in range(n)]
def ev(p,x): 
    r=Fr(0)
    for a in reversed(p): r=r*x+a
    return r
def rnd(): return Fr(random.randint(-999,999),random.randint(1,999))
def trim(p):
    p=list(p)
    while p and p[-1]==0: p.pop()
    return p
pats=[[1,1,-1,-1],[1,-1,1,-1],[2,-1,-1],[-2,1,1],[1,-2,1]]
for trial in range(300):
    l=random.choice(pats); m=len(l); E=[rnd() for _ in range(m)]; EE=E+[Fr(7)]*(4-m)     # auxiliary energy E_4 (any number) for m=3
    a=[rnd() for _ in range(m)]; b=[rnd() for _ in range(m)]; V={x:rnd() for x in range(12)}
    psi=[{0:a[i],1:b[i]} for i in range(m)]
    for i in range(m):
        for x in range(1,10): psi[i][x+1]=(E[i]-V[x])*psi[i][x]-psi[i][x-1]
    P=[Fr(1)]
    for e in EE: P=pmul(P,[-e,Fr(1)])
    Pi=[]
    for i in range(m):
        q=[Fr(1)]
        for j in range(4):
            if j!=i: q=pmul(q,[-EE[j],Fr(1)])
        Pi.append(q)
    def comb(f):
        r=[Fr(0)]*4
        for i in range(m): r=padd(r,[l[i]*f(i)*c for c in Pi[i]])
        return r
    F=lambda x: comb(lambda i: psi[i][x]**2); G=lambda x: comb(lambda i: psi[i][x]*psi[i][x+1])
    S0=lambda x: sum(l[i]*psi[i][x]**2 for i in range(m)); C0=lambda x: sum(l[i]*psi[i][x]*psi[i][x+1] for i in range(m))
    for x in range(1,9):
        L=pmul([-V[x],Fr(1)],F(x)); R=padd(padd(G(x),G(x-1)),[S0(x)*c for c in P]); assert trim(padd(L,R,-1))==[]
        L=pmul([-V[x],Fr(1)],padd(G(x-1),G(x),-1)); R=padd(padd(F(x-1),F(x+1),-1),[(C0(x-1)-C0(x))*c for c in P]); assert trim(padd(L,R,-1))==[]
        assert F(x)[3]==S0(x) and G(x)[3]==C0(x)
    # relation with (3.9): 2*G_{y-1}(E) at E=V_y equals the left side of (3.9) up to C^0,S^0 terms
    e1=sum(EE); e2=sum(EE[i]*EE[j] for i in range(4) for j in range(i)); e3=sum(EE[i]*EE[j]*EE[k] for i in range(4) for j in range(i) for k in range(j))
    y=5; C=lambda k,x: sum(l[i]*E[i]**k*psi[i][x]*psi[i][x+1] for i in range(m))
    c,c1,c2=C(1,y-1),C(2,y-1),C(3,y-1); t=C0(y-1)
    lhs39=2*c*V[y]**2+(2*c1-2*e1*c)*V[y]+(2*c2-2*e1*c1+2*e2*c)
    assert 2*ev(G(y-1),V[y])==lhs39+2*t*(V[y]**3-e1*V[y]**2+e2*V[y]-e3)
print('polynomial identities (A),(B) and the relation with (3.9): exact in 300 random rational instances')
# the exact degenerate family (Remark): Gamma(E)=gamma (E-v1)(E-v2), F_x=2 gamma (E-mu_x), mu_x = the other value
import sympy as sp
v1,v2,Es=sp.symbols('v1 v2 E',real=True); s=(v1+v2)/2; d=sp.sqrt(((v1-v2)/2)**2+4); Ep,Em=s+d,s-d
# eigenvectors of [[v1,2],[2,v2]]: (2,Ep-v1)/norm, (2,Em-v1)/norm
def nv(e): 
    n2=4+(e-v1)**2; return (4/n2,(e-v1)**2/n2,2*(e-v1)/n2)     # psi(0)^2, psi(1)^2, psi(0)psi(1)
s1=nv(Ep); s2=nv(Em)
print('Remark: S^0 even/odd:',sp.simplify(s1[0]+s2[0]-1),sp.simplify(s1[1]+s2[1]-1),' C^0:',sp.simplify(s1[2]+s2[2]),' E1+E2-E3-E4:',sp.simplify(Ep+Em-v1-v2))
EN=[Ep,Em,v1,v2]; l=[1,1,-1,-1]; sq0=[s1[0],s2[0],1,0]; pq=[s1[2],s2[2],0,0]
def Pi(i): return sp.prod([Es-EN[j] for j in range(4) if j!=i])
F0=sum(l[i]*sq0[i]*Pi(i) for i in range(4)); G0=sum(l[i]*pq[i]*Pi(i) for i in range(4))
gam=sum(l[i]*EN[i]*pq[i] for i in range(4))
print('gamma=c=C^1 =',sp.simplify(gam)); print('G - gamma(E-v1)(E-v2) =',sp.simplify(sp.expand(G0-gam*(Es-v1)*(Es-v2)))); print('F_even - 2 gamma(E-v2) =',sp.simplify(sp.expand(F0-2*gam*(Es-v2))))
