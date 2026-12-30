"""Majorant recursion for Claim 3 with equality signs, exact rationals; closed form w = 2 - e^A/2 - (3/2)e^{-A}."""
from fractions import Fraction as Fr
import math
S=60
# scaled: G=1 ; A_1=1 ; s A_s = (s-1)A_{s-1} + sum_{i<s} i e_{s-i} A_i ; s e_s = sum_{j<=s} j A_j e_{s-j}
A=[Fr(0)]*(S+1); e=[Fr(0)]*(S+1); e[0]=Fr(1)
A[1]=Fr(1); e[1]=Fr(1)
for s in range(2,S+1):
    A[s]=(Fr(s-1)*A[s-1]+sum(i*e[s-i]*A[i] for i in range(1,s)))/s
    e[s]=sum(j*A[j]*e[s-j] for j in range(1,s+1))/s
# closed form check: w(A)=2-exp(A)/2-1.5exp(-A)
x=0.1
a=sum(float(A[s])*x**s for s in range(1,S+1))
print("closed form check:", 2-math.exp(a)/2-1.5*math.exp(-a), x, " sum e_s x^s:", sum(float(e[s])*x**s for s in range(S+1)), math.exp(a))
print("ratio A_{s+1}/A_s ->", float(A[S]/A[S-1]), " 1/(2-sqrt3) =", 1/(2-math.sqrt(3)))
# the claims: kappa*||Psi_s|| = A_s G^s <= G (32G)^{s-1}/s^2  <=> A_s <= 32^{s-1}/s^2 ; e_s <= 32^s/(16 s^2)
print("max_s A_s s^2/32^(s-1) =", max(float(A[s]*s*s/Fr(32)**(s-1)) for s in range(1,S+1)),
      " max_s e_s 16 s^2/32^s =", max(float(e[s]*16*s*s/Fr(32)**s) for s in range(1,S+1)))
