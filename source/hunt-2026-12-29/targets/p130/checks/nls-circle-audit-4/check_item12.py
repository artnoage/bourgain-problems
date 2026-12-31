# Item 12: sum_{l in S_n} u^a_{n,l} <= u_{n,*},  u^a = a_l/50, <l> > Y_n ; all exponents as exact rationals (log2).
from fractions import Fraction as F
q=10**8; M=10**15; g=F(1,10**4)
# sum_{|l|>Y} |l|^{-M} <= 4 Y^{1-M}  (Y>=1, M>=2);  log2 of (A/50)*4*Y^{1-M} <= -(M-1)*3 m/q   (A<=1, 4/50<1)
lhs = -F(3,q)*(M-1)          # coefficient of m_n
rhs = -(F(12,10)+2*g)        # log2 u_{n,*} / m_n
print('log2 sum / m_n <= %s ;  log2 u_* / m_n = %s ;  ok: %s' % (float(lhs), float(rhs), lhs < rhs))
# row sum for d alpha_n:  dynamic part 3 Y_n C eps' 2^{2g m},  spectators C eps' ; exponent of the dynamic part:
dyn = F(3,q)+2*g-F(72,100)
print('dynamic part exponent', float(dyn), '<= -0.7 :', dyn < -F(7,10), ' margin per m_n:', float(-F(7,10)-dyn))
# Gaussian version (Section 13): a_l = A s_l <l>^{-M} with s_l <= 2^{eps m_0} <l>^{eps}-type bounds (eps=1e-5) still fine:
eps=F(1,10**5)
print('Gaussian version:', float(-F(3,q)*(M-1-2)+2*eps) , '<', float(rhs))
