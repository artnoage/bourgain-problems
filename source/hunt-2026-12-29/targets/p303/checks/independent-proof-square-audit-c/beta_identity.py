# Second derivation of (6.4): F = exp(al1 l1+al2 l2+be1 m1+be2 m2) = s^{a}(s-t)^{b}-type; closed form by Beta integrals
import sympy as sp, mpmath as mp, random
al1,al2,be1,be2=sp.symbols('al1 al2 be1 be2')
I=sp.I; pi=sp.pi
a=al1+be1; b=al2+be2
e=lambda x: sp.exp(I*pi*x)
A,B,aa,bb=e(2*al1),e(2*al2),e(2*be1),e(2*be2); S=e(al2-be2); E=e(al1-be1+al2-be2)
sn=lambda x:(e(x)-e(-x))/(2*I)
# singular part of I(t) is  C t^{a+b+1},  C = B(-a-b-1,b+1) + S B(a+1,b+1) + E B(a+1,-a-b-1)
# with G = Gamma(a+1)Gamma(b+1)Gamma(-a-b-1)/pi :  C/G = sin pi(a+1) + S sin pi(-a-b-1) + E sin pi(b+1),  B(a+1,b+1)/G = sin pi(-a-b-1)
lhs=(e(2*(a+b))-1)*(sn(a+1)+S*sn(-a-b-1)+E*sn(b+1))
P=S*(A*B*aa*bb-1+bb-A*aa*bb+A-A*B*bb)
rhs=P*sn(-a-b-1)
print('identity (monodromy of C t^{a+b+1}) = P * B(a+1,b+1) t^{a+b+1}:', sp.simplify(sp.expand(sp.expand(lhs-rhs),power_exp=True)))
P2=S*(A*bb*(B-1)*(aa-1)-(A-1)*(bb-1))
print('second form of (6.4):', sp.simplify(sp.expand(sp.expand(P-P2),power_exp=True)))
# numerical sanity of the value C (finite parts) for random exponents
mp.mp.dps=25; random.seed(3)
x=[mp.mpc(random.uniform(-.4,.4),random.uniform(-.4,.4)) for _ in range(4)]
aN=x[0]+x[2]; bN=x[1]+x[3]; SN=mp.exp(1j*mp.pi*(x[1]-x[3])); EN=mp.exp(1j*mp.pi*(x[0]-x[2]+x[1]-x[3]))
def It(t,d=mp.mpf('0.5')):
    f1=mp.quad(lambda s:s**aN*(s-t)**bN,[t,2*t,d]); f2=SN*mp.quad(lambda s:s**aN*(t-s)**bN,[0,t/2,t]); f3=EN*mp.quad(lambda s:s**aN*(t+s)**bN,[0,t,d]); return f1+f2+f3
C=mp.beta(-aN-bN-1,bN+1)+SN*mp.beta(aN+1,bN+1)+EN*mp.beta(aN+1,-aN-bN-1)
g=[It(t)-C*t**(aN+bN+1) for t in [mp.mpf('0.08')/2**k for k in range(6)]]
# g should be analytic in t: divided differences bounded
ts=[mp.mpf('0.08')/2**k for k in range(6)]
dd=list(g)
for o in range(1,5):
    dd=[(dd[i+1]-dd[i])/(ts[i+o]-ts[i]) for i in range(len(dd)-1)]
    print('order',o,[mp.nstr(abs(z),6) for z in dd])
