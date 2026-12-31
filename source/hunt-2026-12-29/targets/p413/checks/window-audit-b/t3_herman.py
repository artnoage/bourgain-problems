# Lyapunov exponent of A = [[1+s p, p],[s,1]] with s -> s+eta' v'(x)  (27.1) and the bounds of 27.9 (i), (ii), 13(c).
import numpy as np
rng=np.random.default_rng(1)
def lyap(v,dv,om,f1,fm1,s,etap,N=60000):
    x=0.1234567+om*np.arange(N)
    w=v(x+om)-v(x)
    dp=w+f1; dm=-w+fm1; q=f1+fm1
    p=dp*dm/q; sl=s+etap*dv(x)
    a,b=1.0,0.3; L=0.0
    a11=1+sl*p
    for n in range(N):
        a,b=a11[n]*a+p[n]*b, sl[n]*a+b
        if n%8==0:
            r=abs(a)+abs(b); L+=np.log(r); a/=r; b/=r
    return (L+np.log(abs(a)+abs(b)))/N
om=(np.sqrt(5)-1)/2
def poly(cs):   # odd harmonics: {j:(a,b)}
    v=lambda x: sum(a*np.cos(2*np.pi*j*x)+b*np.sin(2*np.pi*j*x) for j,(a,b) in cs.items())
    dv=lambda x: sum(2*np.pi*j*(-a*np.sin(2*np.pi*j*x)+b*np.cos(2*np.pi*j*x)) for j,(a,b) in cs.items())
    d=max(cs); vd=np.hypot(*cs[d])/2
    return v,dv,d,vd
print("Herman bounds: columns  s, eta', L(numerical), bound (i) log(|s|/(lam r)), bound (ii) log(2 pi d |v_d| |eta'|/(lam r))")
worst=9
for trial in range(24):
    if trial%3==0: cs={1:(1.0,0.0)}
    elif trial%3==1: cs={1:(0.6,0.1),3:(0.3,-0.05)}
    else: cs={1:(0.2,0.5),3:(0.1,0.1),5:(-0.15,0.05)}
    v,dv,d,vd=poly(cs)
    f1,fm1=rng.uniform(-3,3,2)
    if abs(f1+fm1)<0.3: continue
    lamr=abs(f1+fm1)/(4*vd**2*np.sin(np.pi*d*om)**2)
    s=rng.uniform(-3,3)*lamr; etap=0.0 if trial%2==0 else rng.uniform(-2,2)*lamr/(2*np.pi*d*vd)
    L=lyap(v,dv,om,f1,fm1,s,etap,30000)
    bi=np.log(abs(s)/lamr) if etap==0 else np.nan
    bii=np.log(2*np.pi*d*vd*abs(etap)/lamr) if etap!=0 else np.nan
    m=L-max([t for t in (bi,bii) if t==t]+[0]); worst=min(worst,m)
    print("d=%d f1=%6.2f f-1=%6.2f  s=%8.3f eta'=%7.3f  L=%7.4f   (i) %7.4f   (ii) %7.4f   L-max(0,bound)=%8.4f"%(d,f1,fm1,s,etap,L,bi,bii,m))
print("smallest L - max(0,bound):",worst)
# effect of s for eta' fixed: the bound (ii) must hold for ALL real s
v,dv,d,vd=poly({1:(1.0,0.0)}); f1,fm1=1.0,-2.2; lamr=1.2/np.sin(np.pi*om)**2; etap=1.3*lamr/np.pi
print("eta'=1.3 lam r/pi; bound (ii)=",np.log(1.3)," min over s of L:",min(lyap(v,dv,om,f1,fm1,s,etap,12000) for s in np.linspace(-12,12,49)))
# Theorem 13(c)
print("13(c): eps, delta0, s, L, bound")
for (eps,d0) in ((0.1,0.2),(0.5,0.5),(0.05,1.0)):
    for sg in (1,-1):
        f1=sg*(2+d0); fm1=sg*(2+d0*1.0)
        for s in (sg*eps, sg*3*eps):
            print("   ",eps,d0,"s=%.3f"%s,"L=%.4f"%lyap(v,dv,om,f1,fm1,s,0.0),"bound %.4f"%(0.5*np.log(1+np.sqrt(2*eps*d0))))
        s=-sg*8*(1+eps)/d0
        print("   ",eps,d0,"s=%.3f"%s,"L=%.4f"%lyap(v,dv,om,f1,fm1,s,0.0),"bound %.4f (second set)"%np.log(1+4*eps))
# slow frequency: worst case for (c), w small:  p ~ nearly constant
