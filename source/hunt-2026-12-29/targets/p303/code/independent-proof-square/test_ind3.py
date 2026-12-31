import sys; sys.path.insert(0,'.')
import numpy as np
from mnum import *
from cert_c0cond import *
F_=Fr; np.set_printoptions(precision=6,suppress=True,linewidth=200)
g2n=lambda M: np.array([[complex(float(e.r),float(e.i)) for e in r] for r in M])
def Cof(KK):   # C=1/4 one one^* + f-part of (K-i)(K+i)^-1 on (1,1,1,1)-perp
    u=np.ones(4)/2; P=np.eye(4)-np.outer(u,u); return np.outer(u,u)+P@(KK-1j*np.eye(4))@np.linalg.inv(KK+1j*np.eye(4))@P
for q0 in (10,-10):
    c=C0coin(F_(1),F_(1,2),F_(1),F_(7,10),F_(q0),F_(1,3)); c.points(); L=local(c); KK=g2n(c.KK); C0=g2n(c.C)
    print('C from KK: %.1e'%abs(Cof(KK)-C0).max())
    Fm=g2n(L['Ph']); u1=np.ones(4,complex); u2=np.array([complex(float(e.r),float(e.i)) for e in c.u[1]]); b=np.array([0,0,1,-1.]); n2=np.vdot(u2,u2).real
    dl=float(L['dl']); fac=1/(np.pi*abs(dl)); v0=float(c.v0); T2=np.diag([1,1,(v0+1j)/(v0-1j),(v0-1j)/(v0+1j)])
    print('(1-C)u2-2ib: %.1e'%abs((np.eye(4)-C0)@u2-2j*b).max(),' (1-T2C)u2: %.1e'%abs(u2-T2@C0@u2).max(),'delta_*',dl,2*(u2[1]-u2[0]).real)
    Ct=lambda t: Cof(KK-t*n2/8*np.outer(b,b))
    # energy omega_2(t) of the critical point near x_2 and x_1
    for t in (1e-3,2e-3):
        C=Ct(t); 
        # critical energies from eigenvalues of T2 C near 1 (kappa_1=0): find by Newton in (k1,k2)
        def E(k1,k2):
            D=np.diag(np.exp(1j*np.array([k1,-k1,k2,-k2]))); w=np.linalg.eigvals(D@C); return -np.angle(w[np.argmin(abs(w-1))])
        x=np.array([0.0,2*np.arctan2(1,v0)]); h=1e-3
        for _ in range(8):
            g=np.array([(E(x[0]+h,x[1])-E(x[0]-h,x[1]))/2/h,(E(x[0],x[1]+h)-E(x[0],x[1]-h))/2/h]); H=np.array([[(E(x[0]+h,x[1])-2*E(*x)+E(x[0]-h,x[1]))/h/h,0],[0,0]])
            H[0,1]=H[1,0]=(E(x[0]+h,x[1]+h)-E(x[0]+h,x[1]-h)-E(x[0]-h,x[1]+h)+E(x[0]-h,x[1]-h))/4/h/h; H[1,1]=(E(x[0],x[1]+h)-2*E(*x)+E(x[0],x[1]-h))/h/h
            x=x-np.linalg.solve(H,g)
        om=E(*x); print('t=%g: critical energy near x_2: %.10f (ratio %.6f), at x_1: %.1e, kappa_1 at the critical point %.2e'%(t,om,om/t,E(0,0),x[0]))
        S=[];Y=[]; k2=x[1]
        for ce in (0,om/2,om):
            for rho in np.geomspace(t/6,4*t if ce!=om/2 else 6*t,8):
                for ph in np.linspace(0.1,np.pi-0.1,9): S.append(ce+rho*np.exp(1j*ph)); Y.append(Mnum(C,S[-1],tol=2e-14,brk=[0.0,k2]).ravel())
        S=np.array(S); Y=np.array(Y); KD=5; z=S/t; Ls=np.log(z); Lt=np.log(z-om/t)
        A=np.stack([z**k for k in range(KD)]+[z**k*Ls for k in range(KD)]+[z**k*Lt for k in range(KD)],1); sc=abs(A).max(0)
        sol,_,rk,sv=np.linalg.lstsq(A/sc,Y,rcond=1e-16); sol=(sol/sc[:,None]).reshape(3*KD,4,4); res=abs(A@sol.reshape(3*KD,16)-Y).max()
        a=lambda j,xi: sum(sol[KD*j+k]*xi**k for k in range(KD))
        print('  fit residual %.1e cond %.1e'%(res,sv[0]/sv[-1]))
        for xi in (0.25,0.5,0.8,1.3):
            out=[]
            for j in (1,2):
                al=sum(g2n(L['al'][j][k])*xi**k for k in range(3))*fac; B=[sum(g2n(L['Bs'][j][i][k])*xi**k for k in range(2))*fac for i in (1,2)]
                FF=Fm.conj().T@a(j,xi)@Fm/t**2; Fa=Fm.conj().T@a(j,xi)/t; pr=B[0]@u1[None,:].conj()+B[1]@u2[None,:].conj()
                out+=['a_%d: FF err %.1e of %.1e, F err %.1e of %.1e'%(j,abs(FF-al).max(),abs(al).max(),abs(Fa-pr).max(),abs(pr).max())]
            print('  xi=%.2f'%xi,' | '.join(out))
        # Gamma with F(0) and F(t), beta_j
        w,vec_=np.linalg.eig(np.diag(np.exp(1j*np.array([x[0],-x[0],x[1],-x[1]])))@C); u2t=vec_[:,np.argmin(abs(w-np.exp(-1j*om)))]; u2t=u2t*np.vdot(u2t,u2)/np.vdot(u2t,u2t)
        V0=np.column_stack([u1,u2]); Vt=np.column_stack([u1,u2t]); Ft=Fm-Vt@np.linalg.solve(Vt.conj().T@Vt,Vt.conj().T@Fm)
        d1=sol[KD][:,:]; 
        def Gam(FF,VV,l1,l2,xi):
            a1,a2=a(1,xi),a(2,xi); Vd=VV@np.linalg.inv(VV.conj().T@VV); Fd=FF@np.linalg.inv(FF.conj().T@FF); X=l1*a1+l2*a2; m=np.diag(np.diag(Vd.conj().T@X@Vd)); n=Vd.conj().T@X@FF; nt=FF.conj().T@X@Vd
            return FF.conj().T@X@FF-nt@np.linalg.inv(m)@n
        bt=betas(L)
        for xi in (0.3,0.7):
            for (nme,FF,VV) in (('F(0)',Fm,V0),('F(t)',Ft,Vt)):
                e=1e-4; b1=(Gam(FF,VV,1+e,1,xi)-Gam(FF,VV,1-e,1,xi))/2/e/t**2; b2=(Gam(FF,VV,1,1+e,xi)-Gam(FF,VV,1,1-e,xi))/2/e/t**2
                c1,c2=[sum(g2n(bt[j][k])*xi**k for k in range(3))*fac for j in (1,2)]
                print('  xi=%.1f %s: beta_1 err %.1e of %.1e, beta_2 err %.1e of %.1e'%(xi,nme,abs(b1-c1).max(),abs(c1).max(),abs(b2-c2).max(),abs(c2).max()))
