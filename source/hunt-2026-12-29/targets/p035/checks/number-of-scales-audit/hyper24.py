# (2.4), exact enumeration: J uniform n-subset of [L], G_J=sum_{i in J}P^i,  E (1/n) sum_{i in J}<G_J,y_i> = avg <P^i,y_i> + (n-1)/(L(L-1)) sum_{i != l}<P^l,y_i>
# and the bound E (1/n) sum_{i} sum_{l in J, l != i}|<P^l,y_i>| <= (n-1)/r1 + (n-1) M(r1)/(L-1)
from itertools import combinations
from fractions import Fraction as F
import random
random.seed(5)
for L,n in ((6,3),(8,2),(9,4),(10,5)):
    A=[[F(random.randint(-50,50),50) for _ in range(L)] for _ in range(L)]   # A[l][i]=<P^l,y_i>
    subs=list(combinations(range(L),n))
    lhs=sum(F(1,n)*sum(A[l][i] for i in J for l in J) for J in subs)/len(subs)
    rhs=sum(A[i][i] for i in range(L))/L+F(n-1,L*(L-1))*sum(A[l][i] for i in range(L) for l in range(L) if i!=l)
    lhs2=sum(F(1,n)*sum(abs(A[l][i]) for i in J for l in J if l!=i) for J in subs)/len(subs)
    ok=True
    for r in (F(1),F(2),F(4),F(10)):
        M=max(sum(1 for l in range(L) if abs(A[l][i])>1/r) for i in range(L))
        ok&= lhs2<=(n-1)/r+F((n-1)*M,L-1)
    print(L,n,lhs==rhs,ok)
