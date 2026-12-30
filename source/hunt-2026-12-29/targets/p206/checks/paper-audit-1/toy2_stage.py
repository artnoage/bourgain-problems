"""Toy II: ONE COMPLETE STAGE (Steps A-E) with small parameters, double precision.
P=27, a in Z/4 (K={0,1/2}), sigma=1, wall prime 5, gadget R=2,l=4, one step A, T=4 N1, N1=3^k, a=N1 t.
Old state (exact): S(n,k)=(-1)^n; Q=Qk+x, H=Hk+y with Qk Hk != 0 on F0 = two small arcs, int Qk Hk = 0, avg_K(xy)=0 exactly."""
import numpy as np, itertools, sys, time
from scipy.linalg import cho_factor, cho_solve, eigvalsh
kk=int(sys.argv[1]) if len(sys.argv)>1 else 6; pattern=sys.argv[2] if len(sys.argv)>2 else 'A'
P=27; N1=3**kk; Aord=4; T=Aord*N1; L=N1//16-1; q=5; s=4; R,l=2,4
t=np.arange(T)/T; ai=np.arange(T)%Aord              # a = N1 t mod 1 = i/4
fr=np.fft.fftfreq(T,1/T).astype(int)                # frequencies n
nabs=lambda n,P_: np.minimum(np.mod(n,P_),P_-np.mod(n,P_))
g=np.where(8*nabs(fr,P)<=P,-1,1); par=np.where(fr%2==0,1,-1); low=np.abs(fr)<=L
print(f'T={T} N1={N1} L={L} P={P} pattern {pattern}')
def step(x): x=np.clip(x,0,1); a=np.where(x>0,np.exp(-1/np.maximum(x,1e-300)),0); b=np.where(x<1,np.exp(-1/np.maximum(1-x,1e-300)),0); return a/(a+b)
def plateau(d,r1,r2): return 1-step((np.abs(d)-r1)/(r2-r1))       # 1 for |d|<=r1, 0 for |d|>=r2
cd=lambda x: x-np.round(x)
# ---------- old state
iota=0.4/54; F0=np.minimum(np.abs(cd(t)),np.abs(cd(t-.5)))
kap1=plateau(cd(t),0,iota); kap2=plateau(cd(t-.1*iota),.2*iota,.8*iota)
half=lambda f: np.roll(f,-T//2)
Qk=kap1+half(kap1); Hk=.5*(kap2-half(kap2)); assert abs((Qk*Hk).mean())<1e-17 and np.abs(Qk*Hk).max()>.4
tc=13/54; f=plateau(cd(t-tc),1/54,4/54); f=f+half(f); gg=plateau(cd(t-tc),1/54,3.7/54); gg=gg-half(gg)
if pattern=='A': vx,vy=np.array([1,.5]),np.array([.5,-1])                # pairs of type 1
else:            vx,vy=np.array([.5,-1]),np.array([1,.5])                # pairs of type 2
assert vx@vy==0
kap_a=(np.arange(Aord)>=Aord//2).astype(int)
x=f[:,None]*vx[kap_a]; y=gg[:,None]*vy[kap_a]                            # (t,a)
assert np.abs(x*y+np.roll(x*y,2,axis=1)).max()==0
def specviol(F,S): c=np.fft.fftn(F)/F.size; return np.abs(c[S]).max() if S.any() else 0.
print('old state: spectral error',specviol(Qk[:,None]+x,np.broadcast_to((par==-1)[:,None],x.shape)),specviol(Hk[:,None]+y,np.broadcast_to((par==1)[:,None],x.shape)))
# ---------- variables: w in Z/5, aQ,aH in Z/2.  arrays [t,a,aQ,aH,w]
M=54; w=np.arange(q)/q; ph=M*t[:,None]+w[None,:]; cellj=np.floor(ph).astype(int)%M            # [t,w]
eps,e2=.04,.1; zeta=plateau(cd(ph),eps,2*eps); assert ((zeta>0).sum(1)<=1).all()
leg=np.array([1,1,-1,-1,1]); kapq=np.fft.fft(leg).real/q                                        # S_5(0)=1
def Sop(b): return np.real(np.fft.ifft(np.fft.fft(b,axis=1)*leg,axis=1))
be=zeta/(1+1/q); bp=zeta/(1-1/q); c=(1-(be+Sop(be)))/(1-2*be.mean(1,keepdims=True)); cp=1-(bp-Sop(bp)); rho=1-zeta
print('walls: c/(1-zeta) in',(c/np.where(rho>0,rho,1))[rho>1e-3].min().round(3),(c/np.where(rho>0,rho,1))[rho>1e-3].max().round(3),' c=0 on walls',np.abs(c[zeta==1]).max(),np.abs(cp[zeta==1]).max())
E=lambda f,sh: np.broadcast_to(f.reshape(sh),(T,Aord,2,2,q))
X_,Y_=E(x,(T,Aord,1,1,1)),E(y,(T,Aord,1,1,1)); C_,Cp_,Rh=E(c,(T,1,1,1,q)),E(cp,(T,1,1,1,q)),E(rho,(T,1,1,1,q)); J=E(cellj,(T,1,1,1,q))
KA=E(kap_a,(1,Aord,1,1,1)); AQ=E(np.arange(2),(1,1,2,1,1)); AH=E(np.arange(2),(1,1,1,2,1))
U=~np.isin(J,[M-1,0,1,26,27,28]); assert np.abs(X_[~U]).max()==0 and np.abs(Y_[~U]).max()==0
sgn=np.where(J==13,1,-1); act=np.isin(J,[13,40]); xo=np.where(act,vx[KA],0); yo=np.where(act,sgn*vy[KA],0)
q0t=np.where(vx[:,None]==.5,[[1,0]],vx[:,None]*np.ones((1,2))); h0t=np.where(vy[:,None]==.5,[[1,0]],vy[:,None]*np.ones((1,2)))
q0=np.where(act,q0t[KA,AQ],0.); h0=np.where(act,sgn*h0t[KA,AH],0.)
tr=lambda F,z: np.roll(F,(2*z[0],z[1],z[2]),axis=(1,2,3)); Kh=list(itertools.product((0,1),repeat=3))
assert np.abs(sum(tr(q0*h0,z) for z in Kh)).max()==0
qs,hs=q0-xo,h0-yo; ex,ey=X_-xo,Y_-yo; r=X_*Y_-xo*yo; la=1.; ot=(U&tr(U,(1,0,0))).astype(float); nU=2
A={0:X_+qs,1:-la*qs,2:ex/la*U,3:la*ot}; B={0:Y_+hs,1:ey/la*U,2:-la*hs,3:-ot*(r-tr(r,(1,0,0)))/(la*nU)}
print('(5.7): |avg_b(xhat yhat) - q0 h0| =',np.abs(sum(A[m]*B[m] for m in A)-q0*h0).max())
# ---------- gadget R=2, l=4
W=np.array(list(itertools.product((1,-1),repeat=l+1))); om=R*W[:,0]+W[:,1:l].sum(1); w0=W[:,l]; Zp=(om==1)&(w0==1); Zm=(om==1)&(w0==-1); Zz=Zp|Zm; oc=(~Zz).astype(float)
mw=np.where(W[:,0]==1,1/(2*R),(R-1)/(2*R)); Ps=np.concatenate([np.ones((len(W),1)),W[:,:l]],1); Gm=(Ps*oc[:,None]).T@Ps/len(W)
lam=oc*(Ps@np.linalg.solve(Gm,np.eye(l+1)[1]*(-1/R))); lam0=oc*(Ps@np.linalg.solve(Gm,np.eye(l+1)[0])); mu=np.sqrt((lam**2).mean()/oc.mean())
chi=2**(l+1)*mw*Zm+oc*(lam+mu*w0*W[:,0]); chip=2**(l+1)*mw*Zp+oc*(lam-mu*w0*W[:,0]); chi0=oc*lam0; ff=oc
assert max(abs(chi.mean()-1),abs(chip.mean()-1),abs(chi0.mean()-1),abs((chi*chip).mean()),np.abs(np.concatenate([(chi[:,None]*W[:,:l]).mean(0),(chip[:,None]*W[:,:l]).mean(0),(chi0[:,None]*W[:,:l]).mean(0)])).max())<1e-13
chars=np.array([np.prod(np.where(np.array(k)==1,W,1),axis=1) for k in itertools.product((0,1),repeat=l+1)]); ks=list(itertools.product((0,1),repeat=l+1)); inC0=np.array([sum(k)==1 and k[-1]==0 for k in ks])
print('gadget: |Z| =',Zz.sum(),'of',len(W),' cond(I-G) =',np.linalg.cond(Gm).round(1))
th=lambda v,a,b: step((v-a)/(b-a)); T1,T2=th(Rh,e2,2*e2),th(Rh,3*e2,4*e2)
gad=[]
for j,sg in ((13,1),(40,-1)):
    pr={(k,a_,b_):q0t[k,a_]*sg*h0t[k,b_] for k,a_,b_ in Kh}; Pl=[z for z in Kh if pr[z]==1]; Mi=[z for z in Kh if pr[z]==-1]; assert len(Pl)==len(Mi)>0
    for z,zz in zip(Pl,Mi[::-1]): gad.append((j,1 if q0t[z[0],z[1]]==q0t[zz[0],zz[1]] else 2,z,zz))
    for z in Kh:
        if pr[z]==0 and q0t[z[0],z[1]]!=0: gad.append((j,'Q',z,z))
        if pr[z]==0 and h0t[z[0],z[2]]!=0: gad.append((j,'H',z,z))
print('gadgets:',[(j,ty,tuple(np.bitwise_xor(z,zz))) for j,ty,z,zz in gad])
sheet=lambda j,z: (J==j)&(KA==z[0])&(AQ==z[1])&(AH==z[2])
# ---------- corrections: P_V(theta z)=psi
zeroF=np.minimum(np.abs(cd(t)),np.abs(cd(t-.5)))<=1.1*iota
lo,hi=(13-.8+eps)/54,(14-eps)/54; tt=np.mod(t,.5); zeroW=(tt>=lo)&(tt<=hi)
def smooth_theta(zero):
    # smooth function in [0,1] with this zero set: product over arcs of 1-plateau
    th_=np.ones(T)
    for ce,r_ in ((0,1.1*iota),(.5,1.1*iota)): th_*=1-plateau(cd(t-ce),r_,r_+.35/54)
    if zero=='W':
        for ce in ((lo+hi)/2,(lo+hi)/2+.5): th_*=1-plateau(cd(t-ce),(hi-lo)/2,(hi-lo)/2+.35/54)
    return th_
thA,thD=smooth_theta('F'),smooth_theta('W'); assert (thA[zeroF]==0).all() and (thD[zeroF|zeroW]==0).all()
cnt=lambda z: z.reshape(P,-1).sum(0).max() if T%P==0 else None
print('zeros per 27-fibre: theta',cnt(thA==0),' theta_D',cnt(thD==0),'  |R^-| =',sum(1 for r_ in range(P) if 3*P<8*r_<5*P),' |R^0| =',7)
class Corr:
    def __init__(s_,theta,V,name):
        s_.V=np.where(V)[0]; s_.th=theta; h=np.fft.fft(theta)/T; Mx=h[(s_.V[:,None]-s_.V[None,:])%T]; s_.cf=cho_factor(Mx,lower=True,overwrite_a=False,check_finite=False)
        d=np.random.default_rng(0).normal(size=len(s_.V))+0j                      # inverse power iteration for the smallest eigenvalue
        for _ in range(30): d=cho_solve(s_.cf,d,check_finite=False); ev=1/np.linalg.norm(d); d=d*ev
        s_.c=ev; print(f'   positivity {name}: dim {len(s_.V)}, smallest eigenvalue {ev:.2e}')
    def __call__(s_,F):
        """F real array [t,...] -> F - theta*z with P_V(result)=0; acts for every value of the other variables"""
        sh=F.shape; F2=F.reshape(T,-1); h=np.fft.fft(F2,axis=0)/T; z=np.zeros_like(h); z[s_.V]=cho_solve(s_.cf,h[s_.V],check_finite=False)
        zz=np.fft.ifft(z*T,axis=0); return (F2-s_.th[:,None]*zz).reshape(sh)
if __name__=='__main__':
    t0=time.time()
    c1=Corr(thA,(~low)&(g==-1),'B,Q'); c2=Corr(thA,(~low)&(g==1),'B,H'); c1g=Corr(thD,(~low)&(g==-1),'C,Q'); c2g=Corr(thD,(~low)&(g==1),'C,H')
    cA=Corr(thA,(~low)&(g==-1)&(par==1),'A,Q'); cAh=Corr(thA,(~low)&(g==1)&(par==-1),'A,H')
    # S^D : pattern (sign for k even, sign for k odd) or 'par' for k_n=0
    kof=np.array([0,1,2,-1]); 
    def SD(pat):
        S=g.copy()
        for k in kof:
            n=fr[low]; v=par[low] if pat=='par' else np.full(low.sum(),pat[k%2]); S[(n+N1*k)%T]=v
        return S
    pats=['par',(1,1),(1,-1),(-1,1),(-1,-1)]; SDs={p:SD(p) for p in pats}; assert all((S[(-fr)%T]==S[fr%T]).all() for S in SDs.values())
    for p in pats:                                                      # claim (2) of Step D, by enumeration
        worst=10**9
        for k in kof:
            SC=np.where(low,par if p=='par' else p[k%2],g); npr=(fr+N1*k)%T
            for sg in (1,-1):
                b=(SC==sg)&(SDs[p][npr]==-sg); 
                if b.any(): worst=min(worst,np.maximum(np.abs(fr[b]),abs(k)).min())
        assert worst>=N1/4-L; print('   5.8(2), pattern',p,': smallest |(n,k)| of a wrong frequency',worst,'>= N1/4-L =',N1/4-L)
    DQ={p:Corr(thD,SDs[p]==-1,f'D,Q,{p}') for p in pats}; DH={p:Corr(thD,SDs[p]==1,f'D,H,{p}') for p in pats}
    print('matrices ready',round(time.time()-t0),'s',flush=True)
    fftk=lambda F: np.fft.fftn(F,axes=(1,2,3,4))
    kQ,kH,kw=np.arange(2),np.arange(2),np.fft.fftfreq(q,1/q).astype(int); S5=lambda k: leg[k%5]
    def tab_sign(mode):
        """sign table for (k,kQ,kH,kw) in this mode; mode=(b,G,kv,bG)"""
        b,G,kv,bG=mode; S=np.ones((4,2,2,q),int); k=np.arange(4)[:,None,None,None]; a_=kQ[None,:,None,None]; h_=kH[None,None,:,None]; w_=kw[None,None,None,:]
        if G is None:
            if b==0: S=np.where((a_==0)&(h_==1),-1,S); S=np.where((a_==0)&(h_==0)&(w_!=0)&(S5(w_)==-1),-1,S)
            if b==1: S=np.where(a_==0,-1,S)
            if b==2: S=np.where(h_==1,-1,S)
            if b==3: S=np.where(k%2==1,-1,S)
            return S
        j,ty,z,zz=gad[G]; ta=np.bitwise_xor(z,zz); e_=np.where((k*ta[0]+a_*ta[1]+h_*ta[2])%2==0,1,-1); sk=-1 if inC0[kv] else 1; one=np.ones((4,2,2,q),int)
        if bG: return e_*one
        return {1:sk*e_*one,2:-sk*e_*one,'Q':sk*one,'H':-sk*one}[ty]
    phi0=np.zeros((T,2,2,q)); res={'B':0.,'C':0.,'D':0.,'imag':0.,'xB0':0.}; intQH=0.; sup={}; frozenprod=0.
    base={}
    def descend_and_correct(F,mode,isQ):
        """F [t,a,aQ,aH,w] real -> after descent and Step D correction, [t,aQ,aH,w]"""
        G_=F[np.arange(T),ai]; h=np.fft.fftn(G_,axes=(1,2,3)); S=tab_sign(mode); out=np.zeros_like(h)
        for a_,h_,w_ in itertools.product(range(2),range(2),range(q)):
            p=(S[0,a_,h_,w_],S[1,a_,h_,w_]); assert S[2,a_,h_,w_]==p[0] and S[3,a_,h_,w_]==p[1]
            if mode==(0,None,0,0) and a_==h_==kw[w_]==0: p='par'
            v=(DQ if isQ else DH)[p](h[:,a_,h_,w_]); out[:,a_,h_,w_]=v
            res['D']=max(res['D'],np.abs((np.fft.fft(v)/T/20)[SDs[p]==(-1 if isQ else 1)]).max())
        o=np.fft.ifftn(out,axes=(1,2,3)); res['imag']=max(res['imag'],np.abs(o.imag).max()); return o.real
    def add(mode,xF,yF):
        global phi0,intQH
        xd=descend_and_correct(xF,mode,True); yd=descend_and_correct(yF,mode,False); intQH+=(xd*yd).mean()
        if mode==(0,None,0,0): 
            base['Q'],base['H']=xd,yd; xd=xd-Qk[:,None,None,None]; yd=yd-Hk[:,None,None,None]
        z=zeroF; sup['x']=max(sup.get('x',0),np.abs(xd[z]).max(),np.abs(yd[z]).max()); phi0+=xd*yd
    def check(F,mode,isQ,key):          # spec of F[t,a,...] in {S^B=+1} or {S^C=+1}
        h=np.fft.fftn(F)/F.size; S=tab_sign(mode); S=np.where(low[:,None,None,None,None],S[None],g[:,None,None,None,None]); 
        if mode==(0,None,0,0): S=S.copy(); S[:,:,0,0,0]=np.where(low,par,g)[:,None]
        res[key]=max(res[key],np.abs(h[S==(-1 if isQ else 1)]).max())
    # Step B with Step A
    xB={};yB={}
    for m in range(4):
        fq=(C_*A[m]).astype(float); fh=(Cp_*B[m]).astype(float)
        if m==0:
            # k_new=0 part: Q^A ; the rest: (c-1)x + c q#
            QA=cA(Qk[:,None]+x).real; HA=cAh(Hk[:,None]+y).real; restQ=fq-X_; restH=fh-Y_
            assert np.abs(restQ.mean((2,3,4))).max()<1e-13 and np.abs(restH.mean((2,3,4))).max()<1e-13
            Qb=QA[:,:,None,None,None]+c1(restQ).real; Hb=HA[:,:,None,None,None]+c2(restH).real
            xB[0]=Qb-Qk[:,None,None,None,None]; yB[0]=Hb-Hk[:,None,None,None,None]; check(Qb,(0,None,0,0),True,'B'); check(Hb,(0,None,0,0),False,'B'); add((0,None,0,0),Qb,Hb)
        else:
            xB[m]=c1(fq).real; yB[m]=c2(fh).real; check(xB[m],(m,None,0,0),True,'B'); check(yB[m],(m,None,0,0),False,'B'); add((m,None,0,0),xB[m],yB[m])
        res['xB0']=max(res['xB0'],np.abs(xB[m][zeroF]).max(),np.abs(yB[m][zeroF]).max())
    print('Step A: |Q^A-Q|',np.abs(QA-Qk[:,None]-x).max(),' Step B: |x^B - c xhat| =',max(np.abs(xB[m]-C_*A[m]).max() for m in range(4)),' spectral error',res['B'],round(time.time()-t0),'s',flush=True)
    xh=A; yh=B; ngad=0
    for G,(j,ty,z,zz) in enumerate(gad):
        ta=np.bitwise_xor(z,zz); UG=sheet(j,z)|sheet(j,zz); ev=lambda F: .5*(F+tr(F,ta)); od=lambda F: .5*(F-tr(F,ta)); IX=np.nonzero(UG)
        t1,t2=T1[IX][:,None],T2[IX][:,None]; Xv=1+t1*((1-t2)*(chi0-1)+t2*(chi-1)); Xpv=1+t1*((1-t2)*(chi0-1)+t2*(chip-1)); Psv=1-t1*om
        m1,m2=(Xv*Xpv).mean(1),(Psv**2).mean(1); lp=1.
        if ty in (1,2):
            eo=sum(ev(xh[m])*od(yh[m]) for m in range(4))[IX]; oe=sum(od(xh[m])*ev(yh[m]) for m in range(4))[IX]
            Gam=m1*eo+m2*oe if ty==1 else m1*oe+m2*eo; AG=C_[IX][:,None]*lp*ff; BG=-(Cp_[IX]*Gam)[:,None]*ff/(lp*(ff**2).mean())
        for m in range(4):
            if ty in (1,2):
                xe,xo_,ye,yo_=ev(xB[m])[IX][:,None],od(xB[m])[IX][:,None],ev(yB[m])[IX][:,None],od(yB[m])[IX][:,None]
                XX=xe*Xv+xo_*Psv if ty==1 else xo_*Xv+xe*Psv; YY=yo_*Xpv+ye*Psv if ty==1 else ye*Xpv+yo_*Psv
            elif ty=='Q': XX=xB[m][IX][:,None]*Xv; YY=yB[m][IX][:,None]*Psv
            else: XX=xB[m][IX][:,None]*Psv; YY=yB[m][IX][:,None]*Xpv
            fz=(Rh[IX]>2*e2)[:,None]&Zz; frozenprod=max(frozenprod,np.abs((XX*YY)[fz]).max() if m==0 else 0)
            cx=(XX-xB[m][IX][:,None])@chars.T/len(W); cy=(YY-yB[m][IX][:,None])@chars.T/len(W); assert max(np.abs(cx[:,0]).max(),np.abs(cy[:,0]).max())<1e-12
            for kv in range(1,len(W)):
                if max(np.abs(cx[:,kv]).max(),np.abs(cy[:,kv]).max())<1e-14: continue
                F1=np.zeros(UG.shape); F2=np.zeros(UG.shape); F1[IX]=cx[:,kv]; F2[IX]=cy[:,kv]; mode=(m,G,kv,0); F1=c1g(F1).real; F2=c2g(F2).real
                if ngad%37==0: check(F1,mode,True,'C'); check(F2,mode,False,'C')
                add(mode,F1,F2); ngad+=1
        if ty in (1,2):
            cx=AG@chars.T/len(W); cy=BG@chars.T/len(W)
            for kv in range(len(W)):
                F1=np.zeros(UG.shape); F2=np.zeros(UG.shape); F1[IX]=cx[:,kv]; F2[IX]=cy[:,kv]; mode=(0,G,kv,1); F1=c1g(F1).real; F2=c2g(F2).real
                if ngad%37==0: check(F1,mode,True,'C'); check(F2,mode,False,'C')
                add(mode,F1,F2); ngad+=1
        print('   gadget',G,ty,'done',round(time.time()-t0),'s',flush=True)
    print('modes with gadget variables:',ngad)
    print('spectral errors (largest forbidden coefficient): Step B %.1e, Step C %.1e, after descent and correction (S^D) %.1e'%(res['B'],res['C'],res['D']))
    print('product on W_G: %.1e ; active parts near F_0 after Step D: %.1e ; imaginary parts %.1e'%(frozenprod,sup['x'],res['imag']))
    print('int Q^D H^D = %.2e ; int phi_0 = %.2e ; sup|phi_0| = %.3f'%(intQH,phi0.mean(),np.abs(phi0).max()))
    print('(a): sup_t |int Q_+ da - Q(t,Nt)| =',np.abs(base['Q'].mean((1,2,3))-Qk-x[np.arange(T),ai]).max(),' for H:',np.abs(base['H'].mean((1,2,3))-Hk-y[np.arange(T),ai]).max())
    np.savez(f'toy2_{kk}_{pattern}.npz',phi0=phi0,Qk=Qk,Hk=Hk)
