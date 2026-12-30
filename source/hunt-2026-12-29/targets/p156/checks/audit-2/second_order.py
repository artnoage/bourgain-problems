# Test of (7.4)-(7.6): exact zeros of det(H_Lambda'(x,y)-lambda e) against the second order formula
from mpmath import mp, mpf, mpc, cos, sin, pi, findroot, sqrt, fabs
import mpmath as mpm
mp.dps=60
om=(sqrt(5)-1)/2
def det(v,lam,e,x,y,L0,L1,skip=None):
    # tridiagonal determinant on [L0,L1]
    a,b=mpf(1),mpf(0)
    for k in range(L0,L1+1):
        xk=x+k*y+mpf(k*(k-1))/2*om
        d=lam*(v(xk)-e)
        a,b=d*a-b,a
    return a
def R(v,zeta,Y,chi):
    r=0
    if chi[0]: r+=1/(v(zeta+Y)-v(zeta))
    if chi[1]: r+=1/(v(zeta-Y+om)-v(zeta))
    return r
def test(name,v,dv,ddv,zeta,y,k,L0,L1,critical=False):
    e=v(zeta)
    print("==",name,"e=",mpm.nstr(e,8),"site k=",k,"block",(L0,L1))
    for lam in [mpf(50),mpf(200),mpf(800),mpf(3200)]:
        Y=y+k*om
        chi=(k+1<=L1,k-1>=L0)
        r=R(v,zeta,Y,chi)
        # starting guess for X
        if not critical:
            X0=zeta+r/lam**2/dv(zeta)
            starts=[X0]
        else:
            s=mpm.sqrt(2*r/ddv(zeta))/lam
            starts=[zeta+s,zeta-s]
        for X0 in starts:
            f=lambda X: det(v,lam,e,X-k*y-mpf(k*(k-1))/2*om,y,L0,L1)/lam**(L1-L0)
            try:
                X=findroot(f,(X0,X0+mpf(10)**(-12)*(1+1j) if critical else X0+mpf(10)**(-12)),tol=mpf(10)**(-80),maxsteps=200,verify=False)
            except Exception as ex:
                print("fail",ex); continue
            err=lam**2*(v(X)-e)-r
            print(" lam=",mpm.nstr(lam,5)," R=",mpm.nstr(r,10)," |X-zeta|=",mpm.nstr(fabs(X-zeta),4)," |lam^2(v(X)-e)-R|=",mpm.nstr(fabs(err),4), " times lam^2:",mpm.nstr(fabs(err)*lam**2,4)," times lam:",mpm.nstr(fabs(err)*lam,4))
v1=lambda x: cos(2*pi*x); d1=lambda x:-2*pi*sin(2*pi*x); dd1=lambda x:-4*pi**2*cos(2*pi*x)
v2=lambda x: cos(2*pi*x)+mpf(3)/10*sin(4*pi*x)+mpf(1)/5*cos(6*pi*x)
d2=lambda x: -2*pi*sin(2*pi*x)+mpf(3)/10*4*pi*cos(4*pi*x)-mpf(1)/5*6*pi*sin(6*pi*x)
dd2=lambda x: -4*pi**2*cos(2*pi*x)-mpf(3)/10*16*pi**2*sin(4*pi*x)-mpf(1)/5*36*pi**2*cos(6*pi*x)
y=mpf('0.137')
test("cos regular interior",v1,d1,dd1,mpf('0.171'),y,3,0,7)
test("cos regular left end",v1,d1,dd1,mpf('0.171'),y,0,0,7)
test("cos regular right end",v1,d1,dd1,mpf('0.171'),y,7,0,7)
test("cos critical value e=1",v1,d1,dd1,mpf(0),y,3,0,7,critical=True)
test("trig poly regular",v2,d2,dd2,mpf('0.33'),y,4,0,8)
xc=findroot(d2,mpf('0.05')); print("crit pt",mpm.nstr(xc,10),"v''=",mpm.nstr(dd2(xc),6))
test("trig poly critical",v2,d2,dd2,xc,y,4,0,8,critical=True)
# complex root: e slightly above the maximum of cos -> zeta imaginary
zi=mpc(0,mpf('0.01'))
test("cos complex root, e>1",v1,d1,dd1,zi,y,3,0,7)
