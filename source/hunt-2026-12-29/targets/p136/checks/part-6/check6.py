#!/usr/bin/env python3
# Checks for Part 6 (NOTE-PART-6.md).  Not needed for the proof.
#  35.2: moments of q(t), supports, norms, identity (35.5)
#  36.3: the quartic normal form of KdV, coefficient -3 of I_k^2 and no mixed terms (exact, all modes <= 6)
#  36.7: moments of order 5, the numbers 439200, 219600, 106197.6..; Section 37: 1440, 696.3..; exponent of l
#  34.1: (D1), (D2), (D3) for m <= 12, coordinates (34.10)
import sys, random
from fractions import Fraction as Fr
from itertools import product
from mpmath import mp, mpf
mp.dps=40; random.seed(5)
A=[0,4,7,11]; B=[1,2,9,10]
def ok(name,cond):
    print(('ok   ' if cond else 'FAIL ')+name)
    if not cond: sys.exit(1)
def q(t): 
    d={t+a:1 for a in A}; d.update({t+b:-1 for b in B}); return d
D=lambda j:{n:2*x for n,x in q(24*j+1).items()}
Y=lambda j:{n:2*x for n,x in q(24*j+13).items()}
mom=lambda v,r:sum(n**r*x for n,x in v.items())
# 35.2
ok('(35.2), t<=200',all([mom(q(t),r) for r in range(6)]==[0,0,0,0,720,3600*t+19800] for t in range(201)))
ok('power sums for t=0',[(sum(a**r for a in A),sum(b**r for b in B)) for r in range(1,6)]==[(22,22),(186,186),(1738,1738),(17298,16578),(178882,159082)])
ok('supports',all(set(D(j))=={24*j+n for n in (1,2,3,5,8,10,11,12)} and set(Y(j))=={24*j+n for n in (13,14,15,17,20,22,23,24)} and 24*j+6 not in D(j) and 24*j+6 not in Y(j) for j in range(50)))
ok('|D_j|^2=|Y_j|^2=32',all(sum(x*x for x in V(j).values())==32 for V in (D,Y) for j in range(50)))
r=True
for _ in range(50):
    a,b=mpf(random.uniform(-9,9)),mpf(random.uniform(-9,9)); c=mp.cos
    r&=abs(c(a)+c(b)-c(a+b)/2-c(a-b)/2-1+(1-c(a))*(1-c(b)))<mpf(10)**-36
ok('identity (35.5)',r)
# 36.3 : average of -3/2 sum_{j!=0} sum_{l+n=-j, l'+n'=j} c_l c_n c_l' c_n'/(l' n')  over the flow, |c_k|^2 = 2 pi k I_k
M=6; R=[k for k in range(-M,M+1) if k]
co={}
for l,n,l1 in product(R,R,R):
    n1=-l-n-l1
    if n1==0 or abs(n1)>M or l+n==0: continue
    if l**3+n**3+l1**3+n1**3!=0: continue
    ks=sorted((l,n,l1,n1))
    assert ks[0]==-ks[3] and ks[1]==-ks[2]            # only |c_k|^2 |c_k'|^2
    key=tuple(sorted((abs(ks[0]),abs(ks[1]))))
    # c_l c_n c_l' c_n' = |c_a|^2|c_b|^2 = (2 pi)^2 a b I_a I_b ;  prefactor -3/(2 (2 pi)^2)
    co[key]=co.get(key,Fr(0))-Fr(3,2)*Fr(key[0]*key[1],l1*n1)
ok('36.3: coefficient of I_k^2 is -3, k<=%d'%M,all(co[(k,k)]==-3 for k in range(1,M+1)))
ok('36.3: no mixed terms I_k I_l',all(v==0 for k,v in co.items() if k[0]!=k[1]) and any(k[0]!=k[1] for k in co))
ok('k^3+l^3+n^3=3kln for k+l+n=0',all(k**3+l**3+(-k-l)**3==3*k*l*(-k-l) for k in R for l in R))
# 36.7
ok('fifth moments',all(mom(D(j),5)==172800*j+46800 and mom(Y(j),5)==172800*j+133200 for j in range(60)))
S1=172800*2+46800*2; S2=Fr(1,2)*(133200+172800+133200)
ok('439200 and 219600',S1==439200 and S2==219600)
v=(mpf(S1)+mpf(S2.numerator)/S2.denominator)/mp.sqrt(mpf(11)/6)-mpf(S1)/mp.sqrt(mpf(4)/3)
w=1440*(3/mp.sqrt(mpf(11)/6)-2/mp.sqrt(mpf(4)/3))
print('     limits:',mp.nstr(v,12),mp.nstr(w,9)); ok('106197.6.., 696.3..',106197.6<v<106197.7 and 696.3<w<696.4)
ok('Section 37: fourth moments 1440',all(mom(V(j),4)==1440 for V in (D,Y) for j in range(60)))
ok('exponent 30+199(4p+11)+200(2p+3)=1196p+2819',all(30+199*(4*p+11)+200*(2*p+3)==1196*p+2819 for p in range(9)))
# T ~ kappa^-1 l^30 Lambda^4 w^-1, Lambda=(kappa rho)^-40, w=eps kappa^38 rho^40
ok('powers of kappa and rho in T',(1+160+38,160+40)==(199,200))
# 34.1
r=True
for m in range(1,13):
    prev=None
    for i in range(2**(m-1)+1):
        x=Fr(i,2**m); th=[x]
        for j in range(m+1): th.append(min(th[-1],Fr(1,2**j)-th[-1]))
        r&=th[m+1]==0 and all(0<=th[j]<=Fr(1,2**j) for j in range(m+2))
        r&=all((th[j+1]-th[j])*(th[j+1]+th[j]-Fr(1,2**j))==0 for j in range(m+1))
        vec=[Fr(1,2**j) for j in range(m+1)]+th
        r&=all((2**m*z).denominator==1 for z in vec) and vec[0]==1
        r&=all(vec[j]-2*vec[j+1]==0 for j in range(m)) and 1<=sum(z*z for z in vec)<=Fr(23,12)
        if prev: r&=sum((a-b)**2 for a,b in zip(vec,prev))<=Fr(m+2,4**m)
        prev=vec
ok('(D1), (D2), (D3) for m<=12',r)
r=True
for m in range(1,9):
    d=[Fr(random.randint(-99,99),7) for _ in range(m+1)]; e=[d[j]-2*d[j+1] for j in range(m)]
    r&=all(d[j]==d[0]/2**j-sum(e[i]*Fr(2)**(i-j) for i in range(j)) for j in range(m+1))
ok('(34.10)',r)
print('all checks passed')
