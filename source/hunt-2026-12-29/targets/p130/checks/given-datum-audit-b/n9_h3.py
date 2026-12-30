# Check of the inequality used in the second derivation of (H3):
#  binom(m',m) e^{(11/8)|m|} x^{|m'|-|m|} <= (e^{11/8}+x)^{|m'|} <= e^{(3/2)|m'|} for 0<=x<=1/2,
# and of the iteration a_k <= C1 eta_k (2 sum_{|j-k|<=L} a_j + 1_{|i-k|<=L})  ==>  a_k <= 2 C1 eta_k u^n for n L<|i-k|<=(n+1)L
import numpy as np
from math import comb,exp
ok=all(comb(q,p)*exp(11/8*p)*x**(q-p)<=(exp(11/8)+x)**q*(1+1e-12)<=exp(1.5*q)*(1+1e-9) for q in range(0,40) for p in range(q+1) for x in (1e-9,.1,.3,.5))
print('majorant inequality:',ok, ' e^{11/8}+1/2 =',exp(11/8)+.5,' e^{3/2} =',exp(1.5))
rng=np.random.default_rng(3); worst=0
for rep in range(2000):
    n=60; L=rng.integers(1,4); i=rng.integers(0,n)
    eta=10**rng.uniform(-6,0,n); C1=1.0
    # neighbouring eta comparable up to factor 2 per site is not even needed here; scale so that u<=1/2
    b=2*L+1; eta*=0.5/(2*b*eta.max())*rng.uniform(.01,1); u=2*b*C1*eta.max()
    d=np.abs(np.arange(n)[:,None]-np.arange(n)[None,:]); B=(d<=L)*1.0
    A=np.linalg.solve(np.eye(n)-2*C1*eta[:,None]*B, C1*eta*(d[:,i]<=L))   # largest solution of the inequality
    nn=np.maximum(np.ceil(d[:,i]/L)-1,0)
    worst=max(worst,(A/(2*C1*eta*u**nn)).max())
print('max of a_k/(2 C1 eta_k u^n) =',worst,' (claimed <= 1)')
