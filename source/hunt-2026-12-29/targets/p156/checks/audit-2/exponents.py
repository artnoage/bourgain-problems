from math import comb, isqrt, ceil, log
from fractions import Fraction as Fr
# 8.3: check for all d1>=100 and kappa = 6/sqrt(d1) (worst case): kappa*e2(n1) >= sum w + 1
def e2(n0):
    # sum of degrees of first n0 monomials in 2 variables
    K=0; s=0; cnt=0
    # largest K with K(K+1)/2<=n0
    K=(isqrt(8*n0+1)-1)//2
    s=(K-1)*K*(K+1)//3
    s+=(n0-K*(K+1)//2)*K
    return s
worst=None
for d1 in list(range(100,3000))+[36*320**2, 36*640**2, 10**7,10**8]:
    n1=comb(d1+3,3); sw=4*comb(d1+3,4)
    E2=e2(n1)
    # claims of the text
    assert E2 >= Fr(6,100)*Fr(isqrt(d1**9)) , d1   # 0.06 d1^{9/2}
    assert sw <= Fr(19,100)*d1**4
    kap2=Fr(36,d1)  # kappa^2 >= 36/d1
    # kappa*E2>=0.36 d1^4  <=> kappa^2 E2^2 >= (0.36 d1^4)^2
    assert kap2*E2**2 >= (Fr(36,100)*d1**4)**2, d1
    assert Fr(36,100)*d1**4>=sw+1
    # brute force for sums
    if d1<=130:
        s=sum((a+b+2*c) for a in range(d1+1) for b in range(d1+1-a) for c in range(d1+1-a-b))
        assert s==sw
print("8.3 exponents ok")
# 8.5
for d1 in list(range(1,2000)):
    n2=comb(d1+2,2)
    assert n2==comb(d1+3,3)-comb(d1+2,3)
    assert Fr(n2-1,2)>=Fr(d1*d1+3*d1,4)
print("8.5 dims ok; kappa(n2-1)/2 >= kappa d1^2/4 = (kappa d1) d1/4 >= 9 d1 when kappa d1>=36")
# 7.6 dimension count
bad=0
for d in range(1,60):
    for M in range(1,6):
        J=3*M; d3=d*(J+1); K3=d3*(1+J)
        for dh in range(1,d+1):
            dim=comb(K3+2,2)-comb(K3-dh+2,2)
            assert dim<=dh*(K3+1)<=d3*d3+d<(d3+1)**2
print("7.6 dims ok")
# parameters
for eps in [Fr(1,2),Fr(2,5),Fr(1,4),Fr(1,10),Fr(1,100)]:
    ep=min(eps/10,Fr(1,40)); beta=1-4*ep; sigma=1-7*ep; kap=ep/8
    print("eps",eps,"eps'",ep,"beta",float(beta),"sigma",float(sigma),"1-eps",float(1-eps),"sigma>1-eps",sigma>1-eps,"d1",ceil(36/kap**2),"6*sigma",float(6*sigma),"6*beta",float(6*beta),"4kappa<=eps'",4*kap<=ep)
