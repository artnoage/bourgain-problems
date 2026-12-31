"""End-to-end test of (6.15),(6.16) (Case I, real t>0) on a 4x4 model M=M0+s*M1+t*M2+(d1 u1u1^*+s*A1)log(s)+(d2 u2u2^*+(s-t)*A2)log(s-t):
I(t)=int_{-1/8}^{1/8} N^*N ds by Gauss-Legendre in logarithmic variables (150 digits), t=10^-10..; blocks of T^*IT/(2 pi):
xf: rho0+rho1 t+rho2 t^2+t^2(g/L+...),  ff: rho0+rho1 t+rho2 t^2+t^3(L*K_1+const+...)."""
from flint import acb,arb,acb_mat,ctx
import mpmath as mp, numpy as np, sys, time
ctx.prec=560; mp.mp.prec=560
def b(x): return acb(arb(mp.nstr(mp.re(x),165)),arb(mp.nstr(mp.im(x),165)))
xs=[(arb(mp.nstr(x,165)),arb(mp.nstr(w,165))) for x,w in mp.calculus.quadrature.GaussLegendre(mp.mp).calc_nodes(6,560)]
def H(A): return acb_mat([[A[i,j].conjugate() for i in range(A.nrows())] for j in range(A.ncols())])
def cm(M): return acb_mat([[acb(arb(int(round(1000*z.real)))/1000,arb(int(round(1000*z.imag)))/1000) for z in r] for r in M])
rng=np.random.default_rng(7)
def model(imag):
    r=lambda n,m,s: s*(rng.normal(size=(n,m))+1j*rng.normal(size=(n,m)))
    V=r(4,2,.5)+np.eye(4)[:,:2]; M0=cm(3*np.eye(4)+r(4,4,.3)); M1=cm(r(4,4,.3)); M2=cm(r(4,4,.3)); V=cm(V)
    d=[acb(0,arb(3)/10),acb(0,-arb(2)/10)] if imag else [acb(-arb(3)/10),acb(-arb(2)/10)]
    h=[r(4,4,.4) for _ in range(2)]; A=[cm((x+x.conj().T)/2)*dd for x,dd in zip(h,d)]
    return M0,M1,M2,V,d,A
def run(imag):
    M0,M1,M2,V,d,A=model(imag); PI=arb.pi(); ip=acb(0,1)*PI; col=lambda j: acb_mat([[V[i,j]] for i in range(4)]); U=[col(j)*H(col(j))*d[j] for j in (0,1)]
    def NN(s,t,l1,l2): N=(M0+M1*s+M2*t+(U[0]+A[0]*s)*l1+(U[1]+A[1]*(s-t))*l2).inv(); return H(N)*N
    def quadv(f,pts):
        tot=acb_mat(4,4)
        for a,c in zip(pts[:-1],pts[1:]):
            h=(c-a)/2; m=(a+c)/2
            for x,w in xs: tot=tot+f(m+h*x)*(w*h)
        return tot
    def grid(a,c,st):
        n=int(float((c-a)/st))+1; return [a+(c-a)*k/n for k in range(n+1)]
    Y=arb(330); y00=arb(8).log()
    def I(t):
        if t==0:
            return quadv(lambda y: NN((-y).exp(),arb(0),acb(-y),acb(-y))*(-y).exp()+NN(-(-y).exp(),arb(0),-y+ip,-y+ip)*(-y).exp(),grid(y00,Y,3))
        L=-t.log(); y0=-(arb(1)/8-t).log()
        def g3(a): return grid(a,L-4,3)+grid(L-4,L+4,2)[1:]+grid(L+4,L+Y,3)[1:]
        R=quadv(lambda y: (lambda v: NN(t+v,t,acb((t+v).log()),acb(-y))*v)((-y).exp()),g3(y0)); Lf=quadv(lambda y: (lambda v: NN(-v,t,-y+ip,(t+v).log()+ip)*v)((-y).exp()),g3(y00))
        l2=arb(2).log(); g=grid(l2,l2+4,1)+grid(l2+4,Y,3)[1:]
        Mi=quadv(lambda y: (lambda e: NN(t*e,t,acb(-L-y),-L+(1-e).log()+ip)*e+NN(t-t*e,t,acb(-L+(1-e).log()),-L-y+ip)*e)((-y).exp()),g); return R+Lf+Mi*t
    # orthonormal basis F of the complement
    P=acb_mat([[acb(1 if i==j else 0) for j in range(4)] for i in range(4)])-V*(H(V)*V).inv()*H(V); f1=acb_mat([[P[i,2]] for i in range(4)]); f1=f1*(1/(H(f1)*f1)[0,0].sqrt()); f2=acb_mat([[P[i,3]] for i in range(4)]); f2=f2-f1*(H(f1)*f2)[0,0]; f2=f2*(1/(H(f2)*f2)[0,0].sqrt())
    F=acb_mat([[f1[i,0],f2[i,0]] for i in range(4)]); D0=H(F)*M0*F; Di=D0.inv(); al=[H(F)*A[j]*F for j in (0,1)]; Vt=V*(H(V)*V).inv(); W=Vt-F*Di*H(F)*M0*Vt
    g=acb_mat(2,2)
    for row,(j,o) in enumerate(((0,1),(1,0))):
        w=acb_mat([[W[i,j]] for i in range(4)]); r=H(w)*F*Di*al[o]*(acb(0,1)/2/d[j].conjugate())
        for k in (0,1): g[row,k]=r[0,k]
    Hh=(D0*H(D0)).inv(); X=H(al[0])*Hh*al[1]; K1=(X-H(X))*(1/acb(0,6))
    ks=list(range(10,10+2*17,2)); n=len(ks); T0=time.time(); I0=I(arb(0)); xf=[];ff=[];Ls=[];ts=[]
    for k in ks:
        t=arb(10)**(-k); It=I(t); MF=(M0+M2*t)*F; Tm=acb_mat([[V[i,0],V[i,1],MF[i,0],MF[i,1]] for i in range(4)]); Rm=H(Tm)*It*Tm*(1/(2*PI)); xf.append([Rm[i,j] for i in (0,1) for j in (2,3)]); ff.append([Rm[i,j] for i in (2,3) for j in (2,3)]); Ls.append(t.log()); ts.append(t)
    def fit(rows,cols):
        A_=acb_mat([[acb(c(t,L)) for c in cols] for t,L in zip(ts,Ls)]); B=acb_mat(rows)
        A_=acb_mat([[A_[i,j].mid() for j in range(n)] for i in range(n)]); B=acb_mat([[B[i,j].mid() for j in range(4)] for i in range(n)]); return A_.solve(B)
    m=n-3-3; cx=[lambda t,L: arb(1),lambda t,L: t,lambda t,L: t*t]+[(lambda p: (lambda t,L: t*t/L**p))(p) for p in range(1,m+1)]+[lambda t,L: t**3*L,lambda t,L: t**3,lambda t,L: t**3/L]
    s=fit(xf,cx); print('both imaginary' if imag else 'both real','time %.0f'%(time.time()-T0)); c=lambda z: complex(z)
    print('  g   fit',np.round([c(s[3,j]) for j in range(4)],7),'\n  g (6.15)',np.round([c(g[i,j]) for i in (0,1) for j in (0,1)],7))
    m=n-3-3; cf=[lambda t,L: arb(1),lambda t,L: t,lambda t,L: t*t,lambda t,L: t**3*L,lambda t,L: t**3]+[(lambda p: (lambda t,L: t**3/L**p))(p) for p in range(1,m)]+[lambda t,L: t**4*L*L,lambda t,L: t**4*L]
    s=fit(ff,cf); print('  K_1 fit',np.round([c(s[3,j]) for j in range(4)],8),'\n  K_1 (6.16)',np.round([c(K1[i,j]) for i in (0,1) for j in (0,1)],8),flush=True)
if __name__=='__main__':
    run(False); run(True)
