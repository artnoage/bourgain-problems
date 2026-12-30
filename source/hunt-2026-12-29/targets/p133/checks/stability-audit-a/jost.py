# Jost solutions of (E_k) by Frobenius series in x=(1-tanh 2y)/2  (radius of convergence 1, y=0 <-> x=1/2)
# d/dy = -4(1-x) theta, theta = x d/dx; w=4x(1-x)
import mpmath as mp
mp.mp.dps=40
def series(alpha,k,a0,b0,nmax=260):
    mu2=k*k+2
    a=[mp.mpc(0)]*(nmax+1); b=[mp.mpc(0)]*(nmax+1)
    a[0]=mp.mpc(a0); b[0]=mp.mpc(b0)
    for n in range(1,nmax+1):
        be=alpha+n; b1=be-1; b2=be-2
        ra=(2*b1*b1+b1)*16*a[n-1]-4*(9*a[n-1]+6*b[n-1])
        rb=(2*b1*b1+b1)*16*b[n-1]-4*(6*a[n-1]+9*b[n-1])
        if n>=2:
            ra+=-16*(b2*b2+b2)*a[n-2]+4*(9*a[n-2]+6*b[n-2])
            rb+=-16*(b2*b2+b2)*b[n-2]+4*(6*a[n-2]+9*b[n-2])
        a[n]=ra/(16*be*be+k*k); b[n]=rb/(16*be*be-mu2)
    return a,b
def evalat(alpha,a,b,y):
    y=mp.mpf(y); x=(1-mp.tanh(2*y))/2
    # e^{-4 alpha y}: x^alpha with x/(1-x)=e^{-4y}; the prefactor used is x^alpha
    pa=mp.mpc(0); pb=mp.mpc(0); da=mp.mpc(0); db=mp.mpc(0)
    xn=mp.mpf(1)
    for n in range(len(a)):
        pa+=a[n]*xn; pb+=b[n]*xn
        da+=(alpha+n)*a[n]*xn; db+=(alpha+n)*b[n]*xn
        xn*=x
    pre=mp.e**(alpha*mp.log(x)); fac=-4*(1-x)
    return pre*pa,pre*pb,pre*fac*da,pre*fac*db
def jost(k):
    k=mp.mpf(k); mu=mp.sqrt(k*k+2)
    al1=mp.mpc(0,-k/4); al3=mu/4
    s1=series(al1,k,1,0); s3=series(al3,k,0,1)
    return (al1,)+s1,(al3,)+s3
def Deltas(k):
    s1,s3=jost(k)
    f1=evalat(*s1,0); f3=evalat(*s3,0)
    Dm=f1[0]*f3[1]-f1[1]*f3[0]
    Dp=f1[2]*f3[3]-f1[3]*f3[2]
    return Dp,Dm,f1,f3
if __name__=='__main__':
    # check ODE by numerical differentiation at y=0.7, k=1.3
    k=mp.mpf('1.3'); s1,s3=jost(k)
    y0=mp.mpf('0.7'); h=mp.mpf('1e-12')
    for s in (s1,s3):
        F=lambda y: evalat(*s,y)
        f=F(y0); fp=F(y0+h); fm=F(y0-h)
        w=1/mp.cosh(2*y0)**2
        r1=(fp[2]-fm[2])/(2*h)+k*k*f[0]+9*w*f[0]+6*w*f[1]
        r2=(fp[3]-fm[3])/(2*h)-(k*k+2)*f[1]+6*w*f[0]+9*w*f[1]
        r3=(fp[0]-fm[0])/(2*h)-f[2]
        print('ODE residuals',mp.nstr(abs(r1),5),mp.nstr(abs(r2),5),mp.nstr(abs(r3),5))
    # Delta and phases
    import math
    prev=[0.0,0.0]; ds=[]
    ks=[mp.mpf(i)/50 for i in range(0,1501)]
    out=[]
    minp=1e99;minm=1e99
    for i,k in enumerate(ks):
        Dp,Dm,_,_=Deltas(k)
        ph=[-float(mp.arg(Dp)),-float(mp.arg(Dm))]
        # delta = -arg Delta mod pi
        if i==0:
            cur=[0.0,0.0]
        else:
            cur=[]
            for j in range(2):
                d=ph[j]
                d+=math.pi*round((prev[j]-d)/math.pi)
                cur.append(d)
        prev=cur
        rp=float(abs(Dp)/(1+k*k)); rm=float(abs(Dm))
        minp=min(minp,rp);minm=min(minm,rm)
        out.append((float(k),cur[0],cur[1],rp,rm))
        if i%50==0 and (i<=500 or i%250==0): print('k=%.2f delta+ /pi=%.6f delta-/pi=%.6f |D+|/(1+k^2)=%.5f |D-|=%.5f'%(float(k),cur[0]/math.pi,cur[1]/math.pi,rp,rm))
    print('min |D+|/<k>^2',minp,' min |D-|',minm)
    import json; json.dump(out,open('code/phases.json','w'))
