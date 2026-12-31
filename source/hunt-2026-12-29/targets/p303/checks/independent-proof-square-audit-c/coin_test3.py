# (6.1) at t != 0 for real coins: M(s;C) - a_1(s) log(s-om_1) - a_2(s) log(s-om_2) must be analytic near s=0 ; a_j(s) by period integrals (Remark 1.5), own code.
# also (6.2): a_j(om_j) = d_j u_j u_j^* with the t-dependent critical vectors, and control: wrong branch / wrong coefficient must fail.
from table85 import *
def jobC(a):
    K,sr,si,N=a; Km=mp.matrix([[mp.mpc(mpf(x),mpf(y)) for (x,y) in row] for row in K]); M=M_of_s(coin_from_K(1,1,Km),mp.mpc(mpf(sr),mpf(si)),N)
    return [[(mp.nstr(mp.re(M[i,j]),65),mp.nstr(mp.im(M[i,j]),65)) for j in range(4)] for i in range(4)]
def ser(K): return [[(mp.nstr(mp.re(K[i,j]),65),mp.nstr(mp.im(K[i,j]),65)) for j in range(3)] for i in range(3)]
def main():
    X=mp.matrix([[mpf('0.37'),mpc_('0.21','-0.45'),mpc_('0.33','0.12')],[mpc_('0.21','0.45'),mpf('-0.52'),mpc_('-0.27','0.41')],[mpc_('0.33','-0.12'),mpc_('-0.27','-0.41'),mpf('0.64')]])
    with Pool(8) as pool:
        for nm in ('SS+','EE+','B>','C+'):
            K,X0,v0=COINS[nm]; case2=nm in('C+','C-'); k2=(mpf(0) if case2 else 2*mp.acot(X0),2*mp.acot(v0))
            for eps in (mpf('0.01'),):
                if case2:
                    f,_,_,_=fbasis(1,1); bb=mp.matrix([0,0,1,-1]); Kb=f*K*H(f)*bb; u2=1j*bb+Kb+(v0-Kb[2])*mp.matrix([1,1,1,1]); b3=H(f)*bb; n2=mp.re((H(u2)*u2)[0])
                    Kt=K-(b3*H(b3))*(eps*mpf('0.2')*n2/8)
                else: Kt=K+X*eps
                C=coin_from_K(1,1,Kt)
                k_1,om1,ut1,H1=newton_crit(C,[mpf(0),mpf(0)]); k_2,om2,ut2,H2=newton_crit(C,list(k2))
                # y_1 = u_1 is still a critical vector in the normal form (x_1 stays at T=1, energy 0)
                print('[%s] om_1=%s  om_2=%s  kappa shift of x_2: %s %s'%(nm,mp.nstr(om1,3),mp.nstr(om2,10),mp.nstr(k_2[0]-k2[0],4),mp.nstr(k_2[1]-k2[1],4)))
                rad=mpf('0.008'); N=26000; KR=9
                pts=[r*mp.expj(th*mp.pi/180) for r in (rad,rad*mpf('0.8'),rad*mpf('0.62')) for th in mp.linspace(mpf(25),mpf(155),12)]
                raw=pool.map(jobC,[(ser(Kt),mp.nstr(mp.re(s),65),mp.nstr(mp.im(s),65),N) for s in pts],chunksize=1)
                Ms=[mp.matrix([[mp.mpc(mpf(x),mpf(y)) for (x,y) in row] for row in M]) for M in raw]
                # critical point data
                dd=[]
                for (kk,om,u,Hs) in ((k_1,om1,ut1,H1),(k_2,om2,ut2,H2)):
                    dt=det(Hs); e=-1 if dt<0 else (1j if Hs[0,0]>0 else -1j); dd.append(mp.mpc(e)/(2*mp.pi*mp.sqrt(abs(dt))))
                a1=lambda s: a_of(C,s,k_1[1],rho=mpf('0.45'),N=400); a2=lambda s: a_of(C,s,k_2[1],rho=mpf('0.45'),N=400)
                A10=a1(om1+mpf(10)**-20); A20=a2(om2+mpf(10)**-20); E1=ut1*H(ut1)*dd[0]; E2=ut2*H(ut2)*dd[1]
                sg=[mpf(1),mpf(1)]
                # the sheet at k_2c+rho selects the orientation of the cycle: compare with d_j u_j u_j^*
                for j,(A,E) in enumerate(((A10,E1),(A20,E2))):
                    if mp.mnorm(A+E,'f')<mp.mnorm(A-E,'f'): sg[j]=mpf(-1)
                print('     |a_1(om_1)-d_1u_1u_1^*|=%s  |a_2(om_2)-d_2u_2u_2^*|=%s  orientation signs %s'%(mp.nstr(mp.mnorm(A10*sg[0]-E1,'f'),2),mp.nstr(mp.mnorm(A20*sg[1]-E2,'f'),2),[int(x) for x in sg]))
                def resid(f):
                    A=mp.matrix(len(pts),KR); Y=mp.matrix(len(pts),16)
                    for i,s in enumerate(pts):
                        for k in range(KR): A[i,k]=(s/rad)**k
                        R=Ms[i]-f(i,s)
                        for p in range(4):
                            for q in range(4): Y[i,4*p+q]=R[p,q]
                    AH=H(A); Xx=mp.lu_solve(AH*A,AH*Y[:,0]) ; G=(AH*A)**-1; Xx=G*(AH*Y); D=A*Xx-Y; return max(abs(z) for z in D)
                av=[(a1(s)*sg[0],a2(s)*sg[1]) for s in pts]
                good=resid(lambda i,s: av[i][0]*mp.log(s-om1)+av[i][1]*mp.log(s-om2))
                bad1=resid(lambda i,s: av[i][0]*mp.log(s-om1)); bad2=resid(lambda i,s: av[i][0]*mp.log(s-om1)+av[i][1]*mp.log(s-om2)*mpf('1.0001')); bad3=resid(lambda i,s: av[i][0]*mp.log(s-om1)+av[i][1]*mp.log(s-om2*mpf('1.001')))
                print('     residual of the polynomial fit of M_reg (degree 8, |s|<=0.008): %s   controls: without a_2 %s, a_2*1.0001 %s, om_2*1.001 %s'%tuple(mp.nstr(x,2) for x in (good,bad1,bad2,bad3)),flush=True)
if __name__=="__main__": main()
