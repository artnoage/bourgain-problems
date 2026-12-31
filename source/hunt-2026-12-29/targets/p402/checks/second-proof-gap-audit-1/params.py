# bookkeeping of the parameters: exact rational arithmetic, for many sample values of the unknown constants
# (eps_H, k_R, eps_R, k_C are not known explicitly; the inequalities must hold for ALL admissible values)
from fractions import Fraction as F
import math, random
random.seed(1)
bad=0; cnt=0
for t in range(200000):
    d0=F(random.randint(1,999),1000)
    kap1=d0/4; kap=d0/8
    epsH=F(random.randint(1,249),1000)*F(1,random.choice([1,10,1000]))        # in (0,1/4)
    epsast=epsH/2
    kR=random.randint(1,60); epsR=F(random.randint(1,999),1000)*F(1,random.choice([1,50,5000]))
    lam=epsR/(100*kR)
    n2=math.ceil(1/epsast); n1=n2+1; n0=3*n1-1
    lam1=lam/(2*n2+2)
    # Proposition 2.1 for (kappa,lambda')
    c2=F(1,2200); eps2=c2*min(epsH,lam1,kap); s=math.ceil(2/eps2); k=s+2
    # eps = min(eps2/(4(k+1)), kappa 2^(-s-5)) : 2^(-s-5) is astronomically small; use exact rational only for the first bound
    epsC_upper=eps2/(4*(k+1))
    epsC=epsC_upper*F(random.randint(1,1000),1000)
    kC=k
    m=kR+n0*kC+n1; M0=n0+3*m; na=M0+n0; nb=na+n2
    eps6=min(epsC/4,F(1,500)); eps7=min(epsC,F(3,100)*epsR)
    N=n2+F(95,100)                      # N=tau^{-N}
    ok=True
    ok&= (3*s+1)*epsC_upper<eps2 and (k+1)*epsC_upper<=eps2      # Step 1, Step 3
    ok&= s*eps2>=2                                               # flattening ends
    ok&= 7*eps2<kap/4                                            # Step 2
    ok&= N*epsast>=1                                             # (S2): N^{-eps*}<=tau
    ok&= lam/2>=N*lam1                                           # tau^{lam/2}<=N^{-lam'}
    ok&= n0>=n2+2 and n0-N>=1                                    # error N tau^{n0} <= tau
    ok&= na-N>=1                                                 # h^-1 tau^{2na}=N tau^{na}
    ok&= 2*n0>=N                                                 # sigma_min<=1/N
    ok&= 3*(n0-n1)+1>=n0                                         # |a_i|>=n0
    ok&= 2*eps6<epsC*N                                           # |eta|>=N^{1-eps_C}
    ok&= epsC*N>eps7*kap                                         # (S1) for large r
    ok&= F(95,100)-2*eps6-F(9,10)>F(4,100)                       # (b1): |eta'|>=tau^{-0.04}
    ok&= eps7<=F(4,100)*epsR and lam*kR==epsR/100                # classes
    ok&= nb-F(95,100)>=1
    bad+= (not ok); cnt+=1
print('samples',cnt,'violations',bad)
