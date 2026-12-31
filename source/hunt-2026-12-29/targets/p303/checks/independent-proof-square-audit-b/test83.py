"""(8.3) for the coin of 8.2: kappa_1-integral at s=i sigma against Psi_0; and the behaviour near the turning point v=-2/3."""
import mpmath as mp, my82_exact as X
mp.mp.dps=40
fr=lambda q: mp.mpf(q.numerator)/q.denominator
C=mp.matrix(4,4); K4=mp.matrix(4,4); Bm=mp.matrix(4,3)
for r in range(4):
    for c in range(4): C[r,c]=mp.mpc(fr(X.C[r][c].r),fr(X.C[r][c].i)); K4[r,c]=mp.mpc(fr(X.K4[r][c].r),fr(X.K4[r][c].i))
    for c in range(3): Bm[r,c]=fr(X.B[r][c].r)
I=mp.mpc(0,1)
def adj3(m):
    a=mp.matrix(3,3)
    for i in range(3):
        for j in range(3):
            r=[q for q in range(3) if q!=j]; c=[q for q in range(3) if q!=i]
            a[i,j]=(-1)**(i+j)*(m[r[0],c[0]]*m[r[1],c[1]]-m[r[0],c[1]]*m[r[1],c[0]])
    return a
def T(x,v):
    k=mp.diag([x,-x,v,-v]); m=Bm.T*(K4-k)*Bm; S=Bm*adj3(m)*Bm.T/16
    return (k+I*mp.eye(4))*S*(k-I*mp.eye(4))
P=lambda x,v:((x-v+mp.mpf(1)/2)**2+3*v+2)/2
def Psi0(v):
    G=(I/2)*(mp.diag([-I,I,v,-v])-I*mp.eye(4)+T(-I,v)/P(-I,v))
    tau=-mp.sqrt(-3*v-2) if v<-mp.mpf(2)/3 else -I*mp.sqrt(3*v+2)
    x=v-mp.mpf(1)/2+tau
    return G+T(x,v)/((1+x*x)*tau)
def Psi(s,v,n):
    """exact residue-free evaluation: trapezoidal rule in kappa_1 (geometric convergence, rate exp(-n dist))"""
    k2=2*mp.acot(v); z=mp.exp(I*s); S=mp.matrix(4,4)
    for j in range(n):
        k1=2*mp.pi*(j+mp.mpf('0.5'))/n; d=[mp.expj(k1),mp.expj(-k1),mp.expj(k2),mp.expj(-k2)]
        A=mp.eye(4)
        for r in range(4):
            for c in range(4): A[r,c]-=z*d[r]*C[r,c]
        S+=mp.inverse(A)
    return S/n
mp.mp.dps=20
for v in ('-2','-0.8','1','-0.3'):
    v=mp.mpf(v); print("v=",mp.nstr(v,4)," |Psi_s-Psi_0| for s=i*0.04, 0.02, 0.01:",[mp.nstr(mp.norm(Psi(I*mp.mpf(q),v,m)-Psi0(v)),4) for q,m in (('0.04',1500),('0.02',3000),('0.01',6000))])
print("near the turning point: |Psi_0(v)| for v+2/3 = 1e-2,1e-4,1e-6:",[mp.nstr(mp.norm(Psi0(-mp.mpf(2)/3+mp.mpf(q))),5) for q in ('1e-2','1e-4','1e-6')])
