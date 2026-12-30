from remarkA9_lib import *
def E1b(eps,N=110,Lh=14.):
    F=lambda t2: (lambda r: (r[0]-r[1]/t2**2, r))(G(eps,1+t2**-2,N=N,Lh=Lh))
    a=sqrt(2); fa,ra=F(a); bb=a+1e-3; fb,rb=F(bb)
    for k in range(4):
        cc=bb-fb*(bb-a)/(fb-fa); fc,rc=F(cc); a,fa=bb,fb; bb,fb,rb=cc,fc,rc
        if abs(bb-a)<1e-11: break
    return bb*rb[0],bb,rb[3],fb
for m1 in [12,16,20,24,32]:
    e=1/m1; val,t2,nr,res=E1b(e)
    rem=(val-b-e**2*Sig)
    print("m1=%d: E(eps1,0)=%.12f, tau2-sqrt2=%.3e, 8pi^2 (E-b-eps1^2 Sigma)/eps1^4 = %.4f   (Newton step %.1e, resid %.1e)"%(m1,val,t2-sqrt(2),rem/e**4*8*pi**2,nr,res),flush=True)
