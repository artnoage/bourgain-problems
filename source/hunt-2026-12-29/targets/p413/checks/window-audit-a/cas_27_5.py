# CAS check of Lemma 27.5, (27.12), (27.2), (27.4), Lemma 27.4 (formulas), all symbolic
import sympy as sp
N=6
R=range(-N,N+1)
q=sp.symbols('q',nonzero=True)
dp={n:sp.Symbol(f'dp_{n+N}') for n in R}
dm={n:q-dp[n] for n in R}                  # d_+ + d_- = q
s ={n:sp.Symbol(f's_{n+N}') for n in R}
Fd={n:sp.Symbol(f'Fd_{n+N}') for n in R}
Fp={n:sp.Symbol(f'Fp_{n+N}') for n in R}
Fq={n:sp.Symbol(f'Fq_{n+N}') for n in R}
a ={n:sp.Symbol(f'a_{n+N}') for n in R}
J ={n:sp.Symbol(f'J_{n+N}') for n in R}
sg=lambda n:(-1)**(n%2)
p={n:dp[n]*dm[n]/q for n in R}
F1={n:sg(n)*Fd[n] for n in R}
F2={n:-sg(n)*(dm[n]*Fp[n]+dp[n]*Fq[n])/q for n in R}
ud={n:sg(n)*a[n] for n in R}
up={n:(sg(n)*dm[n]*J[n]+Fp[n]-Fq[n])/q for n in R}
uq={n:(sg(n)*dp[n]*J[n]-Fp[n]+Fq[n])/q for n in R}
ok=True
for n in range(-3,4):
    e1=J[n]-J[n-1]-s[n]*a[n]-F1[n]
    e2=a[n+1]-a[n]-p[n]*J[n]-F2[n]
    # chain operator: d_n neighbours p_n,q_n,p_{n-1},q_{n-1};   p_n,q_n neighbours d_n,d_{n+1}
    Hd=-s[n]*ud[n]+up[n]+uq[n]+up[n-1]+uq[n-1]
    Hp=dp[n]*up[n]+ud[n]+ud[n+1]
    Hq=dm[n]*uq[n]+ud[n]+ud[n+1]
    r=[sp.simplify(Hd-Fd[n]-sg(n)*e1), sp.simplify(Hp-Fp[n]+sg(n)*e2), sp.simplify(Hq-Fq[n]+sg(n)*e2)]
    ok = ok and all(x==0 for x in r)
print("Lemma 27.5 (n=-3..3):",ok)
# (27.12)
n=0
A=sp.Matrix([[1+s[n]*p[n],p[n]],[s[n],1]])
X=sp.Matrix([a[n],J[n-1]])
Z=sp.Matrix([p[n]*F1[n]+F2[n],F1[n]])
Y=A*X+Z
Jn=J[n-1]+s[n]*a[n]+F1[n]
an1=a[n]+p[n]*Jn+F2[n]
print("(27.12):",sp.simplify(Y[0]-an1)==0,sp.simplify(Y[1]-Jn)==0," det A =",sp.simplify(A.det()))
# (27.2): eta'=0
S=sp.symbols('S',nonzero=True)
# J_n-J_{n-1}=S a_n ; a_{n+1}-a_n=p_n J_n => J_{n+1}+J_{n-1}=(2+S p_n)J_n
Jm1,J0,J1,p0=sp.symbols('Jm1 J0 J1 p0')
a0=(J0-Jm1)/S; a1=(J1-J0)/S
sol=sp.solve(sp.Eq(a1-a0,p0*J0),J1)[0]
print("(27.2):",sp.simplify(sol+Jm1-(2+S*p0)*J0)==0)
# conjugation: (J_{n+1},J_n) = C (a_{n+1},J_n), with a_{n+1}=(J_{n+1}-J_n)/S : constant matrix
# (27.4)
x,om,b,ss=sp.symbols('x omega b s',real=True)
v=lambda t: sp.cos(2*sp.pi*t)
w=v(x+om)-v(x)
print("w formula:",sp.simplify(sp.expand_trig(w+2*sp.sin(sp.pi*om)*sp.sin(2*sp.pi*x+sp.pi*om)))==0)
# f1-f0=-b=f_{-1}-f0, q=-2b
dplus=w-b; dminus=-w-b; qq=-2*b
pp=dplus*dminus/qq
lhs=2+ss*pp
mu=ss*sp.sin(sp.pi*om)**2/(2*b)
rhs=2+ss*(2*sp.sin(sp.pi*om)**2-b**2)/(2*b)-2*mu*sp.cos(4*sp.pi*x+2*sp.pi*om)
d=sp.simplify((lhs-rhs).subs({x:sp.Rational(1,7),om:sp.Rational(2,9)}))
print("(27.4) at a rational point:",sp.N(d.subs({b:1.3,ss:0.7}),30))
print("(27.4) symbolic:",sp.simplify(sp.expand(sp.expand_trig(lhs-rhs).rewrite(sp.exp))))
