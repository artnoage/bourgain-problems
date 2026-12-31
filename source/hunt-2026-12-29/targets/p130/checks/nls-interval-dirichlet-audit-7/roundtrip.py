# (f) One round trip with N=8, f(y)=y+y^2 (b=f_2=1), M=10^15: exponents (base 2) in units of m_0; exact rational arithmetic, m_0=10^30.
from fractions import Fraction as F
from math import isqrt
N=8; M=10**15; q=10**8; mu=F(1,1000); g=F(1,10**4); m0=F(10**30)
ceil=lambda x: -((-x.numerator)//x.denominator)
m=[m0]
for _ in range(3): m.append(F(ceil((1+mu)*m[-1])))
chi=lambda n:(1-mu/8)*m[n]; Y=lambda n:3*m[n]/q
Ss=lambda x:max(F(6,10)*m0+F(11,10)*x,F(14,10)*x); SE=lambda x:2*Ss(x)-F(108,100)*x; SV=lambda x:F(159998,100000)*x+F(98,100)*m0
la=F(99,100)*m0+2                 # A = 2^{-la}; a_8 = A 8^{-M}: exponent la+3M
def f(x): return "%.6f"%float(x/m0)
quad=[(a,b,c,d) for b in range(2,N+1) for a in range(1,b) for c in range(a+1,b) for d in range(c,b) if a*a+b*b==c*c+d*d]
print("quadruples with b<=8:",quad)
print("log2(1/A)/m_0 =",f(la)," log2(A/a_8)/m_0 =",float(3*M/m0),"(all eight modes have the same scale)")
for n in range(3):
    act=[j for j in range(1,N+1) if la+3*M<=F(99,100)*m[n]]
    close=la+3*M<=(F(101,100)+g)*m[n]
    unit=(F(101,100)+2*g)*m[n]
    six=3*la-unit; ten=5*la-unit
    print(f"\nn={n}: m_n={f(m[n])}  all modes dynamic: {Y(n)>3}, close: {close}; active modes: {act}")
    print("  sizes as 2^-(..m_0): term of degree 6 in units of n:",f(six),"; S_*:",f(Ss(m[n])),"; good:",f(Ss(m[n])-F(3,100)*m[n]),"; S_V(m_n):",f(SV(m[n])),"; S_E:",f(SE(m[n])))
    print("  chi_{n+1}:",f(chi(n+1)),"; probability factor 2^{m_n}chi_{n+1}: 2^-(",f(chi(n+1)-m[n]),"m_0 )")
    if n==0:
        print("  weak: the quadruples (D=0, no active mode, n<n_2).  strong: only D != 0, true divisor >= 1/2: F_0 ~",f(six)," (bound of the text",f(Ss(m[0])-F(1032,1000)*m[0]),")")
    else:
        print("  all indices strong; divisor of (1,8;4,7): -(I_1+I_8-I_4-I_7)/2+O(A^2) ~",f(la)," if not resonant; F_n <=",f(six-chi(n+1)),"(bound of the text",f(Ss(m[n])-F(1032,1000)*m[n]),")")
    print("  new terms {F_n,R_n} (degree >= 10):",f(ten if n==0 else ten-chi(n+1)),"; bound of the text for E_n:",f(SE(m[n])))
