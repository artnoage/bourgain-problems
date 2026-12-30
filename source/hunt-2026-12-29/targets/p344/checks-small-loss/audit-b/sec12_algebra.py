# exact check of the algebra in Section 12 and (13.1), rational arithmetic
from fractions import Fraction as F
def q(n):
    if 3<=n<=6: return F(n+1,n-1)
    return F(1,3)*(2*q(n-1)+F(n,n-1))
for n in range(4,41):
    qn, qm = q(n), q(n-1)
    pc = F(n+1,n-1)
    kp = max(qm-1, F(1,2))
    # 5 gamma(q_*) = (qm-q_*)/kp + n/(n-1) - q_*  is affine in q_*: zero at
    zero = (qm/kp + F(n,n-1))/(1/kp+1)
    ok = (zero==qn)
    ok13 = (qn>F(n-1,n-2)) and (qn<qm) and (n<=6 or qn<pc) and qn<=pc
    kappa_at = (qm-qn)/kp
    if n<=12 or not (ok and ok13):
        print(n, 'q(n)=',qn, float(2*qn), 'pc=',float(2*pc),'q(n-1)=',qm,"kappa'=",kp,'kappa at q(n)=',kappa_at,'n/(n-1)=',F(n,n-1),'zero ok',ok,'(13.1) etc ok',ok13, 'q-kappa==n/(n-1):', qn-kappa_at==F(n,n-1))
print('all n<=40 ok:', all(((q(n-1)/max(q(n-1)-1,F(1,2))+F(n,n-1))/(1/max(q(n-1)-1,F(1,2))+1))==q(n) for n in range(4,41)))
