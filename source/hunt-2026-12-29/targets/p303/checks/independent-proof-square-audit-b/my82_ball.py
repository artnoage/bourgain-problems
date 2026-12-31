"""Own check of Section 8.2, second part: (8.2) for K, data of (5.8), B_3 by (5.7), four different eigenvalues.
Exact input from my82_exact.py; then ball arithmetic (python-flint, Arb)."""
from fractions import Fraction as Fr
from flint import arb, acb, acb_mat, ctx, fmpq
import my82_exact as X
from my82_exact import G,g
ctx.prec=400
def q(fr): return arb(fmpq(fr.numerator,fr.denominator))
def b(z): z=g(z); return acb(q(z.r),q(z.i))
def bm(A): return acb_mat([[b(z) for z in r] for r in A])
PI=arb.pi(); IU=acb(0,1)
# ---------- exact statements about poles and about f at infinity
def polymul(a,c):
    r=[G()]*(len(a)+len(c)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(c): r[i+j]=r[i+j]+x*y
    return r
def interp(vals,xs):
    """exact interpolation polynomial"""
    n=len(xs); coef=[G()]*n
    for i in range(n):
        L=[G(1)]; d=G(1)
        for j in range(n):
            if j!=i: L=polymul(L,[G(-xs[j]),G(1)]); d=d*(xs[i]-xs[j])
        for k in range(n): coef[k]=coef[k]+L[k]*vals[i]/d
    return coef
vt=lambda t:-(t*t+2)*Fr(1,3)            # v(tau)
Xt=lambda t: vt(t)-Fr(1,2)+t            # X(tau)
ts=[Fr(k) for k in range(-6,7)]         # 13 points, degree of T in tau <= 8 expected
Tv=[X.Tmat(Xt(t),vt(t)) for t in ts]
Tpoly=[[interp([Tv[i][r][c] for i in range(len(ts))],ts) for c in range(4)] for r in range(4)]
deg=max(k for r in range(4) for c in range(4) for k,z in enumerate(Tpoly[r][c]) if not z==0)
den=interp([(1+vt(t)*vt(t))*(1+Xt(t)*Xt(t)) for t in ts],ts); ddeg=max(k for k,z in enumerate(den) if not z==0)
print("degree of T(tau):",deg," degree of (1+v^2)(1+X^2):",ddeg)
# f = -(2/3)/pi * T/den : coefficients at infinity: T_8/den_8 , then tau^{-1}: (T_7 - (T_8/den_8) den_7)/den_8
f1=[[ (Tpoly[r][c][7]-Tpoly[r][c][8]/den[8]*den[7])/den[8] for c in range(4)] for r in range(4)]
print("coefficient of 1/tau in f at infinity is exactly 0:",all(z==0 for r in f1 for z in r))
print("P(-i,v) vanishes at v=i/2 and v=-2-5i/2:",X.P(G(0,-1),G(0,Fr(1,2))),X.P(G(0,-1),G(-2,Fr(-5,2)))," leading coefficient:",X.P(G(0,-1),G(1))+X.P(G(0,-1),G(-1))-2*X.P(G(0,-1),G(0)),"/2")
# poles of f: v=+-i: tau^2=-2 -+3i ; X=+-i: tau^2-3tau+7/2+-3i=0, roots 5/2-3i/2,1/2+3i/2 (X=i), conj (X=-i)
for z,s in ((G(Fr(5,2),Fr(-3,2)),1),(G(Fr(1,2),Fr(3,2)),1),(G(Fr(5,2),Fr(3,2)),-1),(G(Fr(1,2),Fr(-3,2)),-1)):
    assert Xt(z)==G(0,s)
print("poles of f with X=+-i have Re tau>0 (exact); poles with v=+-i: tau=+-sqrt(-2-+3i)")
p=-(acb(-2,3)).sqrt()                   # third quadrant, v=-i
print("pole p in the third quadrant: ",p.str(12)," v(p)+i contains 0:", (-(p*p+2)/3+IU).contains(0))
# T as ball matrices at a point given by balls: through the exact polynomials in tau
def Tball(t):
    M=acb_mat(4,4)
    for r in range(4):
        for c in range(4):
            s=acb(0)
            for k in range(deg,-1,-1): s=s*t+b(Tpoly[r][c][k])
            M[r,c]=s
    return M
Xp=-(p*p+2)/3-arb(1)/2+p
# first term of (8.2): v=i and v=i/2
mi=G(0,-1); vi=G(0,1); vh=G(0,Fr(1,2))
G1=X.calG(mi,vi)
# exact derivative of P(-i,v) at v=i/2: P is quadratic in v
dP=(X.P(mi,vh+1)-X.P(mi,vh-1))*Fr(1,2)
G2=X.scal(-Fr(4,3)/dP,X.Tmat(mi,vh))
K_exactpart=X.add(G1,G2)
K=bm(K_exactpart)+Tball(p)*(1/(p*(1+Xp*Xp)))
if __name__=="__main__":
    print("K:")
    for r in range(4): print("  ",[K[r,c].str(15,radius=False) for c in range(4)])
def phi(m,l,k):
    """coefficient of theta^k in phi_{ml}, by (5.3)"""
    bb=arb(l)-arb(1)/2; bn=arb(1)
    for i in range(k): bn=bn*(bb-i)/(i+1)
    n=m+k; be=bb-k; x=arb(n+1)/3; y=-be-x
    beta=x.gamma()*y.gamma()/(x+y).gamma()
    return acb(bn*arb(3)**k*beta/3)*(acb((-1)**n)+(-IU*PI*(n+1)/3).exp())
# ---------- data at the cusp, formulas of 8.2 (re-derived by hand)
E,U=X.E,X.U
E02,E30,E21,E12,E40=[E[k].r for k in ((0,2),(3,0),(2,1),(1,2),(4,0))]
phi2=-E21/(2*E02); c4=E40+E21*phi2+E02*phi2**2
g1=q(E30)**(-arb(1)/3); g2=-q(c4)*g1*g1/(3*q(E30)); j1=g2/g1-q(E12)*g1/(4*q(E02)); j0=(2*g1/(4*PI**2*q(E02).sqrt())).sqrt()
col=lambda w: acb_mat([[b(z)] for z in w])
U00,U10,U01,U20=[col(U[k]) for k in ((0,0),(1,0),(0,1),(2,0))]
u0=U00*acb(j0); u1=(U10*acb(g1)+U00*acb(j1))*acb(j0)
u2=(U10*acb(g2)+(U20+U01*acb(q(phi2)))*acb(g1*g1)+U10*acb(j1*g1))*acb(j0); w1=U01*acb(j0/q(E02).sqrt())
def dag(M): return M.transpose().conjugate() if hasattr(M,'conjugate') else acb_mat([[M[i,j].conjugate() for i in range(M.nrows())] for j in range(M.ncols())])
A00=u0*dag(u0); A10=u0*dag(u1)+u1*dag(u0); A20=u0*dag(u2)+u2*dag(u0)+u1*dag(u1); A30=u1*dag(u2)+u2*dag(u1); A01=w1*dag(w1)
# ---------- N by adjugate/determinant:  H=vs*M, N = vs*adj(H)/det(H);  double series in (vs,theta)
KMAX=3; WM=8
Z=lambda: [[acb(0)]*(KMAX+1) for _ in range(WM+1)]
def smul(a,c):
    r=Z()
    for w1_ in range(WM+1):
        for k1 in range(KMAX+1):
            x=a[w1_][k1]
            if x==0: continue
            for w2_ in range(WM+1-w1_):
                for k2 in range(KMAX+1-k1):
                    y=c[w2_][k2]
                    if not y==0: r[w1_+w2_][k1+k2]=r[w1_+w2_][k1+k2]+x*y
    return r
def sadd(a,c,s=1): return [[a[w][k]+s*c[w][k] for k in range(KMAX+1)] for w in range(WM+1)]
def Hseries(K,data):
    A00,A10,A20,A30,A01=data
    Hs=[[Z() for _ in range(4)] for _ in range(4)]
    for r in range(4):
        for c in range(4):
            e=Hs[r][c]; e[1][0]=K[r,c]
            for k in range(KMAX+1):
                e[0][k]=PI*A00[r,c]*phi(0,0,k); e[2][k]=PI*A10[r,c]*phi(1,0,k); e[4][k]=PI*A20[r,c]*phi(2,0,k)
                e[6][k]=PI*(A30[r,c]*phi(3,0,k)+A01[r,c]*phi(0,1,k))
    return Hs
def sdet(M):
    if len(M)==1: return M[0][0]
    r=Z()
    for j in range(len(M)): r=sadd(r,smul(M[0][j],sdet([row[:j]+row[j+1:] for row in M[1:]])),(-1)**j)
    return r
def Nseries(Hs):
    ad=[[sdet([[Hs[r][c] for c in range(4) if c!=i] for r in range(4) if r!=j]) for j in range(4)] for i in range(4)]
    dt=Z()
    for j in range(4): dt=sadd(dt,smul(Hs[0][j],ad[j][0]),1) if False else dt
    # det by expansion along the first row with signed cofactors
    for j in range(4):
        cof=ad[j][0]; dt=sadd(dt,smul(Hs[0][j],cof),(-1)**j)
    # orders: rank H(0,theta)=1 => ad has vs-order >=2, det has vs-order >=3 (theorem); the balls must contain 0
    for i in range(4):
        for j in range(4):
            for w in (0,1):
                for k in range(KMAX+1): assert ad[i][j][w][k].contains(0)
    for w in (0,1,2):
        for k in range(KMAX+1): assert dt[w][k].contains(0)
    WN=WM-3
    gs=[[dt[w+3][k] for k in range(KMAX+1)] for w in range(WN+1)]     # g = det H / vs^3
    # 1/g as a double series
    inv=[[acb(0)]*(KMAX+1) for _ in range(WN+1)]
    for w in range(WN+1):
        for k in range(KMAX+1):
            s=acb(1) if (w,k)==(0,0) else acb(0)
            for a in range(w+1):
                for d in range(k+1):
                    if (a,d)!=(0,0): s=s-gs[a][d]*inv[w-a][k-d]
            inv[w][k]=s/gs[0][0]
    N=[[acb_mat(4,4) for _ in range(KMAX+1)] for _ in range(WN+1)]
    for i in range(4):
        for j in range(4):
            sg=(-1)**(i+j)
            for w in range(WN+1):
                for k in range(KMAX+1):
                    s=acb(0)
                    for a in range(w+1):
                        for d in range(k+1): s=s+ad[i][j][a+2][d]*inv[w-a][k-d]
                    N[w][k][i,j]=sg*s
    return N,gs
def Bk(N,kap):
    R=acb_mat(4,4); top=4*kap-6
    for k in range(kap+1):
        kp=kap-k
        for w in range(top+1):
            wp=top-w; e=wp-4*kp
            if e%6==0: continue                    # factor exactly 0
            if w==0 or wp==0: raise AssertionError("w=0 or w'=0 must have factor 0 or N_{0,k}=0")
            R=R+dag(N[w][k])*N[wp][kp]*(1-(IU*PI*e/3).exp())
    return R
def charpoly_at(B,x): return (B-acb_mat([[acb(x) if i==j else acb(0) for j in range(4)] for i in range(4)])).det()
if __name__=="__main__":
    Hs=Hseries(K,(A00,A10,A20,A30,A01)); N,gs=Nseries(Hs)
    print("g(0,0)=",gs[0][0].str(12)," nonzero:",not gs[0][0].contains(0))
    # check M N = 1 to the available order: sum over H_a N_{w-a}
    ok=True
    for w in range(0,6):
        for k in range(KMAX+1):
            S=acb_mat(4,4)
            for a in range(w+1):
                for d in range(k+1): S=S+acb_mat([[Hs[r][c][a][d] for c in range(4)] for r in range(4)])*N[w-a][k-d]
            T_=acb_mat([[acb(1) if (r==c and w==1 and k==0) else acb(0) for c in range(4)] for r in range(4)])
            ok&=all((S[r,c]-T_[r,c]).contains(0) for r in range(4) for c in range(4))
    print("H*N = vs*1 up to order vs^5 (balls contain 0):",ok)
    print("N_{0,k}, k=1,2,3 contain 0:",all(N[0][k][r,c].contains(0) for k in (1,2,3) for r in range(4) for c in range(4)))
    def Bk2(N):
        R=acb_mat(4,4)
        for k in range(3):
            R=R+dag(N[1][k])*N[1][2-k]*(1-(IU*PI*(1-4*(2-k))/3).exp())
        return R
    B2=Bk2(N); print("B_2 contains 0:",all(B2[r,c].contains(0) for r in range(4) for c in range(4))," max radius",max(float(B2[r,c].abs_upper()) for r in range(4) for c in range(4)))
    B3=acb_mat(4,4)
    for k in range(4):
        kp=3-k
        for w in range(1,6):
            wp=6-w; e=wp-4*kp
            if e%6==0: continue
            B3=B3+dag(N[w][k])*N[wp][kp]*(1-(IU*PI*e/3).exp())
    print("B_3 Hermitian (balls):",all((B3[r,c]-B3[c,r].conjugate()).contains(0) for r in range(4) for c in range(4)))
    for r in range(4): print("  ",[B3[r,c].str(14,radius=False) for c in range(4)])
    text={-1000:"8.6001e11",-1:"-395.003",fmpq(-1,100):"0.129800",1:"-147.003",3:"1358.11"}
    for x,tx in text.items():
        d=charpoly_at(B3,arb(x)); print("det(B_3-x), x=",x,":",d.real.str(12)," text:",tx," certified sign:",("+" if d.real>0 else "-" if d.real<0 else "?"))
    d0=charpoly_at(B3,arb(0)); print("det B_3 contains 0:",d0.contains(0)," |det B_3| <=",d0.abs_upper().str(3))
    cp=B3.charpoly(); 
    co=[cp[i] for i in range(5)]
    print("charpoly coefficients:",[c.str(12,radius=False) for c in co])
    # cubic factor (eigenvalue 0 is exact, see report): discriminant of x^3+a x^2+b x+c and c != 0
    a3,b3_,c3=co[3].real,co[2].real,co[1].real
    disc3=18*a3*b3_*c3-4*a3**3*c3+a3**2*b3_**2-4*b3_**3-27*c3**2
    print("disc of the cubic factor:",disc3.str(12)," c3:",c3.str(12)," disc B_3 = c3^2*disc3 =",(c3**2*disc3).str(12))
    import pickle
    pickle.dump(dict(K=[[ (K[r,c].real.str(60,radius=False),K[r,c].imag.str(60,radius=False)) for c in range(4)] for r in range(4)],
      B3=[[ (B3[r,c].real.str(60,radius=False),B3[r,c].imag.str(60,radius=False)) for c in range(4)] for r in range(4)],
      vec={n:[(v[r,0].real.str(60,radius=False),v[r,0].imag.str(60,radius=False)) for r in range(4)] for n,v in (("u0",u0),("u1",u1),("u2",u2),("w1",w1))}),open("my82.pkl","wb"))
