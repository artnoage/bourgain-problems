# exact rational checks of (1.1), (13.1), 12.1 and of the sharp (focusing) example
from fractions import Fraction as F
q={}
for n in range(3,401):
    q[n]=F(n+1,n-1) if n<=6 else (2*q[n-1]+F(n,n-1))/3
print("q(7),q(8),2q:",q[7],q[8],float(2*q[7]),float(2*q[8]))
for m in range(4,401):
    assert q[m]>F(m-1,m-2)
    assert q[m]<q[m-1]
    if m>=7: assert q[m]<F(m+1,m-1)
    assert q[m-1]>F(m,m-1)
# limit of 5*gamma = kappa + n*a - q_*   with q'->q(n-1), a->1/(n-1): linear in q_*; zero at q_*=q(n)
for n in range(4,401):
    qp=q[n-1]; kp=max(qp-1,F(1,2))
    # kappa=(qp-qs)/kp ; root of kappa + n/(n-1) - qs = 0
    root=(qp/kp+F(n,n-1))/(1+1/kp)
    assert root==q[n],(n,root,q[n])
print("root of the final condition equals q(n) for 4<=n<=400: OK")
# with kappa'=q'-1 for all n (hypothetical, 13.2): root for q(n-1)=n/(n-2)
for n in range(4,401):
    qp=F(n,n-2); kp=qp-1
    root=(qp/kp+F(n,n-1))/(1+1/kp)
    assert root==F(n+1,n-1)
print("hypothetical kappa'=q'-1: root is the critical exponent for all n: OK")
# range p in [2(n-1)/(n-2), 2q(n)) non-empty
for n in range(4,12): print(n, float(2*F(n-1,n-2)), float(2*q[n]), float(2*F(n+1,n-1)))
# focusing example: k(y)=d(J-y), e(y)=2^{dJ+2y}; sigma(y+)=y+-y ; needs kappa_true=1/d at q_*=(n+1)/(n-1)
for n in range(4,30):
    d=n-1; qc=F(n+1,n-1)
    # Prop 6.1 in the focusing example: log2 e(P)/sum e(Q) = -2*(b-y); right side: kp*(b-y) - (q'-1) d (b-y)
    for qp in [q[n-1], (q[n-1]+1)/2, F(101,100)]:
        kp=max(qp-1,F(1,2))
        assert -2 <= kp-(qp-1)*d, (n,qp)
print("Prop 6.1 consistent with the focusing example")
