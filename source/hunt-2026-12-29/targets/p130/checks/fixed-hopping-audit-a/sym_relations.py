# Exact checks: Lemma 1 Jacobian; relations (3.4)-(3.7); chain of Step 2(b) and (3.9) with an explicit error certificate
import sympy as sp, random
from fractions import Fraction as Fr

# ---------- Lemma 1 Jacobian, n = 2..6, symbolic
for n in range(2,7):
    lam=sp.Symbol('lam'); z=sp.symbols('z1:%d'%n)
    V=[]
    for k in range(1,n+1):
        e=lam
        if k<n: e-=z[k-1]
        if k>1: e-=1/z[k-2]
        V.append(e)
    J=sp.Matrix(V).jacobian([lam]+list(z)).det()
    phi=[sp.Integer(1)]
    for k in range(n-1): phi.append(phi[-1]*z[k])
    target=sum(p**2 for p in phi)/phi[-1]**2     # = phi(n)^(-2) for the normalised vector
    print('n',n,'Jacobian^2 - target^2 = ',sp.simplify(sp.factor(J**2-target**2)))
    # eigenvector check
    for k in range(n):
        lhs=V[k]*phi[k]+(phi[k+1] if k<n-1 else 0)+(phi[k-1] if k>0 else 0)-lam*phi[k]
        assert sp.simplify(lhs)==0

# ---------- relations (3.4)-(3.7), with random rationals (exact)
def rnd(): return Fr(random.randint(-10**6,10**6),random.randint(1,10**6))
def build(m,l,E,V,a,b,x0,x1):
    # psi_i(x0)=a_i, psi_i(x0+1)=b_i, solve (3.3) at sites x0+1..x1-1
    psi=[{x0:a[i],x0+1:b[i]} for i in range(m)]
    for i in range(m):
        for x in range(x0+1,x1):
            psi[i][x+1]=(E[i]-V[x])*psi[i][x]-psi[i][x-1]
    S=lambda k,x: sum(l[i]*E[i]**k*psi[i][x]**2 for i in range(m))
    C=lambda k,x: sum(l[i]*E[i]**k*psi[i][x]*psi[i][x+1] for i in range(m))
    return psi,S,C
pats=[[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1],[2,-1,-1],[-1,2,-1],[1,1,-2],[-2,1,1]]
random.seed(1)
cnt=0
for trial in range(200):
    l=random.choice(pats); m=len(l)
    E=[rnd() for _ in range(m)]; a=[rnd() for _ in range(m)]; b=[rnd() for _ in range(m)]
    V={x:rnd() for x in range(0,12)}
    psi,S,C=build(m,l,E,V,a,b,0,10)
    for x in range(1,9):
        for k in range(0,4):
            assert S(k+1,x)==V[x]*S(k,x)+C(k,x)+C(k,x-1)                               # (3.4)
            assert C(k+1,x-1)-C(k+1,x)==V[x]*(C(k,x-1)-C(k,x))+S(k,x-1)-S(k,x+1)       # (3.5)
            cnt+=1
    for x in range(0,8):
        beta=2*(C(0,x)-S(1,x+1)); betap=S(2,x+1)-2*C(1,x)+S(0,x)
        assert S(0,x+2)==V[x+1]**2*S(0,x+1)+beta*V[x+1]+betap                           # (3.6)
        assert beta==-2*C(0,x+1)-2*V[x+1]*S(0,x+1)                                      # (3.7)
print('relations (3.4)-(3.7) exact on',cnt,'random rational instances')

# ---------- dependence on V: psi(x) must not change if V_z, z>=x is changed
for trial in range(50):
    l=random.choice(pats); m=len(l)
    E=[rnd() for _ in range(m)]; a=[rnd() for _ in range(m)]; b=[rnd() for _ in range(m)]
    V={x:rnd() for x in range(0,12)}
    psi,S,C=build(m,l,E,V,a,b,0,10)
    x=random.randint(1,7)
    V2=dict(V)
    for z in range(x+1,12): V2[z]=rnd()
    psi2,S2,C2=build(m,l,E,V2,a,b,0,10)
    # quantities at x which may depend on V_z, z<=x only: C^k(x), beta(x), beta'(x); S^k(x), S^k(x+1)
    for k in range(4):
        assert C(k,x)==C2(k,x) and S(k,x)==S2(k,x) and S(k,x+1)==S2(k,x+1)
    # and S^k(x) does not depend on V_x
    V3=dict(V); 
    for z in range(x,12): V3[z]=rnd()
    psi3,S3,C3=build(m,l,E,V3,a,b,0,10)
    for k in range(4): assert S(k,x)==S3(k,x)
print('dependence statements checked')

# ---------- chain of Step 2(b), symbolic: everything is linear in the small quantities s_x=S^0(x), t_z=C^0(z), and c,c',c''
v={j:sp.Symbol('V%s'%(('m%d'%-j) if j<0 else ('p%d'%j if j>0 else '0'))) for j in range(-3,3)}
s={j:sp.Symbol('s%s'%(('m%d'%-j) if j<0 else ('p%d'%j if j>0 else '0'))) for j in range(-3,3)}   # S^0(y+j), j=-3..2
t={j:sp.Symbol('t%s'%(('m%d'%-j) if j<0 else ('p%d'%j if j>0 else '0'))) for j in range(-3,2)}   # C^0(y+j), j=-3..1
c,c1,c2=sp.symbols('c cprime csecond'); e1,e2,e3,e4=sp.symbols('e1:5')
S1={j:sp.expand(v[j]*s[j]+t[j]+t[j-1]) for j in range(-2,2)}                 # z=y-2..y+1
C1={-1:c}
# C^1(x)=C^1(x-1)-V_x(C^0(x-1)-C^0(x))-S^0(x-1)+S^0(x+1)
for x in (0,1): C1[x]=sp.expand(C1[x-1]-v[x]*(t[x-1]-t[x])-s[x-1]+s[x+1])
for x in (-1,-2): C1[x-1]=sp.expand(C1[x]+v[x]*(t[x-1]-t[x])+s[x-1]-s[x+1])
S2={j:sp.expand(v[j]*S1[j]+C1[j]+C1[j-1]) for j in range(-2,2)}
C2={-1:c1}
C2[0]=sp.expand(C2[-1]-v[0]*(C1[-1]-C1[0])-S1[-1]+S1[1])
C2[-2]=sp.expand(C2[-1]+v[-1]*(C1[-2]-C1[-1])+S1[-2]-S1[0])
S3={j:sp.expand(v[j]*S2[j]+C2[j]+C2[j-1]) for j in (-1,0)}
C3={-1:c2}
C3[0]=sp.expand(C3[-1]-v[0]*(C2[-1]-C2[0])-S2[-1]+S2[1])
S4=sp.expand(v[0]*S3[0]+C3[0]+C3[-1])
small=list(s.values())+list(t.values())
zero={q:0 for q in small}
print('S1 lead',[S1[j].subs(zero) for j in S1])
print('C1 lead',{j:C1[j].subs(zero) for j in C1})
print('S2 lead',{j:S2[j].subs(zero) for j in S2})
print('C2 lead',{j:C2[j].subs(zero) for j in C2})
print('S3 lead',{j:sp.factor(S3[j].subs(zero)) for j in S3})
print('C3 lead',{j:C3[j].subs(zero) for j in C3})
print('S4 lead',sp.expand(S4.subs(zero)))
full=sp.expand(S4-e1*S3[0]+e2*S2[0]-e3*S1[0]+e4*s[0])
lead=2*c*v[0]**2+(2*c1-2*e1*c)*v[0]+(2*c2-2*e1*c1+2*e2*c)
rest=sp.expand(full-lead)
print('lead - (3.9) =',sp.expand(full.subs(zero)-lead))
print('error certificate: full - (3.9) = sum of')
for q in small:
    cf=sp.factor(sp.diff(rest,q))
    if cf!=0: print('   ',q,'*',cf)
assert sp.expand(rest-sum(sp.diff(rest,q)*q for q in small))==0
# check the certificate with actual solutions (exact rationals): full=0 must hold
for trial in range(100):
    l=random.choice(pats); m=len(l)
    E=[rnd() for _ in range(m)]; EE=E+[Fr(0)]*(4-m)
    if trial%5==0 and m==3: E[random.randint(0,2)]=Fr(0); EE=E+[Fr(0)]            # E_4=0 coincides with one of E_1,E_2,E_3
    a=[rnd() for _ in range(m)]; b=[rnd() for _ in range(m)]
    V={x:rnd() for x in range(0,12)}
    psi,S,C=build(m,l,E,V,a,b,0,10); y=5
    x=sp.Symbol('x')
    E1=sum(EE); E2=sum(EE[i]*EE[j] for i in range(4) for j in range(i)); E3=sum(EE[i]*EE[j]*EE[k] for i in range(4) for j in range(i) for k in range(j)); E4=EE[0]*EE[1]*EE[2]*EE[3]
    assert S(4,y)-E1*S(3,y)+E2*S(2,y)-E3*S(1,y)+E4*S(0,y)==0
    sub={v[j]:sp.Rational(V[y+j].numerator,V[y+j].denominator) for j in v}
    conv=lambda f: sp.Rational(f.numerator,f.denominator)
    sub.update({s[j]:conv(S(0,y+j)) for j in s}); sub.update({t[j]:conv(C(0,y+j)) for j in t})
    sub.update({c:conv(C(1,y-1)),c1:conv(C(2,y-1)),c2:conv(C(3,y-1)),e1:conv(Fr(E1)),e2:conv(Fr(E2)),e3:conv(Fr(E3)),e4:conv(Fr(E4))})
    assert full.subs(sub)==0
    assert S3[-1].subs(sub)==conv(S(3,y-1)) and S4.subs(sub)==conv(S(4,y)) and C3[0].subs(sub)==conv(C(3,y)) and C2[-2].subs(sub)==conv(C(2,y-2))
print('identity full=0 exact for 100 random rational instances (m=3 with E_4=0, also coinciding)')
