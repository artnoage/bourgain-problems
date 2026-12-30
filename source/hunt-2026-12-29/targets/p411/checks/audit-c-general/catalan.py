# K_{jq} from paths (exact) against  K_{jq} = j(j-1)(j-2)(j-3)/6 * C(j-4,q-2) * Catalan((j-2-q)/2)  (q = j mod 2), else 0
from itertools import product
from fractions import Fraction
from math import comb
from collections import defaultdict
def paths(j):
    K=defaultdict(Fraction)
    # dynamic programming over (position, #zero steps, sum s, sum s^2) -> count
    st={(0,0,0,0):1}
    for _ in range(j):
        n=defaultdict(int)
        for (p,q,a,b),c in st.items():
            n[(p+1,q,a,b)]+=c; n[(p-1,q,a,b)]+=c; n[(p,q+1,a+p,b+p*p)]+=c
        st=n
    for (p,q,a,b),c in st.items():
        if p==0 and q>=2: K[q]+=c*Fraction(2*q*b-2*a*a,2)     # (1/2) sum_{i,k}(s_i-s_k)^2
    return K
cat=lambda k: comb(2*k,k)//(k+1)
ok=True
for j in range(2,19):
    K=paths(j)
    for q in range(2,j+1):
        pred=0
        if j>=4 and q<=j-2 and (j-q)%2==0: pred=Fraction(j*(j-1)*(j-2)*(j-3),6)*comb(j-4,q-2)*cat((j-2-q)//2)
        if K[q]!=pred: ok=False; print('mismatch',j,q,K[q],pred)
print('all equal for 2<=j<=18:',ok)
