# Size of the new range [2(n-1)/(n-2), 2q(n)) relative to [2(n-1)/(n-2), p_c(n)); exact rationals.
from fractions import Fraction as F
q={3:F(2)}
for n in range(4,2001): q[n]=F(n+1,n-1) if n<=6 else (2*q[n-1]+F(n,n-1))/3
for n in (4,5,6,7,8,9,10,12,15,20,30,50,100,500,2000):
    lo=F(2*(n-1),n-2); pc=F(2*(n+1),n-1)
    print(n, "%.6f"%float(lo), "%.6f"%float(2*q[n]), "%.6f"%float(pc), "covered part of the gap: %.4f"%float((2*q[n]-lo)/(pc-lo)), " n^2*(q-1-1/(n-2)) = %.4f"%float(n*n*(q[n]-1-F(1,n-2))))
