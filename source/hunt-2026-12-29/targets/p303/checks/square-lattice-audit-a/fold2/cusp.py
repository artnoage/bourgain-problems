"""cusp integrals J_j(sigma,delta)=int y^j (sigma+delta y-y^3+i0)^(-1/2) dy, j=0,1, by own formulas:
 for sigma>0: J_j = sigma^((2j-1)/6) j_j(x), x=delta sigma^(-2/3); j_j is a combination of two 2F1 in u=4x^3/27."""
import mpmath as mp
def ct(p,q):
    a=mp.mpf(p+1)/3; q=mp.mpf(q)
    return ((-1)**p*mp.beta(a,q-a)+mp.beta(a,1-q)+mp.expjpi(-q)*mp.beta(q-a,1-q))/3
def coeff(j,k): return mp.binomial(mp.mpf(-1)/2,k)*ct(j+k,mp.mpf(1)/2+k)
def jser(j,x,K=400):
    s=mp.mpf(0); m=1
    for k in range(K):
        t=coeff(j,k)*x**k; s+=t; m=max(m*(k%3!=0),abs(t))
        if k%3==2 and k>5 and m<mp.eps*abs(s)*1e-3: break
    return s
class F:
    """2F1(a,b;a+b;u) for real u, u-i0 if u>1, given also d=1-u"""
    def __init__(s,a,b): s.a=mp.mpf(a); s.b=mp.mpf(b); s.g=-mp.gamma(s.a+s.b)/(mp.gamma(s.a)*mp.gamma(s.b)); s.c=[]
    def __call__(s,u,d):
        if abs(d)<0.5:
            L=mp.log(d) if d>0 else mp.log(-d)+1j*mp.pi
            t=mp.mpf(1); S=mp.mpf(0); n=0
            while True:
                if len(s.c)<=n: s.c.append(-2*mp.psi(0,n+1)+mp.psi(0,s.a+n)+mp.psi(0,s.b+n))
                S+=t*(L+s.c[n])
                if abs(t)*(abs(L)+10)<mp.eps*1e-2: break
                t*=(s.a+n)*(s.b+n)/mp.mpf(n+1)**2*d; n+=1
            return s.g*S
        if u>1: return mp.hyp2f1(s.a,s.b,s.a+s.b,mp.mpc(u,-mp.mpf(10)**(-mp.mp.dps*3)))
        return mp.hyp2f1(s.a,s.b,s.a+s.b,u)
class Cusp:
    def __init__(s):
        q=lambda n: mp.mpf(n)/12
        s.f=[F(q(1),q(7)),F(q(5),q(11)),F(q(-1),q(5)),F(q(7),q(13))]
        s.c={(j,k):coeff(j,k) for j in (0,1) for k in (0,1,2,3)}
    # j_0 = c00 F(1/12,7/12;2/3;u) + c01 x F(5/12,11/12;4/3;u)
    def j0(s,x,u,d): return s.c[0,0]*s.f[0](u,d)+s.c[0,1]*x*s.f[1](u,d)
    # j_1 = c10 F(-1/12,5/12;1/3;u) + c12 x^2 F(7/12,13/12;5/3;u)
    def j1(s,x,u,d): return s.c[1,0]*s.f[2](u,d)+s.c[1,2]*x**2*s.f[3](u,d)
if __name__=="__main__":
    mp.mp.dps=30
    # check series coefficients against direct quadrature with a contour below the cut structure: y -> real line, sigma complex
    def direct(j,sig,de):
        # finite part for j=1 : subtract nothing (y^{1-3/2} integrable? no: y^{-1/2}); rotate the ends: y=t*exp(-i a sgn) convergent as finite part
        f=lambda y: y**j*mp.sqrt(1/(sig+de*y-y**3))
        g=lambda t: f(t)
        return mp.quad(g,[-mp.inf,-2,0,1,2,mp.inf])
    sig=mp.mpc(1,0.4); de=mp.mpf('0.7'); x=de*sig**(-mp.mpf(2)/3)
    print("J0 direct",direct(0,sig,de)," series",sig**(-mp.mpf(1)/6)*jser(0,x))
    # J1 by d/d(delta) J0 = -1/2 int y P^{-3/2}; use instead: d/dsigma: check through derivative relation dJ1/dsigma = d/d(delta) J0
    h=mp.mpf(10)**(-8); J1=lambda s,d: s**(mp.mpf(1)/6)*jser(1,d*s**(-mp.mpf(2)/3)); J0=lambda s,d: s**(-mp.mpf(1)/6)*jser(0,d*s**(-mp.mpf(2)/3))
    print("dJ1/dsigma - dJ0/ddelta =",(J1(sig+h,de)-J1(sig-h,de))/(2*h)-(J0(sig,de+h)-J0(sig,de-h))/(2*h))
    x=mp.mpf('0.9'); u=4*x**3/27; C=Cusp(); print("2F1 form of j_0:",C.j0(x,u,1-u)-jser(0,x),C.j1(x,u,1-u)-jser(1,x))
    # hypergeometric form of j_1: ratios
    for r in (0,1,2): print("j=1 r=",r,[mp.nstr(coeff(1,r+3*(n+1))/coeff(1,r+3*n)*27/4 if coeff(1,r+3*n)!=0 else 0,12) for n in range(3)], mp.nstr(coeff(1,r),8))
