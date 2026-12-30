# Case II of Theorem 11.1 as a linear programme, exact rational arithmetic.
# Unknowns: K_i = alpha^{k_i}, sum |B_l| = alpha^{-p+beta} K E for one class.  Constraints (up to constants):
#   beta <= q k_2,  beta <= k_i + delta (i=1,3), delta = q c_cut,  k_i >= -2 c_0,  max k_i >= c_3.
# Value: v = 3 c_0 + beta - a (k_1+k_2+k_3), a = 1/2 - 2^{-12}.  For fixed beta the k_i are taken as small as allowed, so v is a
# concave piecewise linear function of beta in each of the cases "k_1 >= c_3" and "k_2 >= c_3"; its maximum is at a break point.
from fractions import Fraction as Fr
def exps(p):
    q=p/2; cn=(2-q)/100; cb=cn/64; c6=cb/8; e1=(q-1)/4*c6; c5=(q-1)/8*e1; c3=c5/8; cc=c3/256; e2=(4-p)/4*cc; c0=(q-1)/16*e2
    return q,c3,c5,cc,e2,c0
a=Fr(1,2)-Fr(1,2**12)
def value(beta,case,q,c3,cc,c0,pruned=(1,3)):
    d=q*cc; lo={1:-2*c0,2:-2*c0,3:-2*c0}
    for i in (1,2,3): lo[i]=max(lo[i],(beta-d) if i in pruned else beta/q)
    lo[case]=max(lo[case],c3)
    return 3*c0+beta-a*sum(lo.values())
def best(q,c3,cc,c0,pruned=(1,3)):
    d=q*cc; bps=[d-2*c0,-2*q*c0,c3+d,q*c3]
    return max((value(b,case,q,c3,cc,c0,pruned),case) for b in bps for case in (1,2,3))
worst=None
grid=[2+Fr(2*k,400) for k in range(1,400)]+[2+Fr(1,10**6),4-Fr(1,10**6)]
for p in grid:
    q,c3,c5,cc,e2,c0=exps(p); v,case=best(q,c3,cc,c0); r=v/c3
    predA=3*c0+c3*(Fr(1,2**11)-a/q)+q*cc*(1-a/q)      # k_1 or k_3 >= c_3, maximum at beta = c_3+delta
    predB=3*c0+c3*(q*Fr(1,2**11)-a)+2*a*q*cc            # k_2 >= c_3, maximum at beta = q c_3
    assert v==max(predA,predB), (p,v,predA,predB)
    if worst is None or r>worst[0]: worst=(r,p,case)
print("largest value of v/c_3 on the grid:",float(worst[0]),"at p =",float(worst[1]),"case k_%d>=c_3"%worst[2])
print("paper: -225/4096 =",-225/4096," claimed bound -1/20")
# Remark 11.2: only h waves pruned, a=1/2, no small powers: sup over beta of beta - a*sum <= 0 for large beta iff h/2+(3-h)/(2q) >= 1
for h in (0,1,2):
    crit=[p for p in grid if Fr(h,2)+Fr(3-h,2)/(p/2)>1]
    print("h =",h,": gain for p up to",float(max(crit)),"on the grid")
