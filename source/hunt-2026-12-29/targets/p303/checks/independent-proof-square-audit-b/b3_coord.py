"""Is B_3 independent of the choice of the coordinates (x,y) in 5.1?  The flow of V=2y d_x-(3x^2-3t) d_y preserves x^3-3tx+y^2.
At t=0 and time f:  x'=x+2fy-3f^2x^2+..., y'=y-3fx^2+...  so  u_1->u_1, w_1->w_1+2f u_1, u_2->u_2-3f w_1-3f^2 u_1.
Test for coin I (K from the fit) and for random data; also a control: a change of u_2 alone (not of this form)."""
import mpmath as mp, random
from b3 import *
mp.mp.dps=60
def test(name,K,u0,u1,u2,w1):
    N=Ncoef(K,u0,u1,u2,w1); B=Bk(N,3); n=mp.norm(B)
    for f in ('0.37','-1.3'):
        f=mp.mpf(f); Nf=Ncoef(K,u0,u1,u2-3*f*w1-3*f*f*u1,w1+2*f*u1)
        print(name,"f=",mp.nstr(f,3)," |B_3'-B_3|/|B_3| =",mp.nstr(mp.norm(Bk(Nf,3)-B)/n,4)," |B_2'| =",mp.nstr(mp.norm(Bk(Nf,2)),3))
    f=mp.mpf('0.37'); Nc=Ncoef(K,u0,u1,u2-3*f*w1,w1)
    print(name,"control, only u_2 changed by -3f w_1:  |B_3'-B_3|/|B_3| =",mp.nstr(mp.norm(Bk(Nc,3)-B)/n,4))
K,u0,u1,u2,w1=data(); test("coin I",K,u0,u1,u2,w1)
random.seed(11); r=lambda n,m: mp.matrix([[mp.mpc(random.gauss(0,1),random.gauss(0,1)) for _ in range(m)] for _ in range(n)])
A=r(4,4); H=(A+A.H)/2; D=r(4,4); test("random",D*D.H/4+mp.eye(4)/2+1j*H,*[r(4,1)/3 for _ in range(4)])
