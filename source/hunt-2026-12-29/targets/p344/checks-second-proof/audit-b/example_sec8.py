# The example of Section 8 (all caps, equal coefficients, all waves focused at one point) inserted in every inequality of Section 7.
# Exact rational arithmetic with exponents (base alpha), errors epsilon', c_0, 1/log alpha dropped.
from fractions import Fraction as F
allok=True
def chk(name,ok):
    global allok
    if not ok: allok=False; print('   FAILS:',name)
for n in range(3,9):
    qc=F(n-1,n-2)
    for frac in (F(1,10),F(1,2),F(9,10),F(99,100),F(1),F(11,10)):
        q=1+frac*(qc-1); p=2*q
        eta=F(1,1000000); c3=eta; c9=eta**2
        q1=(q+qc)/2 if q<qc else q+F(1,1000); w=q1/(n-1)
        sinv=F(2,n-1)                 # s^-1 = alpha^{2/(n-1)}
        E=(n+1)*sinv                  # energy s^{-(n+1)}
        T=2*c3/(n-1); r=-T/2
        x=c3; X=n*x; c=F(n,2)*T; d=(n-1)*c-X; M=-r     # mass of a slab of width r is ~ r
        valid = q<qc
        # stopping time: P_t|F|^2(x_lambda) = alpha^2 t^{-(n-1)/2}
        chk('stopping (7.5)',2-F(n-1,2)*T==2-c3)
        chk('(7.7) not used',c<(q+1)*c3)
        chk('7.3(a)',d>=0); chk('7.3(b)',x<=4*n*n*c3); chk('7.3(c) sharp form',d>=c3-x); chk('7.3(c)',max(X,d)>=c3/2)
        chk('7.4',x<=(n-1)*M); chk('(7.12)',n*(n-1)*M>=X-(n-2)*d)
        # far indices: if C_k is a fixed small constant, e_k and B e_l (l != k) are independent (Lemma 7.5), so slabs of
        # direction D near e_l still have mass ~ r and all numbers are the same; Lemma 7.6 holds with equality
        chk('7.6 (far index of fixed size), equality',x==(n-1)*M+d)
        Xl=(n-1)*x
        s713=(q-1)*(n-1)*M>=q*Xl-(n-1)*c+(n-1)*c9
        chk('(7.13) iff q below critical (up to c_9)', s713==(q*(n-2)<=(n-1)-(n-1)*c9/c3))
        if not valid: continue
        th=2*q1-w*Xl; k0=1-q/q1
        # Lemma 7.8 on the axis (t,0), t=alpha^tau
        for j in range(0,401):
            tau=2*sinv*F(j,400)
            y=F(n-1,2)*tau; Y=(n-1)*y; z=2*q1-w*Y
            phi=min(z,k0*th+(q/q1)*z)
            chk('7.8 at t',phi+q*y-(q-1)*M<=2*q1-w*Xl+c-c9)
        # Lemma 7.9: int Phi(t) dy for t in [T,s^-2]:  alpha^{2q1} t^{n/2-q1(n-1)/2}
        rhs=th-p+c-c9+E
        for tau in (T,2*sinv): chk('7.9',2*q1+tau*(F(n,2)-q1*F(n-1,2))<=rhs)
        # Proposition 7.7 and Theorem 7.1
        chk('7.7',F(n,2)*T<=-p+c-F(3,4)*c9+E)
        chk('Theorem 7.1',0<=-p-eta**7+E)
        # Lemma 7.10: the two brackets
        chk('7.10',((n-1)-q*(n-2))*X+(n-(q-1)*(n-2))*d>0)
print('all inequalities of Section 7 true for the example:',allok)
