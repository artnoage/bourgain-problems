# T2: toy version of steps D and E of NOTE-SIGN-PARTNERS.md (version 1) (5.8, 5.9) on an exact finite model.
# t in Z/N_t, a in Z/A (one fast variable, m=1), b in Z/B (one active new variable, K_n={0,1/2}); N_1=N_t/A, so that
# a=N_1 t is i -> i mod A.  P=27, g(n)=-1 iff |n|_P<=P/8.  All spectral conditions are exact conditions on the finite
# group; everything is checked to rounding error.  (e>=7 in the text is only needed for numerical margins.)
import numpy as np, sys, time
from scipy.fft import fftn, ifftn
W=8
P=27; s=P//16; A=27; B=8
N1=int(sys.argv[1]); Nt=N1*A; L=4
assert N1>=16*(L+1)
rng=np.random.default_rng(7)
def cent(n,M): return (n+M//2)%M-M//2
nf=cent(np.arange(Nt),Nt); kf=cent(np.arange(A),A); bf=cent(np.arange(B),B)
absP=np.abs(cent(nf%P,P))
g=np.where(absP<=P/8,-1,1)
pi0=np.where(absP<=s,-1,1)
pi1=np.where(np.isin(nf%P,[(2*r)%P for r in range(-s,s+1)]),-1,1)
pi2=np.where((absP>0)&(absP<=2*s),-1,1)
# S^C : random even sign for |(n,k,kb)|<=L, g(n) otherwise
tab={}
def rs(n,k,kb):
    key=max((n,k,kb),(-n,-k,-kb))
    if key not in tab: tab[key]=1 if rng.random()<0.5 else -1
    return tab[key]
SC=np.broadcast_to(g[:,None,None],(Nt,A,B)).copy()
for n in range(-L,L+1):
  for k in range(-L,L+1):
    for kb in range(-min(L,B//2-1),min(L,B//2-1)+1):
      SC[n%Nt,k%A,kb%B]=rs(n,k,kb)
# (kb=B/2 is its own negative on Z/B; there we keep g)
# geometry: frozen set F^C = {|t|<=w0} u {|t-c(a)|<=w1, b in {1/8,2/8}}
t=np.arange(Nt)/Nt; a=np.arange(A)/A; b=np.arange(B)/B
w0=.012; w1=.005; r1=.004
c=0.5+0.1*np.sin(2*np.pi*a)
def dc(x): return np.abs((x+.5)%1-.5)
d0=dc(t)-w0
d1=dc(t[:,None]-c[None,:])-w1
D=np.minimum(d0[:,None,None],np.where(np.isin(np.arange(B),[1,2])[None,None,:],d1[:,:,None],1.0))
def step(u):   # C^infinity, 0 for u<=0, 1 for u>=1
    u=np.clip(u,0,1); f=lambda x: np.where(x>0,np.exp(-1/np.maximum(x,1e-300)),0.0)
    return f(u)/(f(u)+f(1-u))
thC=step((D-2*r1)/.03); thD=step((D-r1)/.03)
# kink with int Q_K H_K = 0 on |t|<=w0 (b from -pi/2 to pi/2 through an overshoot), Q_f also a bump in the strip
def kink():
    x=(cent(np.arange(Nt),Nt)/Nt)/w0
    def bfun(x,h):
        b1=-np.pi/2+np.pi/2*step((x+.8)/.35)                   # -pi/2 -> 0 on [-.8,-.45]
        b2=(np.pi/2+h)*step((x+.3)/.3)-h*step((x-.05)/.3)       # 0 -> pi/2+h -> pi/2
        return b1+b2
    lo,hi=0.0,np.pi/4
    def flux(h):
        bb=bfun(x,h); m=(x>-.3)&(x<.35)
        return np.sum(np.sin(2*bb)[m])
    for _ in range(200):
        mid=(lo+hi)/2
        if flux(mid)>0: lo=mid
        else: hi=mid
    h=lo; bb=bfun(x,h)
    QK=np.where((x>-.8)&(x<.35),np.cos(bb),0.0)
    HK=np.where(x>-.3,0.5*np.sin(bb),0.0)*(1-step((x-.5)/.3)); HK=np.where(np.abs(x)<=1,HK,0.0)
    return QK,HK,h
QK,HK,h=kink()
print('kink: overshoot h=%.4f, sum Q_K H_K/N=%.2e, max|QH| outside its support:%g'%(h,np.sum(QK*HK)/Nt,np.max(np.abs((QK*HK)[np.abs(cent(np.arange(Nt),Nt)/Nt)>w0]))))
Qf=np.broadcast_to(QK[:,None,None],(Nt,A,B)).copy(); Hf=np.broadcast_to(HK[:,None,None],(Nt,A,B)).copy()
bump=step((w1-dc(t[:,None]-c[None,:]))/w1)
for j in (1,2): Qf[:,:,j]+=0.7*bump
def fr(x): return fftn(x,workers=W)/x.size
def inv(X): return ifftn(X*X.size,workers=W).real
def solve(theta,V,psi_hat,tol=1e-13,itmax=4000):
    # P_V(theta w)=psi, spec w in V : conjugate gradients in Fourier space
    w=np.zeros_like(psi_hat); r=psi_hat.copy(); p=r.copy(); rr=np.vdot(r,r).real; r0=rr; it=0
    if r0==0: return w,0
    while rr>tol**2*r0 and it<itmax:
        Ap=fr(theta*inv(p))*V
        al=rr/np.vdot(p,Ap).real
        w+=al*p; r-=al*Ap; rn=np.vdot(r,r).real; p=r+(rn/rr)*p; rr=rn; it+=1
    return w,it
def lowfreq(amp):
    X=np.zeros((Nt,A,B),complex)
    for n in range(-6,7):
        for k in range(-2,3):
            for kb in range(-2,3):
                X[n%Nt,k%A,kb%B]=(rng.normal()+1j*rng.normal())
    x=inv(X); return amp*x/np.max(np.abs(x))
t0=time.time()
out={}
for name,ff,bad in (('Q',Qf,-1),('H',Hf,1)):
    f0=ff+thC*lowfreq(.3)
    V=(SC==bad)
    F=fr(f0)*V
    w,it=solve(thC,V,F)
    fC=f0-thC*inv(w)
    e=np.sqrt(np.sum(np.abs(fr(fC)*V)**2))
    out[name]=fC
    print('C-state %s: CG it=%d, forbidden part %.1e, max|active|=%.3f, vanishes near F^C: %.1e'%(name,it,e,np.max(np.abs(fC-ff)),np.max(np.abs((fC-ff)[D<=2*r1]))))
QC,HC=out['Q'],out['H']
print('  int Q^C H^C = %.2e   (%.0fs)'%(np.mean(QC*HC),time.time()-t0))
# ---- step D
i=np.arange(Nt); down=lambda f: f[i,i%A,:]
SD=np.broadcast_to(g[:,None],(Nt,B)).copy(); cnt=np.zeros(Nt,int)
for n in range(-L,L+1):
  for k in range(-L,L+1):
    nn=(n+N1*k)%Nt; cnt[nn]+=1; SD[nn,:]=SC[n%Nt,k%A,:]
print('step D: N_1=%d, S^D well defined (max multiplicity %d), even: %s'%(N1,cnt.max(),np.array_equal(SD,SD[(-np.arange(Nt))%Nt][:,(-np.arange(B))%B])))
Qd,Hd=down(QC),down(HC); tD=down(thD); DD=down(D)
QfD,HfD=down(Qf),down(Hf)
res={}
for name,f,ff,fC,bad in (('Q',Qd,QfD,QC,-1),('H',Hd,HfD,HC,1)):
    V=(SD==bad); F=fr(f)*V
    # (2): which frequencies of Q^C land on forbidden ones?
    XC=np.abs(fr(fC)); mn=10**9
    # smallest |(n,k)| among frequencies with S^C allowed and S^D forbidden
    nn=(nf[:,None]+N1*kf[None,:])%Nt
    forb=(SD[nn,:]==bad)&(SC!=bad)
    big=np.maximum(np.abs(nf)[:,None],np.abs(kf)[None,:])
    mn=big[np.any(forb,axis=2)].min()
    w,it=solve(tD,V,F)
    corr=tD*inv(w); fD=f-corr
    e=np.sqrt(np.sum(np.abs(fr(fD)*V)**2))
    res[name]=fD
    print('  %s: error before correction (l2) %.2e, min |(n,k)| of a frequency landing on a forbidden one: %d (claim >= N_1/4-L=%.0f); CG it=%d; sup of correction %.2e; forbidden part after %.1e; active part on (F^C)^[r_1]: %.1e'%(name,np.sqrt(np.sum(np.abs(F)**2)),mn,N1/4-L,it,np.max(np.abs(corr)),e,np.max(np.abs((fD-ff)[DD<=r1]))))
QD,HD=res['Q'],res['H']; xD,yD=QD-QfD,HD-HfD
# ---- step E
Kn=[0,B//2]
avgn=lambda f: sum(np.roll(f,k,axis=1) for k in Kn)/len(Kn)
phi0=avgn(xD*yD)
mu=step((DD-2*r1/5)/(r1/5))
den=avgn(mu)
phi=np.where(den>0,-phi0*mu/np.where(den>0,den,1),0.0)
print('step E: |phi_0|=%.3f |phi|=%.3f, avg_n phi+phi_0: %.1e, int phi=%.2e, phi on F^(2): %.1e, phi_0 where den=0: %.1e'%(np.max(np.abs(phi0)),np.max(np.abs(phi)),np.max(np.abs(avgn(phi)+phi0)),np.mean(phi),np.max(np.abs(phi[DD<=2*r1/5])),np.max(np.abs(phi0[den==0])) if np.any(den==0) else 0))
# Lemma 3.4 with an explicit partition: "near/far" the two pieces of F.  Q:=P-fibres of (t,b).
Q=Nt//P                                       # t=i/Nt, t+j/P = i+jQ
ph=phi.reshape(P,Q,B)                         # index j (sheet number), i0, b
tt=t.reshape(P,Q)
D0=(dc(tt)-w0)[:,:,None]*np.ones(B)
aa=(np.arange(Nt)%A).reshape(P,Q)             # a is constant on P-fibres because P|N_1:
assert np.all(aa==aa[0])
D1=np.where(np.isin(np.arange(B),[1,2])[None,None,:],(dc(tt-c[aa])-w1)[:,:,None],1.0)
nuF3=((np.minimum(D0,D1)<=3*r1/5).sum(0)).max(); print('  nu_P(F^(3))=%d <= 2s=%d'%(nuF3,2*s))
def solver(J):
    # Lemma 3.2: right inverse phi -> (A_0,A_1) on Z/P, phi=0 on J, sum phi=0
    J=list(J); zs=[f/P for f in J]; gg=[x for x in range(P) if x not in J][:2*s-len(J)]; zs+= [(x+1/3)/P for x in gg]
    j=np.arange(P)/P
    B0=np.prod([2*np.sin(np.pi*(j-z)) for z in zs],axis=0); B1=np.prod([2*np.sin(2*np.pi*(j-z)) for z in zs],axis=0)
    B0[J]=0; B1[J]=0
    r=np.arange(P); E=np.exp(-2j*np.pi*np.outer(r,np.arange(P))/P)
    con=[]
    for q in range(-s,s+1): con.append(np.concatenate([E[q%P],np.zeros(P)])); con.append(np.concatenate([np.zeros(P),E[(2*q)%P]]))
    for f in J:
        e=np.zeros(2*P,complex); e[f]=1; con.append(e); e=np.zeros(2*P,complex); e[P+f]=1; con.append(e)
    con=np.array(con); con=np.vstack([con.real,con.imag])
    u,sv,vt=np.linalg.svd(con); rk=(sv>1e-9).sum(); N=vt[rk:].T        # admissible (A_0,A_1)
    M=np.hstack([np.diag(B0),np.diag(B1)])@N
    X=N@np.linalg.pinv(M,rcond=1e-10)
    # check: range = {phi=0 on J, sum=0}
    test=np.eye(P); test[J]=0; 
    pr=np.eye(P); pr[J]=0; mJ=np.ones(P); mJ[J]=0
    tst=pr-np.outer(mJ,mJ)/mJ.sum()@np.eye(P)
    err=np.max(np.abs(np.hstack([np.diag(B0),np.diag(B1)])@X@tst-tst))
    return X[:P],X[P:],B0,B1,err
def alphas(J):
    _,_,B0,_,_=solver(J)
    a2=B0**2/np.mean(B0**2)
    Jc=[x for x in range(P) if x not in J]
    rr=range(-2*s,2*s+1); C=np.array([[np.exp(-2j*np.pi*q*x/P)/P for x in Jc] for q in rr]); y=np.array([1.0 if q==0 else 0.0 for q in rr])
    v=np.linalg.lstsq(np.vstack([C.real,C.imag]),np.concatenate([y,0*y]),rcond=None)[0]
    a1=np.zeros(P); a1[Jc]=v; return a1,a2
def cover(lo,hi):
    # smooth weights: near0(orbit)=1 if a point of the orbit is in {D0<=lo}, 0 if none in {D0<=hi}
    n0=1-step((D0.min(0)-lo)/(hi-lo)); n1=1-step((D1.min(0)-lo)/(hi-lo)); j0=D0.argmin(0); j1=D1.argmin(0)
    return n0,n1,j0,j1
def pieces(lo,hi):
    n0,n1,j0,j1=cover(lo,hi); L_=[]
    for u0 in (0,1):
        for u1 in (0,1):
            om=(n0 if u0 else 1-n0)*(n1 if u1 else 1-n1)
            L_.append((u0,u1,om,j0,j1))
    return L_
cache={}; cacheA={}
def Jof(u0,u1,j0,j1):
    J=set(); 
    if u0: J.add(int(j0))
    if u1: J.add(int(j1))
    return tuple(sorted(J))
lam=np.sqrt(np.max(np.abs(ph)))
# first pair (alpha_1,alpha_2) with the cover for F^(2) c F^(3)
al1=np.zeros((P,Q,B)); al2=np.zeros((P,Q,B))
for u0,u1,om,j0,j1 in pieces(2*r1/5,3*r1/5):
    for i0,bb in zip(*np.nonzero(om)):
        J=Jof(u0,u1,j0[i0,bb],j1[i0,bb])
        if J not in cacheA: cacheA[J]=alphas(J)
        al1[:,i0,bb]+=om[i0,bb]*cacheA[J][0]; al2[:,i0,bb]+=om[i0,bb]*cacheA[J][1]
phb=ph.mean(0)
pairs=[(phb[None]*al1/lam,lam*al2,'pi2')]
psi=ph-phb[None]*al1*al2
errs=0
for u0,u1,om,j0,j1 in pieces(r1/5,2*r1/5):
    A0=np.zeros((P,Q,B)); A1=A0.copy(); B0=A0.copy(); B1=A0.copy()
    for i0,bb in zip(*np.nonzero(om)):
        J=Jof(u0,u1,j0[i0,bb],j1[i0,bb])
        if J not in cache: cache[J]=solver(J); errs=max(errs,cache[J][4])
        X0,X1,b0,b1,_=cache[J]
        # smooth cut-off omega~ : here the constant functions b0,b1 are used where omega>0 with sqrt(omega) in both factors
        so=np.sqrt(om[i0,bb]); v=psi[:,i0,bb]
        A0[:,i0,bb]=so*(X0@v)/lam; A1[:,i0,bb]=so*(X1@v)/lam; B0[:,i0,bb]=lam*so*b0; B1[:,i0,bb]=lam*so*b1
    pairs+= [(A0,B0,'pi0'),(A1,B1,'pi1')]
print('  Lemma 3.2: %d index sets J, solver error %.1e'%(len(cache),errs))
tot=sum(x*y for x,y,_ in pairs)
print('  n_c=%d pairs; max|sum A_nu B_nu - phi|=%.1e'%(len(pairs),np.max(np.abs(tot-ph))))
pat={'pi0':pi0,'pi1':pi1,'pi2':pi2}; worst=0; wz=0
for x,y,nm in pairs:
    Fx=np.abs(fr(x.reshape(Nt,B))); Fy=np.abs(fr(y.reshape(Nt,B))); p_=pat[nm]
    bx=(p_==-1)[:,None]*np.ones(B,bool); by=(p_==1)[:,None]*np.ones(B,bool)
    if nm=='pi2': bx=bx.copy(); by=by.copy(); bx[0,0]=True; by[0,0]=False
    worst=max(worst,Fx[bx].max(),Fy[by].max())
    z=(np.minimum(D0,D1)<=r1/5); wz=max(wz,np.max(np.abs(x[z])),np.max(np.abs(y[z])))
print('  spectra of A_nu, B_nu respect pi^0,pi^1,pi^2 (with the (0,0) exception): max forbidden coefficient %.1e; values on F^(1): %.1e'%(worst,wz))
print('  bound: max|A|,|B| / |phi|^(1/2) = %.2f'%(max(max(np.max(np.abs(x)),np.max(np.abs(y))) for x,y,_ in pairs)/lam))
s6=avgn(xD*yD+tot.reshape(Nt,B)); print('  (S6) for the new state: max|avg_{K_+}(x_+ y_+)|=%.1e'%np.max(np.abs(s6)))
FQ,FH=np.abs(fr(QD)),np.abs(fr(HD)); print('  (S1) for k_{b+}=0: max forbidden coefficient Q %.1e, H %.1e'%(FQ[SD==-1].max(),FH[SD==1].max()))
# (S5) counts nu_M(F_+^sharp) for M=27,81,...
Fsh=np.zeros((Nt,B),bool)
for k in Kn: Fsh|=np.roll(DD<=0,k,axis=1)
M=P
while M<=Nt:
    if Nt%M==0:
        print('   nu_%d(F_+^sharp)/%d = %.4f'%(M,M,Fsh.reshape(M,Nt//M,B).sum(0).max()/M),end=';')
    M*=3
print(); print('time %.0fs'%(time.time()-t0))
