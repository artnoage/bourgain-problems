"""Independent end-to-end test of the expansions at pair walls (A),(B): exact loop integral Delta(t,L), t and L independent,
random values for all data that should not matter; compare with Phi_k, g, K_k used in the certificates."""
from mpmath import mp, mpf, mpc, matrix, quad, log, pi, inverse
import random, sys
mp.dps=40
from cert_q1 import *
import cert_cond as cc
def m_(A): return matrix([[mpc(mpf(str(A[i,j].real.mid().str(45,radius=False))),mpf(str(A[i,j].imag.mid().str(45,radius=False)))) for j in range(A.ncols())] for i in range(A.nrows())])
def H(A): return A.transpose_conj()
random.seed(7); rc=lambda n,m,sc=0.3: matrix([[mpc(random.gauss(0,sc),random.gauss(0,sc)) for _ in range(m)] for _ in range(n)])
def setup(c):
    r,x=cc.conditions(c,show=False); M0=m_(x['M0']); u=[matrix([mpc(mpf(e.r.numerator)/e.r.denominator,mpf(e.i.numerator)/e.i.denominator) for e in c.u[k]]) for k in (0,1)]
    d=[c.eps[k].ball()/(2*PI*(arb(c.sH[k].numerator)/c.sH[k].denominator)*(arb(c.n2[k].numerator)/c.n2[k].denominator)) for k in (0,1)]
    d=[m_(acb_mat([[e]]))[0,0] for e in d]
    Ph=m_(cc.bm(cc.null2(c.u)))            # basis of F (columns), not orthonormal
    al=[]
    for k in (0,1):
        Y=[[sum((cc.null2(c.u)[i][a].c()*w[i] for i in range(4)),G()) for w in (cc.deriv(c,k,0),cc.deriv(c,k,1))] for a in range(2)]; h=c.H[k]; D=c.dH[k]; Hi=[[h[1][1]/D,-h[0][1]/D],[-h[0][1]/D,h[0][0]/D]]
        al.append(m_(cc.bm(mm(mm(Y,Hi),ct(Y))))*d[k])       # Ph^* a_tilde Ph
    return r,x,M0,u,d,Ph,al
def run(name,c):
    r,x,M0,u,d,Ph,al=setup(c); S=H(Ph)*Ph; Si=inverse(S); V=matrix(4,2)
    for i in range(4): V[i,0],V[i,1]=u[0][i],u[1][i]
    # full a_tilde_j with prescribed F-block and random other blocks
    Pf=Ph*Si*H(Ph); Pu=matrix([[1 if i==j else 0 for j in range(4)] for i in range(4)])-Pf
    at=[]
    for k in (0,1):
        Rn=rc(4,4); at.append(Ph*Si*al[k]*Si*H(Ph)+Pu*Rn*Pu+Pu*Rn*Pf+Pf*Rn*Pu)
    M10,M01=rc(4,4),rc(4,4); du=[rc(4,1),rc(4,1)]
    def Minv(s,t,l1,l2,conj):
        u1=u[0]+t*du[0]; u2=u[1]+t*du[1]
        a1=d[0]*(u1*H(u1))+s*at[0]; a2=d[1]*(u2*H(u2))+(s-t)*at[1]; Mr=M0+s*M10+t*M01
        if conj: a1,a2,Mr=H(a1),H(a2),H(Mr)
        return inverse(Mr+l1*a1+l2*a2)
    words=[(1,(1,1,1,1)),(-1,(0,0,0,0)),(1,(0,0,0,1)),(-1,(1,0,1,1)),(1,(1,0,0,0)),(-1,(1,1,0,1))]; tw=2j*pi
    E=matrix(4,4)                      # columns: V, M0*Ph
    MP=M0*Ph
    for i in range(4):
        for j in (0,1): E[i,j]=V[i,j]; E[i,j+2]=MP[i,j]
    def Delta(t,L):
        def f(xi):
            s=xi*t; l1=L+log(xi); l2=L+log(1-xi); tot=matrix(4,4)
            for sg,w in words: tot+=sg*(Minv(s,t,l1+tw*w[2],l2+tw*w[3]-1j*pi,True)*Minv(s,t,l1+tw*w[0],l2+tw*w[1]+1j*pi,False))
            return tot
        n=[mpf(0),mpf(1)/2,mpf(1)]; nodes=GL
        tot=matrix(4,4)
        for y,w in nodes: tot+=w*f(y)
        return H(E)*(tot*(t/(2*pi)))*E
    return x,Delta,al,d
# quadrature on (0,1) for log singularities: xi = y^3(10-15y+6y^2) smooth step applied twice, Gauss-Legendre
def nodes(n):
    import mpmath
    xs=[];
    P=lambda y: y**3*(10-15*y+6*y*y); dP=lambda y: 30*y*y*(1-y)**2
    from numpy.polynomial.legendre import leggauss
    import numpy as np
    x0,_=leggauss(n); out=[]
    for a in x0:
        a=mpf(a)
        for _ in range(4):
            p0,p1=mpf(1),a
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*a*p1-(k-1)*p0)/k
            dp=n*(a*p1-p0)/(a*a-1); a-=p1/dp
        w=2/((1-a*a)*dp*dp); y=(1+a)/2; w=w/2; z=P(y); out.append((P(z),w*dP(y)*dP(z)))
    return out
GL=nodes(60)
def show(A): return [mp.nstr(A[i,j],7) for i in range(A.rows) for j in range(A.cols)]
if __name__=='__main__':
    for n,c in L6().items():
        x,Delta,al,d=run(n,c); print('==',n)
        A,Gm,dd=geom(c,x['M0']); Ph=[m_(P) for P in phis(A,Gm,dd)]; g=m_(x['g1']); KK=[m_(k) for k in x['KK']]
        # xx: t->0 , L=-3000
        L=mpc(-400,150); t=mpf(10)**(-14); D=Delta(t,L); pr=sum((P*((L+tw_)**(-k)-L**(-k)) for P,k,tw_ in zip(Ph,(3,4,5),[2j*pi]*3)),matrix(2,2))
        print(' xx ratio (1+O(L^-3)):',show(matrix([[D[i,j]/t/pr[i,j] for j in (0,1)] for i in (0,1)])))
        pr=g*(1/(L+2j*pi)-1/L); L2=L*20; D2=Delta(t,L2); pr2=g*(1/(L2+2j*pi)-1/L2)
        print(' xf/t^2 ratio L:',show(matrix([[D[i,j+2]/t**2/pr[i,j] for j in (0,1)] for i in (0,1)])),' 20L:',show(matrix([[D2[i,j+2]/t**2/pr2[i,j] for j in (0,1)] for i in (0,1)])))
        for lam in (mpc(0,'0.02'),mpc('0.03','-0.02')):
            for t in (mpf(10)**(-6),mpf(10)**(-8)):
                D=Delta(t,lam/t); sc=max(abs(KK[0][i,j]) for i in (0,1) for j in (0,1)); pr=sum((KK[k]*((k+1)*lam**k) for k in range(len(KK))),matrix(2,2))
                print(' ff lam',mp.nstr(lam,3),'t',mp.nstr(t,2),'max rel error',mp.nstr(max(abs(D[i+2,j+2]/t**3/(2j*pi)-pr[i,j]) for i in (0,1) for j in (0,1))/sc,3))
