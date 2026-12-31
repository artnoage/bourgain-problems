"""Conditions (P0)...(P10) and g_C at a coincidence coin. README.md gives their names F_1 to F_6 in the text (8.5), in ball arithmetic (cert_c.py supplies the exact data and M_0)."""
from cert_c import *
PI=arb.pi(); J=acb(0,1)
def bm(A): return acb_mat([[e.ball() for e in r] for r in A])
def H_(A): return A.transpose().conjugate() if hasattr(A,'conjugate') else acb_mat([[A[i,j].conjugate() for i in range(A.nrows())] for j in range(A.ncols())])
def sub(A,rows,cols): return acb_mat([[A[i,j] for j in cols] for i in rows])
def nz(x): return not acb(x).contains(acb(0))
def null2(U):                               # exact basis of the orthogonal complement of two vectors
    r=[[e.c() for e in u] for u in U]; A=[[r[0][0],r[0][2]],[r[1][0],r[1][2]]]; cols=[]
    for j in (1,3):
        z=solve(A,[[-r[0][j]],[-r[1][j]]]); f=[G()]*4; f[0]=z[0][0]; f[2]=z[1][0]; f[j]=G(1); cols.append(f)
    return [[cols[c][i] for c in range(2)] for i in range(4)]
def deriv(c,k,al):                           # d_alpha u_k modulo u_k: (1-D_kC) w = i Z_alpha u_k, exact
    A=[c.A1,c.A2][k]; u=c.u[k]; rhs=[I*Z[al][i]*u[i] for i in range(4)]
    B=[[A[i][j]+u[i]*u[j].c() for j in range(4)] for i in range(4)]     # invertible since the eigenvalue is simple
    return [r[0] for r in solve(B,[[e] for e in rhs])]
def conditions(c,nk=5,show=True):
    c.points(); M0=acb_mat(c.M0()); V=[[c.u[0][i],c.u[1][i]] for i in range(4)]; Ph=null2(c.u); Vb,P=bm(V),bm(Ph); Ps,Vs=H_(P),H_(Vb)
    d=[c.eps[k].ball()/(2*PI*(arb(c.sH[k].numerator)/c.sH[k].denominator)*(arb(c.n2[k].numerator)/c.n2[k].denominator)) for k in (0,1)]
    al=[]
    for k in (0,1):
        Y=[[sum((Ph[i][a].c()*w[i] for i in range(4)),G()) for w in (deriv(c,k,0),deriv(c,k,1))] for a in range(2)]; h=c.H[k]; D=c.dH[k]; Hi=[[h[1][1]/D,-h[0][1]/D],[-h[0][1]/D,h[0][0]/D]]
        al.append(bm(mm(mm(Y,Hi),ct(Y)))*d[k])
    Dg=Ps*M0*P; Di=Dg.inv(); S=Ps*P; Vt=Vb*(Vs*Vb).inv(); W=Vt-P*Di*Ps*M0*Vt; g=H_(W)*W
    gam=g[0,1]/(d[0].conjugate()*d[1]); Phi3=acb_mat([[0,gam/(3*J)],[(gam/(3*J)).conjugate(),0]]); W1,W2=sub(W,range(4),[0]),sub(W,range(4),[1])
    r1=H_(W1)*P*Di*al[1]*(J/2/d[0].conjugate()); r2=H_(H_(al[0])*H_(Di)*Ps*W2*(1/d[1]))*(J/2); g1=acb_mat([[r1[0,0],r1[0,1]],[r2[0,0],r2[0,1]]])
    # K_k by the 7 point Newton-Cotes rule (exact for degree <=7)
    KK=[acb_mat(2,2) for _ in range(nk)]
    for m,wt in enumerate((41,216,27,272,27,216,41)):
        xi=arb(m)/6; w=arb(wt)/840; be=al[0]*xi-al[1]*(1-xi); T=[Di]
        for n in range(1,nk): T.append(T[-1]*be*Di*(-1))
        X=[[sum((T[a]*aj*T[n-a]*Dg for a in range(1,n+1)),T[0]*aj*T[n]*Dg) for n in range(nk)] for aj in al]
        for n in range(nk):
            Q=sum((H_(X[0][a])*S*X[1][n-a] for a in range(1,n+1)),H_(X[0][0])*S*X[1][n]); KK[n]=KK[n]+(Q-H_(Q))*(2*w*xi*(1-xi)/(n+1)/(2*J))
    K1=KK[0]; mff=H_(M0*P)*(M0*P); Gyf=Vs*M0*P; X5=K1-H_(g1)*Phi3.inv()*g1
    p5=(X5[0,0]*mff[1,1]-X5[1,1]*mff[0,0], X5[0,0]*mff[0,1]-X5[0,1]*mff[0,0])
    dets=[acb(0)]*(nk+1)
    for i in range(nk):
        for j in range(nk):
            if i+j+2<=nk: dets[i+j+2]+=KK[i][0,0]*KK[j][1,1]-KK[i][0,1]*KK[j][1,0]
    A5=acb_mat([[KK[k][0,0],KK[k][1,1],2*KK[k][0,1].real,-2*KK[k][0,1].imag,-dets[k+1]] for k in range(5)])
    A5n=acb_mat([[A5[k,j]/abs(K1[0,1])**(k+1) for j in range(5)] for k in range(5)])
    adjP=acb_mat([[0,-Phi3[0,1]],[-Phi3[1,0],0]]); Ph_=H_(Gyf)*adjP*Gyf; mi=mff.inv(); T_=mi*K1; t0=(mi*Ph_).trace(); t1=(mi*Ph_*T_).trace(); p10=t1*t1-t0*t1*T_.trace()+t0*t0*T_.det()
    z=[sum((c.u[0][i].c()*Z[a][i]*c.u[1][i] for i in range(4)),G()) for a in (0,1)]; gC=(z[0]*z[1].c()).i
    res=dict(P0=g[0,1],P3=(mi*K1).det(),P5=p5[0] if nz(p5[0]) else p5[1],P8=A5n.det(),P9=Gyf.det(),P10=p10/(T_.det()*t0*t0) if nz(t0) else p10,gC=gC,detD0=Dg.det())
    ok=all(nz(res[k]) for k in ('P0','P3','P5','P8','P9','P10','detD0')) and gC!=0
    if show:
        print(''.join(c.typ),'ALL OK' if ok else 'FAIL')
        for k,v in res.items(): print('   %-6s'%k, v if k=='gC' else (v.str(8) if hasattr(v,'str') else v))
    return res,dict(M0=M0,KK=KK,Phi3=Phi3,g1=g1,mff=mff,T=T_)
if __name__=='__main__':
    F=Fr
    L={'SS, K11K22>0':coinA(1,1,F(5,4),F(1,2),F(1,2),F(-1,3),F(1,2),F(1,3)),'SS, K11K22<0':coinA(1,-1,F(3,4),F(1,2),F(1,2),F(-1,3),F(1,2),F(1,3)),
     'EE(A) det>0':coinA(1,1,F(3,5),F(2,5),F(1,2),F(-1,3),F(1,2),F(1,3)),'EE(A) det<0':coinA(1,1,F(3,5),F(6,5),F(1,2),F(-1,3),F(1,2),F(1,3)),
     'EE(B) lam K33>|mu|^2':coinB(1,1,G(F(1,2),1),G(F(1,5),F(1,7)),1,F(1,3),F(1,2)),'EE(B) lam K33<|mu|^2':coinB(1,1,G(F(1,2),1),G(F(1,5),F(1,2)),F(-1,2),F(1,3),F(1,2))}
    print('P8 (a first form of F_5) and gC are not used in the text. FAIL is printed below because gC is 0 or the ball of P8 contains 0.')
    print('The conditions of the text are tested by cert_d4.py, cert_q1b.py and cert_c0cond.py.')
    for n,c in L.items(): print(n); conditions(c)
