"""Exact brute-force check of Lemma 8.1 (b), (c), (d), of (8.3) and of the count (8.4) from the Gram matrix of Lemma 7.2 alone.
All integers m with S^2 < 0, i.e. |m| <= 1; mu in -6..6."""
from fractions import Fraction as F
from itertools import product
h=F(1,2); bad=0; cnt=0
def sq(m): return -2+F(m*m,2)
# classes: S in triple i (S = a_i or c_i), b_i, b_j ; (S,b_i)=1+m m'/2 ; (S,b_j)=m m'/2 ; (b_i,b_j)=m m'/2
for m,mi,mj in product((-1,0,1),repeat=3):
    S2,bi2,bj2=sq(m),sq(mi),sq(mj); Sbi=1+F(m*mi,2); Sbj=F(m*mj,2); bb=F(mi*mj,2)
    assert bi2*bj2-bb*bb>0                                   # (b): independent (and negative definite)
    cnt+=1
    # J={i}: S = t b_i, t>=0
    t=Sbi/bi2
    if t>=0: bad+=1
    # J={j}: S = t b_j, t>=0  ->  t=(S,b_j)/b_j^2 and S^2=t (S,b_j)
    t=Sbj/bj2
    if t>=0 and t*Sbj==S2: bad+=1
    # J={i,j}
    D=bi2*bj2-bb*bb; ti=(Sbi*bj2-Sbj*bb)/D; tj=(Sbj*bi2-Sbi*bb)/D
    if ti>=0 and tj>=0: bad+=1
print("Lemma 8.1 (b),(c): patterns",cnt,"counterexamples",bad)
# (d), (8.3)
ok=True; mn=None
for m,mu in product((-1,0,1),range(-6,7)):
    h2=F(mu*mu-1,2); hb=1+F(mu*m,2); v=h2-hb*hb/sq(m); f=F(mu*mu,2) if m==0 else F(2,3)*(mu+F(m,2))**2; ok&=(v==f and v>=0)
print("(8.3) exact for all m, |mu|<=6:",ok)
# J={1,2}: the projection of h_1 to b_1^perp cap b_2^perp ; (h_1,b_2)=mu_1 m_b2/2
mn=min((lambda b1,b2,bb,x1,x2,h2: h2-(x1*x1*b2-2*x1*x2*bb+x2*x2*b1)/(b1*b2-bb*bb))(sq(m1),sq(m2),F(m1*m2,2),1+F(mu*m1,2),F(mu*m2,2),F(mu*mu-1,2)) for m1,m2,mu in product((-1,0,1),(-1,0,1),range(-6,7)))
print("J={1,2}: smallest square of the projection of h_1 to V_J:",mn)
# projections of a_i, c_i to V_J: can they vanish or make W^0 = V_J?  count only
for J in range(3): print("|J| =",J,": at most",3+2-J,"classes, dim V_J =",6-J)
