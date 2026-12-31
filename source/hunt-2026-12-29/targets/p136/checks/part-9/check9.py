# Numerical tests for Part 9 (not needed for the proof).
import math
from fractions import Fraction as Fr
import numpy as np
def r(j): return max(5,int(math.floor(0.5*math.log2(j+1)+1e-12)))
J=300000
j=np.arange(J+1,dtype=float); lam=np.log2(j+1)
rj=np.maximum(5,np.floor(0.5*lam+1e-12)); beta=2.0**(rj+1); L=2*beta+1
s=np.concatenate([[0],np.cumsum(L)])          # s[0..J+1]
c=beta/64
print('(N1) beta:',bool(np.all((j+1)**.5<=beta+1e-9) and np.all(beta<=64*(j+1)**.5+1e-9)),
      ' c:',bool(np.all(c>=1) and np.all(c<=(j+1)**.5+1e-9)),
      ' L_{j+1}<=2L_j:',bool(np.all(L[1:]<=2*L[:-1])),
      ' s_j:',bool(np.all(129*j<=s[:-1]) and np.all(s[:-1]<=129*j**1.5+1e-9)),
      ' s_i/i nondecreasing:',bool(np.all(np.diff(s[1:]/np.arange(1,J+2))>=-1e-9)))
rho=2.0**(-lam**2/8)
print('(N2) rho_j>=2^-j:',bool(np.all(-lam**2/8>=-j)),' decreasing:',bool(np.all(np.diff(rho)<0)))
print('     first j with r_j=6:',int(np.argmax(rj>5)),' first j with r_j=7:',int(np.argmax(rj>6)))
# (N3)
worst=0
for jj in list(range(1,3000))+[4094,4095,4096,10000,65535,65536,100000,262143,262144,299999]:
    th=1/(4*lam[jj]); thr=(1-th)*s[jj]
    # smallest j' with s_{j'+1} > thr
    jp=int(np.searchsorted(s,thr,side='right'))-1
    assert s[jp+1]>thr and (jp==0 or s[jp]<=thr)
    worst=max(worst,rho[jp]/rho[jj])
print('(N3) max rho_j\'/rho_j =',worst,'(<=2)')
# moments (exact), blocks 4094, 4095, 4096 and 0,1
def tau(a): return -1 if bin(a).count('1')%2 else 1
def sj(k):
    q=0
    for i in range(k): q+=2*2**(r(i)+1)+1
    return q
for k in (0,1,4094,4095,4096):
    b=2**(r(k)+1); s0=sj(k)
    D={2*(s0+a)+1:2*tau(a) for a in range(b)}; Y={2*(s0+b+a)+1:2*tau(a) for a in range(b)}
    assert all(sum(v*n**e for n,v in D.items())==0 for e in range(r(k)+1))
    assert all(sum(v*n**e for n,v in Y.items())==0 for e in range(r(k)+1))
    assert sum(v*n**(r(k)+1) for n,v in D.items())!=0
    assert sum(v*v for v in D.values())==4*b
    assert not set(D)&set(Y) and 2*(s0+2*b)+1 not in set(D)|set(Y) and max(Y)<2*(s0+2*b)+1
print('(49.3) exact for the blocks 0, 1, 4094, 4095, 4096')
# bracket of 51.5 for kappa -> 0 (exact rational, blocks < 200; the rest is < 4^-190)
def N(k,off):
    b=2**(r(k)+1); s0=sj(k)+off*b
    return sum((2*(s0+a)+1)**2 for a in range(b))
Q=129**2*64
Theta=sum(Fr(1,4**k) for k in range(200))
S=sum(Fr(N(k,0),4**k) for k in range(200))
br=Fr(N(0,1)+N(1,1))/(4*(Theta+Fr(1,2)))-(1/Theta-1/(Theta+Fr(1,2)))*S
print('bracket/Q =',float(br/Q),'>= 2/3; Q =',Q)
# Xi_j <= rho_j: logarithms (base 2) with the lower bound N>=2 s_j+1; s_j for huge j from a formula
def s_big(j):   # sum of L_i for i<j
    q=129*min(j,4095); rr=6
    while 2**(2*rr)-1<j:
        lo=2**(2*rr)-1; hi=min(j,2**(2*rr+2)-1); q+=(hi-lo)*(2*2**(rr+1)+1); rr+=1
    return q
assert s_big(299999)==int(s[299999]) and s_big(4096)==sj(4096)
def logXi(j):
    l=math.log2(j+1); R=max(5,int(0.5*l+1e-12))+1; th=1/(4*l); Nn=2*s_big(j)+1
    return R*(R-1)/2+math.lgamma(R+1)/math.log(2)+R*math.log2(10/(th*Nn)), -l*l/8, 2*2**R/(th*Nn)
first=None
for e in np.arange(2,60,0.25):
    jj=int(2**e); a,b,q=logXi(jj)
    if a<=b and q<=0.4:
        if first is None: first=jj
    else: first=None
print('Xi_j<=rho_j and 2beta_j<=0.4 theta N hold (on the grid 2^2..2^60) from j =',first)
for e in (12,20,30,48,55): 
    a,b,q=logXi(2**e); print('  j=2^%d: log2 Xi=%.1f  log2 rho=%.1f  -lam^2/4=%.1f'%(e,a,b,-e*e/4))
