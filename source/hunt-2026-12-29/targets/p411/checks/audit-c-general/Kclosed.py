# closed form of K_{jq} from the semiclassical (Weyl) expansion:  M_j''(0) = -(1/12) j(j-1)(j-2)(j-3) avg_p int (2cos p+u)^{j-4} (2 sin p)^2 u'^2 dx
from fractions import Fraction as Fr
from math import comb
from moments import K_and_N
def avg(a):   # avg of (2cos p)^a (2 sin p)^2 = avg (2cos)^a (4-(2cos)^2)
    f=lambda n: comb(n,n//2) if n%2==0 else 0
    return 4*f(a)-f(a+2)
for j in range(4,12):
    N,K=K_and_N(j)
    ok=all(K.get(q,0)==Fr(j*(j-1)*(j-2)*(j-3),12)*comb(j-4,q-2)*avg(j-2-q) for q in range(2,j-1)) and all(K.get(q,0)==0 for q in (0,1,j-1,j))
    print(j,ok)
