# second version of follow.py: the paths of the proof of Prop. 5.9 are computed with 60 digits, so that the signs of f, J^2, r_1-r_0, r_2-r_1
# are certain up to the end; the type is checked with the independent count of the unimodular roots of Disc_3 (numpy, with 60-digit fallback)
import numpy as np, sys, mpmath as mp, collections, time
from follow import counts, RS
mp.mp.dps=60
M=mp.mpf; pi=mp.pi
def fJ(r0,r1,r2,d):
    f=r0**2*r1**2+r0**2*r2**2+r1**2*r2**2-2*r0*r1*r2*mp.cos(d); return f,(1-r0**2-r1**2-r2**2)**2-4*f
def from_crit(k,s,c):
    S=sum(s); z=(c-1j*S)*(k+1j*s[0])*(k+1j*s[1])*(k+1j*s[2]); return [*[mp.sqrt(k*k+x*x) for x in s],-mp.arg(z)]
G=lambda x,r:1/mp.sqrt(r[0]**2-x)-1/mp.sqrt(r[1]**2-x)-1/mp.sqrt(r[2]**2-x)
def bis(fun,a,b,n=190):
    fa=fun(a)
    for _ in range(n):
        m=(a+b)/2; fm=fun(m)
        if (fm>0)==(fa>0): a=m
        else: b=m
    return (a+b)/2
def kstar(r): return mp.sqrt(bis(lambda x:G(x,r),M(0),r[0]**2*(1-M(10)**-50)))
def sig_of(k,r): return [-mp.sqrt(max(r[0]**2-k**2,M(0))),mp.sqrt(r[1]**2-k**2),mp.sqrt(r[2]**2-k**2)]
def delta_of(k,r):
    s=sig_of(k,r); S=sum(s); return from_crit(k,s,-mp.sqrt(max(1-S*S,M(0))))[3]
J2=lambda r,d:fJ(*r,d)[1]; ff=lambda r,d:fJ(*r,d)[0]
T=[M(x) for x in np.concatenate([np.linspace(0,.9,16),1-np.geomspace(.1,1e-9,24)[1:]])]
def pathII(r,d):
    # delta(kappa) is increasing on L=(-kappa_*,b): bisection
    ks=kstar(r); lo=-ks; hi=ks
    for _ in range(190):
        m=(lo+hi)/2; dm=delta_of(m,r)
        if dm>0 and dm<d and J2(r,dm)>0: lo=m
        else: hi=m
    k=(lo+hi)/2; assert abs(delta_of(k,r)-d)<M(10)**-45,'no middle saddle found'
    s=sig_of(k,r); S=sum(s); c=-mp.sqrt(1-S*S); e2=s[0]*s[1]+s[1]*s[2]+s[2]*s[0]; assert e2<0,'e2'
    D=mp.sqrt(c*c+3*e2); th=(3*k-c)/D; assert abs(th)<2 and abs(th)!=1,'theta'
    a=-s[0]/s[2]; b=s[1]/s[2]; u=(a-b/(1+b))/(b-b/(1+b)); lmax=lambda a,b:1/mp.sqrt((1+b-a)**2+3*(a*(1+b)-b)); lam=s[2]/lmax(a,b); P=[]
    for t in T:
        bb=b+(1-b)*t; uu=u*(1-t); aa=bb/(1+bb)+uu*(bb-bb/(1+bb)); L=lam+(1-lam)*t; l=L*lmax(aa,bb); sg=[-l*aa,l*bb,l]; SS=sum(sg)
        cc=-mp.sqrt(1-SS*SS); ee=l*l*(aa*(1+bb)-bb); assert ee>0 and SS<1 and 3*ee<1-SS*SS,'S'
        P.append(from_crit((cc+th*mp.sqrt(cc*cc-3*ee))/3,sg,cc))
    return P,'II, th in '+('(-2,-1)' if th<-1 else '(-1,1)' if th<1 else '(1,2)')
def pathK(k,s,c,sgn,e0):
    th=k/c; b=s[1]/s[2]; S=sum(s); P=[]
    for t in T:
        bb=b+(1-b)*t; SS=S+(1-S)*t; l=SS/(1+bb-bb/(1+bb)); sg=[-l*bb/(1+bb),l*bb,l]; cc=-mp.sqrt(1-SS*SS)
        q=from_crit(th*cc,sg,cc); q[3]+=sgn*e0*(cc*cc/(c*c))**2; P.append(q)     # J^2=c^4(1-th)^3(1+3th) on K_3: the shift is proportional to J^2
    return P,th
def pathI(r,d):
    h=1/r[1]+1/r[2]-1/r[0]
    if h<=0:
        P=[[*r,d*(1-M(j)/14)] for j in range(15)]; rs=[M(1)/3,M(2)/3,M(2)/3]
        return P+[[*[r[i]+(rs[i]-r[i])*t for i in range(3)],M(0)] for t in T],'I case 2'
    f=ff(r,d); ks=kstar(r); dm=delta_of(-ks,r); dp=delta_of(ks,r); Lne=J2(r,dm)>0
    if f>0 and Lne:
        if d>dm:
            assert J2(r,dp)>0 and d>dp,'case1'; k=ks; dd=dp; sgn=1
        else: k=-ks; dd=dm; sgn=-1
        s=sig_of(k,r); S=sum(s); c=-mp.sqrt(1-S*S); e0=min(M('1e-3'),abs(d-dd)/2,J2(r,dd)/50)
        P=[[*r,d+(dd+sgn*e0-d)*M(j)/14] for j in range(15)]; Q,th=pathK(k,s,c,sgn,e0)
        assert (sgn==1 and -M(1)/3<th<0) or (sgn==-1 and M(2)/3<th<1),'theta'
        return P+Q,'I case 1, delta>delta+' if sgn==1 else 'I case 1, delta<delta-'
    if f<0:
        assert (not Lne) or d<dm,'case3'
        P=[[*r,d*(1-M(j)/14)] for j in range(15)]; l=min(M(1),M('.95')/(r[1]+r[2])); P+=[[*[x*(1-(1-l)*M(j)/14) for x in r],M(0)] for j in range(15)]
        r=[x*l for x in r]; x=r[1]*r[2]/(r[1]+r[2])*M('.99'); P+=[[r[0]+(x-r[0])*M(j)/24,r[1],r[2],M(0)] for j in range(25)]
        Q,_=pathI([x,r[1],r[2]],M(0)); return P+Q,'I case 3'
    g=(r[0]*r[1]/r[2]+r[0]*r[2]/r[1]+r[1]*r[2]/r[0])/2
    if g>1:
        P=[[*r,d*(1-M(j)/14)] for j in range(15)]; s=[1/x for x in r]; ca=lambda i,j,k:(s[j]**2+s[k]**2-s[i]**2)/(2*s[j]*s[k])
        A=[mp.acos(ca(0,1,2)),mp.acos(ca(1,0,2)),mp.acos(ca(2,0,1))]; tau=r[0]*mp.sin(A[0])
        lo=lambda A:1/sum(mp.cot(x) for x in A); hi=lambda A:1/(mp.csc(A[1])+mp.csc(A[2])-mp.csc(A[0])); lam=(tau-lo(A))/(hi(A)-lo(A)); assert 0<lam<1,'lam'
        for t in T:
            a2=A[2]*(1-t); q0=A[1]/A[2]; a1=a2*(q0+(1-q0)*t); B=[pi-a1-a2,a1,a2]; ta=lo(B)+lam*(hi(B)-lo(B)); P.append([*[ta/mp.sin(x) for x in B],M(0)])
        return P,'I case 4(i)'
    dT=mp.acos(g); q=[1/x**2 for x in r]; a=[x/sum(q) for x in q]; EE=a[0]*a[1]+a[0]*a[2]+a[1]*a[2]; v0=2*g; assert v0**2*EE>1,'rho^2 E'
    e0=min(M('1e-3'),(d-dT)/2); P=[[*r,d+(dT+e0-d)*M(j)/14] for j in range(15)]; aT=[M(2)/3,M(1)/6,M(1)/6]; lam=(v0-1/mp.sqrt(EE))/(2-1/mp.sqrt(EE))
    for t in T:
        aa=[a[i]+(aT[i]-a[i])*t for i in range(3)]; E2=aa[0]*aa[1]+aa[0]*aa[2]+aa[1]*aa[2]; L=lam+(1-lam)*t; v=1/mp.sqrt(E2)+L*(2-1/mp.sqrt(E2))
        rr=[v*mp.sqrt(aa[1]*aa[2]),v*mp.sqrt(aa[0]*aa[2]),v*mp.sqrt(aa[0]*aa[1])]; dd=mp.acos(v/2); JJ=J2(rr,dd); ks=kstar(rr)
        assert abs(ff(rr,dd))<M(10)**-40 and JJ>0,'T3'; ep=min(e0,JJ/50)*(1-t)
        if J2(rr,delta_of(-ks,rr))>0:
            dmm=delta_of(-ks,rr); ep=min(ep,abs(dmm-dd)/2) if dmm>dd else ep; Q,lab=pathI(rr,dd+ep); return P+Q,'I case 4(ii) -> '+lab
        P.append([*rr,dd+ep])
    return P,'I case 4(ii) direct'
NOCOUNT=[0]
def check(P,n0):
    s0=None; near=[]
    for q in P:
        r0,r1,r2,d=q; f,J=fJ(*q); h=1/r1+1/r2-1/r0
        if not (0<r0<r1<r2<1): return 'order'
        if not J>0: return 'J2 '+mp.nstr(J,5)
        if h>0:
            if f==0: return 'f=0'
            if s0 is not None and (f>0)!=s0: return 'f changes its sign'
            s0=f>0
        else: s0=None                      # crossing of f=0 is allowed where h<=0
        if J>M('1e-5'): near.append([float(x) for x in q])
    if not near: NOCOUNT[0]+=1; return None        # J^2<=1e-5 on the whole path: only the signs were tested
    n=counts(near)
    if (n!=n0).any(): return 'type changes: '+str(n.tolist())
    return None
if __name__=="__main__":
    N=int(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2])); mode=sys.argv[3]; t0=time.time()
    stat=collections.Counter(); bad=[]; far=collections.defaultdict(float); jm=collections.defaultdict(float); n=0; tri=0
    while n<N:
        if mode=='uniform': r=np.sort(rng.uniform(0,1,3)); d=rng.uniform(0,np.pi)
        elif mode=='edge':
            r=np.sort(rng.uniform(0,1,3)); u=rng.integers(4)
            if u==0: r[2]=r[1]+(1-r[1])*10**rng.uniform(-4,0)
            if u==1: r[0]=r[1]*r[2]/(r[1]+r[2])*(1+rng.choice([-1,1])*10**rng.uniform(-4,-.5))
            if u==2: r[0]=r[1]+r[2]-1+(1-r[2])*10**rng.uniform(-4,0)
            if u==3: r[1]=r[2]*(1-10**rng.uniform(-4,0))
            d=rng.uniform(0,np.pi) if rng.random()<.5 else 10**rng.uniform(-3,.4)
        elif mode=='level':
            r=np.sort(rng.uniform(0,1,3)); x=J2([M(v) for v in r],0)/(8*r.prod())
            if x<=0: continue
            dm=np.arccos(max(1-float(x),-1)); d=dm*(1-10**rng.uniform(-4,0))
        elif mode=='tplus':   # points just above T_3, sampled from the set T_+ of the proof; only those with L(r) empty (case 4(ii))
            aa=np.sort(rng.dirichlet((1,1,1)))[::-1]; EE=aa[0]*aa[1]+aa[0]*aa[2]+aa[1]*aa[2]
            if EE<=.25: continue
            lo=EE**-.5; v=lo+(2-lo)*(rng.random() if rng.random()<.5 else 10**rng.uniform(-4,0)); r=v*np.sqrt(np.array([aa[1]*aa[2],aa[0]*aa[2],aa[0]*aa[1]]))
            dT=np.arccos(v/2); d=dT+(np.pi-dT)*10**rng.uniform(-6,-1); RR=[M(float(x)) for x in r]
            if not (r[2]<1 and r[0]<r[1]<r[2]): continue
            if J2(RR,delta_of(-kstar(RR),RR))>0: continue
        else:   # 'case4ii': g<1, 1/r0<1/r1+1/r2, delta a little larger than delta_T
            r=np.sort(rng.uniform(0,1,3)); g=(r[0]*r[1]/r[2]+r[0]*r[2]/r[1]+r[1]*r[2]/r[0])/2
            if not (g<1 and 1/r[0]<1/r[1]+1/r[2]): continue
            dT=np.arccos(g); d=dT+(np.pi-dT)*10**rng.uniform(-4,0)
        if not (0<r[0]<r[1]<r[2]<1 and 0<=d<=np.pi): continue
        if not J2([M(v) for v in r],M(d))>1e-7: continue
        n0=counts([[*r,d]])[0]; R=[M(float(v)) for v in r]; D=M(float(d)); n+=1
        try:
            P,lab=(pathII(R,D) if n0==6 else pathI(R,D)) if n0 in (4,6) else ([],'count %d'%n0); e=check(P,n0) if P else 'count'
        except AssertionError as ex: e,lab='assert '+str(ex),'?'
        stat[(lab,'ok' if e is None else 'PROBLEM')]+=1
        if e is None:
            far[lab]=max(far[lab],float(mp.sqrt(sum((P[-1][i]-M(x))**2 for i,x in enumerate((mp.mpf(1)/3,mp.mpf(2)/3,mp.mpf(2)/3)))))); jm[lab]=max(jm[lab],float(J2(P[-1][:3],P[-1][3])))
        else: bad.append((e,lab,r.tolist(),float(d)))
    print('mode',mode,'N',N)
    for k,v in sorted(stat.items()): print(k,v)
    print('largest distance of an end point to r_* and J^2 there; time %.0f'%(time.time()-t0))
    for k in far: print('   %-44s %.1e  %.1e'%(k,far[k],jm[k]))
    print('paths with J^2<=1e-5 everywhere, type not counted:',NOCOUNT[0]); print('problems:',len(bad))
    for b in bad[:12]: print(b)
