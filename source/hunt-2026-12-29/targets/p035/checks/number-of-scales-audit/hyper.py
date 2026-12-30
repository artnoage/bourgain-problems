# (2.2), exact: J uniform n-subset of {1..L}, condition i0 in J, B a set of M labels.
# exact P(#(B n J) > a | i0 in J)  <=  ((n M)/L)^a  for all small parameters (both cases i0 in B, i0 not in B)
from fractions import Fraction as F
from math import comb
viol=0;cnt=0;mx=F(0)
for L in range(2,41):
    for n in range(1,L//2+1):
        for M in range(1,L+1):
            for a in range(1,7):
                bound=F(n*M,L)**a
                for inB in (0,1):
                    m=M-inB                      # labels of B different from i0
                    if m>L-1: continue
                    # J\{i0} is a uniform (n-1)-subset of L-1 labels, X = #(B\{i0} n J)
                    tot=comb(L-1,n-1)
                    p=sum(F(comb(m,t)*comb(L-1-m,n-1-t),tot) for t in range(0,n) if t+inB>a and t<=m and n-1-t<=L-1-m)
                    cnt+=1
                    if p>bound: viol+=1
                    if bound>0 and bound<1: mx=max(mx,p/bound)
print("cases",cnt,"violations",viol,"largest ratio exact/bound (bound<1):",float(mx))
