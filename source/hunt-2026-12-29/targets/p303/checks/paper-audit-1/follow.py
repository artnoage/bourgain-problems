# follow the paths of the proof of Prop 5.9 from random points of O_3 and check them with the independent root count
import numpy as np, sys, mpmath as mp, collections, time
from flood import count, fJh, disc_coeffs, uni_roots
RS=np.array([1/3,2/3,2/3])
def mpcount(r0,r1,r2,dl):
    mp.mp.dps=60
    r0,r1,r2,dl=[mp.mpf(float(v)) for v in (r0,r1,r2,dl)]; E=mp.expj(dl)
    m=16; vals=[]
    for k in range(m):
        W=mp.expj(2*mp.pi*k/m)
        p2=-r1; p1=1-W*E; p0=W*E*r1
        a=p2*p2; b=2*p2*p1-4*W*E*r0*E*r2; c=p1*p1+2*p2*p0+4*W*(E*r0*r0+E*r2*r2); d=2*p1*p0-4*W*r0*r2; e=p0*p0
        vals.append(256*a**3*e**3-192*a**2*b*d*e**2-128*a**2*c**2*e**2+144*a**2*c*d**2*e-27*a**2*d**4+144*a*b**2*c*e**2-6*a*b**2*d**2*e
          -80*a*b*c**2*d*e+18*a*b*c*d**3+16*a*c**4*e-4*a*c**3*d**2-27*b**4*e**2+18*b**3*c*d*e-4*b**3*d**3-4*b**2*c**3*e+b**2*c**2*d**2)
    co=[sum(vals[k]*mp.expj(-2*mp.pi*k*j/m) for k in range(m))/m for j in range(3,10)]
    z=mp.polyroots(co[::-1],maxsteps=500,extraprec=400)
    return sum(1 for t in z if abs(abs(t)-1)<mp.mpf(10)**(-20))
def counts(P):
    P=np.asarray(P); z=uni_roots(*P.T); dv=np.abs(np.abs(z)-1)
    n=(dv<1e-7).sum(1); amb=((dv>1e-10)&(dv<1e-4)).any(1)|((n!=4)&(n!=6))
    for i in np.where(amb)[0]: n[i]=mpcount(*P[i])
    return n
def from_crit(kap,sig,c):
    r=np.sqrt(kap**2+np.asarray(sig)**2); S=sum(sig)
    z=(c-1j*S)*np.prod([kap+1j*s for s in sig]); return np.array([*r,-np.angle(z)])
def G(x,r): return (r[0]**2-x)**-.5-(r[1]**2-x)**-.5-(r[2]**2-x)**-.5
def bis(fun,a,b,n=200):
    fa=fun(a)
    for _ in range(n):
        m=(a+b)/2; fm=fun(m)
        if (fm>0)==(fa>0): a=m
        else: b=m
    return (a+b)/2
def kstar(r):
    return np.sqrt(bis(lambda x:G(x,r),0,r[0]**2*(1-1e-13)))
def sig_of(kap,r): return np.array([-np.sqrt(max(r[0]**2-kap**2,0)),np.sqrt(r[1]**2-kap**2),np.sqrt(r[2]**2-kap**2)])
def delta_of(kap,r):
    s=sig_of(kap,r); S=s.sum(); return from_crit(kap,s,-np.sqrt(max(1-S*S,0)))[3]
def J2(r,d): return fJh(r[0],r[1],r[2],d)[1]
def ff(r,d): return fJh(r[0],r[1],r[2],d)[0]
T=np.concatenate([np.linspace(0,.9,25),1-np.geomspace(.1,1e-6,30)[1:]])
def pathII(r,d):
    ks=kstar(r); h=lambda k:np.angle(np.exp(1j*(delta_of(k,r)-d)))
    # bracket the middle saddle with c<0 on a fine grid, then bisect
    g=np.linspace(-ks,ks,2001); v=np.array([h(k) for k in g]); I=np.where((v[:-1]*v[1:]<=0)&(np.abs(v[:-1]-v[1:])<1))[0]
    sol=[]
    for i in I:
        k=bis(h,g[i],g[i+1],60); 
        if J2(r,d)>0: sol.append(k)
    assert len(sol)==1,('middle saddles',sol)
    k=sol[0]; s=sig_of(k,r); S=s.sum(); c=-np.sqrt(1-S*S); e2=s[0]*s[1]+s[1]*s[2]+s[2]*s[0]
    assert e2<0; D=np.sqrt(c*c+3*e2); th=(3*k-c)/D
    assert abs(th)<2 and abs(abs(th)-1)>1e-9
    a=-s[0]/s[2]; b=s[1]/s[2]; u=(a-b/(1+b))/(b-b/(1+b))
    def lmax(a,b): return (( 1+b-a)**2+3*(a*(1+b)-b))**-.5
    lam=s[2]/lmax(a,b); P=[]
    for t in T:
        bb=b+(1-b)*t; uu=u*(1-t)**1.0+0*t; aa=bb/(1+bb)+uu*(bb-bb/(1+bb)); L=lam+(1-lam)*t
        if t==1: break
        ll=L*lmax(aa,bb); sg=ll*np.array([-aa,bb,1.]); SS=sg.sum(); cc=-np.sqrt(1-SS*SS); ee=ll*ll*(aa*(1+bb)-bb)
        DD=np.sqrt(cc*cc-3*ee); P.append(from_crit((cc+th*DD)/3,sg,cc))
    return P,'II th in '+('(-2,-1)' if th<-1 else '(-1,1)' if th<1 else '(1,2)')
def pathK(kap,s,c,sgn,eps):
    th=kap/c; b=s[1]/s[2]; S=s.sum(); P=[]
    for t in T:
        bb=b+(1-b)*t; SS=S+(1-S)*t; l=SS/(1+bb-bb/(1+bb)); sg=l*np.array([-bb/(1+bb),bb,1.]); cc=-np.sqrt(1-SS*SS)
        q=from_crit(th*cc,sg,cc); q[3]+=sgn*eps*(1-t)*cc**2; P.append(q)
    return P,th
def pathI(r,d,depth=0):
    h=1/r[1]+1/r[2]-1/r[0]
    if h<=0:
        P=[np.array([*r,d*(1-t)]) for t in np.linspace(0,1,15)]
        P+=[np.array([*(r+(RS-r)*t),0.]) for t in T]; return P,'I case 2'
    f=ff(r,d); ks=kstar(r); dm=delta_of(-ks,r); dp=delta_of(ks,r)
    Lne=J2(r,dm)>0
    if f>0 and Lne:
        if d>dm:
            assert J2(r,dp)>0 and d>dp,('case1',d,dm,dp)
            s=sig_of(ks,r); S=s.sum(); c=-np.sqrt(1-S*S); eps=min(1e-3,(d-dp)/2)
            P=[np.array([*r,d+(dp+eps-d)*t]) for t in np.linspace(0,1,15)]; Q,th=pathK(ks,s,c,1,eps/c**2 if eps/c**2<1 else 1.)
            return P+Q,'I case 1, delta>delta+'
        s=sig_of(-ks,r); S=s.sum(); c=-np.sqrt(1-S*S); eps=min(1e-3,(dm-d)/2)
        P=[np.array([*r,d+(dm-eps-d)*t]) for t in np.linspace(0,1,15)]; Q,th=pathK(-ks,s,c,-1,min(eps/c**2,1.)); assert 2/3<th<1,('theta',th)
        return P+Q,'I case 1, delta<delta-'
    if f<0:
        assert (not Lne) or d<dm
        P=[np.array([*r,d*(1-t)]) for t in np.linspace(0,1,15)]
        l=min(1,.95/(r[1]+r[2])); P+=[np.array([*(r*(1-(1-l)*t)),0.]) for t in np.linspace(0,1,15)]; r=r*l
        x=r[1]*r[2]/(r[1]+r[2])*.99
        P+=[np.array([r[0]+(x-r[0])*t,r[1],r[2],0.]) for t in np.linspace(0,1,25)]
        r=np.array([x,r[1],r[2]]); Q,_=pathI(r,0.); return P+Q,'I case 3'
    g=.5*(r[0]*r[1]/r[2]+r[0]*r[2]/r[1]+r[1]*r[2]/r[0])
    if g>1:
        P=[np.array([*r,d*(1-t)]) for t in np.linspace(0,1,15)]
        # triangle with sides 1/r_j
        s=1/r; cosA=lambda i,j,k:(s[j]**2+s[k]**2-s[i]**2)/(2*s[j]*s[k])
        A=np.arccos([cosA(0,1,2),cosA(1,0,2),cosA(2,0,1)]); tau=r[0]*np.sin(A[0])
        lo=lambda A:1/np.sum(1/np.tan(A)); hi=lambda A:1/(1/np.sin(A[1])+1/np.sin(A[2])-1/np.sin(A[0]))
        lam=(tau-lo(A))/(hi(A)-lo(A)); assert 0<lam<1,('lam',lam)
        for t in T:
            a2=A[2]*(1-t)+t*1e-4; q0=A[1]/A[2]; a1=a2*(q0+(1-q0)*t); AA=np.array([np.pi-a1-a2,a1,a2]); ta=lo(AA)+lam*(hi(AA)-lo(AA))
            P.append(np.array([*(ta/np.sin(AA)),0.]))
        return P,'I case 4(i)'
    dT=np.arccos(g); rm2=r**-2.; a=rm2/rm2.sum(); EE=a[0]*a[1]+a[0]*a[2]+a[1]*a[2]; vr=2*g
    assert vr**2*EE>1,('rho^2 E',vr**2*EE)
    eps=min(1e-3,(d-dT)/2); P=[np.array([*r,d+(dT+eps-d)*t]) for t in np.linspace(0,1,15)]
    aT=np.array([2/3,1/6,1/6]); lam=(vr-EE**-.5)/(2-EE**-.5)
    for t in T:
        aa=a+(aT-a)*t; E2=aa[0]*aa[1]+aa[0]*aa[2]+aa[1]*aa[2]; L=lam+(1-lam)*t; v=E2**-.5+L*(2-E2**-.5)
        rr=v*np.sqrt(np.array([aa[1]*aa[2],aa[0]*aa[2],aa[0]*aa[1]])); dd=np.arccos(v/2)
        ks=kstar(rr)
        if J2(rr,delta_of(-ks,rr))>0:
            q=np.array([*rr,dd+eps*(1-t)*1e-1]); Q,lab=pathI(rr,q[3],1); return P+Q,'I case 4(ii) -> '+lab
        P.append(np.array([*rr,dd+eps*(1-t)*1e-1]))
    return P,'I case 4(ii) direct'
def check(P,n0):
    P=np.array(P); f,J,h=fJh(*P.T)
    if not ((P[:,0]>0).all() and (P[:,0]<P[:,1]).all() and (P[:,1]<=P[:,2]).all() and (P[:,2]<1).all()): return 'order'
    if not (J>-1e-13).all(): return 'J2 %.2e'%J.min()
    bad=(np.sign(f[1:])!=np.sign(f[:-1]))&((h[1:]>0)|(h[:-1]>0))
    if bad.any(): return 'f changes sign with h>0'
    Q=P[J>1e-5]                     # the end of the path is degenerate
    n=counts(Q)
    if (n!=n0).any(): return 'type changes: '+str(n.tolist())
    return None
if __name__=="__main__":
    N=int(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2])); mode=sys.argv[3]; t0=time.time()
    stat=collections.Counter(); bad=[]; far=collections.defaultdict(float); jm=collections.defaultdict(float); n=0
    while n<N:
        if mode=='uniform': r=np.sort(rng.uniform(0,1,3)); d=rng.uniform(0,np.pi)
        elif mode=='edge':  # many points close to the walls r1+r2=1+r0, r0=r1r2/(r1+r2), r1=r2, r2=1, delta=0
            r=np.sort(rng.uniform(0,1,3)); u=rng.integers(4)
            if u==0: r[2]=r[1]+(1-r[1])*10**rng.uniform(-4,0)
            if u==1: r[0]=r[1]*r[2]/(r[1]+r[2])*(1+rng.choice([-1,1])*10**rng.uniform(-4,-.5))
            if u==2: r[0]=r[1]+r[2]-1+(1-r[2])*10**rng.uniform(-4,0)
            if u==3: r[1]=r[2]*(1-10**rng.uniform(-4,0))
            d=rng.uniform(0,np.pi) if rng.random()<.5 else 10**rng.uniform(-3,.4)
        else: # 'level': choose delta relative to the maximal delta allowed by J^2>0
            r=np.sort(rng.uniform(0,1,3)); x=J2(r,0.)/(8*r.prod()); 
            if x<=0: continue
            dm=np.arccos(max(1-x,-1)); d=dm*(1-10**rng.uniform(-4,0))
        if not (0<r[0]<r[1]<r[2]<1 and 0<=d<=np.pi and J2(r,d)>1e-7): continue
        n0=counts([[*r,d]])[0]; n+=1
        try:
            P,lab=(pathII(r,d) if n0==6 else pathI(r,d)) if n0 in (4,6) else ([],'count %d'%n0)
            e=check(P,n0) if P else 'count'
        except AssertionError as ex: e,lab='assert '+str(ex),'?'
        stat[(lab,'ok' if e is None else 'PROBLEM')]+=1
        if e is None:
            far[lab]=max(far[lab],np.linalg.norm(P[-1][:3]-RS)); jm[lab]=max(jm[lab],J2(P[-1][:3],P[-1][3]))
        else: bad.append((e,lab,r.tolist(),d))
    for k,v in sorted(stat.items()): print(k,v)
    print('largest distance of an end point to r_* and J^2 there, time %.0f'%(time.time()-t0))
    for k in far: print('   %-40s %.5f  %.2e'%(k,far[k],jm[k]))
    print('problems:',len(bad)); 
    for b in bad[:12]: print(b)
