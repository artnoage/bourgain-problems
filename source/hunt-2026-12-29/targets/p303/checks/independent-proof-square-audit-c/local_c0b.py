# Case II: data of 8.4 = data in the CONSTANT frame F.  (6.18) is defined with the moving frame F(t), F(t)^#V(t)=0.
# compare: (1) constant-frame true data with 8.4, (2) Gamma computed in both frames, (3) the entries of the matrix frakB
from local_c0 import *
def local(K,v0,name,verbose=True):
    C=coin_from_K(1,1,K); k2=2*mp.acot(v0)
    u1,u2,bb,Kop=data_84(K,v0,C)
    ds=2*mp.re(u2[1]-u2[0]); n2=mp.re((H(u2)*u2)[0]); d=[-1/(mp.pi*abs(ds)),-1/(mp.pi*abs(ds)*(1+v0**2))]
    V=mp.matrix(4,2)
    for i in range(4): V[i,0]=u1[i]; V[i,1]=u2[i]
    P=mp.eye(4)-V*(H(V)*V)**-1*H(V)
    cols=[]
    for j in range(4):
        v=P[:,j]
        for c in cols: v=v-c*(H(c)*v)[0]
        if mp.norm(v)>0.1 and len(cols)<2: cols.append(v/mp.norm(v))
    F=mp.matrix(4,2)
    for i in range(4): F[i,0]=cols[0][i]; F[i,1]=cols[1][i]
    Vd=V*(H(V)*V)**-1                                   # dual basis: Vd^* V = 1
    sg=mp.sign(ds); s1,s2=sg,-sg
    uv=lambda tau: u2+tau*u1
    def h12(u):
        uE,uW=u[0],u[1]; return mp.matrix([uE,-uW,-(uE-uW)/2,-(uE-uW)/2]),mp.matrix([uE,uW,-(uE+uW)/2,-(uE+uW)/2])
    KI=lambda x: Kop*x+1j*(x-u1*(H(u1)*x)[0]/4)
    nrm_c=lambda tau: n2+tau*((H(u1)*u2)[0]+(H(u2)*u1)[0])+4*tau**2
    def q(tau,s,t):
        u=uv(tau); k1=(s*nrm_c(tau)-t*n2)/(ds*tau); a,b=h12(u)
        return H(F)*(KI(a)*(k1/2)+KI(b)*(s/2)-bb*(t*n2/4))
    qs=lambda tau,s,t: H(q(mp.conj(tau),mp.conj(s),mp.conj(t)))
    def res(func,which,N=160):
        tot=None; r=mpf('0.2') if which==2 else mpf(40)
        for n in range(N):
            tau=r*mp.expj(2*mp.pi*(n+mpf('0.5'))/N); v=v0+tau; val=func(tau)/((1+v*v)*N)
            tot=val if tot is None else tot+val
        return tot if which==2 else -tot
    A2=lambda j,s,t: res(lambda tau: q(tau,s,t)*qs(tau,s,t),j)*({1:s1,2:s2}[j]/(mp.pi*ds))       # F^# a_j F, second order
    A1=lambda j,s,t: res(lambda tau: q(tau,s,t)*H(uv(mp.conj(tau))),j)*({1:s1,2:s2}[j]/(mp.pi*ds))  # F^# a_j, first order (2x4)
    return dict(C=C,k2=k2,u1=u1,u2=u2,V=V,Vd=Vd,F=F,d=d,ds=ds,n2=n2,A2=A2,A1=A1,bb=bb,Kop=Kop)
def Gamma(A2,A1,Vd,d,l1,l2,s,t):
    X=A1(1,s,t)*l1+A1(2,s,t)*l2                         # 2x4
    Y=X*Vd                                              # columns: coefficients of u_i^#
    Xs=H(A1(1,mp.conj(s),mp.conj(t)))*l1+H(A1(2,mp.conj(s),mp.conj(t)))*l2; Ys=H(Vd)*Xs
    G=A2(1,s,t)*l1+A2(2,s,t)*l2
    for i,l in ((0,l1),(1,l2)): G=G-Y[:,i]*Ys[i,:]/(d[i]*l)
    return G
if __name__=="__main__":
    for nm,cp in (('C+',mpf(5)/8),('C-',-mpf(5)/8)):
        K=coin_C0(mpf(1),mpc_(1,mpf(1)/2),mpf(1)/3,mpc_(mpf(3)/20,mpf(7)/10)/(2*r2),mpc_(-mpf(1)/6,1)/(2*r2),(1-16*cp)/20)
        D=local(K,mpf(1)/3,nm); F=D['F']; t=mpf(10)**-14
        f,_,_,_=fbasis(1,1); b3=H(f)*D['bb']; Ct=coin_from_K(1,1,K-(b3*H(b3))*(t*D['n2']/8))
        kk,om,ut,Hs=newton_crit(Ct,[mpf(0),D['k2']]); ph=(H(ut)*D['u2'])[0]; ut=ut*ph/abs(ph)*mp.norm(D['u2'])
        ud=(ut-D['u2'])/t; e=H(F)*ud                    # F^* \dot u_2
        u2d=D['Vd'][:,1]                                 # dual vector of u_2
        def Fmov():
            F1=F-u2d*H(e)*t                              # F(t) to first order: F(t)^# V(t)=O(t^2)
            return F1
        Ft=Fmov(); VV=mp.matrix(4,2)
        for i in range(4): VV[i,0]=D['u1'][i]; VV[i,1]=ut[i]
        # exact orthogonalisation (second order)
        P=mp.eye(4)-VV*(H(VV)*VV)**-1*H(VV); Ft=P*Ft; S=H(Ft)*Ft; E=S-mp.eye(2); Ft=Ft*(mp.eye(2)-E/2)
        print(nm,' |F^* u2dot| =',mp.nstr(mp.norm(e),6),'  omega_2/t=',mp.nstr(om/t,10))
        true={}
        for xi in (mpf('0.3'),mpf('0.8'),mpf('-0.7')):
            for j,kc in ((1,mpf(0)),(2,D['k2'])): true[(j,xi)]=a_of(Ct,t*xi,kc)
        for xi in (mpf('0.3'),mpf('0.8'),mpf('-0.7')):
            for j in (1,2):
                a=true[(j,xi)]
                Ac=H(F)*a*F/t**2; Bc=H(F)*a/t           # constant frame
                Am=H(Ft)*a*Ft/t**2; Bm=H(Ft)*a/t        # moving frame
                f1=D['A1'](j,xi,mpf(1)); f2=D['A2'](j,xi,mpf(1))
                extra=e*H(D['u2'])*D['d'][1] if j==2 else mp.matrix(2,4)
                print('   xi=%5s j=%d  8.4 vs constant frame: FU %.1e FF %.1e | 8.4 vs moving frame: FU %.3g FF %.3g | FU corrected by -d_2 (F^*u2dot)u_2^*: %.1e'%(mp.nstr(xi,3),j,mp.mnorm(Bc-f1,'f'),mp.mnorm(Ac-f2,'f'),mp.mnorm(Bm-f1,'f'),mp.mnorm(Am-f2,'f'),mp.mnorm(Bm-(f1-extra),'f')))
                # the coefficients entering frakB: coefficient of u_2^# in F^#a_1, of u_1^# in F^#a_2
                i=1 if j==1 else 0
                print('        entry for frakB (column u_%d of a_%d): |8.4 - moving frame| = %.1e  (size %.3g)'%(i+1,j,mp.norm((Bm-f1)*D['Vd'][:,i]),mp.norm(f1*D['Vd'][:,i])))
            # Gamma in both frames
            for l1,l2 in ((mpc_(1,0),mpc_(1,0)),(mpc_(1,0),mpc_('1.7',0)),(mpc_(1,'0.4'),mpc_('0.6','-0.3'))):
                G84=Gamma(D['A2'],D['A1'],D['Vd'],D['d'],l1,l2,xi,mpf(1))
                mv2=lambda j,s,tt: H(Ft)*true[(j,s)]*Ft/t**2
                mv1=lambda j,s,tt: H(Ft)*true[(j,s)]/t
                Gm=Gamma(mv2,mv1,D['Vd'],D['d'],l1,l2,xi,mpf(1))
                print('        Gamma: |8.4 - moving frame F(t)| = %.1e   (size %.3g)'%(mp.mnorm(G84-Gm,'f'),mp.mnorm(Gm,'f')))
