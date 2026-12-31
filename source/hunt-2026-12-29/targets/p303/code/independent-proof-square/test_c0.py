"""Independent end-to-end test at (C0) walls: a_j(s,t) from contour integrals of the flat-line formula + random higher order terms;
exact loop integral Delta(t,L); compare with b_2 (xf) and K~(lambda) (ff) of cert_c0cond.py"""
from test_pair import *
import test_pair as tp
from cert_c0cond import conditions0, C0coin
from mpmath import exp
F=Fr
def fl(e): return mpc(mpf(e.r.numerator)/e.r.denominator,mpf(e.i.numerator)/e.i.denominator)
def runC0(c):
    r,x=conditions0(c,show=False); M0=m_(x['M0']); u1=matrix([1,1,1,1]); u2=matrix([fl(e) for e in c.u[1]]); K=matrix([[fl(c.KK[i][j]) for j in range(4)] for i in range(4)])
    Ph=m_(cc.bm(x['L']['Ph'])); S=H(Ph)*Ph; Si=inverse(S); Pf=Ph*Si*H(Ph); One=matrix([[1 if i==j else 0 for j in range(4)] for i in range(4)]); Pu=One-Pf; Ki=K+1j*One
    v0=mpf(c.v0.numerator)/c.v0.denominator; dl=2*(u2[1]-u2[0]).real; n2=(H(u2)*u2)[0].real; b=matrix([0,0,1,-1]); sgn=1 if dl>0 else -1
    def uq(v,s,t):
        tau=v-v0; u=u2+tau*u1; nn=n2+2*tau*sum(z.real for z in u2)+4*tau*tau; k1=(s*nn-t*n2)/(dl*tau); e,w=u[0],u[1]
        h1=matrix([e,-w,-(e-w)/2,-(e-w)/2]); h2=matrix([e,w,-(e+w)/2,-(e+w)/2])
        return u+Pf*(Ki*h1)*(k1/2)+Pf*(Ki*h2)*(s/2)-Pf*b*(t*n2/4)
    def ab(s,t):          # a_1,a_2 for real s,t
        out=[]
        for (R,cen,sg) in ((mpf(4),v0,-1),(mpf(1)/4,v0,1)):       # large circle: residue at infinity = - integral ; small circle around v0
            N=64; tot=matrix(4,4)
            if R==4: N=160
            for k in range(N):
                z=exp(2j*pi*k/N); v=cen+R*z; y=uq(v,s,t); yc=uq(mp.conj(v),s,t); tot+=(y*H(yc))*(R*z/((1+v*v)*(v-v0)*N))
            out.append(tot*(sg/(pi*dl)))
        a1=out[0]*sgn; a2=out[1]*(-sgn); return a1,a2
    # a_j(s,t) are polynomials of degree 2 in (s,t): interpolate once (homogeneous pieces), at t=1 scale
    pts=[(mpf(i),mpf(j)) for (i,j) in ((0,0),(1,0),(0,1),(1,1),(2,0),(0,2))]; vals=[ab(*p) for p in pts]; A_=matrix([[1,s,t,s*t,s*s,t*t] for s,t in pts]); Ai=inverse(A_)
    co=[[sum((vals[q][k]*Ai[m,q] for q in range(6)),matrix(4,4)) for m in range(6)] for k in (0,1)]
    chk=ab(mpf('0.3'),mpf('0.7')); sq,tq=mpf('0.3'),mpf('0.7'); print(' polynomial check',[mp.nstr(max(abs((sum((co[k][m]*z for m,z in enumerate((1,sq,tq,sq*tq,sq*sq,tq*tq))),matrix(4,4))-chk[k])[i,j]) for i in range(4) for j in range(4)),3) for k in (0,1)])
    print(' a_j(0,0) rank one with d_j:',mp.nstr(co[0][0][0,0],12),mp.nstr(-1/(pi*abs(dl)),12),'|',mp.nstr((H(u2)*co[1][0]*u2)[0]/n2**2,12),mp.nstr(-1/(pi*abs(dl)*(1+v0**2)),12))
    R1=[Pu*rc(4,4)*Pu for _ in (0,1)]; R2=[(lambda Z: Pu*Z*Pf+Pf*Z*Pu)(rc(4,4)) for _ in (0,1)]; R3=[Pf*rc(4,4)*Pf for _ in (0,1)]; M10,M01=rc(4,4),rc(4,4)
    def Minv(s,t,l1,l2,conj):
        mon=(1,s,t,s*t,s*s,t*t); a=[sum((co[k][m]*z for m,z in enumerate(mon)),matrix(4,4))+(s-(0,t)[k])*(R1[k]+t*R2[k]+t*t*R3[k]) for k in (0,1)]; Mr=M0+s*M10+t*M01
        if conj: a=[H(z) for z in a]; Mr=H(Mr)
        return inverse(Mr+l1*a[0]+l2*a[1])
    words=[(1,(1,1,1,1)),(-1,(0,0,0,0)),(1,(0,0,0,1)),(-1,(1,0,1,1)),(1,(1,0,0,0)),(-1,(1,1,0,1))]; tw=2j*pi; E=matrix(4,4); MP=M0*Ph
    for i in range(4):
        E[i,0],E[i,1]=u1[i],u2[i]
        for j in (0,1): E[i,j+2]=MP[i,j]
    def Delta(t,L):
        tot=matrix(4,4)
        for xi,w in tp.GL:
            s=xi*t; l1=L+log(xi); l2=L+log(1-xi); z=matrix(4,4)
            for sg,q in words: z+=sg*(Minv(s,t,l1+tw*q[2],l2+tw*q[3]-1j*pi,True)*Minv(s,t,l1+tw*q[0],l2+tw*q[1]+1j*pi,False))
            tot+=w*z
        return H(E)*(tot*(t/(2*pi)))*E
    return x,Delta,dl,v0
if __name__=='__main__':
    for q0 in (10,-10):
        c=C0coin(F(1),F(1,2),F(1),F(7,10),F(q0),F(1,3)); x,Delta,dl,v0=runC0(c); print('== C0 q0',q0); A,Gm,dd=geom(c,x['M0']); Ph=[m_(P) for P in phis(A,Gm,dd)]
        L=mpc(-400,150); t=mpf(10)**(-14); D=Delta(t,L); pr=sum((P*((L+2j*pi)**(-k)-L**(-k)) for P,k in zip(Ph,(3,4,5))),matrix(2,2)); print(' xx ratio',show(matrix([[D[i,j]/t/pr[i,j] for j in (0,1)] for i in (0,1)])))
        # b_2=(i/4) diag(1/d) G diag(1/d) [B2^(1)hat ; B1^(2)hat]/(pi|dl|)
        f=1/(pi*abs(dl)); B21,B12=x['L']['Bs'][2][1],x['L']['Bs'][1][2]; Bh=matrix([[mp.conj(fl(B21[1][i][0]))*f for i in (0,1)],[mp.conj(fl(B12[1][i][0]))*f for i in (0,1)]])
        d=[m_(acb_mat([[e]]))[0,0] for e in dd]; q=matrix([[mpf(1)/2,0],[0,1]]); d[0]=d[0]/4; G1_=q*m_(Gm)*q; Di=matrix([[1/d[0],0],[0,1/d[1]]]); b2=Di*G1_*Di*Bh*(mpc(0,1)/4)   # everything for u1=(1,1,1,1)
        for LL in (L,20*L):
            D=Delta(t,LL); pr=b2*((LL+2j*pi)**(-2)-LL**(-2)); print(' xf/t^2 ratio',show(matrix([[D[i,j+2]/t**2/pr[i,j] for j in (0,1)] for i in (0,1)])))
        KK=[m_(k) for k in x['KK']]; sc=max(abs(KK[0][i,j]) for i in (0,1) for j in (0,1))
        for lam in (mpc(0,'0.01'),mpc('0.015','-0.01')):
            for t in (mpf(10)**(-4),mpf(10)**(-6)):
                D=Delta(t,lam/t**2); pr=sum((KK[k]*((k+1)*lam**k) for k in range(len(KK))),matrix(2,2)); print(' ff lam',mp.nstr(lam,3),'t',mp.nstr(t,2),'max rel err',mp.nstr(max(abs(D[i+2,j+2]/t**5/(2j*pi)-pr[i,j]) for i in (0,1) for j in (0,1))/sc,3))
