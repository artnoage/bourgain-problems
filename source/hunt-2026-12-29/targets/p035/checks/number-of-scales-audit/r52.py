# Remark 5.2, exact: digits j<=J, N split into Lambda_1,...,Lambda_m; check  sum_i |dphi_i| <= 2|dtheta|  for all pairs of points of K_J, and slope exactly 1.
from fractions import Fraction as F
from itertools import product
for J,m in ((8,2),(9,3),(10,4)):
    lam=[j%m for j in range(J)]                      # digit j+1 belongs to Lambda_{lam[j]}
    w=[4**(J-1-j) for j in range(J)]                 # weights times 4^J
    pts=[(sum(a*b for a,b in zip(c,w)),[sum(c[j]*w[j] for j in range(J) if lam[j]==i) for i in range(m)]) for c in product((0,1),repeat=J)]
    worst=F(0)
    for a in range(len(pts)):
        for b in range(a):
            r=F(sum(abs(p-q) for p,q in zip(pts[a][1],pts[b][1])),abs(pts[a][0]-pts[b][0]))
            if r>worst: worst=r
    print("J=%d m=%d: max sum|dphi_i|/|dtheta| = %s = %.5f"%(J,m,worst,float(worst)))
