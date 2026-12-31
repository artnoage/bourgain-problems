"""Second derivation of the measure estimate of App. B (conditional Markov inequality in every step, deterministic recursion on the good set).
All numbers are exponents of 2^{m_n}; exact fractions."""
from fractions import Fraction as F
s=F(1,10)
chi=F(99,100); step=F(5,4)
p=1-chi*step                      # exponent of 2^{m_n} chi_{n+1}: conditional expectation of the surviving part / r_n
eps=5*s*(step-1)                  # exponent of eps_n^{-s}
theta=F(1,100)
gain=-(p+theta)                   # surviving part <= 2^{-gain m_n} r_n outside of conditional probability 8*2^{-theta m_n}
rec=gain-eps                      # r_{n+1} <= C 2^{-rec m_n} r_n + 2^{-0.64 m_n}
a=F(4,10)
print('p =',p,'=',float(p),'; eps_n^{-s} exponent',eps,'; gain',float(gain),'; recursion exponent',float(rec))
print('threshold a=0.4: rec + a - 1.25 a =',rec+a-step*a,'(must be > 0)')
print('largest possible threshold exponent a = 4 rec =',4*rec,'; for theta -> 0:',4*(-p-eps))
print('new terms: 0.64 - 1.25*0.4 - 0.05 =',F(64,100)-step*a-F(5,100),'(must be > 0; the 0.05 m_0 is kept)')
print('start: 0.5 - 0.4 - 0.05 =',F(1,2)-a-F(5,100),'(must be >= 0)')
assert rec+a-step*a>0 and F(64,100)-step*a-F(5,100)>0 and F(1,2)-a-F(5,100)>=0
print('probability of failure in step n: 8*2^{-m_n/100}; the sum over n is at most 2^{-0.009 m_0} for large m_0')
