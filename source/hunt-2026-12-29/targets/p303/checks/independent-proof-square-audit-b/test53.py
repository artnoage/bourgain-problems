"""(5.3): phi_{ml}(theta) by direct integration (path below the zero near 1, finite part tails by the binomial series at infinity)
against the Beta function series; and the reduction identities used in the second derivation:
phi_20 = th phi_00, phi_30 = (9/5) th phi_10 + (2/5) phi_00, phi_01 = (3/5) phi_00 + (6/5) th phi_10."""
import mpmath as mp, random
mp.mp.dps=40
from test52_t0 import phi_k
mp.mp.dps=40
random.seed(3)
def series(m,l,th,N=150): return mp.fsum(phi_k(m,l,k)*th**k for k in range(N))
def direct(m,l,th,R=mp.mpf(3)):
    b=mp.mpf(l)-mp.mpf(1)/2
    # continuous branch along the path -R -> 0 -> lower arc -> R, arg in (0,pi) at theta=0
    f=lambda X:1-X**3+3*th*X
    zs=mp.polyroots([-1,0,3*th,1],maxsteps=200,extraprec=100)
    # f = prod (z_j - X) * 1  since leading coefficient -1: -(X-z1)(X-z2)(X-z3)=(z1-X)(z2-X)(z3-X)
    z1=min(zs,key=lambda z:abs(z-1)); oth=[z for z in zs if z is not z1]
    def F(X):
        # near-1 zero: X passes below: z1-X has arg from 0 to +pi ; others: principal branch of (z-X)/z continuous on the path
        a=z1-X; la=mp.log(a) if mp.im(a)>=0 or mp.re(a)>0 else mp.log(a)+2j*mp.pi
        lb=sum(mp.log(1-X/z) for z in oth)
        c=mp.log(oth[0]*oth[1]*z1)-mp.log(z1)     # product of the zeros is 1
        return X**m*mp.exp(b*(la+lb+c))
    path=[-R,-1,0,mp.mpc('0.6','-0.5'),mp.mpc('1.4','-0.5'),2,R]
    I=mp.quad(F,path)
    # tails: (-X^3)^b (1-3 th X^-2 - X^-3)^b
    tail=mp.mpc(0)
    for k in range(120):
        for j in range(k+1):
            c=mp.binomial(b,k)*(-1)**k*mp.binomial(k,j)*(3*th)**(k-j)     # X^{-2(k-j)-3j}
            p=-2*(k-j)-3*j; al=m+3*b+p
            tail+=c*mp.expj(mp.pi*b)*(-R**(al+1)/(al+1))                      # X>R
            tail+=c*(-1)**(m+p)*(-R**(al+1)/(al+1))                            # X<-R, |X|
    return I+tail
worst=0
for m in range(5):
    for l in range(3):
        th=mp.mpc(random.uniform(-.25,.25),random.uniform(-.25,.25))
        a,b_=series(m,l,th),direct(m,l,th); worst=max(worst,abs(a-b_)/(1+abs(a)))
print("max rel. deviation (5.3) vs direct:",mp.nstr(worst,4))
th=mp.mpc('0.21','-0.13'); p=lambda m,l:series(m,l,th)
print("identities:",[mp.nstr(abs(x),4) for x in (p(2,0)-th*p(0,0),p(3,0)-(mp.mpf(9)/5*th*p(1,0)+mp.mpf(2)/5*p(0,0)),p(0,1)-(mp.mpf(3)/5*p(0,0)+mp.mpf(6)/5*th*p(1,0)))])
