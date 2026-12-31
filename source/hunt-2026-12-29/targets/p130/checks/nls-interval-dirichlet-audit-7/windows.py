"""Windows for the constants of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md (all other constants as in the text), exact rational arithmetic; x = m_n in units of m_0."""
from fractions import Fraction as F
q=F(10**8); M=F(10**15); mu=F(1,1000); s=F(1,10); Y=3/q
back=1/(1+mu)                                   # m_{n-1} >= back*m_n
print('xi in n_2=min{m_n>=xi m_0}:')
print('  lower: a_a negligible   0.99 xi (1-4/M) >= 1.98+0.01  -> xi >=', float((F(198,100)+F(1,100))/(F(99,100)*(1-4/M))))
print('  lower: >= 2chi_{n+1}    1.0008 xi >= 1.99+4Y xi       -> xi >=', float(F(199,100)/(F(10008,10000)-4*Y)))
c4=F(99,100)+0; sl=F(198,100)*back-F(10102002,10**7)          # four kappa-letters and two others against the unit
print('  slope of the four-letter bound:', float(sl), '(text 0.967)')
xmax=(F(98,100))/(F(143,100)-F(967,1000)); print('  upper: 1.43x <= 0.98m_0+0.967x -> x <=', float(xmax), ' -> xi <=', float(xmax*back))
# largest x for which quadruples could be kept at all with optimal S_*: S_* >= (1.6+1.062)/2 x + 0.0198 m_0
lo=(F(16,10)+F(1062,1000))/2
print('  with the smallest possible S_* =',float(lo),'x+0.0198m_0: x <=', float((F(99,100)-F(198,10000))/(lo-sl)))
print('S_*: lower limit from S_E-1.6x >= 0.99 gamma m_0: S_* >=', float((F(16,10)+F(108,100))/2),'x +', float(F(99,100)/25/2),'m_0 (with 1.08);',float(lo),'x (with 1.062)')
print('     upper limits: 1.95x-0.03x (six letters); 0.99m_0+0.967x-0.03x (four letters, x<=2.103m_0)')
for x in (F(1),F(3,2),F(2),F(2103,1000),F(3)):
    S=max(F(6,10)+F(11,10)*x,F(14,10)*x); up=[F(192,100)*x]+([F(99,100)+sl*x-F(3,100)*x] if x<=F(2103,1000) else [])
    print('     x=%.3f: lower %.4f  S_* %.4f  upper %.4f'%(x,(F(268,100)*x+F(396,10000))/2,S,min(up)))
print('delta in S_V=(1.6-delta)x+c m_0: lower', float(10*F(1,10**6)), '(L5.6(c)), upper', float(F(5,10**4)), '(1.603 in L6.2); in principle', float(F(36,10**4)))
print('c in S_V: lower', float(F(23,10)-F(159998,100000)), '(S_V>=2.3m_0), upper 0.99 (two further letters give only 2^{-0.99m_0})')
print('gamma: lower', float(2*F(102,100)/(F(99,100)*M)), 'upper', float(F(22,100)/F(99,100)))
print('upsilon (Upsilon_n=2^{upsilon m_n}): lower', float(30*Y), 'upper', float(F(2,10**5)*s), '(L5.6(c)),', float(s*mu/40-Y), '(L6.4(b))')
print('probability exponent: available', float(F(49,10**4)/F(99,100)), ' used 0.0015, stated 0.001')
