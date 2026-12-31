"""Conditions (Q1), (P3) to (P10) for the class (C0) (K22=0), exact local data + ball arithmetic."""
from cert_c0 import *
import cert_cond as cc
from cert_cond import bm,H_,nz,null2,PI,J
from cert_q1 import phis,q1,geom
one=[G(1)]*4
def vec(M,x): return [sum((M[i][j]*x[j] for j in range(len(x))),G()) for i in range(len(M))]
def local(c):
    """exact: al[j][k], Bs[j][i][k] : coefficients of xi^k (s=xi t) of alpha_j, B_j^{#(i)} without the factor 1/(pi|dl|); dh=(d1,d2)"""
    u2=c.u[1]; n2=sum((z*z.c()).r for z in u2); Ph=null2([one,u2]); Pc=ct(Ph); dl=2*(u2[1]-u2[0]).r; sg=sum(z.r for z in u2); v0=c.v0
    Ki=[[c.KK[i][j]+(I if i==j else 0) for j in range(4)] for i in range(4)]; pf=lambda h: vec(Pc,vec(Ki,h))
    e,w=u2[0],u2[1]; m=(e-w)/2; pl=(e+w)/2
    p0,p1,p2,p3=pf([e,-w,-m,-m]),pf([1,-1,0,0]),pf([e,w,-pl,-pl]),pf([1,1,-1,-1]); b=vec(Pc,[G(0),G(0),G(1),G(-1)])
    # Q(tau;xi)=sum xi^a tau^e Q[a][e]
    Q=[[[G(0),G(0)] for _ in range(4)] for _ in range(2)]
    def add(a,e_,co,v):
        for i in (0,1): Q[a][e_][i]=Q[a][e_][i]+co*v[i]
    for e_,co in ((0,n2),(1,2*sg),(2,Fr(4))):
        add(1,e_,co/(2*dl),p0); add(1,e_+1,co/(2*dl),p1)
    add(0,0,-n2/(2*dl),p0); add(0,1,-n2/(2*dl),p1); add(1,1,Fr(1,2),p2); add(1,2,Fr(1,2),p3); add(0,1,-n2/4,b)
    # 1/(1+(v0+tau)^2): series at 0 and at infinity
    N=14; A0=[Fr(1)/(1+v0*v0)]; 
    for k in range(1,N): A0.append(-(2*v0*A0[k-1]+(A0[k-2] if k>1 else 0))/(1+v0*v0))
    Ai={-2:Fr(1)}                       # sum_k Ai[k] tau^k, k<=-2
    for k in range(-3,-N,-1): Ai[k]=-(2*v0*Ai.get(k+1,0)+(1+v0*v0)*Ai.get(k+2,0))
    def res(j,P,m):                     # residue of P(tau)/(tau^m (1+v^2)), P=dict degree->matrix; node j=1 (infinity, sign +) or 2 (tau=0, sign -)
        tot=None
        for d,M in P.items():
            k=m-1-d                    # coefficient index of 1/(1+v^2) needed
            cf=(-A0[k] if k>=0 else 0) if j==2 else (-Ai.get(k,0))   # Res_inf = - coefficient of 1/tau ; overall sign sg_j: +1 (j=1), -1 (j=2)
            M2=[[e*cf for e in r] for r in M]; tot=M2 if tot is None else [[x+y for x,y in zip(r,r2)] for r,r2 in zip(tot,M2)]
        return tot
    al={}; Bs={}
    for j in (1,2):
        al[j]=[]
        for k in range(3):
            P={}
            for a in (0,1):
                a2=k-a
                if a2 in (0,1):
                    for e1 in range(4):
                        for e2 in range(4):
                            M=[[Q[a][e1][i]*Q[a2][e2][l].c() for l in (0,1)] for i in (0,1)]; d=e1+e2
                            P[d]=[[x+y for x,y in zip(r,r2)] for r,r2 in zip(P[d],M)] if d in P else M
            al[j].append(res(j,P,3))
        Bs[j]={1:[res(j,{e_:[[Q[a][e_][i]] for i in (0,1)] for e_ in range(4)},1) for a in (0,1)],2:[res(j,{e_:[[Q[a][e_][i]] for i in (0,1)] for e_ in range(4)},2) for a in (0,1)]}
    return dict(Ph=Ph,dl=dl,al=al,Bs=Bs,dh={1:Fr(-1),2:-1/(1+v0*v0)},n2=n2)
def padd(A,B,c=1):
    n=max(len(A),len(B)); z=lambda P,k: P[k] if k<len(P) else None; out=[]
    for k in range(n):
        a,b=z(A,k),z(B,k); out.append([[ (a[i][j] if a else G(0))+(b[i][j]*c if b else G(0)) for j in range(len((a or b)[0]))] for i in range(len(a or b))])
    return out
def pmul(A,B):
    out=None
    for i,a in enumerate(A):
        for j,b in enumerate(B): out=padd(out or [],[[[G(0)]*len(b[0]) for _ in a]]*(i+j)+[mm(a,b)])
    return out
def pct(A): return [ct(a) for a in A]
def betas(L):
    """beta_1,beta_2 as polynomials in xi (exact)"""
    B,dh,al=L['Bs'],L['dh'],L['al']; out={}
    S={i:padd(B[1][i],B[2][i]) for i in (1,2)}
    for j in (1,2):
        r=al[j]
        for i in (1,2): r=padd(r,padd(pmul(B[j][i],pct(S[i])),pmul(S[i],pct(B[j][i]))),-1/dh[i])
        out[j]=padd(r,pmul(S[j],pct(S[j])),1/dh[j])
    return out
def KKt(D0,S,b1,b2,nk=4):
    """K~_1..K~_nk ; b1,b2 lists (powers of xi) of ball matrices"""
    Di=D0.inv(); zero=acb_mat(2,2)
    def mul(A,B):
        out=[acb_mat(2,2) for _ in range(len(A)+len(B)-1)]
        for i,a in enumerate(A):
            for j,b in enumerate(B): out[i+j]=out[i+j]+a*b
        return out
    be=[b1[k]+b2[k] for k in range(3)]; T=[[Di]]
    for n in range(1,nk): T.append([m*(-1) for m in mul(mul(T[-1],be),[Di])])
    def X(bj):    # coefficients (lambda^n) of T bj T D0
        out=[]
        for n in range(nk):
            tot=None
            for a in range(n+1):
                m=mul(mul(mul(T[a],bj),T[n-a]),[D0]); tot=m if tot is None else [x+y for x,y in zip(tot,m)] if len(tot)==len(m) else None
                assert tot is not None
            out.append(tot)
        return out
    X1,X2=X(b1),X(b2); KK=[]
    for n in range(nk):
        Q=None
        for a in range(n+1):
            m=mul(mul([H_(x) for x in X1[a]],[S]),X2[n-a]); Q=m if Q is None else [x+y for x,y in zip(Q,m)]
        I_=zero
        for k,m in enumerate(Q): I_=I_+m*(arb(1)/(k+1))
        KK.append((I_-H_(I_))*(arb(-2)/(n+1)/(2*J)))
    return KK
def D4(KK):
    nk=len(KK); dets=[acb(0)]*(nk+1)
    for i in range(nk):
        for j in range(nk):
            if i+j+2<=nk: dets[i+j+2]+=KK[i][0,0]*KK[j][1,1]-KK[i][0,1]*KK[j][1,0]
    sc=abs(KK[0][0,1])+abs(KK[0][0,0])+abs(KK[0][1,1]); rows=[]
    for k in range(4): rows.append([e/sc**(k+1) for e in (KK[k][0,0].real,KK[k][1,1].real,2*KK[k][0,1].real,-2*KK[k][0,1].imag,-dets[k+1].real)])
    n=[(-1)**j*acb_mat([[r[i] for i in range(5) if i!=j] for r in rows]).det() for j in range(5)]
    return n[0]*n[1]-n[2]*n[2]-n[3]*n[3],n
def p10(Phi3,K1,mff,Gyf):
    adjP=acb_mat([[0,-Phi3[0,1]],[-Phi3[1,0],0]]); Ph_=H_(Gyf)*adjP*Gyf; mi=mff.inv(); T_=mi*K1; t0=(mi*Ph_).trace(); t1=(mi*Ph_*T_).trace(); return t1*t1-t0*t1*T_.trace()+t0*t0*T_.det()
def conditions0(c,show=True):
    c.points(); M0=acb_mat(c.M0()); A,Gm,d=geom(c,M0); L=local(c); b=betas(L)
    P=bm(L['Ph']); Ps=H_(P); D0=Ps*M0*P; S=Ps*P; f=1/(PI*abs(L['dl'].numerator)/L['dl'].denominator)
    b1,b2=[[bm(m)*f for m in b[j]] for j in (1,2)]; KK=KKt(D0,S,b1,b2); mff=H_(M0*P)*(M0*P); V=bm([[c.u[0][i],c.u[1][i]] for i in range(4)]); Gyf=H_(V)*M0*P
    Ph=phis(A,Gm,d); v,_=q1(Ph); D,_=D4(KK); K1=KK[0]
    # 2x2 matrix [B_2^(1)hat ; B_1^(2)hat] : B_2^{(1)}=(s-t)*hat, B_1^{(2)}=s*hat  (exact)
    B21,B12=L['Bs'][2][1],L['Bs'][1][2]; assert all((B21[0][i][0]+B21[1][i][0]).zero() and B12[0][i][0].zero() for i in (0,1))
    db=(B21[1][0][0]*B12[1][1][0]-B21[1][1][0]*B12[1][0][0])
    res=dict(Q1=v,P3=(mff.inv()*K1).det(),P5=db.ball(),P8=D,P9=Gyf.det(),P10=p10(Ph[0],K1,mff,Gyf),detD0=D0.det())
    if show:
        print(''.join(c.typ),'H11 signs',[h[0][0]>0 for h in c.H],'ALL OK' if all(nz(x) for x in res.values()) else 'FAIL')
        for k,x in res.items(): print('   %-6s'%k,x.str(8))
    return res,dict(M0=M0,KK=KK,L=L,b=b,b1=b1,b2=b2,Ph=Ph,mff=mff)
def C0coin(p,y,ka,g2,q0,v0):
    """c12=1+iy, G2=i ka conj(c12), q1=0; h from q0"""
    c12=G(1,y); G2=I*ka*c12.c(); G1=G(p*G2.r-y*g2,g2); r=(-2*p*(G2*G2.c()).r+4*(c12*G2*G1.c()).r-q0); h=r/(16*(c12*c12.c()).r); return CoinC0(p,c12,G1,G2,h,v0)
if __name__=='__main__':
    F=Fr
    for q0 in (F(10),F(-10)):
        c=C0coin(F(1),F(1,2),F(1),F(7,10),q0,F(1,3)); r,x=conditions0(c)
