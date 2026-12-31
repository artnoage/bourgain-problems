"""Checks of the passages of version 2 that are new in Section 8.2 (steps (beta), (gamma)), of the sign convention for y (5.2 / 8.2),
of the rank statement in Lemma 4.2 (C0) and of the remark on the manifold P in 3.1.
Part G (gamma) is exact (Gaussian rationals); the other parts are floating point tests."""
from fractions import Fraction as Fr
import numpy as np
import my82_exact as X
G=X.G; g=X.g

# ---------- (gamma), exact: Laurent expansion of f at tau=infinity
def on_curve(t): v=-(t*t+2)/3; return v-Fr(1,2)+t, v
def polyfit_exact(ts,vals):
    """coefficients of the interpolation polynomial (Newton form -> monomials), exact"""
    n=len(ts); c=list(vals)
    for k in range(1,n):
        for i in range(n-1,k-1,-1): c[i]=(c[i]-c[i-1])*Fr(1,1)/(ts[i]-ts[i-k])
    p=[G()]*n
    for i in range(n-1,-1,-1):
        q=[G()]*n
        for j in range(n-1): q[j+1]=q[j+1]+p[j]
        for j in range(n): q[j]=q[j]-g(ts[i])*p[j]
        q[0]=q[0]+c[i]; p=q
    return p
ts=[Fr(k) for k in range(-7,8)]                                   # 15 points, degree of T on the curve is 8
Ts=[X.Tmat(*on_curve(t)) for t in ts]
den=polyfit_exact(ts,[g((1+on_curve(t)[1]**2)*(1+on_curve(t)[0]**2)) for t in ts])
print("(gamma) degree of (1+v^2)(1+X^2) on the curve:",max(i for i,c in enumerate(den) if not c==0))
N=10; bad=[]; f0=[[None]*4 for _ in range(4)]; odd=0
co={}
for a in range(4):
    for b in range(4):
        p=polyfit_exact(ts,[T[a][b] for T in Ts]); assert all(c==0 for c in p[9:]),"degree >8"
        num=[p[8-i] for i in range(9)]+[G()]*N; dn=[den[8-i] for i in range(9)]+[G()]*N        # series in 1/tau
        s=[]
        for n in range(N): s.append((num[n]-sum((dn[k]*s[n-k] for k in range(1,n+1)),G()))/dn[0])
        co[a,b]=[g(-Fr(2,3))*c for c in s]                                                      # pi*f = sum co tau^-n
print("(gamma) coefficient of 1/tau is 0 for all 16 entries (exact):",all(c[1]==0 for c in co.values()))
print("(gamma) coefficients of tau^0, tau^-2 are not all 0:",any(not c[0]==0 for c in co.values()),any(not c[2]==0 for c in co.values()),"; tau^-3 not all 0:",any(not c[3]==0 for c in co.values()))
# even power series: kappa_2 = 2 arctan(1/v), 1/v=-3/(tau^2+2): only even powers, first one tau^-2 (exact, order 12)
M=13; inv=[Fr(0)]*M                                               # 1/v in z=1/tau:  -3 z^2/(1+2z^2)
k=0
while 2+2*k<M: inv[2+2*k]=-3*Fr(-2)**k; k+=1
mul=lambda p,q:[sum((p[i]*q[n-i] for i in range(n+1)),Fr(0)) for n in range(M)]
c3=mul(inv,mul(inv,inv)); c5=mul(c3,mul(inv,inv)); kap=[2*(inv[n]-c3[n]/3+c5[n]/5) for n in range(M)]
print("(gamma) kappa_2 in powers of 1/tau (up to order 12, exact):",[str(x) for x in kap])
# calG(-i,v) bounded for v -> infinity: exact values at large v
vals=[X.calG(G(0,-1),Fr(10)**k) for k in (3,6,9)]
print("(gamma) max |G(-i,v)| for v=1e3,1e6,1e9:",[max(abs(complex(float(x.r),float(x.i))) for r in V for x in r) for V in vals])
# full identity: f(tau) d tau = [Psi_0-G(-i,v)] dkappa_2/2pi is the definition; the odd part of f starts with tau^-3 (exact, seen above)

# ---------- (beta), test: behaviour near v=-2/3
C=np.array([[complex(float(X.C[r][c].r),float(X.C[r][c].i)) for c in range(4)] for r in range(4)])
def poly_w(k2,s):
    """coefficients of w*det(1-e^{is}D C)=c0+c1 w+c2 w^2, from three values"""
    w=np.exp(2j*np.pi*np.arange(3)/3); y=[]
    for z in w: y.append(z*np.linalg.det(np.eye(4)-np.exp(1j*s)*np.diag([z,1/z,np.exp(1j*k2),np.exp(-1j*k2)])@C))
    return np.array([np.mean(np.array(y)*w**(-m)) for m in range(3)])
def disc(k2,s): c=poly_w(k2,s); return c[1]**2-4*c[0]*c[2]
k0=2*np.arctan2(1,-2/3)                                            # v=cot(k2/2)=-2/3
print("(beta) v at k0:",1/np.tan(k0/2)," |disc(k0,0)| =",abs(disc(k0,0))," d disc/dk2 =",(disc(k0+1e-5,0)-disc(k0-1e-5,0))/2e-5,"(nonzero: simple zero)")
c=poly_w(k0,0); print("(beta) c0,c2 at k0 (nonzero):",abs(c[0]),abs(c[2]))
def kstar(s):
    k=complex(k0)
    for _ in range(60):
        d=(disc(k+1e-6,s)-disc(k-1e-6,s))/2e-6; st=disc(k,s)/d; k-=st
        if abs(st)<1e-14: break
    return k
def Psi(k2,s,sel=None):
    """(1/2pi) int (1-e^{is}DC)^{-1} dk1 by residues at w=0 and at the zero inside |w|<1"""
    c=poly_w(k2,s); r=np.roots(c[::-1]); i=int(np.argmin(np.abs(r))) if sel is None else sel(r)
    w=r[i]; o=r[1-i]
    def wadj(z):
        """z*adj(1-e^{is}DC): polynomial of degree <=2 in z, from three values on |z|=1"""
        zz=np.exp(2j*np.pi*np.arange(3)/3+.3j); A=[]
        for q in zz:
            m=np.eye(4)-np.exp(1j*s)*np.diag([q,1/q,np.exp(1j*k2),np.exp(-1j*k2)])@C; A.append(q*np.linalg.det(m)*np.linalg.inv(m))
        L=[np.prod([(z-zz[j])/(zz[i]-zz[j]) for j in range(3) if j!=i]) for i in range(3)]
        return sum(l*a for l,a in zip(L,A))
    return wadj(0)/c[0]+wadj(w)/(w*c[2]*(w-o))
# compare with direct quadrature once
n=4000; th=(np.arange(n)+.5)*2*np.pi/n; s=.2j; k2=1.234
dirc=sum(np.linalg.inv(np.eye(4)-np.exp(1j*s)*np.diag([np.exp(1j*t),np.exp(-1j*t),np.exp(1j*k2),np.exp(-1j*k2)])@C) for t in th)/n
print("(beta) residue formula against quadrature:",np.abs(dirc-Psi(k2,s)).max())
def Psi0(k2): return Psi(k2,1e-11j)                                 # boundary value (s=i*1e-11, far below the distances used)
from numpy.polynomial.legendre import leggauss
xg,wg=leggauss(16)
def L1(s,rad=.3,depth=40):
    """int over |k2-k0|<rad of |Psi_s-Psi_0| (max norm), graded towards k0"""
    tot=0
    for sg in (1,-1):
        h=rad
        for d in range(depth):
            a,b=(h/2,h) if d<depth-1 else (0,h)
            if b<1e-8: break                                          # rest: 4*0.97*(1e-8)^(1/2) < 4e-4
            for x,w in zip(xg,wg):
                u=(a+b)/2+(b-a)/2*x; tot+=w*(b-a)/2*np.abs(Psi(k0+sg*u,s)-Psi0(k0+sg*u)).max()
            h/=2
    return tot
print("(beta)  sigma   kappa_*(i sigma)-k0        sup |Psi_s||k2-k_*|^{1/2}   int_{|k2-k0|<0.3}|Psi_s-Psi_0|")
for sg in (1e-1,1e-2,1e-3,1e-4,1e-5):
    ks=kstar(1j*sg); u=np.concatenate([np.geomspace(1e-7,.3,60)]); sup=max(np.abs(Psi(k0+e*x,1j*sg)).max()*abs(k0+e*x-ks)**.5 for x in u for e in (1,-1))
    print("       %.0e  %s  %.5f   %.3e"%(sg,np.round(ks-k0,9),sup,L1(1j*sg)))
# uniform convergence away from v=-2/3 and kappa_2=0
kk=np.array([k for k in np.linspace(-np.pi,np.pi,401) if abs(k)>.2 and abs(np.angle(np.exp(1j*(k-k0))))>.2])
print("(beta) sup |Psi_s-Psi_0| for |k2|>0.2, |k2-k0|>0.2:",[("%.0e"%sg,float("%.3e"%max(np.abs(Psi(k,1j*sg)-Psi0(k)).max() for k in kk))) for sg in (1e-2,1e-3,1e-4)])

# ---------- sign convention for y
print("(5.2/8.2) det d(kappa)/d(xi,eta) for kappa=xi(1,1)+eta(1,-1):",round(np.linalg.det(np.array([[1,1],[1,-1]]))))
# ---------- (C0): rank of calK(r) >= 2 for all r; corank = dim ker(1-D(kappa)C)
rng=np.random.default_rng(5); mins=[]; dimok=True
f=np.array([[1,0,1],[-1,0,1],[0,1,-1],[0,-1,-1]])/np.array([2**.5,2**.5,2])
for _ in range(200):
    p,x,y=rng.normal(size=3); k=rng.normal(size=2)+1j*rng.normal(size=2); K=np.array([[p,x+1j*y,k[0]],[x-1j*y,0,k[1]],[k[0].conj(),k[1].conj(),rng.normal()]])
    for r in rng.normal(size=(20,2))*3:
        S=np.linalg.svd(K-np.array([[0,0,r[0]],[0,0,r[1]],[r[0],r[1],0]]),compute_uv=False); mins.append(S[1]/abs(x+1j*y))
print("(C0) min over 4000 random (K,r) of second singular value / |K_12| (positive):",min(mins))
# ---------- 3.1: p -> (T,E,Phi(p)) is injective with inverse K''=i(1+C'')(1-C'')^{-1}, C''=T Phi(p)|_F
err=0
for _ in range(200):
    A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); Q,_r=np.linalg.qr(A); Fb=Q[:,2:]; H=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); H=H+H.conj().T
    a,b,c_=rng.uniform(0,2*np.pi,3); T=np.diag(np.exp(1j*np.array([a+b,a-b,a+c_,a-c_])))
    Cpp=(H-1j*np.eye(2))@np.linalg.inv(H+1j*np.eye(2)); Co=T.conj().T@(Q[:,:2]@Q[:,:2].conj().T+Fb@Cpp@Fb.conj().T)
    c2=Fb.conj().T@T@Co@Fb; back=1j*(np.eye(2)+c2)@np.linalg.inv(np.eye(2)-c2); err=max(err,np.abs(back-H).max()/np.abs(H).max())
print("(3.1) K'' recovered from (T,E,Phi(p)), 200 random points, largest relative error:",err)
