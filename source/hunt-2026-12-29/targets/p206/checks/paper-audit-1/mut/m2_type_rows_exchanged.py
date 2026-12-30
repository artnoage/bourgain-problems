import sys; sys.path.insert(0,'..')
"""Toy I: Steps B and C of Prop 5.3 in EXACT arithmetic over F_q (all variables in finite groups, |K|=4, sigma=2, the true gadget R=8,l=10).
Checks: (5.6),(5.7), Table 2 (all frequencies), Table 3 (all frequencies), claim 5.7(3) (flux exactly 0), 5.7(4) (frozen set)."""
import numpy as np, itertools, random, sys
from fractions import Fraction as Fr
from sec4_exact import solve            # exact linear solver
seed=int(sys.argv[1]) if len(sys.argv)>1 else 0
rng=random.Random(seed); 
q=2147483029                                   # placeholder, replaced below
def isprime(n):
    if n%2==0: return n==2
    d=n-1;r=0
    while d%2==0: d//=2;r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
# ---- gadget over Q, then reduced mod q
R,l=8,10; pts=list(itertools.product((1,-1),repeat=l)); om=[R*w[0]+sum(w[1:]) for w in pts]; Z=[i for i,o in enumerate(om) if o==1]; n0=2**l
mm={i:(Fr(1,2*R) if pts[i][0]==1 else Fr(R-1,2*R)) for i in Z}
psi=lambda j,w: 1 if j==0 else w[j-1]
GM=[[Fr(sum(psi(i,pts[z])*psi(j,pts[z]) for z in Z),n0) for j in range(l+1)] for i in range(l+1)]
AA=[[Fr(int(i==j))-GM[i][j] for j in range(l+1)] for i in range(l+1)]
a1=solve(AA,[Fr(0),Fr(-1,R)]+[Fr(0)]*(l-1)); a0=solve(AA,[Fr(1)]+[Fr(0)]*l); Zs=set(Z)
lam=[Fr(0) if i in Zs else a1[0]+sum(x*y for x,y in zip(a1[1:],w)) for i,w in enumerate(pts)]
lam0=[Fr(0) if i in Zs else a0[0]+sum(x*y for x,y in zip(a0[1:],w)) for i,w in enumerate(pts)]
mu2=(sum(x*x for x in lam)/n0)/(1-Fr(l,n0))
order=4*5*13
q=(2**31-1)//order*order+1
def okq(q): return isprime(q) and pow(mu2.numerator*pow(mu2.denominator,q-2,q)%q,(q-1)//2,q)==1 and q%4==1
while not (q<2**31 and okq(q)): q-=order
inv=lambda x: pow(int(x)%q,q-2,q)
F=lambda f: f.numerator%q*inv(f.denominator)%q
def sqrtmod(a):
    # Tonelli-Shanks
    Q_,S=q-1,0
    while Q_%2==0: Q_//=2;S+=1
    z=2
    while pow(z,(q-1)//2,q)!=q-1: z+=1
    M,c,t,r=S,pow(z,Q_,q),pow(a,Q_,q),pow(a,(Q_+1)//2,q)
    while t!=1:
        i,tt=0,t
        while tt!=1: tt=tt*tt%q;i+=1
        b=pow(c,1<<(M-i-1),q); M,c=i,b*b%q; t,r=t*c%q,r*b%q
    return r
mu=sqrtmod(F(mu2)); g=np.random.default_rng(seed)
W1=np.array([w[0] for w in pts]); lamq=np.array([F(x) for x in lam]); lam0q=np.array([F(x) for x in lam0]); mq=np.array([F(mm[i])*n0*2%q if i in Zs else 0 for i in range(n0)]); onec=np.array([0 if i in Zs else 1 for i in range(n0)]); omq=np.array(om)%q
# v = (w, w0), w0=+1 first half, -1 second half
chi =np.concatenate([(lamq+onec*mu*W1)%q,        (mq+lamq-onec*mu*W1)%q])        # delta part on Z^- (w0=-1)
chip=np.concatenate([(mq+lamq-onec*mu*W1)%q,     (lamq+onec*mu*W1)%q])
chi0=np.concatenate([lam0q]*2); omega=np.concatenate([omq]*2); inZ=np.concatenate([1-onec]*2).astype(bool); Zp=np.concatenate([1-onec,0*onec]).astype(bool); Zm=np.concatenate([0*onec,1-onec]).astype(bool)
ff=(~inZ).astype(np.int64); nW=2*n0; iW=inv(nW); EW=lambda f: int(np.sum(f%q)%q)*iW%q
assert EW(chi)==EW(chip)==EW(chi0)==1 and EW(chi*chip%q)==0 and EW(chi*omega%q)==EW(chip*omega%q)==EW(chi0*omega%q)==0 and not chi[Zp].any() and not chip[Zm].any() and not chi0[inZ].any()
cW=[np.concatenate([[w[j] for w in pts]]*2) for j in range(l)]
assert all(EW(f*w%q)==0 for f in (chi,chip,chi0) for w in cW)
print('field F_q, q =',q,'; gadget R=8,l=10: all identities of Lemma 4.4 exact in F_q')
# ---- base grid: t(6) a'(2) a''(4,4) aQ(2,2) aH(2,2) u(5) w(13)
sh=(6,2,4,4,2,2,2,2,5,13); It,Iap,I1,I2,Iq1,Iq2,Ih1,Ih2,Iu,Iw=np.indices(sh)
M=2; tt=It/6+0.011; ap=Iap/2+0.017; w=(Iw+0.37)/13
Pp=[tt,ap,(2*I1/4)%1,(2*I2/4)%1]+[np.zeros(sh)]*4
eps=0.03
Ms=[6]+[M]*7                                   # finer cells in t, so that whole sheets can be frozen
xi=[M*w]+[Mi*p+w for Mi,p in zip(Ms,Pp)]; near=lambda z: np.abs(z-np.round(z))
wall=np.any([near(z)<eps for z in xi],axis=0)
fl=[np.floor(Mi*p+w).astype(int) for Mi,p in zip(Ms,Pp)]; lift=[p-(f==Mi) for Mi,p,f in zip(Ms,Pp,fl)]; cellidx=[np.floor(M*w).astype(int)]+[f%Mi for Mi,f in zip(Ms,fl)]
lab=lambda a,pt: np.mod(np.rint(2*(a-pt/2)).astype(int),2)
k1,k2=lab(I1/4,lift[2]),lab(I2/4,lift[3]); kq1,kq2,kh1,kh2=Iq1,Iq2,Ih1,Ih2
assert np.abs((I1/4-lift[2]/2-k1/2+.5)%1-.5).max()<1e-9
cell=np.zeros(sh,int)
for c in cellidx[:5]: cell=cell*6+c            # (the 4 doubled variables of a^Q,a^H have p=0, nothing to add)
kap=2*k1+k2; kQ=2*kq1+kq2; kH=2*kh1+kh2
print('grid points',cell.size,' cells',len(np.unique(cell)),' wall points',int(wall.sum()),' max walls in a 13-fibre',int(wall.sum(axis=-1).max()))
# translations by K-hat
def tr(f,z):
    s=(2*z[0],2*z[1],z[2],z[3],z[4],z[5]); return np.roll(f,[-i for i in s],axis=(2,3,4,5,6,7))
Khat=list(itertools.product((0,1),repeat=6))
for z in Khat: 
    assert np.array_equal(tr(wall,z),wall) and np.array_equal(tr(cell,z),cell) and np.array_equal(tr(k1,z),k1^z[0]) and np.array_equal(tr(kq2,z),kq2^z[3])
# state: x,y on (t,a',a'') with avg_K(xy)=0; frozen part: t index 0, and (t index 3, a''_1 in {0,1}) partly frozen
half=inv(2); quarter=inv(4)
X0=np.zeros((6,2,4,4),dtype=np.int64); Y0=X0.copy()
for i,j,a,b in itertools.product(range(6),range(2),range(2),range(2)):
    if i==0: continue
    orb=[(a+2*c,b+2*d) for c in (0,1) for d in (0,1)]; xs=[rng.randrange(q) for _ in orb]; ys=[rng.randrange(q) for _ in orb]
    if i in (2,3): xs[0]=ys[0]=xs[1]=ys[1]=0      # sheets kappa_1=0 frozen: n_U=2
    if i in (4,5): xs[0]=ys[0]=0                  # one frozen sheet: n_U=3
    if i==1: xs=[0,0,0,xs[3]]; ys=[0]*4           # only one free sheet: n_U=1, x y = 0 there
    k=next(z for z in (3,2) if xs[z]); ys[k]=-sum(xs[z]*ys[z] for z in range(4) if z!=k)*inv(xs[k])%q
    for z,o in enumerate(orb): X0[(i,j)+o]=xs[z]; Y0[(i,j)+o]=ys[z]
ex=lambda f: np.broadcast_to(f[...,None,None,None,None,None,None],sh)
x,y=ex(X0),ex(Y0)
# U, x0,y0,q0,h0 cell by cell (constant on sheets)
inU=np.zeros(sh,bool); xo=np.zeros(sh,np.int64); yo=xo.copy(); q0=xo.copy(); h0=xo.copy(); nU=xo.copy(); Glist=[]
sheetid=kap*16+kQ*4+kH; off=~wall
def zero_sum():
    """x0,y0 in Z/4 with sum 0"""
    while True:
        a=[rng.randint(-4,4) for _ in range(4)]; b=[rng.randint(-4,4) for _ in range(4)]
        if rng.random()<.3: a[rng.randrange(4)]=0
        if rng.random()<.3: b[rng.randrange(4)]=0
        yield a,b
def spread(v):
    s=[0]*4
    if v==0: return s
    # mean v/4 with values 0,+-1
    while True:
        s=[rng.choice((-1,0,1)) for _ in range(4)]
        if sum(s)==v: return s
gid=np.full(sh,-1); gtype={}; gtau={}
for c in np.unique(cell[off]):
    m=(cell==c)&off
    U=[]
    for kk in range(4):
        s=m&(kap==kk)
        if s.any() and (x[s].any() or y[s].any()): U.append(kk); inU[s]=True
    nU[m]=len(U)
    if not U: continue
    for a,b in zero_sum():
        a=[a[k] if k in U else 0 for k in range(4)]; b=[b[k] if k in U else 0 for k in range(4)]
        if sum(p*r for p,r in zip(a,b))==0 and (any(a) or rng.random()<.05): break
    qq=[spread(v) for v in a]; hh=[spread(v) for v in b]; P1=[];M1=[];sg=[]
    for kk in range(4):
        xo[m&(kap==kk)]=a[kk]*quarter%q; yo[m&(kap==kk)]=b[kk]*quarter%q
        for i in range(4):
            q0[m&(kap==kk)&(kQ==i)]=qq[kk][i]; h0[m&(kap==kk)&(kH==i)]=hh[kk][i]
            for j in range(4):
                z=(kk,i,j); pr=qq[kk][i]*hh[kk][j]
                if pr==1: P1.append(z)
                elif pr==-1: M1.append(z)
                elif qq[kk][i]: sg.append(('Q',z))
                elif hh[kk][j]: sg.append(('H',z))
    assert len(P1)==len(M1); rng.shuffle(M1)
    sel=lambda z: m&(kap==z[0])&(kQ==z[1])&(kH==z[2])
    for z,zz in zip(P1,M1):
        G=len(gtype); gid[sel(z)]=G; gid[sel(zz)]=G; t1=qq[z[0]][z[1]]==qq[zz[0]][zz[1]]; assert t1!=(hh[z[0]][z[2]]==hh[zz[0]][zz[2]])
        gtype[G]=1 if t1 else 2; d=[z[i]^zz[i] for i in range(3)]; gtau[G]=(d[0]>>1,d[0]&1,d[1]>>1,d[1]&1,d[2]>>1,d[2]&1)
    for ty,z in sg: G=len(gtype); gid[sel(z)]=G; gtype[G]=ty; gtau[G]=(0,)*6
q0%=q; h0%=q
print('gadgets:',len(gtype),{k:list(gtype.values()).count(k) for k in (1,2,'Q','H')},' n_U values',sorted(set(nU[off].tolist())))
def avgK(f): return sum(tr(f,z) for z in Khat)%q
assert not avgK(q0*h0%q)[off].any(); print('(5.6) sum over K-hat of q0*h0 = 0: exact')
# (4) carriers
la=rng.randrange(1,q); ila=inv(la); Uu=inU.astype(np.int64)
qs=(q0-xo)%q; hs=(h0-yo)%q; ex_=(x-xo)%q*off; ey_=(y-yo)%q*off; r=(x*y-xo*yo)%q*off
assert not (ex_*(1-Uu)).any() and not (ey_*(1-Uu)).any()
A={1:(-la*qs)%q,2:ex_*ila%q}; B={1:ey_*ila%q,2:(-la*hs)%q}; taus=[(0,1),(1,0),(1,1)]
invn=np.array([0]+[inv(i) for i in range(1,5)])[nU]
for tau in taus:
    z=tau+(0,0,0,0); ot=Uu*tr(Uu,z); A[tau]=la*ot%q; B[tau]=(-ot*((r-tr(r,z))%q)%q)*(ila*invn%q)%q
tot=sum(A[n]*B[n]%q for n in A)%q; assert np.array_equal(tot,(-(qs*ey_%q)-(ex_*hs%q)-r)%q*off)
xh0=(x+qs)%q*off; yh0=(y+hs)%q*off
assert np.array_equal((xh0*yh0+tot)%q*off,q0*h0%q*off); print('(5.7) avg_b(xhat yhat) = q0 h0: exact, |K| = 4, n_U values',sorted(set(nU[off].tolist())))
# walls: c_W (spectrum {0} u {S_13=1}, mean 1, zero on walls), c_W' (S_13=-1);  labels c_S(u,t), c_S'
z5=pow(next(h for h in range(2,99) if pow(h,(q-1)//5,q)!=1),(q-1)//5,q); z13=pow(next(h for h in range(2,99) if pow(h,(q-1)//13,q)!=1),(q-1)//13,q)
def solve_mod(A,b):
    A=[[int(v)%q for v in r]+[int(c)%q] for r,c in zip(A,b)]; n=len(A[0])-1; piv=[]; rk=0
    for c in range(n):
        p=next((i for i in range(rk,len(A)) if A[i][c]),None)
        if p is None: continue
        A[rk],A[p]=A[p],A[rk]; iv=inv(A[rk][c]); A[rk]=[v*iv%q for v in A[rk]]
        for i in range(len(A)):
            if i!=rk and A[i][c]: f=A[i][c]; A[i]=[(v-f*w_)%q for v,w_ in zip(A[i],A[rk])]
        piv.append(c); rk+=1
    assert not any(r[n] for r in A[rk:]),'no solution'
    s=[rng.randrange(q) if c not in piv else 0 for c in range(n)]
    for i,c in enumerate(piv): s[c]=(A[i][n]-sum(A[i][j]*s[j] for j in range(n) if j not in piv))%q
    return s
def wallfun(Nq,z,sgn,zeros):
    leg={k*k%Nq for k in range(1,Nq)}; fr=[k for k in range(1,Nq) if (k in leg)==(sgn==1)]
    s=solve_mod([[pow(z,k*j%Nq,q) for k in fr] for j in zeros],[-1]*len(zeros)) if zeros else [rng.randrange(q) for _ in fr]
    return np.array([(1+sum(s[i]*pow(z,k*j%Nq,q) for i,k in enumerate(fr)))%q for j in range(Nq)])
cW_=np.zeros(sh,np.int64); cWp=cW_.copy()
key=np.zeros(sh,int)
for i in range(13): key[...]+= wall[...,i][...,None]*(1<<i)
seen={}
pk=(It*2+Iap)*4+(I1%2)*2+(I2%2)                   # p  (invariant under K-hat)
for v in np.unique(pk):
    m0=pk==v; zs=[i for i in range(13) if (wall&m0&(Iw==i)).any()]
    c_=wallfun(13,z13,1,zs); cp_=wallfun(13,z13,-1,zs); cW_[m0]=c_[Iw[m0]]; cWp[m0]=cp_[Iw[m0]]
c1=wallfun(5,z5,1,[0]); c1p=wallfun(5,z5,-1,[0]); lbl=(Iu-It)%5; on=(lbl!=0)
c=c1[lbl]*cW_%q; cp=c1p[lbl]*cWp%q; assert not c[wall].any() and not cp[wall].any() and not c[~on].any()
# ---- Table 2
def dft(f,ax,N):
    zz={2:q-1,4:pow(next(h for h in range(2,99) if pow(h,(q-1)//2,q)!=1),(q-1)//4,q),5:z5,13:z13}[N]
    Mx=np.array([[pow(zz,(-i*j)%N,q) for j in range(N)] for i in range(N)]); f=np.moveaxis(f,ax,-1); out=np.zeros_like(f)
    for i in range(N): 
        s=np.zeros(f.shape[:-1],np.int64)
        for j in range(N): s=(s+f[...,j]*Mx[i,j])%q
        out[...,i]=s
    return np.moveaxis(out,-1,ax)
def full(f,axes=((2,4),(3,4),(4,2),(5,2),(6,2),(7,2),(8,5),(9,13))):
    for ax,N in axes: f=dft(f,ax,N)
    return f
Qev=(Iq1==0)&(Iq2==0); Hev=(Ih1==0)&(Ih2==0)                     # now indices are frequencies
S5=lambda k: np.isin(k,(1,4)); S13=lambda k: np.isin(k,[j*j%13 for j in range(1,13)])
Kp=((Iu==0)|S5(Iu))&((Iw==0)|S13(Iw))&((Iu>0)|(Iw>0)); Km=((Iu==0)|~S5(Iu))&((Iw==0)|~S13(Iw))&((Iu>0)|(Iw>0)); assert not (Kp&Km).any()
Sn={}
s0=np.ones(sh,int); s0[Qev&~Hev]=-1; s0[Qev&Hev&Km]=-1; Sn[0]=s0
s1=np.ones(sh,int); s1[Qev]=-1; Sn[1]=s1; s2=np.ones(sh,int); s2[~Hev]=-1; Sn[2]=s2
for tau in taus: s_=np.ones(sh,int); s_[(I1*tau[0]+I2*tau[1])%2==1]=-1; Sn[tau]=s_
Qm={0:((c-1)%q*x+c*qs)%q,**{n:c*A[n]%q for n in A}}; Hm={0:((cp-1)%q*y+cp*hs)%q,**{n:cp*B[n]%q for n in B}}
bad=0; nz=0
for n in Qm:
    a=full(Qm[n]); b=full(Hm[n]); 
    if n==0:
        k0=Qev&Hev&(Iu==0)&(Iw==0); assert not a[k0].any() and not b[k0].any()   # k_new=0 part of the new terms is 0
    bad+=int(np.count_nonzero(a[Sn[n]==-1]))+int(np.count_nonzero(b[Sn[n]==1])); nz+=int(np.count_nonzero(a))+int(np.count_nonzero(b))
print('Table 2: non-zero coefficients',nz,', on the wrong side:',bad); assert bad==0
# ---- Step C  (x^B = c xhat, y^B = c' yhat, no negligible terms)
th1=np.zeros(sh,np.int64); th2=th1.copy(); sheetkey=pk*65+Iu*13+Iw
cls=g.integers(0,5,sheetkey.max()+1)[sheetkey]; r1=g.integers(1,q,sheetkey.max()+1)[sheetkey]; 
th1=np.select([cls==0,cls==1,cls==2,cls==3,cls==4],[0*r1,r1,0*r1+1,0*r1+1,0*r1+1]); th2=np.select([cls==3,cls==4],[r1,0*r1+1],0*r1); live=off&on; th1=th1*live; th2=th2*live
modes=[0]+list(A); xB={0:c*xh0%q,**{n:c*A[n]%q for n in A}}; yB={0:cp*yh0%q,**{n:cp*B[n]%q for n in B}}
badsign=badflux=badfro=0; nzc=0; chars=[(0,)*(l+1)]
Wc=[np.concatenate([[w[j] for w in pts]]*2) for j in range(l)]+[np.concatenate([np.ones(n0,int),-np.ones(n0,int)])]
def character(k): 
    f=np.ones(nW,int)
    for i,b in enumerate(k): 
        if b: f=f*Wc[i]
    return f%q
def inC0(k): return sum(k)==1 and k[-1]==0
testk=[tuple(int(i==j) for i in range(l+1)) for j in range(l+1)]+[tuple(rng.randint(0,1) for _ in range(l+1)) for _ in range(12)]+[(1,)+(0,)*(l-1)+(1,),(1,1)+(0,)*(l-1)]; testk=[k for k in dict.fromkeys(testk) if any(k)]
lp=rng.randrange(1,q); ilp=inv(lp); iaf=inv(EW(ff))
gl=list(gtype); rng.shuffle(gl); done={1:0,2:0,'Q':0,'H':0}
for G in gl:
    ty=gtype[G]
    if done[ty]>=2: continue
    done[ty]+=1; tau=gtau[G]; idx=np.nonzero(gid==G); 
    flat=np.ravel_multi_index(idx,sh); T1,T2=th1[idx][:,None],th2[idx][:,None]
    Xv=(1+T1*(((1-T2)%q*((chi0-1)%q)+T2*((chi-1)%q))%q))%q; Xpv=(1+T1*(((1-T2)%q*((chi0-1)%q)+T2*((chip-1)%q))%q))%q; Psv=(1-T1*omega)%q
    s=(2*tau[0],2*tau[1],tau[2],tau[3],tau[4],tau[5]); jd=list(idx)
    for ax,d,N in zip(range(2,8),s,(4,4,2,2,2,2)): jd[ax]=(idx[ax]+d)%N
    pos={f:i for i,f in enumerate(flat)}; pt=np.array([pos[f] for f in np.ravel_multi_index(jd,sh)])      # partner under tau
    ev=lambda f: (f+f[pt])*half%q; od=lambda f: (f-f[pt])*half%q
    xg={n:xB[n][idx] for n in modes}; yg={n:yB[n][idx] for n in modes}; xhg={0:xh0[idx],**{n:A[n][idx] for n in A}}; yhg={0:yh0[idx],**{n:B[n][idx] for n in B}}
    mean=lambda f: np.sum(f,axis=1)%q*iW%q
    m1=mean(Xv*Xpv%q); m2=mean(Psv*Psv%q)
    if ty in (1,2):
        a_ev_b_od=sum(ev(xhg[n])*od(yhg[n])%q for n in modes)%q; a_od_b_ev=sum(od(xhg[n])*ev(yhg[n])%q for n in modes)%q
        Gam=(m1*a_ev_b_od+m2*a_od_b_ev)%q if ty==1 else (m1*a_od_b_ev+m2*a_ev_b_od)%q
        AG=(c[idx]*lp%q)[:,None]*ff%q; BG=(-(cp[idx]*Gam%q)*(ilp*iaf%q)%q)[:,None]*ff%q
        XC={n:(ev(xg[n])[:,None]*Xv+od(xg[n])[:,None]*Psv)%q if ty==1 else (od(xg[n])[:,None]*Xv+ev(xg[n])[:,None]*Psv)%q for n in modes}
        YC={n:(od(yg[n])[:,None]*Xpv+ev(yg[n])[:,None]*Psv)%q if ty==1 else (ev(yg[n])[:,None]*Xpv+od(yg[n])[:,None]*Psv)%q for n in modes}
    elif ty=='Q': AG=BG=np.zeros((len(flat),nW),np.int64); XC={n:xg[n][:,None]*Xv%q for n in modes}; YC={n:yg[n][:,None]*Psv%q for n in modes}
    else: AG=BG=np.zeros((len(flat),nW),np.int64); XC={n:xg[n][:,None]*Psv%q for n in modes}; YC={n:yg[n][:,None]*Xpv%q for n in modes}
    flux=(sum(mean(XC[n]*YC[n]%q) for n in modes)+mean(AG*BG%q))%q; badflux+=int(np.count_nonzero(flux))
    fz=(th1[idx]==1)[:,None]&inZ                       # W_G in the finite model: theta_1=1, v in Z
    # product 0 for all values of all b's: here x = X-part * sum rho A + ..., and one of the two factors vanishes identically
    xx=np.any([XC[n]!=0 for n in modes]+[AG!=0],axis=0); yy=np.any([YC[n]!=0 for n in modes]+[BG!=0],axis=0); badfro+=int(np.count_nonzero(xx&yy&fz)); z2=(th2[idx]==0)[:,None]&fz; badfro+=int(np.count_nonzero((xx|yy)&z2))
    # Table 3: frequencies in v (tested characters) and in (a'',aQ,aH) (complete)
    ptau=sum(a_*b_ for a_,b_ in zip((I1,I2,Iq1,Iq2,Ih1,Ih2),tau))%2           # khat.tau
    def spec(vals):
        f=np.zeros(cell.size,np.int64); f[flat]=vals; return full(f.reshape(sh),((2,4),(3,4),(4,2),(5,2),(6,2),(7,2)))
    for k in testk:
        ch=character(k); sk=-1 if inC0(k) else 1; e_=np.where(ptau==0,1,-1)
        Sg={1:-sk*e_,2:sk*e_,'Q':sk*np.ones(sh,int),'H':-sk*np.ones(sh,int)}[ty]
        for n in (0,1,2,taus[2]):
            a=spec(mean((XC[n]-xg[n][:,None])%q*ch%q)); b=spec(mean((YC[n]-yg[n][:,None])%q*ch%q)); badsign+=int(np.count_nonzero(a[Sg==-1])+np.count_nonzero(b[Sg==1])); nzc+=int(np.count_nonzero(a)+np.count_nonzero(b))
    # k_v = 0 part of the gadget terms is 0:
    for n in modes: badsign+=int(np.count_nonzero(mean((XC[n]-xg[n][:,None])%q))+np.count_nonzero(mean((YC[n]-yg[n][:,None])%q)))
    if ty in (1,2):
        for k in testk[:3]+[(0,)*(l+1)]:
            ch=character(k); a=spec(mean(AG*ch%q)); b=spec(mean(BG*ch%q)); badsign+=int(np.count_nonzero(a[ptau==1])+np.count_nonzero(b[ptau==0])); nzc+=int(np.count_nonzero(a)+np.count_nonzero(b))
print('Step C, gadgets tested',done,': Table 3 non-zero coefficients',nzc,', on the wrong side:',badsign,'; points with flux != 0:',badflux,'; frozen-set violations:',badfro)
assert badsign==badflux==badfro==0
