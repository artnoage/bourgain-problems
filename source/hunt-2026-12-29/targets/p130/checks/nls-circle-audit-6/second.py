# Second derivation of the critical step (AUDIT-NLS-CIRCLE-6.md, Section 6): exact arithmetic for the two exponents, and a direct numerical test with
# Schwarz radii.  Units of x^- = m_{n-1}; y = x'/x^- in [0,1].
from fractions import Fraction as F
D=F
G=lambda y:max(F(0),D('0.495')-D('0.6')*y)
f3=lambda y:D('3.585')*y+6*G(y)        # case (ii): old size 2.385 x' + old unit 1.2 x' + six letters
f2=lambda y:D('2.385')*y+4*G(y)        # case (iii): two letters pay the unit, four letters remain
pts=[F(0),D('0.825'),F(1)]
print('min of 3.585y+6G(y):',min(map(f3,pts)),float(min(map(f3,pts))),' min of 2.385y+4G(y):',min(map(f2,pts)),float(min(map(f2,pts))))
mu=F(1,1000); back=1/(1+mu)
print('exponent of the relative size at generation n, case (ii): >= %.6f, case (iii): >= %.6f  (needed 1.752)'%(float(min(map(f3,pts))*back-D('1.20021')-D('0.0006')),float(min(map(f2,pts))*back-D('0.0006'))))
# what breaks: number of letters L, activity threshold rho
for L in (4,5,6,8):
    for rho in ('0.97','0.975','0.98','0.99','0.999'):
        r=D(rho); y0=(r/2)/D('0.6')
        H=lambda y:max(F(0),r/2-D('0.6')*y)
        m=min(D('3.585')*y+L*H(y) for y in (F(0),y0 if y0<1 else F(1),F(1)))
        print('letters',L,'activity threshold',rho,'-> exponent %.4f'%float(m*back-D('1.20021')-D('0.0006')), 'ok' if m*back-D('1.20021')-D('0.0006')>D('1.7525') else 'FAILS')
# expectation half: rate per Delta for general s
for s in ('0.05','0.1','0.15','0.2','0.25','1'):
    s=D(s); prob=1-(1+mu)/8; loss=s*(D('2.4')+D('0.2'))+D('0.01'); need=s*D('1.752')
    print('s=',float(s),'net gain per Delta %.4f'%float(prob-loss),'needed > %.4f'%float(need),'ok' if prob-loss>need else 'FAILS')
# chain formula: sum_{n0<=n} 2^{-0.1752 m_{n0} - 0.59 (m_n-m_{n0})}  <= 2 * 2^{-0.1752 m_n}
import math
m=[10**6]                                  # a toy m_0 (the scheme needs a much larger one); only the summation is tested
while len(m)<400: m.append(-(-m[-1]*1001//1000))
worst=max(sum(2.0**max(-1074,(-(0.59-0.1752)*(m[n]-m[j]))) for j in range(n+1)) for n in range(400))
print('chain sum / 2^{-0.1752 m_n}: max',worst)
