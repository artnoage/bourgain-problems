# Lyapunov exponent of the cocycle (27.1); comparison with max(0,log|mu|) (almost Mathieu) and with the Herman bounds
import numpy as np
gold=(np.sqrt(5)-1)/2
def lyap(v,dv,f,s,etap,om,N=20000,nph=64):
    fm,f0,f1=f; q=f1+fm-2*f0
    x=(np.arange(nph)+0.5)/nph
    a=np.ones(nph); b=np.zeros(nph)+0.3
    L=np.zeros(nph)
    c=np.zeros(nph)+0.2; d=np.ones(nph)
    # use matrix product norm: columns
    A11=np.ones(nph);A12=np.zeros(nph);A21=np.zeros(nph);A22=np.ones(nph)
    for n in range(N):
        y=x+n*om
        dp=v(y+om)-v(y)+f1-f0; dm=v(y)-v(y+om)+fm-f0
        p=dp*dm/q; ss=s+etap*dv(y)
        m11=1+ss*p; m12=p; m21=ss; m22=1.0
        B11=m11*A11+m12*A21; B12=m11*A12+m12*A22
        B21=m21*A11+m22*A21; B22=m21*A12+m22*A22
        nn=np.sqrt(B11**2+B12**2+B21**2+B22**2)
        L+=np.log(nn)
        A11,A12,A21,A22=B11/nn,B12/nn,B21/nn,B22/nn
    return L.mean()/N, L.min()/N, L.max()/N
v=lambda t: np.cos(2*np.pi*t); dv=lambda t:-2*np.pi*np.sin(2*np.pi*t)
if __name__=="__main__":
    om=gold
    print("cosine, f=u*lambda*delta_0, f0=u, f1=f_-1=0, eta'=0; threshold lambda*r=2u/sin^2(pi om)")
    for u in (2.5,0.5):
        thr=2*u/np.sin(np.pi*om)**2
        print(" u=",u," lambda r=",round(thr,4))
        for ratio in (0.2,0.5,0.9,1.1,1.5,2,4):
            for sg in (1,-1):
                s=sg*ratio*thr
                L=lyap(v,dv,(0,u,0),s,0.0,om)
                print("   s/thr=%5.2f  L=%.4f  (min %.4f max %.4f)  max(0,log|mu|)=%.4f"%(sg*ratio,L[0],L[1],L[2],max(0,np.log(ratio))))
    print("Herman bounds, random f and random (s,eta'), v=cos and v=cos+0.4cos(6 pi x) normalized")
    rng=np.random.default_rng(1)
    w=lambda t:(np.cos(2*np.pi*t)+0.4*np.cos(6*np.pi*t))/1.4
    dw=lambda t:(-2*np.pi*np.sin(2*np.pi*t)-0.4*6*np.pi*np.sin(6*np.pi*t))/1.4
    worst=9
    for k in range(40):
        f=rng.uniform(-2,2,3); q=f[0]+f[2]-2*f[1]
        if abs(q)<0.1: continue
        s=rng.uniform(-20,20); e=rng.uniform(-3,3)*(k%2)
        for (vv,dd,d,vd) in ((v,dv,1,0.5),(w,dw,3,0.2/1.4)):
            L=lyap(vv,dd,f,s,e,om,N=4000,nph=32)[0]
            thr=abs(q)/(4*vd**2*np.sin(np.pi*d*om)**2)
            b1=np.log(abs(s)/thr) if e==0 else -9
            b2=np.log(2*np.pi*d*vd*abs(e)/thr) if e!=0 else -9
            worst=min(worst,L-max(b1,b2,0))
            if L<max(b1,b2,0)-0.002: print("  VIOLATION",f,s,e,d,L,b1,b2)
    print("  smallest L - max(0,bounds):",worst)
