# Exact checks of computable items of Section 4 (KdV). Not a proof of the section.
import sympy as sp
from fractions import Fraction as Fr
# 1. Riccati recursion psi_{l+1} = -psi_l' - sum_{i=1}^{l-1} psi_i psi_{l-i}, integrals modulo derivatives
U=sp.symbols('u0:12')
def D(f): return sp.expand(sum(sp.diff(f,U[i])*U[i+1] for i in range(11)))
psi={1:U[0]}
for l in range(1,7):
    psi[l+1]=sp.expand(-D(psi[l])-sum(psi[i]*psi[l-i] for i in range(1,l)))
def euler(f):
    r=0
    for i in range(11):
        t=sp.diff(f,U[i])
        for _ in range(i): t=D(t)
        r+=(-1)**i*t
    return sp.expand(r)
u,u1,u2=U[:3]
claims={2:0,3:-u**2,4:0,5:u1**2+2*u**3,6:0,7:-(u2**2+10*u*u1**2+5*u**4)}
for l,c in claims.items(): print("psi_%d = claim mod derivatives:"%l, euler(psi[l]-c)==0)
# 2. expansion of w and the residue of w^6
a,H,J,L=sp.symbols('a H J L')   # a = int u^2, L = 1/lambda
M=sp.symbols('M')
I=sp.I
w=I*(M-a/(2*M)**3+2*H/(2*M)**5-2*J/(2*M)**7)
x=sp.symbols('x')  # x = sqrt(lambda) = i M
ww=sp.expand(sp.simplify(w.subs(M,x/I)))
print("w in x=sqrt(lambda):",ww)
c=sp.expand(sp.expand(ww**6)).coeff(x,-2)
print("coefficient of 1/lambda in w^6 (without O-terms):",sp.factor(c), "claim:",sp.simplify(c-(-sp.Rational(6,64)*J+sp.Rational(15,64)*a**2))==0)
# 3. exact J_2 formula from the residues: J_2 = 5/2 a^2 - (64/6)*coefficient
n=sp.symbols('n',positive=True)
pi=sp.pi
A1,A3,A5,In=sp.symbols('A1 A3 A5 I_n') # integrals of v, v^3, v^5 over the gap; (W3): A1 = pi/2 I_n
co=-(6*(pi*n)**5*A1-20*(pi*n)**3*A3+6*pi*n*A5)/pi
J2=sp.expand((-sp.Rational(64,6)*co).subs(A1,pi*In/2))
print("J_2 terms per mode:",J2, "| claim ok:",sp.simplify(J2-((2*pi*n)**5*In-sp.Rational(640,3)*pi**2*n**3*A3+64*n*A5))==0)
# 4. size: int v^3 dlambda ~ 2 pi n * (3 pi/8) delta^4, I_n = 2 pi n delta^2
d,t=sp.symbols('d t',positive=True)
i1=sp.integrate(sp.sqrt(1-t**2),(t,-1,1)); i3=sp.integrate((1-t**2)**sp.Rational(3,2),(t,-1,1))
I0=sp.simplify(4/pi*pi*n*d**2*i1); A30=sp.simplify(2*pi*n*d**4*i3)
print("I_n leading:",I0,"| int v^3:",A30,"| ratio to 3/16 I^2/n:",sp.simplify(A30/(sp.Rational(3,16)*I0**2/n)))
print("-(640/3) pi^2 n^3 * 3/16 I^2/n = ",sp.simplify(-sp.Rational(640,3)*pi**2*n**3*sp.Rational(3,16)*In**2/n))
print("quadratic part of H_K by (W4): -16 n*3/16 I^2/n =",sp.simplify(-16*n*sp.Rational(3,16)*In**2/n))
# 5. Thue-Morse cell, supports, norms and numbers of Section 4.10
tau=lambda a:(-1)**bin(a).count('1')
beta=64
for k in range(0,8): 
    s=sum(tau(a)*(129+2*a)**k for a in range(beta)); print("moment",k,s, end="; ")
print()
Y0=[129+2*a for a in range(64)]; Y1=[387+2*a for a in range(64)]
print("supports",Y0[0],Y0[-1],Y1[0],Y1[-1],"N(Y0),N(Y1),sum:",sum(x*x for x in Y0),sum(x*x for x in Y1),sum(x*x for x in Y0+Y1))
Q=129**2*64; print("Q",Q,"14.5 Q",14.5*Q)
j=sp.symbols('j',integer=True,nonnegative=True)
print("sum 4^-j (2j+1)^2 =",sp.summation(sp.Rational(1,4)**j*(2*j+1)**2,(j,0,sp.oo)))
Th=Fr(4,3); half=Fr(1,2)
print("1/(4(Theta+1/2)) =",1/(4*(Th+half)),"| 1/Theta-1/(Theta+1/2) =",1/Th-1/(Th+half))
v=Fr(3,22)*Fr(29,2)-Fr(9,44)*Fr(164,27); print("3/22*14.5-9/44*164/27 =",v,float(v),">= 2/3:",v>=Fr(2,3))
print("160 pi^2 * 2/3 =",float(160*sp.pi**2*2/3))
print("|Delta(P)|^2 per unit c_k P_k^2 (S=2 tau, 64 modes):",4*64,"| q=24*64 =",24*64,"| 6*256 =",6*256)
print("norm change of I_n: 2*(0.70*0.5-0.02-0.02) =",2*(0.70*0.5-0.02-0.02))
