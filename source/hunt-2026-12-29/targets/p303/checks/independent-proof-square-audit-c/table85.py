# independent recomputation of F_1..F_6 (8.5) from the formulas of Part 6: M_0 from a fit of M(s;C_0) (own code), local data from own code,
# Case II: a_j(s,t) from period integrals in the MOVING frame F(t) of 6.1 (not from the residue formulas of 8.4)
import sys, time
from coin import *
mp.mp.dps=60
from multiprocessing import Pool
from local_c0 import coin_C0, a_of, newton_crit
mpf=mp.mpf; mpc_=mp.mpc; r2=mp.sqrt(2)
def mkcoins():
    D={}
    e=(mpf(1)/2,-mpf(1)/3)
    for nm,(p,q,x,y) in {'SS+':(1,1,mpf(5)/4,mpf(1)/2),'SS-':(1,-1,mpf(3)/4,mpf(1)/2),'EE+':(1,1,mpf(3)/5,mpf(2)/5),'EE-':(1,1,mpf(3)/5,mpf(6)/5)}.items():
        X0,v0=mpf(1)/2,mpf(1)/3
        D[nm]=(classA(1,1,p,q,x,y,(r2*e[0],r2*e[1]),(X0/r2,-v0/r2)),X0,v0)
    for nm,m,K33 in (('B>',mpc_(mpf(1)/5,mpf(1)/7),mpf(1)),('B<',mpc_(mpf(1)/5,mpf(1)/2),-mpf(1)/2)):
        X0,v0=mpf(1)/3,mpf(1)/2; z=(mpc_(1),mpc_(mpf(1)/2,1))
        D[nm]=(classB(1,z,r2*m,K33,(X0/r2,-v0/r2)),X0,v0)
    for nm,cp in (('C+',mpf(5)/8),('C-',-mpf(5)/8)):
        D[nm]=(coin_C0(mpf(1),mpc_(1,mpf(1)/2),mpf(1)/3,mpc_(mpf(3)/20,mpf(7)/10)/(2*r2),mpc_(-mpf(1)/6,1)/(2*r2),(1-16*cp)/20),None,mpf(1)/3)
    return D
COINS=mkcoins()
def job(a):
    nm,sr,si,N=a; M=M_of_s(coin_from_K(1,1,COINS[nm][0]),mp.mpc(mpf(sr),mpf(si)),N)
    return [[(mp.nstr(mp.re(M[i,j]),65),mp.nstr(mp.im(M[i,j]),65)) for j in range(4)] for i in range(4)]
def fitM0(nm,rad,KR,N,pool):
    pts=[r*mp.expj(th*mp.pi/180) for r in (rad,rad*mpf('0.8'),rad*mpf('0.62'),rad*mpf('0.45')) for th in mp.linspace(mpf(25),mpf(155),12)]
    raw=pool.map(job,[(nm,mp.nstr(mp.re(s),65),mp.nstr(mp.im(s),65),N) for s in pts],chunksize=1)
    A=mp.matrix(len(pts),2*KR); Y=mp.matrix(len(pts),16)
    for i,s in enumerate(pts):
        l=mp.log(s)
        for k in range(KR): A[i,k]=(s/rad)**k; A[i,KR+k]=(s/rad)**k*l
        for p in range(4):
            for q in range(4): Y[i,4*p+q]=mp.mpc(mpf(raw[i][p][q][0]),mpf(raw[i][p][q][1]))
    AH=A.transpose_conj(); X=(AH*A)**-1*(AH*Y)
    g=lambda row: mp.matrix([[X[row,4*p+q] for q in range(4)] for p in range(4)])
    return g(0),g(KR)
T3={(0,1,1,0):1j*mpf(1)/3}; pi=mp.pi; J=mpc_(0,1)
T4={(0,1,1,0):-pi/2+J,(0,1,1,1):J/4,(0,1,2,0):J/2,(0,2,1,0):J/2,(1,1,1,0):J/4}
T5={(0,1,1,0):-2*pi-7*J*pi**2/15+4*J,(0,1,1,1):-2*pi/5+J,(0,1,2,0):-4*pi/5+2*J,(0,2,1,0):-6*pi/5+2*J,(1,1,1,0):-3*pi/5+J,(0,1,1,2):J/5,(0,1,2,1):2*J/5,(0,1,3,0):3*J/5,
    (0,2,1,1):2*J/5,(0,2,2,0):4*J/5,(0,3,1,0):3*J/5,(1,1,2,0):2*J/5,(1,2,1,0):2*J/5,(2,1,1,0):J/5}
def val(T,p):
    if p in T: return T[p]
    q=(p[2],p[3],p[0],p[1]); return mp.conj(T[q]) if q in T else 0
def phis(Ap,GW,d):
    E=[mp.matrix([[1,0],[0,0]]),mp.matrix([[0,0],[0,1]])]; Di=[E[k]/d[k] for k in (0,1)]
    cur={(1,0):Di[0],(0,1):Di[1]}; S=dict(cur)
    for n in (2,3):
        new={}
        for (a,b),X in cur.items():
            for k in (0,1):
                q=(a+1,b) if k==0 else (a,b+1); Y=-(X*Ap*Di[k]); new[q]=new[q]+Y if q in new else Y
        for q,X in new.items(): S[q]=S[q]+X if q in S else X
        cur=new
    out=[mp.matrix(2,2) for _ in range(3)]
    for (q1,q2),B in S.items():
        for (p1,p2),C in S.items():
            if p1+p2+q1+q2<=4:
                co=H(C)*GW*B
                for k,T in enumerate((T3,T4,T5)): out[k]+=co*val(T,(p1,p2,q1,q2))
    return out
def det(X): return X[0,0]*X[1,1]-X[0,1]*X[1,0]
def tr(X): return X[0,0]+X[1,1]
def minors(rows):
    n=len(rows)+1; return [(-1)**j*mp.det(mp.matrix([[r[i] for i in range(n) if i!=j] for r in rows])) for j in range(n)]
def F2of(Ph):
    rows=[]
    for P in Ph:
        nn=abs(P[0,1])+abs(P[0,0])+abs(P[1,1]); rows.append([mp.re(P[0,0])/nn,mp.re(P[1,1])/nn,2*mp.re(P[0,1])/nn,-2*mp.im(P[0,1])/nn])
    n=minors(rows); return n[0]*n[1]-n[2]**2-n[3]**2
def Kser(D0,S,b1f,b2f,weight,nk=4):
    """coefficients frakK_1.. of K(lambda), K'(lambda)(f,f)=int weight(xi) Im< Dc b1 Dc D0 f, Dc b2 Dc D0 f>, Dc=(D0+lambda B(xi))^-1; b1f,b2f,B functions of xi; Gauss-Legendre in xi"""
    xs,ws=zip(*[(x,w) for x,w in GL]); out=[mp.matrix(2,2) for _ in range(nk)]; Di=D0**-1
    for x,w in zip(xs,ws):
        b1,b2,B=b1f(x),b2f(x),BF(b1f,b2f,x)
        T=[Di]
        for n in range(1,nk): T.append(-(T[-1]*B*Di))
        X=[[sum((T[a]*b*T[n-a]*D0 for a in range(1,n+1)),T[0]*b*T[n]*D0) for n in range(nk)] for b in (b1,b2)]
        for n in range(nk):
            Q=mp.matrix(2,2)
            for a in range(n+1): Q+=H(X[0][a])*S*X[1][n-a]
            out[n]+=(Q-H(Q))*(w*weight(x)/(n+1)/(2*J))
    return out
xx,ww=np.polynomial.legendre.leggauss(2)
def gl(n):
    P=mp.taylor(lambda x: mp.legendre(n,x),0,n)[::-1]; rts=mp.polyroots(P,maxsteps=200,extraprec=200); o=[]
    for r in rts:
        r=mp.re(r); dP=mp.diff(lambda x: mp.legendre(n,x),r); o.append(((1+r)/2,1/((1-r*r)*dP**2)))
    return o
GL=gl(12)
if __name__=="__main__":
    tab={'SS+':('0.01601-0.0000207i','-0.0020979','-0.00059316','-0.003183','-0.9536','1.3073e-5','-150.6'),'SS-':('0.005649+0.000573i','0.00017130','-9.7654e-5','-0.0001005','-0.4163','-1.16890','-1.072'),
     'EE+':('-0.03189+0.01392i','0.0054564','0.042186','-0.0001661','0.02658','6.6190e10','-13.89'),'EE-':('0.04248-0.000796i','-0.072361','-0.0019819','-0.008783','0.8213','946.82','-3781'),
     'B>':('-0.003111+0.01083i','0.00029757','0.00018694','-0.004834','0.2296','1.98843e-4','-18.49'),'B<':('0.002532-0.008814i','-0.0041380','-0.00014743','-0.004834','-0.6360','2.2056','-18.49'),
     'C+':('-0.13696+0.11648i','-0.0079916','-0.0022681','-3.296e-5','5.526-1.539i','-7.536e-5','2.795e-5'),'C-':('-0.12961+0.11581i','-0.0012739','-0.011389','-1.397e-4','2.394-5.284i','0.009631','6.232e-6')}
    with Pool(8) as pool:
        for nm in (sys.argv[1:] or list(COINS)):
            t0=time.time(); K,X0,v0=COINS[nm]; C=coin_from_K(1,1,K); case2=nm in('C+','C-')
            ks=[(mpf(0),mpf(0)),((mpf(0) if case2 else 2*mp.acot(X0)),2*mp.acot(v0))]
            dat=[crit_data(C,k) for k in ks]
            u1=mp.matrix([1,1,1,1])/2
            if case2:
                f,_,_,_=fbasis(1,1); bb=mp.matrix([0,0,1,-1]); Kb=f*K*H(f)*bb; u2=J*bb+Kb+(v0-Kb[2])*mp.matrix([1,1,1,1])
            else:
                g3=mp.matrix([[1,0,1],[-1,0,1],[0,1,-1],[0,-1,-1]]); n3=[r2,r2,mpf(2)]
                Km=mp.matrix(3,3)          # <g_a,(K-K_T)g_b>
                for a in range(3):
                    for b in range(3): Km[a,b]=K[a,b]*n3[a]*n3[b]
                Km[0,2]-=2*X0; Km[2,0]-=2*X0; Km[1,2]+=2*v0; Km[2,1]+=2*v0
                adj=mp.matrix(3,3)
                for i in range(3):
                    for j in range(3):
                        rr=[a for a in range(3) if a!=j]; cc=[a for a in range(3) if a!=i]; adj[i,j]=(Km[rr[0],cc[0]]*Km[rr[1],cc[1]]-Km[rr[0],cc[1]]*Km[rr[1],cc[0]])*(-1)**(i+j)
                b=adj[:,0]; kt=[X0,-X0,v0,-v0]; gb=g3*b; u2=mp.matrix([(kt[i]+J)*gb[i] for i in range(4)])
            chk=max(mp.norm(Dk(*ks[1])*C*u2-u2)/mp.norm(u2),mp.norm(C*u1-u1),dat[1][4][0],dat[1][4][1])
            us=[u1,u2]; ds=[]; 
            for (u,Hs,du,res,bal),uu in zip(dat,us):
                dt=det(Hs); eps=-1 if dt<0 else (J if Hs[0,0]>0 else -J); ds.append(eps/(2*pi*mp.sqrt(abs(dt))*mp.re((H(uu)*uu)[0])))
            rad=mpf('0.008'); N=26000
            if nm in ('EE-',): rad=mpf('0.004'); N=52000
            M0,S0=fitM0(nm,rad,9,N,pool)
            S0p=u1*H(u1)*ds[0]+u2*H(u2)*ds[1]; q=mp.mnorm(S0-S0p,'f')
            V=mp.matrix(4,2)
            for i in range(4): V[i,0]=u1[i]; V[i,1]=u2[i]
            # basis (*,1,*,0),(*,0,*,1) of U^perp
            Pb=mp.matrix(4,2)
            for col,j in ((0,1),(1,3)):
                A=mp.matrix([[mp.conj(u1[0]),mp.conj(u1[2])],[mp.conj(u2[0]),mp.conj(u2[2])]]); z=mp.lu_solve(A,mp.matrix([-mp.conj(u1[j]),-mp.conj(u2[j])])); Pb[0,col]=z[0];Pb[2,col]=z[1];Pb[j,col]=1
            S=H(Pb)*Pb; D0=H(Pb)*M0*Pb; Mi=M0**-1; Ap=(H(V)*Mi*V)**-1; W=Mi*V*Ap; GW=H(W)*W; Gff=H(M0*Pb)*(M0*Pb); Gxf=H(V)*M0*Pb
            Ph=phis(Ap,GW,ds); sw=lambda X: mp.matrix([[X[1,1],X[1,0]],[X[0,1],X[0,0]]]); Ph21=phis(sw(Ap),sw(GW),[ds[1],ds[0]])
            if not case2:
                als=[]
                for (u,Hs,du,res,bal),uu,dd in zip(dat,us,ds):
                    ph=(H(u)*uu)[0]; Hi=Hs**-1; y=[H(Pb)*(v*ph) for v in du]; al=mp.matrix(2,2)
                    for i in range(2):
                        for j in range(2): al+=(y[i]*H(y[j]))*Hi[i,j]
                    als.append(al*dd)
                BF=lambda b1f,b2f,x: als[0]*x-als[1]*(1-x)
                KK=Kser(D0,S,lambda x: als[0],lambda x: als[1],lambda x: 2*x*(1-x))
                Di=D0**-1; g=mp.matrix(2,2); r_1=H(W[:,0])*Pb*Di*als[1]*(J/2/mp.conj(ds[0])); r_2=H(W[:,1])*Pb*Di*als[0]*(J/2/mp.conj(ds[1]))
                for j in range(2): g[0,j]=r_1[j]; g[1,j]=r_2[j]
                Xm=KK[0]-H(g)*Ph[0]**-1*g; F4=Xm[0,0]*Gff[1,1]-Xm[1,1]*Gff[0,0]
            else:
                # true a_j(s,t) in the moving frame F(t) (Pb-basis), t=1e-14
                t=mpf(10)**-14; f,_,_,_=fbasis(1,1); b3=H(f)*bb; n2=mp.re((H(u2)*u2)[0]); Ct=coin_from_K(1,1,K-(b3*H(b3))*(t*n2/8))
                kk,om,ut,_=newton_crit(Ct,[mpf(0),ks[1][1]]); phs=(H(ut)*u2)[0]; ut=ut*phs/abs(phs)*mp.norm(u2)
                Vt=mp.matrix(4,2)
                for i in range(4): Vt[i,0]=u1[i]; Vt[i,1]=ut[i]
                Pt=mp.eye(4)-Vt*(H(Vt)*Vt)**-1*H(Vt); Ft=Pt*Pb; Vd=Vt*(H(Vt)*Vt)**-1
                xis=[mpf('0.25'),mpf('0.5'),mpf('0.9')]
                al2={};ct={}
                for j,kc in ((1,mpf(0)),(2,ks[1][1])):
                    for x in xis:
                        a=a_of(Ct,t*x,kc); al2[j,x]=H(Ft)*a*Ft/t**2; ct[j,x]=H(Ft)*a*Vd/t      # columns: coefficient of u_i^#
                def beta(j,x):                      # derivative of (6.18) with respect to l_j at l=(1,1); FU-columns c~ , UF rows = adjoint (d_j real)
                    B=ct[1,x]+ct[2,x]; r=al2[j,x].copy()
                    for i in (0,1): r-=(ct[j,x][:,i]*H(B[:,i])+B[:,i]*H(ct[j,x][:,i]))/ds[i]
                    return r+B[:,j-1]*H(B[:,j-1])/ds[j-1]
                bv={(j,x): beta(j,x) for j in (1,2) for x in xis}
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
                BF=lambda b1f,b2f,x: b1f(x)+b2f(x)
                KK=Kser(D0,S,lag(1),lag(2),lambda x: mpf(-2))
                herm=max(mp.mnorm(bv[k]-H(bv[k]),'f') for k in bv)
                x=xis[0]; c21=H(ct[2,x][:,0])/(x-1); c12=H(ct[1,x][:,1])/x      # rows c_2^(1), c_1^(2)
                Bf=mp.matrix([[c21[0],c21[1]],[c12[0],c12[1]]])
                # u_1=(1,1,1,1) in 8.4 : the coefficient of u_1 scales by 1/2 ; factor (pi|delta|)^2
                dst=2*mp.re(u2[1]-u2[0]); F4=mp.conj(det(Bf))/2*(pi*abs(dst))**2
            K1=KK[0]; Gi=Gff**-1; F3=det(Gi*K1)
            dets=[0]*(5)
            for i in range(4):
                for j in range(4):
                    if i+j+2<=4: dets[i+j+2]+=KK[i][0,0]*KK[j][1,1]-KK[i][0,1]*KK[j][1,0]
            sc=abs(K1[0,1])+abs(K1[0,0])+abs(K1[1,1]); n=minors([[mp.re(z)/sc**(k+1) for z in (KK[k][0,0],KK[k][1,1],2*mp.re(KK[k][0,1]),-2*mp.im(KK[k][0,1]),-dets[k+1])] for k in range(4)]); F5=n[0]*n[1]-n[2]**2-n[3]**2
            P3=Ph[0]; adjP=mp.matrix([[P3[1,1],-P3[0,1]],[-P3[1,0],P3[0,0]]]); Pf=H(Gxf)*adjP*Gxf; Tt=Gi*K1; t_0=tr(Gi*Pf); t_1=tr(Gi*Pf*Tt); F6=t_1**2-t_0*t_1*tr(Tt)+t_0**2*det(Tt)
            if not case2: F6=F6/(t_0**2*det(Tt))
            s=lambda z,n=6: mp.nstr(z,n)
            print('[%s] crit.residual %s  |S0-sum d u u^*|=%s   tr(D0D0^*)^-1 K1 / |K1| = %s   min Re D0 ok: %s'%(nm,s(chk,2),s(q,2),s(abs(tr((D0*S**-1*H(D0))**-1*K1))/mp.mnorm(K1,'f'),2),
                  mp.re(tr(D0+H(D0)-S))>=0 and mp.re(det(D0+H(D0)-S))>=0)+('   herm(beta) %s'%s(herm,2) if case2 else ''))
            for lab,mine,tb in zip(('F1','F2(12)','F2(21)','F3','F4','F5','F6'),(GW[0,1],F2of(Ph),F2of(Ph21),F3,F4,F5,F6),tab[nm]):
                print('     %-7s own %-34s table %s'%(lab,s(mp.re(mine) if lab!='F1' and not(lab=='F4' and case2) else mine,7),tb))
            print('     [%.0fs]'%(time.time()-t0)); sys.stdout.flush()
