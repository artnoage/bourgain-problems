# (7.4)-(7.6) at a triple root (M>=3): v = sin(2 pi x)^3, e=0, zeta=0; and at a double root of a potential with period 1/2 and critical value
exec(open('second_order.py').read().split('def test(')[0])
import mpmath as mpm
def run(name,v,zeta,m,lead,y,k,L0,L1):
    e=v(zeta); print("==",name,"multiplicity",m)
    for lam in [mpf(100),mpf(1000),mpf(10000),mpf(100000)]:
        Y=y+k*om; chi=(k+1<=L1,k-1>=L0); r=R(v,zeta,Y,chi)
        out=[]
        for t in range(m):
            X0=zeta+(mpm.mpc(r)/lam**2/lead)**(mpf(1)/m)*mpm.expjpi(mpf(2*t)/m)
            f=lambda X: det(v,lam,e,X-k*y-mpf(k*(k-1))/2*om,y,L0,L1)/lam**(L1-L0)
            X=findroot(f,(X0,X0*(1+mpf(10)**-6)+mpf(10)**-14),tol=mpf(10)**(-60),maxsteps=300,verify=False)
            out.append(fabs(lam**2*(v(X)-e)-r))
        print(" lam=",mpm.nstr(lam,6),"R=",mpm.nstr(r,8),"errors",[mpm.nstr(o,4) for o in out],"max err*lam^(2/m)=",mpm.nstr(max(out)*lam**(mpf(2)/m),5))
run("sin^3, e=0",lambda x: sin(2*pi*x)**3,mpf(0),3,(2*pi)**3,mpf('0.437'),3,0,7)
run("sin^3, e=0, left end",lambda x: sin(2*pi*x)**3,mpf(0),3,(2*pi)**3,mpf('0.437'),0,0,7)
run("cos(4 pi x), e=1",lambda x: cos(4*pi*x),mpf(0),2,-(4*pi)**2/2,mpf('0.183'),3,0,7)
