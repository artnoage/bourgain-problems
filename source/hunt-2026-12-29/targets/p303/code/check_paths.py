"""Numerical test (floating point, NOT part of the proof) of Proposition 4.8: for random (r,delta) in Omega the path of the proof is built, and at every
sample the critical levels are computed independently as the unimodular roots w of Disc(w)/w^3 (degree 6, Section 4.3). No wall is crossed iff
J^2>0, r0<r1<r2 and the unimodular roots stay different, with constant number (4: type I, 6: type II)."""
import numpy as np, sys
from numpy.polynomial import polynomial as P
from collections import Counter
rs=np.array([1/3,2/3,2/3])
def f(r,d): return r[0]**2*r[1]**2+r[0]**2*r[2]**2+r[1]**2*r[2]**2-2*np.prod(r)*np.cos(d)
def J2(r,d): return (1-(r**2).sum())**2-4*f(r,d)
def levels(r,d):
    E=np.exp(1j*d); r0,r1,r2=r
    # q_w(x)=(x al - w et)^2+4wx be ga, coefficients in x are polynomials in w
    u=[np.array([0,E*r1]),np.array([1,-E]),np.array([-r1])]          # x al - w et
    q=[np.zeros(3,complex) for _ in range(5)]
    for i in range(3):
        for j in range(3):
            t=P.polymul(u[i],u[j]); q[i+j][:len(t)]+=t
    be=[-r2,E*r0]; ga=[r0,-E*r2]
    for i in range(2):
        for j in range(2): q[i+j+1][1]+=4*be[i]*ga[j]
    e,dd,c,b,a=q; m=lambda *x: __import__('functools').reduce(P.polymul,x)
    T=[(256,(a,a,a,e,e,e)),(-192,(a,a,b,dd,e,e)),(-128,(a,a,c,c,e,e)),(144,(a,a,c,dd,dd,e)),(-27,(a,a,dd,dd,dd,dd)),(144,(a,b,b,c,e,e)),(-6,(a,b,b,dd,dd,e)),(-80,(a,b,c,c,dd,e)),
       (18,(a,b,c,dd,dd,dd)),(16,(a,c,c,c,c,e)),(-4,(a,c,c,c,dd,dd)),(-27,(b,b,b,b,e,e)),(18,(b,b,b,c,dd,e)),(-4,(b,b,b,dd,dd,dd)),(-4,(b,b,c,c,c,e)),(1,(b,b,c,c,dd,dd))]
    D=np.zeros(13,complex)
    for k,fa in T:
        t=k*m(*fa); D[:len(t)]+=t
    w=np.roots(D[3:10][::-1]); on=np.sort(np.angle(w[abs(np.log(abs(w)))<1e-6]))
    gap=np.min(np.diff(np.concatenate([on,[on[0]+2*np.pi]]))) if len(on)>1 else 0
    return len(on),gap
def levels_mp(r,d):
    """same with 40 digits, used when the double precision count changes"""
    import mpmath as mp
    mp.mp.dps=40; E=mp.expj(mp.mpf(float(d))); r0,r1,r2=[mp.mpf(float(x)) for x in r]
    def disc(w):
        u=[w*E*r1,1-w*E,-r1]; q=[mp.mpc(0)]*5
        for i in range(3):
            for j in range(3): q[i+j]+=u[i]*u[j]
        be=[-r2,E*r0]; ga=[r0,-E*r2]
        for i in range(2):
            for j in range(2): q[i+j+1]+=4*w*be[i]*ga[j]
        e,D,c,b,a=q
        return (256*a**3*e**3-192*a*a*b*D*e*e-128*a*a*c*c*e*e+144*a*a*c*D*D*e-27*a*a*D**4+144*a*b*b*c*e*e-6*a*b*b*D*D*e-80*a*b*c*c*D*e+18*a*b*c*D**3
                +16*a*c**4*e-4*a*c**3*D*D-27*b**4*e*e+18*b**3*c*D*e-4*b**3*D**3-4*b*b*c**3*e+b*b*c*c*D*D)
    n=8; W=[mp.expj(2*mp.pi*k/n) for k in range(n)]; v=[disc(w)/w**3 for w in W]
    co=[sum(v[k]*W[(-k*j)%n] for k in range(n))/n for j in range(7)]
    z=mp.polyroots(co[::-1],maxsteps=400,extraprec=200); on=sorted(float(mp.arg(x)) for x in z if abs(mp.log(abs(x)))<mp.mpf(10)**-12)
    return len(on),(min(np.diff(np.array(on+[on[0]+2*np.pi]))) if len(on)>1 else 0)
def kstar(r):
    G=lambda x:(r[0]**2-x)**-.5-(r[1]**2-x)**-.5-(r[2]**2-x)**-.5
    lo,hi=0,r[0]**2*(1-1e-15)
    for _ in range(100):
        m=(lo+hi)/2
        if G(m)<0: lo=m
        else: hi=m
    return lo**.5
def de(r,k):
    s=np.array([-(r[0]**2-k*k)**.5,(r[1]**2-k*k)**.5,(r[2]**2-k*k)**.5]); S=s.sum(); c=-(1-S*S)**.5
    return -np.angle((c-1j*S)*np.prod(k+1j*s)),s,c
tri=lambda r:1/r[0]<1/r[1]+1/r[2]
g=lambda r:(r[0]*r[1]/r[2]+r[0]*r[2]/r[1]+r[1]*r[2]/r[0])/2
def dJ(r):                    # largest delta with J^2>0
    x=((r[0]*r[1])**2+(r[0]*r[2])**2+(r[1]*r[2])**2-(1-(r**2).sum())**2/4)/(2*np.prod(r)); return np.pi if x<-1 else np.arccos(min(1,x))
def dT(r): return np.arccos(g(r)) if g(r)<1 else 0.
lin=lambda a,b,n=40:[a+(b-a)*t for t in np.linspace(0,1,n)]
def path(r,d,depth=0):
    """list of (r,delta), and the case label"""
    out=[]; lab=''
    low=lambda r,a,b: out.extend((r,x) for x in lin(a,b))
    def B3(r):
        for t in np.linspace(0,1,60): out.append((r+(rs+1e-3*np.array([-1,-2,-1])-r)*t,0.))
    if not tri(r): low(r,d,0.); B3(r); return out,'B3'
    ks=kstar(r); dm,sm,cm=de(r,-ks); dp,sp,cp=de(r,ks); Lne=J2(r,dm)>0 and dm>0
    full=Lne and J2(r,dp)>0; top=dp if full else dJ(r)
    q=5e-3
    if Lne and dm<d<top:                                             # type II
        lo,hi=-ks,ks
        for _ in range(100):
            m=(lo+hi)/2; x=de(r,m)[0]
            if J2(r,x)<=0 or x>d or x<0: hi=m
            else: lo=m
        k=lo; _,s,c=de(r,k); h=-(s[0]*s[1]+s[1]*s[2]+s[2]*s[0]); D=(c*c-3*h)**.5; th=(3*k-c)/D; l=s[2]; b=s[1]/l; a=-s[0]/l; tau=(a-b/(1+b))/(b-b/(1+b))
        b1=1-q; tau1=(q/4)/(b1-b1/(1+b1)); lam=lambda b,tau:np.array([-(b/(1+b)+tau*(b-b/(1+b))),b,1.])
        def pt(l,b,tau):
            s=l*lam(b,tau); S=s.sum(); h=-(s[0]*s[1]+s[1]*s[2]+s[2]*s[0]); c=-(1-S*S)**.5; D=(c*c-3*h)**.5; k=(c+th*D)/3
            r=(k*k+s*s)**.5; return r,-np.angle((c-1j*S)*np.prod(k+1j*s))
        for x in lin(l,min(l,.2)): out.append(pt(x,b,tau))
        for x in np.linspace(0,1,60): out.append(pt(min(l,.2),b+(b1-b)*x,tau+(tau1-tau)*x))
        l1=(1-q)/lam(b1,tau1).sum()
        for x in lin(min(l,.2),l1,80): out.append(pt(x,b1,tau1))
        return out,'II'
    def slide(sign,s,k,c):
        th=k/c; l=s[2]; b=s[1]/l; res=[]
        def pt(l,b):
            s=l*np.array([-b/(1+b),b,1.]); S=s.sum(); c=-(1-S*S)**.5; k=th*c; r=(k*k+s*s)**.5; x=de(r,k)[0]
            return (r,x+.1*(dJ(r)-x)) if sign>0 else (r,x-.1*(x-dT(r)))
        for x in lin(l,min(l,.2)): res.append(pt(x,b))
        for x in lin(b,1-q,60): res.append(pt(min(l,.2),x))
        l1=(1-q)/np.array([-(1-q)/(2-q),1-q,1.]).sum()
        for x in lin(min(l,.2),l1,80): res.append(pt(x,1-q))
        return res
    if Lne and d>=top:                                               # B1
        low(r,d,dp+.1*(dJ(r)-dp)); out.extend(slide(1,sp,ks,cp)); return out,'B1'
    if f(r,d)<0:                                                     # B4
        low(r,d,0.); rho=lambda r:r[1]*r[2]/(r[1]+r[2]); l=min(1,.3/r[2])
        for x in lin(1.,l): out.append((x*r,0.))
        r=l*r
        for x in lin(r[0],.97*rho(r)): out.append((np.array([x,r[1],r[2]]),0.))
        B3(np.array([.97*rho(r),r[1],r[2]])); return out,'B4'
    if Lne:                                                          # B2
        low(r,d,dm-.1*(dm-dT(r))); out.extend(slide(-1,sm,-ks,cm)); return out,'B2'
    if g(r)>1:                                                       # B5a
        low(r,d,0.); sc=r[0]*r[1]*r[2]; x=1/r; A=np.array([np.arccos((x[1]**2+x[2]**2-x[0]**2)/(2*x[1]*x[2])),np.arccos((x[0]**2+x[2]**2-x[1]**2)/(2*x[0]*x[2])),0]); A[2]=np.pi-A[0]-A[1]
        t=r[0]*np.sin(A[0]); lohi=lambda A:(1/(1/np.tan(A)).sum(),1/(1/np.sin(A[1])+1/np.sin(A[2])-1/np.sin(A[0]))); lo,hi=lohi(A); tau=(t-lo)/(hi-lo)
        A1=np.array([np.pi-.0199,.01,.0099])
        for x in np.linspace(0,1,150):
            y=1-(1-x)**2; B=A+(A1-A)*y; lo,hi=lohi(B); T=lo+(tau+(.5-tau)*y)*(hi-lo); out.append((T/np.sin(B),0.))
        return out,'B5a'
    a=r**-2./(r**-2.).sum(); h=2*g(r); EE=lambda a:a[0]*a[1]+a[0]*a[2]+a[1]*a[2]; tau=(h-EE(a)**-.5)/(2-EE(a)**-.5)
    dt=dT(r); eps=lambda r:.1*(dJ(r)-dT(r)); low(r,d,min(d,dt+eps(r))); e0=min(1,(d-dt)/eps(r))
    a1=np.array([4/6-3e-3,1/6+2e-3,1/6+1e-3])
    for x in np.linspace(0,1,120):
        b=a+(a1-a)*x; h=EE(b)**-.5+(tau+(.5-tau)*x)*(2-EE(b)**-.5); r=h*(np.prod(b)/b)**.5; ks=kstar(r); y=dT(r)+e0*eps(r)*.2
        if x>0 and J2(r,de(r,-ks)[0])>0 and de(r,-ks)[0]>0:
            if depth>3: return out,'B5b-loop'
            o,l=path(r,y,depth+1); return out+o,'B5b->'+l
        out.append((r,y))
    return out,'B5b'
def sample(kind,rng):
    """starting points; kind 0: generic r, 1: strict triangle, 2: below the K-point delta^- with f>0, 3: g>1 at delta=0, 4: just above the wall T with h^2E>1"""
    while True:
        try:
            if kind==0: r=np.sort(rng.random(3)); d=np.pi*rng.random()
            elif kind==1:
                A=np.sort(rng.dirichlet((1,1,1))*np.pi)[::-1]; r=rng.random()/np.sin(A)
                if r[2]>=1: continue
                r=r*min(1,1/(r[1]+r[2]-r[0]))*(.3+.7*rng.random()); d=np.pi*rng.random()
            elif kind==2:
                b=rng.random(); th=2/3+rng.random()/3; v=np.array([-b/(1+b),b,1.]); l=rng.random()/v.sum(); S=l*v.sum(); c=-(1-S*S)**.5; k=th*c
                r=(k*k+(l*v)**2)**.5; dm=de(r,k)[0]; d=dT(r)+(dm-dT(r))*rng.random()
            elif kind==3:
                A=np.sort(rng.dirichlet((1,1,1))*np.pi)[::-1]; lo=1/(1/np.tan(A)).sum(); hi=1/(1/np.sin(A[1])+1/np.sin(A[2])-1/np.sin(A[0])); r=(lo+(hi-lo)*rng.random())/np.sin(A)
                if r[2]>=1: continue
                d=dJ(r)*rng.random()
            else:
                a=np.sort(rng.dirichlet((1,1,1)))[::-1]
                if (a*a).sum()>=.5: continue
                E=(1-(a*a).sum())/2; h=E**-.5+(2-E**-.5)*rng.random(); r=h*(np.prod(a)/a)**.5
                if r[2]>=1: continue
                d=dT(r)+(dJ(r)-dT(r))*rng.random()
        except (FloatingPointError,ValueError): continue
        if not r[0]<r[1]<r[2] or np.isnan(d) or d<0: continue
        if J2(r,d)>1e-4 and r[1]+r[2]<1+r[0] and min(np.diff(r))>1e-3 and r[0]>1e-2: return r,d
def work(a):
    kind,seed=a; np.seterr(all='ignore'); rng=np.random.default_rng([kind,seed])
    while True:
        r,d=sample(kind,rng); c0,g0=levels_mp(r,d)
        if g0>1e-3: break
    pth,lab=path(r,d); mn=1; used=0
    for (x,y) in pth:
        c,gp=levels(x,y)
        if c!=c0 or gp<1e-6: c,gp=levels_mp(x,y); used+=1
        if c!=c0 or not J2(x,y)>0 or not x[0]<x[1]<x[2]: return lab,(lab,list(r),d,c0,c,gp,list(x),y),mn,0,used,len(pth)
        mn=min(mn,gp)
    x,y=pth[-1]; return lab,None,mn,np.max(abs(x-rs))+abs(J2(x,y)),used,len(pth)
if __name__=="__main__":
    from multiprocessing import Pool
    N=int(sys.argv[1]) if len(sys.argv)>1 else 100
    with Pool(8) as p: res=p.map(work,[(k,s) for k in range(5) for s in range(N)],chunksize=5)
    cnt=Counter(x[0] for x in res); bad=[x[1] for x in res if x[1]]
    print("paths per case:",dict(cnt)," samples checked:",sum(x[5] for x in res)," (with 40 digits:",sum(x[4] for x in res),")"); print("violations:",len(bad))
    for b in bad[:8]: print(b)
    print("smallest distance of critical levels on the paths:",{k:float('%.2g'%min(x[2] for x in res if x[0]==k)) for k in cnt}); print("largest |r-r_*|+J^2 at the end:",round(max(x[3] for x in res),4))
