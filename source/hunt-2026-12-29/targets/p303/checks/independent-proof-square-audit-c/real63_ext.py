# Case I only: as real63.py, but in addition the NEXT term t^3 P_3 (with its log L part) is subtracted: middle column
# Proposition 6.3 on REAL pair walls of the quantum walk.
# M(s;C(t)) (own code, k-integral) -> M_reg(s,t), a_j(s,t) (a_j by period integrals) -> I(t)=int_{-d1}^{d1} N^*N ds at 60 digits -> R(t)=T^#(I/2pi)T
# -> subtract G(t)= t P_1(L)+t^2 P_2(L)+(t^2 K(tL)) [Case I], ... [Case II], L=log t, with P_i=-sum_j delta_i(L+2 pi i j) from the Taylor data at t=0
# -> divided differences of order 3 (Case I), 4 (Case II)
import sys, time
from coin_test3 import *
import flint
from flint import acb, arb, acb_mat
flint.ctx.prec=230
from prop63 import XI,LX,L1X,WT
from numpy.linalg import inv as npinv, norm
nH=lambda A: np.conj(np.swapaxes(A,-1,-2))
XR=mp.matrix([[mpf('0.37'),mpc_('0.21','-0.45'),mpc_('0.33','0.12')],[mpc_('0.21','0.45'),mpf('-0.52'),mpc_('-0.27','0.41')],[mpc_('0.33','-0.12'),mpc_('-0.27','-0.41'),mpf('0.64')]])
def Kt_of(nm,eps):
    K,X0,v0=COINS[nm]
    if nm in('C+','C-'):
        f,_,_,_=fbasis(1,1); bb=mp.matrix([0,0,1,-1]); Kb=f*K*H(f)*bb; u2=1j*bb+Kb+(v0-Kb[2])*mp.matrix([1,1,1,1]); b3=H(f)*bb; n2=mp.re((H(u2)*u2)[0])
        return K-(b3*H(b3))*(eps*n2/8)
    return K+XR*eps
def job_a(a):
    K,k,sr,si=a; Km=mp.matrix([[mp.mpc(mpf(x),mpf(y)) for (x,y) in row] for row in K]); A=a_of(coin_from_K(1,1,Km),mp.mpc(mpf(sr),mpf(si)),mpf(k),rho=mpf('0.45'),N=400)
    return [[(mp.nstr(mp.re(A[i,j]),65),mp.nstr(mp.im(A[i,j]),65)) for j in range(4)] for i in range(4)]
def unser(raw): return mp.matrix([[mp.mpc(mpf(x),mpf(y)) for (x,y) in row] for row in raw])
def lsq(pts,rad,KR,Ms):
    A=mp.matrix(len(pts),KR); Y=mp.matrix(len(pts),16)
    for i,s in enumerate(pts):
        for k in range(KR): A[i,k]=(s/rad)**k
        for p in range(4):
            for q in range(4): Y[i,4*p+q]=Ms[i][p,q]
    AH=H(A); X=(AH*A)**-1*(AH*Y); D=A*X-Y; r=max(abs(z) for z in D)
    return [mp.matrix([[X[k,4*p+q]/rad**k for q in range(4)] for p in range(4)]) for k in range(KR)],r
def data(nm,eps,pool,rad=mpf('0.008'),N=26000,KR=9,Ka=18):
    Kt=Kt_of(nm,eps); C=coin_from_K(1,1,Kt); K0,X0,v0=COINS[nm]; k2=[(mpf(0) if nm in('C+','C-') else 2*mp.acot(X0)),2*mp.acot(v0)]
    kk,t,ut,H2=newton_crit(C,k2)
    ks,kss=ser(Kt),(mp.nstr(mpf(0),65),mp.nstr(kk[1],65)); n=2*Ka-4; circ=[rad*mp.expj(2*mp.pi*(i+mpf('0.5'))/n) for i in range(n)]
    raw=pool.map(job_a,[(ks,k,mp.nstr(mp.re(s),65),mp.nstr(mp.im(s),65)) for k in kss for s in circ],chunksize=1)
    A1,r1=lsq(circ,rad,Ka,[unser(x) for x in raw[:n]]); A2,r2_=lsq(circ,rad,Ka,[unser(x) for x in raw[n:]])
    ev=lambda P,s: sum((P[k]*s**k for k in range(1,len(P))),P[0])
    pts=[r*mp.expj(th*mp.pi/180) for r in (rad,rad*mpf('0.8'),rad*mpf('0.62')) for th in mp.linspace(mpf(25),mpf(155),12)]
    raw=pool.map(jobC,[(ks,mp.nstr(mp.re(s),65),mp.nstr(mp.im(s),65),N) for s in pts],chunksize=1)
    Ms=[unser(x)-ev(A1,s)*mp.log(s)-ev(A2,s)*mp.log(s-t) for x,s in zip(raw,pts)]
    R,r0=lsq(pts,rad,KR,Ms)
    return dict(C=C,t=t,u2=ut,H2=H2,R=R,A1=A1,A2=A2,res=(r0,r1,r2_))
def fl(M): return acb_mat([[acb(arb(mp.nstr(mp.re(M[i,j]),65)),arb(mp.nstr(mp.im(M[i,j]),65))) for j in range(M.cols)] for i in range(M.rows)])
GLN=gl(24)
def integral(a):
    """int_{-d1}^{d1} N^* N ds, graded Gauss panels at 0 and t"""
    t,d1,R,A1,A2=a; t=arb(t); d1=arb(d1); mk=lambda P:[acb_mat([[acb(arb(x),arb(y)) for (x,y) in row] for row in M]) for M in P]; R,A1,A2=mk(R),mk(A1),mk(A2)
    PI=acb(0,arb.pi()); tot=acb_mat(4,4)
    def F(s,l1,l2):
        def pol(P):
            S=P[-1]
            for M in reversed(P[:-1]): S=S*s+M
            return S
        M=pol(R)+pol(A1)*l1+pol(A2)*l2; N=M.solve(I4) if False else M.inv(nonstop=False); return N.transpose().conjugate()*N
    nodes=[(arb(mp.nstr(x,65)),arb(mp.nstr(w,65))) for x,w in GLN]
    half=t/2
    for (len_,f) in ((d1,lambda y:F(-y,acb(y).log()+PI,acb(y+t).log()+PI)),(half,lambda y:F(y,acb(y).log(),acb(t-y).log()+PI)),(half,lambda y:F(t-y,acb(t-y).log(),acb(y).log()+PI)),(d1-t,lambda y:F(t+y,acb(t+y).log(),acb(y).log()))):
        b=len_
        for k in range(100):
            c=b/2; h=b-c; S=acb_mat(4,4)
            for x,w in nodes: S+=f(c+h*x)*w
            tot+=S*h; b=c
    return [[(tot[i,j].real.mid().str(60,radius=False),tot[i,j].imag.mid().str(60,radius=False)) for j in range(4)] for i in range(4)]
def strl(P): return [[[(mp.nstr(mp.re(M[i,j]),65),mp.nstr(mp.im(M[i,j]),65)) for j in range(4)] for i in range(4)] for M in P]
def npc(M): return np.array([[complex(M[i,j]) for j in range(M.cols)] for i in range(M.rows)])
def taylor_t(ts,Fs,order):
    """Taylor coefficients at t=0 of an analytic matrix function from its values at the nodes ts (Newton interpolation), mp"""
    n=len(ts); c=[F.copy() for F in Fs]
    for j in range(1,n):
        for i in range(n-1,j-1,-1): c[i]=(c[i]-c[i-1])/(ts[i]-ts[i-j])
    # expand Newton form
    P=[c[-1]]+[c[-1]*0]*(order)
    for i in range(n-2,-1,-1):
        Q=[P[k]*(-ts[i])+(P[k-1] if k>0 else c[0]*0) for k in range(order+1)]; Q[0]=Q[0]+c[i]; P=Q
    return P
class RM: pass
def series(m,xi,l1,l2,K):
    xi=xi[...,None,None]; l1=l1[...,None,None]; l2=l2[...,None,None]; Mk=[]
    for k in range(K+1):
        S=np.zeros(xi.shape[:-2]+(4,4),complex)
        for i in range(k+1): S=S+xi**i*(m.Mreg[(i,k-i)]+l1*m.a1[(i,k-i)]+l2*m.a2[(i,k-i)])
        Mk.append(S)
    N0=npinv(Mk[0]); N=[N0]
    for k in range(1,K+1): N.append(-N0@sum(Mk[i]@N[k-i] for i in range(1,k+1)))
    return [sum(N[i]@m.T[k-i] for i in range(k+1)) for k in range(K+1)]
def deltas(m,L,K):
    tp=2j*np.pi; ip=1j*np.pi; l1=L+LX; l2=L+L1X
    g=lambda A,B: series(m,XI,l1+A*tp,l2+ip+B*tp,K); gs=lambda a,b: [nH(x) for x in series(m,XI,np.conj(l1+a*tp),np.conj(l2-ip+b*tp),K)]
    g10=g(1,0); s01=gs(0,1); g11=g(1,1); g00=g(0,0); s11=gs(1,1); s00=gs(0,0); out=[]
    for k in range(K+1):
        S=0
        for i in range(k+1): S=S+(s11[i]-s01[i])@(g11[k-i]-g10[k-i])-(s01[i]-s00[i])@(g10[k-i]-g00[k-i])
        out.append(np.tensordot(WT,S,axes=(0,0))/(2*np.pi))
    return out
def Psums(m,L,K,J=60,nmin=2,nmax=17):
    tot=[np.zeros((4,4),complex) for _ in range(K+1)]
    for j in range(J):
        d=deltas(m,L+2j*np.pi*j,K)
        for i in range(K+1): tot[i]-=d[i]
    z0=L+2j*np.pi*J; nn=nmax-nmin+1; th=(np.arange(2*nn)+0.5)/(2*nn)*np.pi; w=(1+np.cos(th))/2*0.98+0.02
    zs=[z0+1j*abs(z0)*(1/x-1) for x in w]; D=[deltas(m,z,K) for z in zs]; A=np.array([[(z0/z)**n for n in range(nmin,nmax+1)] for z in zs])
    zet=np.array([complex(mp.mpc(z0/(2j*np.pi))**n*mp.zeta(n,mp.mpc(z0/(2j*np.pi)))) for n in range(nmin,nmax+1)])
    for i in range(K+1):
        c,_,_,_=np.linalg.lstsq(A,np.array([d[i].reshape(-1) for d in D]),rcond=None); tot[i]-=(zet@c).reshape(4,4)
    return tot
def P3reg(m,L,K1,J=60,nmax=17):
    """P with P(L+2 pi i)-P(L)=delta_3(L) (ff-block: delta_3-2 pi i K_1); sum_j 1/(L+2 pi i j) regularised by -psi"""
    tp=2j*np.pi; tot=np.zeros((4,4),complex); cst=np.zeros((4,4),complex); cst[2:,2:]=tp*K1
    f=lambda z: deltas(m,z,2)[2]-cst
    for j in range(J): tot-=f(L+tp*j)
    z0=L+tp*J; nn=nmax; th=(np.arange(2*nn)+0.5)/(2*nn)*np.pi; w=(1+np.cos(th))/2*0.98+0.02
    zs=[z0+1j*abs(z0)*(1/x-1) for x in w]; A=np.array([[(z0/z)**n for n in range(1,nmax+1)] for z in zs])
    zt=mp.mpc(z0/tp); zet=np.array([complex(-zt*mp.digamma(zt))]+[complex(zt**n*mp.zeta(n,zt)) for n in range(2,nmax+1)])
    c,_,_,_=np.linalg.lstsq(A,np.array([f(z).reshape(-1) for z in zs]),rcond=None); tot-=(zet@c).reshape(4,4)
    return tot
def divdiff(ts,Fs,J):
    c=[F.copy() for F in Fs]; n=len(ts)
    for j in range(1,J+1): c=[(c[i+1]-c[i])/(ts[i+j]-ts[i]) for i in range(len(c)-1)]
    return c
def run(nm,sign,tmax,nt,pool,d1=mpf('0.006')):
    case2=nm in('C+','C-'); assert not case2; t0=time.time(); K0,X0,v0=COINS[nm]
    # eps nodes with omega_2(eps)=t>0 : slope from a small step
    sl=newton_crit(coin_from_K(1,1,Kt_of(nm,mpf(10)**-12)),[(mpf(0) if case2 else 2*mp.acot(X0)),2*mp.acot(v0)])[1]*mpf(10)**12
    J=4 if case2 else 3; D=[data(nm,tmax*mpf(2)**-k/sl,pool) for k in range(nt)]+[data(nm,mpf(0),pool)] 
    ts=[x['t'] for x in D]; print('[%s] d omega_2/d eps=%s ; t = %s ... %s ; fit residuals (M_reg, a_1, a_2) max: %s'%(nm,mp.nstr(sl,6),mp.nstr(ts[0],5),mp.nstr(ts[-2],5),[mp.nstr(max(x['res'][i] for x in D),2) for i in range(3)]),flush=True)
    # frames
    u1=mp.matrix([1,1,1,1])/2; u20=D[-1]['u2']; V0=None; Fr0=None; Tt=[];Vs=[];Fs=[]
    for x in D[::-1]:
        u=x['u2']; u=u/(H(u20)*u)[0]                         # analytic normalisation <u_2(0),u_2(t)>=1
        V=mp.matrix(4,2)
        for i in range(4): V[i,0]=u1[i]; V[i,1]=u[i]
        P=mp.eye(4)-V*(H(V)*V)**-1*H(V)
        if Fr0 is None:
            cols=[]
            for j in range(4):
                v=P[:,j]
                for c in cols: v=v-c*(H(c)*v)[0]
                if mp.norm(v)>0.1 and len(cols)<2: cols.append(v/mp.norm(v))
            Fr0=mp.matrix(4,2)
            for i in range(4): Fr0[i,0]=cols[0][i]; Fr0[i,1]=cols[1][i]
        X=P*Fr0; S=H(X)*X; E=S-mp.eye(2); Sih=mp.eye(2); term=mp.eye(2); cf=mpf(1)
        for n in range(1,40): cf=cf*(mpf(1)/2-n)/n; term=term*E; Sih=Sih+term*cf
        F=X*Sih; MF=x['R'][0]*F; T=mp.matrix(4,4)
        for i in range(4):
            for j in range(2): T[i,j]=V[i,j]; T[i,2+j]=MF[i,j]
        Tt.append(T);Vs.append(V);Fs.append(F)
    Tt,Vs,Fs=Tt[::-1],Vs[::-1],Fs[::-1]
    # Taylor data at t=0
    K=2; m=RM(); m.Mreg={};m.a1={};m.a2={}
    for i in range(K+1):
        for key,tgt in (('R',m.Mreg),('A1',m.a1),('A2',m.a2)):
            co=taylor_t(ts,[x[key][i] for x in D],K-i)
            for j in range(K-i+1): tgt[(i,j)]=npc(co[j])
    m.T=[npc(X) for X in taylor_t(ts,Tt,K)]
    V=Vs[-1]; F=Fs[-1]; M0=D[-1]['R'][0]; D0=H(F)*M0*F
    print('     structure (6.2): |a_1(0,0)F|=%s |a_2(0,0)F|=%s'%(mp.nstr(mp.mnorm(D[-1]['A1'][0]*F,'f'),2),mp.nstr(mp.mnorm(D[-1]['A2'][0]*F,'f'),2)))
    al=[H(F)*D[-1]['A1'][1]*F,H(F)*D[-1]['A2'][1]*F]
    if case2:
        print('     |alpha_1|,|alpha_2| =',mp.nstr(mp.mnorm(al[0],'f'),2),mp.nstr(mp.mnorm(al[1],'f'),2))
        # Gamma from the Taylor data in the moving frame: F(t)^# a_j F(t) second order, F(t)^# a_j V~(t) first order
        ds=[]
        for A,j in ((D[-1]['A1'][0],0),(D[-1]['A2'][0],1)): Vd=V*(H(V)*V)**-1; ds.append((H(Vd)*A*Vd)[j,j])
        def lin(j,xi,h=mpf(10)**-3):       # values at (s,t)=(xi t,t) from the polynomials: use Taylor in t through nodes
            AA=[sum((x['A%d'%(j+1)][k]*(xi*x['t'])**k for k in range(1,18)),x['A%d'%(j+1)][0]) for x in D]
            FF=taylor_t(ts,[H(f)*A*f for f,A in zip(Fs,AA)],2)[2]; FU=taylor_t(ts,[H(f)*A*(v*(H(v)*v)**-1) for f,A,v in zip(Fs,AA,Vs)],1)[1]; return FF,FU
        xis=[mpf('0.25'),mpf('0.5'),mpf('0.9')]; L_={(j,x):lin(j,x) for j in (0,1) for x in xis}
        def beta(j,x):
            B=L_[0,x][1]+L_[1,x][1]; r=L_[j,x][0].copy(); c=L_[j,x][1]
            for i in (0,1): r-=(c[:,i]*H(B[:,i])+B[:,i]*H(c[:,i]))/ds[i]
            return r+B[:,j]*H(B[:,j])/ds[j]
        bv={k:beta(*k) for k in L_}
        def lag(j):
            def fn(x):
                o=mp.matrix(2,2)
                for a in xis:
                    w=mpf(1)
                    for b in xis:
                        if b!=a: w*=(x-b)/(a-b)
                    o+=bv[j,a]*w
                return o
            return fn
        import table85; table85.BF=lambda b1f,b2f,x: b1f(x)+b2f(x)
        KK=table85.Kser(D0,mp.eye(2),lag(0),lag(1),lambda x: mpf(-2),nk=4)
    else:
        import table85; table85.BF=lambda b1f,b2f,x: al[0]*x-al[1]*(1-x)
        KK=table85.Kser(D0,mp.eye(2),lambda x: al[0],lambda x: al[1],lambda x: 2*x*(1-x),nk=8)
    KK=[npc(X) for X in KK]
    # integrals
    raw=pool.map(integral,[(mp.nstr(x['t'],65),mp.nstr(d1,65),strl(x['R']),strl(x['A1']),strl(x['A2'])) for x in D[:-1]],chunksize=1)
    Rm=[H(T)*unser(r)*T/(2*mp.pi) for r,T in zip(raw,Tt)]; tt=ts[:-1]
    print('     hermitian defect of R: %s ;  time %.0fs'%(mp.nstr(max(mp.mnorm(r-H(r),'f') for r in Rm),2),time.time()-t0),flush=True)
    G=[]; G1=[]; G3=[]
    for z in (-50.,-200.,-1000.,-5000.):
        d3=deltas(m,complex(z),2)[2]; print('     delta_3^ff(L)/(2 pi i) at L=%g: |delta_3/(2 pi i) - K_1| = %.3e , L*(delta_3/(2 pi i)-K_1) norm %.4f ; |L delta_3^xf|=%.4f , |L^2 delta_3^xx|=%.4f'%(z,norm(d3[2:,2:]/(2j*np.pi)-KK[0]),abs(z)*norm(d3[2:,2:]/(2j*np.pi)-KK[0]),abs(z)*norm(d3[:2,2:]),z*z*norm(d3[:2,:2])))
    for t in tt:
        L=complex(mp.log(t)); tf=float(t); P=Psums(m,L,K if case2 else 1); g=np.zeros((4,4),complex); g1=np.zeros((4,4),complex)
        g[:2,:2]=tf*P[0][:2,:2]+tf**2*P[1][:2,:2]; g[:2,2:]=tf**2*P[1][:2,2:]; g[2:,:2]=tf**2*P[1][2:,:2]; g1[:2,:2]=tf*P[0][:2,:2]
        if not case2: la=tf*L; g[2:,2:]=tf**2*sum(X*la**(k+1) for k,X in enumerate(KK))
        else:
            la=tf*tf*L; g+=tf**3*P[2]; g[2:,2:]=tf**3*P[2][2:,2:]+tf**3*sum(X*la**(k+1) for k,X in enumerate(KK))
        G.append(mp.matrix(g.tolist())); G1.append(mp.matrix(g1.tolist())); G3.append(mp.matrix((g+tf**3*P3reg(m,L,KK[0])).tolist()))
    hs=[r-g for r,g in zip(Rm,G)]; h1=[r-g for r,g in zip(Rm,G3)]
    bl=lambda X:' '.join('%9s'%mp.nstr(mp.mnorm(X[a,b],'f'),3) for a,b in ((slice(0,2),slice(0,2)),(slice(0,2),slice(2,4)),(slice(2,4),slice(2,4))))
    print('     order-%d divided differences, blocks xx, xf, ff:   R itself   |   R - G - t^3 P_3^reg   |   R - G (Prop. 6.3)'%J)
    dR,d1_,dh=divdiff(tt,Rm,J),divdiff(tt,h1,J),divdiff(tt,hs,J)
    for i in range(len(dR)): print('       t=%-9s %s | %s | %s'%(mp.nstr(tt[i+J],3),bl(dR[i]),bl(d1_[i]),bl(dh[i])))
    print('     increments of the divided differences from row to row (a term t^%d L gives |coefficient|*log 2 = const; Prop. 6.3 predicts decay after subtraction)'%J)
    for i in range(len(dR)-1): print('       t=%-9s %s | %s | %s'%(mp.nstr(tt[i+1+J],3),bl(dR[i+1]-dR[i]),bl(d1_[i+1]-d1_[i]),bl(dh[i+1]-dh[i])))
    print('     predicted ff-increment log2*|K_1| = %s'%mp.nstr(mp.mnorm(mp.matrix(KK[0].tolist()),'f')*mp.log(2),4) if not case2 else '     |K_1| (t^3 K(t^2 L) = K_1 t^5 L is invisible at order 4 for these t) = %s'%mp.nstr(mp.mnorm(mp.matrix(KK[0].tolist()),'f'),4))
    print('     [%.0fs]'%(time.time()-t0),flush=True)
if __name__=="__main__":
    with Pool(8) as pool:
        for a in sys.argv[1:]:
            nm,nt=a.split(','); run(nm,1,mpf('0.004'),int(nt),pool)
