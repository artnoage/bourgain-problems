# Direct iteration: phi(m) <= L(phi(Mm)), L(z) = D3 log(2+M z), phi(n) <= 3^n.  L^i(3^{M^i m}) -> z_*.
from mpmath import mp, mpf, log
mp.dps=30
def zstar(D3,M):
    z=mpf(10)**6
    for _ in range(2000): z=D3*log(2+M*z)
    return z
for D3,M in ((mpf(5),100),(mpf(1000),10**5),(mpf('0.5'),3)):
    zs=zstar(D3,M); out=[]
    for i in (2,3,4,6,10,20,60):
        lg=mpf(M)**i*log(3)            # log of 3^{M^i m}, m=1
        z=D3*(lg+log(M))               # L(3^{M^i}) up to o(1)
        for _ in range(i-1): z=D3*log(2+M*z)
        out.append((i, mp.nstr(z/zs,8)))
    print("D3=",D3,"M=",M,"z_*=",mp.nstr(zs,10),"L^i(3^{M^i})/z_*:",out)
cs=mp.e**-2/(3*mp.sqrt(2)); print("c_* =",mp.nstr(cs,8)," c_*^2 =",mp.nstr(cs**2,8)," 1/576 =",mp.nstr(mpf(1)/576,8)," 4-log4 =",mp.nstr(4-log(4),8)," 2sqrt2/3 =",mp.nstr(2*mp.sqrt(2)/3,8))
print("r=5000:",mp.nstr(mpf(7)/4999+mpf(5000)/4999**2,8),"< 1/512 =",mp.nstr(mpf(1)/512,8))
