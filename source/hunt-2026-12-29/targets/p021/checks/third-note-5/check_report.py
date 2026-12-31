# Checks of formulas that occur only in AUDIT-THIRD-NOTE-5.md (exact rational arithmetic where possible; evidence only elsewhere).
from fractions import Fraction as Q
import random, math
random.seed(3)
# 5.5: p=(E_j D_i) maps y(chi) to itself, with y_0=chi, y_j=2^{-j/2}[s_{j-1}+2^{j-1}(1-s_{j-1})]chi ; factors 2^{+-j/2} cancel in pairs
def s(i,psi): return 1/(1+Q(1,2**i)*psi)
bad=0
for _ in range(200):
    psi=Q(random.randint(0,10**6),random.randint(1,10**3)); I=60
    # sum_i D_i y_i / chi = 1 + sum_{i>=1} (1-s_i)[s_{i-1}+2^{i-1}(1-s_{i-1})] ; telescoping gives (1/s_0)(s_I) after I steps
    tot=Q(1)
    for i in range(1,I+1): tot+=(1-s(i,psi))*(s(i-1,psi)+Q(2)**(i-1)*(1-s(i-1,psi)))
    if tot!=s(I,psi)/s(0,psi): bad+=1
    for j in range(1,12):
        if (s(j-1,psi)+Q(2)**(j-1)*(1-s(j-1,psi)))*s(0,psi)!=s(j-1,psi): bad+=1
print('5.5: identities violated in',bad,'cases (exact)')
# 5.4: D_i f = 2^{-i/2}(S_i g - S_i f), f=S_0 g: multipliers 2^{i/2}(1-s_i)s_0 = 2^{-i/2}(s_i - s_i s_0)  <=> 2^i(1-s_i)s_0 = s_i(1-s_0)
bad=0
for _ in range(500):
    psi=Q(random.randint(0,10**6),random.randint(1,10**3)); i=random.randint(1,40)
    if Q(2)**i*(1-s(i,psi))*s(0,psi)!=s(i,psi)*(1-s(0,psi)): bad+=1
print('5.4: identity violated in',bad,'cases (exact)')
# 5.4: kernels of m(n)=r_i^|n| (1+2^-i log(1+n^2)) through sum (n+1)|Delta^2 m(n)|
import numpy as np
for i in (0,1,2,3,3.5):
    t=2.0**i; a=-math.log1p(-math.exp(-t)); n=np.arange(0,int(40/a)+10,dtype=float)
    m=np.exp(-a*n)*(1+np.log1p(n*n)/t); d2=np.abs(m[:-2]-2*m[1:-1]+m[2:])
    print('5.4: t=2^%.1f sum (n+1)|D^2 m| = %.3f'%(i,((n[:-2]+1)*d2).sum()))
# 5.4: sup-type bound for exp(-x^2+kappa x), kappa in [1/2, 2 log 2]: int x|phi''| dx
x=np.linspace(0,12,1200001)
for k in (.5,1.,2*math.log(2)):
    phi=np.exp(-x*x+k*x); p2=((k-2*x)**2-2)*phi
    print('5.4: kappa=%.3f int x|phi\'\'| = %.3f'%(k,(x*np.abs(p2)).sum()*(x[1]-x[0])))
# F3: multiplier E(n)=1 exactly for n=2^k: Fournier polynomial with coefficients 1/sqrt(k)
for k in (4,16,36):
    c=1/math.sqrt(k); G=1
    th=np.random.default_rng(0).uniform(0,2*math.pi,20000) if k>16 else np.arange(2**(k+2))*2*math.pi/2**(k+2)
    f=np.zeros_like(th,dtype=complex); g=np.ones_like(th,dtype=complex)
    for j in range(1,k+1):
        e=np.exp(1j*np.mod(th*2.0**j,2*math.pi)); f,g=f+c*e*g,g-c*np.conj(e)*f
    print('Prop M test: k=%d  sum of coefficients at 2^j = sqrt(k) = %.2f,  sampled max|F| = %.3f <= sqrt(e) = %.3f'%(k,math.sqrt(k),np.abs(f).max(),math.sqrt(math.e)))
