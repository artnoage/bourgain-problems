"""Second reading of version 2: constants and inequalities of 3.1 to 3.4, the example for Z, the second example after Theorem 3."""
import random, math
from mpmath import mp, mpf, log, exp, e, floor, ceil, sqrt
mp.dps=40
random.seed(1)
# 3.1: block sizes, number of sets J, product of the three factors
bad=0
for _ in range(20000):
    N=random.randint(1,5000); l=random.randint(1,N)
    if not (N//l>=N/(2*l) and -(-N//l)<=2*N/l): bad+=1
for _ in range(20000):
    l=random.randint(1,400); s=random.uniform(1e-3,1); m=math.ceil(s*l/4)
    if not (1<=m<=l and math.lgamma(l+1)-math.lgamma(m+1)-math.lgamma(l-m+1)<=m*math.log(4*math.e/s)+1e-9): bad+=1
print('3.1 block sizes, m, binomial: violations',bad)
bad=0
for _ in range(20000):
    lam=random.uniform(1e-3,60); s=random.uniform(math.exp(-lam/6),1); l=random.randint(1,1000); m=math.ceil(s*l/4)
    if not (m*(lam-3*math.log(1/s))>=m*lam/2-1e-9 and m*lam/2>=s*l*lam/8-1e-9): bad+=1
print('3.1 exponents: violations',bad)
# 3.2: numbers
print('6/(16e) =',mp.nstr(6/(16*e),8),'<= 1/7 =',mp.nstr(mpf(1)/7,8))
L0=log(1000); print('L e^{L/2} at L=log 1000:',mp.nstr(L0*exp(L0/2),8),'>= 48e =',mp.nstr(48*e,8))
print('second term / k <=',mp.nstr(mpf(27*4)/384**2/e,6),'<= 1/100;  sum of the coefficients',mp.nstr(mpf(1)/7+mpf(1)/100+mpf(1)/10,6))
# 3.2: full chain with random parameters (C_1=31)
C1=mpf(31); bad=0; cnt=0; worst=0
for _ in range(4000):
    eta=mpf(10)**random.uniform(-3,0); kap=sqrt(eta/(384*C1)); delta=mpf(10)**random.uniform(-6,-0.001); Phi=random.choice([0,1,10,10**4,10**9])
    rhs=log(2)+C1*log(2/(kap*delta))
    K=max(mpf(1000),6*mpf(Phi),225*kap**2/delta**2)
    while eta*K/(40*log(K))<rhs: K*=mpf('1.05')
    K*=mpf(10)**random.choice([0,0,random.uniform(0,6)])
    d=K*mpf(10)**random.choice([0,random.uniform(0,30)])
    A=K*d*(d/K)**random.choice([0,1,random.random()])       # K d <= |A| <= d^2
    L=log(A/d); N=A*random.choice([mpf(1)/3,mpf(1)/2,mpf(1)]); d1=3*d; K1=N/d1
    k=floor(eta*d/(2*L)); lam=log(N/(32*e*k)); tau=C1*kap**2/K1
    ok=[log(K)<=L*(1+mpf(10)**-30), L<=log(d)*(1+mpf(10)**-30), K1>=25*kap**2/delta**2*(1-mpf(10)**-30), k>=1, k>=eta*d/(4*L), k>=eta*K/(4*log(K))*(1-mpf(10)**-30),
        lam>=L/2, k<=N, abs(tau*N-eta*d/128)<=mpf(10)**-25*eta*d, tau*N<=k*lam/16*(1+mpf(10)**-30)]
    t1=log(2)+tau*N*exp(-lam/6); t2=C1*kap**4*d1/K1; t3=max(mpf(0),log(N/d1**2)); t4=C1*log(2/(kap*delta))
    ok+=[t1<=log(2)+k/7, t2<=k/100, t3==0, log(2)+t4<=k/10*(1+mpf(10)**-30), t1+t2+t3+t4<k]
    worst=max(worst,(t1+t2+t3+t4)/k); cnt+=1
    if not all(ok): bad+=1; print('violation',eta,delta,Phi,[bool(x) for x in ok])
print('3.2 full chain:',cnt,'parameter sets, violations',bad,', largest (right side of (1.1))/k =',mp.nstr(worst,5))
# 3.3
bad=0; cnt=0
for _ in range(20000):
    ln=mpf(10)**random.uniform(math.log10(12.2),6)                       # log n
    lM=mpf(random.uniform(10,1))if False else mpf(10)+(ln-10)*mpf(random.random())**3
    if lM>ln: continue
    M=exp(lM); l=ceil(4*ln/lM); A2=M*ln/2; cnt+=1
    if not (l<=5*ln/lM and l<=ln/2 and A2/l>=M and l*log(A2/l)>=4*ln and log(2*l+1)+ln<4*ln): bad+=1
print('3.3 chain:',cnt,'cases, violations',bad,'; M<=n for n>=8: 2/log 8 =',mp.nstr(2/log(8),5))
# 3.4
C2=40
for al in (1,.5,.1):
    eta=al/(16*C2); K=mpf(100)
    while 4*e*K*log(K/2)/eta>K**2/4: K*=mpf('1.1')
    print('3.4 alpha',al,'eta',eta,': (4eK log(K/2)/eta) <= (K/2)^2 from K about',mp.nstr(K,4),'; 2 eta d <= (alpha/8) log(n+1):',2*eta*C2<=al/8+1e-15)
# example for Z
bad=0
for _ in range(20000):
    n=random.randint(2,10**6); K=random.uniform(4*C2,1e6); eta=random.uniform(1e-3,1); d=C2*math.log(n+1); A=K*d*random.uniform(1,1e4); M=A/math.log(n)
    if not (M>=4*C2**2 and A/d>=M/(2*C2)*(1-1e-12) and M/(2*C2)>=math.sqrt(M)*(1-1e-12) and eta/(4*C2)*d/math.log(A/d)<=eta*math.log(n)/math.log(M)*(1+1e-12)): bad+=1
print('example for Z: violations',bad)
# second example after Theorem 3
print('second example: j, P_{N_j}/log N_j (exact), bound j/2, P_n/log n at n=sqrt(N_{j+1}), bound')
N=lambda j: 0 if j==0 else 2**(2**(j*j))
lN=lambda j: mpf(2)**(j*j)*log(2)
def P(j,x):   # sum over blocks 1..j plus part of block j+1 up to x (integer x, N_j<=x<=N_{j+1})
    s=sum((1-mpf(N(i-1))/N(i))*i*lN(i) for i in range(1,j+1))
    return s+(mpf(x-N(j))/N(j+1))*(j+1)*lN(j+1)
for j in range(1,4):
    n=2**(2**((j+1)**2-1)); assert n*n==N(j+1) and n==N(j)**(4**j)
    ln=lN(j+1)/2
    print(j, mp.nstr(P(j-1,N(j))/lN(j) if j>1 else P(0,N(1))/lN(1),6), j/2, mp.nstr(P(j,n)/ln,6), mp.nstr(2*j*mpf(4)**-j+2*(j+1)/mpf(n),6))
p=lambda j: j*lN(j)/N(j)
print('p nonincreasing:',all(p(j+1)<=p(j) for j in range(1,4)),' p_1 =',mp.nstr(p(1),5),'<= 1;  sum_{i<=j} i log N_i <= 2 j log N_j:',all(sum(i*lN(i) for i in range(1,j+1))<=2*j*lN(j) for j in range(1,30)),'; N_{j-1}/N_j<=1/2:',all(2*N(j-1)<=N(j) for j in range(1,5)))
