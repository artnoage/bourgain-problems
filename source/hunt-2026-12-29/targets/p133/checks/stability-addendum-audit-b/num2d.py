# Numerical test (no proof), d = 2, radial data: solution with a LARGE flat regular part, computed backwards from tau1.
import numpy as np, sys, time
from scipy.special import j0, j1, jn_zeros
A=float(sys.argv[1]); m=int(sys.argv[2]); tau1=float(sys.argv[3]); R=float(sys.argv[4]); N=int(sys.argv[5]); dt0=float(sys.argv[6]); tauend=float(sys.argv[7]); tag=sys.argv[8]
class DHT:
    # quasi-discrete Hankel transform of order 0 (Guizar-Sicairos & Gutierrez-Vega 2004)
    def __init__(s,R,N):
        z=jn_zeros(0,N+1); s.a=z[:N]; s.S=z[N]; s.R=R; s.V=s.S/(2*np.pi*R)
        s.r=s.a*R/s.S; s.k=s.a/R          # nodes in r and (angular) wave number
        J=np.abs(j1(s.a)); s.T=2*j0(np.outer(s.a,s.a)/s.S)/(np.outer(J,J)*s.S)
        s.fr=R/J; s.w=2*np.pi*R**2*2/(s.S**2*J**2)   # quadrature weights for int f 2 pi r dr
        s.J=J
    def f(s,u):
        v=np.asarray(u*s.fr,dtype=complex); return np.dot(s.T,np.stack([v.real,v.imag],1))@np.array([1,1j])
    def b(s,c):
        c=np.asarray(c,dtype=complex); return (np.dot(s.T,np.stack([c.real,c.imag],1))@np.array([1,1j]))/s.fr
    def ev(s,c,x):                          # evaluate at arbitrary points x<R
        # u(x) = sum_n alpha_n J0(a_n x/R);  alpha_n from coefficients
        al=2*c/(s.R*s.S*s.J)*s.R/ s.R      # fixed by normalisation test below
        return j0(np.outer(x,s.k))@al
D=DHT(R,N); y=D.r; k=D.k
c=D.f(np.exp(-y**2/8)).real; nrm=np.exp(-1.0/8)/ (j0(np.outer([1.0],k))@(c/D.J))[0]
def evalat(D,c,x,nrm): return (j0(np.outer(x,D.k))@(c/D.J))*nrm
print('dht test', np.abs(D.b(D.f(np.exp(-y**2/8)))-np.exp(-y**2/8)).max(), np.abs(evalat(D,c,np.array([0.,0.3,2.7]),nrm)-np.exp(-np.array([0.,0.3,2.7])**2/8)).max())
# ground state: Petviashvili iteration, then Newton with dense matrix
Lap=-(D.T*(k**2))@D.T; Lap=(Lap*D.fr[None,:])/D.fr[:,None]
Q=2.2*np.exp(-y**2/2)
for it in range(400):
    q3=D.f(Q**3).real; q=D.f(Q).real; g=np.sum((1+k**2)*q*q)/np.sum(q*q3); Q=D.b(q3/(1+k**2)).real*g**1.5
for it in range(6):
    Fv=Lap@Q-Q+Q**3; dQ=np.linalg.solve(Lap-np.eye(N)+np.diag(3*Q**2),-Fv); Q=Q+dQ
print('Q(0)~',evalat(D,D.f(Q),np.array([0.0]),nrm)[0],'mass',np.sum(Q**2*D.w),'(2.2062, 11.7009)','res',np.abs(Lap@Q-Q+Q**3).max())
Q3=Q**3
Qr=-(j1(np.outer(y,k))@(D.f(Q).real/D.J*k))*nrm; Q1=Q+y*Qr
rho=np.linalg.solve(-Lap+np.eye(N)-np.diag(3*Q**2),y**2*Q)
B=np.array([1j*Q,Q1,1j*y**2*Q,rho],dtype=complex)
om=lambda f,g: np.imag(np.sum(f*np.conj(g)*D.w))
G=np.array([[om(B[j],B[i]) for j in range(4)] for i in range(4)])
def P0c(f): return np.linalg.solve(G,np.array([om(f,B[i]) for i in range(4)]))
# regular part
Dx=DHT(24.0,900); xs=Dx.r; zs=A*xs**m*np.exp(-xs**2)*(1+0j)
c=Dx.f(np.exp(-xs**2)).real; nx=np.exp(-1.0)/(j0(np.outer([1.0],Dx.k))@(c/Dx.J))[0]
print('max|z*|',abs(zs).max(),'mass z*',np.sum(abs(zs)**2*Dx.w),'mass Q 11.70',flush=True)
class Z:
    def __init__(s): s.h=Dx.f(zs); s.t=0.0
    def to(s,tt,dtm=5e-4):
        n=max(1,int(np.ceil(abs(tt-s.t)/dtm))); d=(tt-s.t)/n
        E=np.exp(-1j*Dx.k**2*d/2); E2=E*E
        def Nl(h):
            u=Dx.b(h); return Dx.f(1j*np.abs(u)**2*u)
        h=s.h
        for j in range(n):
            a=Nl(h); b=Nl(E*(h+d/2*a)); c=Nl(E*h+d/2*b); e=Nl(E2*h+d*E*c)
            h=E2*h+d/6*(E2*a+2*E*(b+c)+e)
        s.h=h; s.t=tt; return h
def sharp(h,tau):
    lam=1/(1+tau); X=lam*y; val=np.zeros(N,complex); ins=X<14.0
    val[ins]=evalat(Dx,h,X[ins],nx)
    return np.exp(-1j-1j*tau)*lam*val*np.exp(0.25j*lam*y**2)
z=Z(); z1=sharp(z.to(-1/(1+tau1)),tau1); eta=z1-P0c(z1)@B; h=D.f(eta)
def Nl(h):
    w=Q+D.b(h); return D.f(1j*((np.abs(w)**2)*w-Q3))
wt=np.exp(-y/4); step=0.25; nsub=max(1,int(round(step/dt0))); d=-step/nsub
E=np.exp(-1j*(k**2+1)*d/2); E2=E*E
tau=tau1; rows=[]; T0=time.time()
while tau>tauend+1e-9:
    for j in range(nsub):
        a=Nl(h); b=Nl(E*(h+d/2*a)); c=Nl(E*h+d/2*b); e=Nl(E2*h+d*E*c)
        h=E2*h+d/6*(E2*a+2*E*(b+c)+e)
    tau-=step
    eta=D.b(h); ze=sharp(z.to(-1/(1+tau)),tau)
    g=np.sqrt(np.sum(abs(eta-ze)**2*D.w))
    rows.append((tau,g,(wt*abs(eta)).max(),(wt*abs(ze)).max(),abs(eta).max()*(1+tau),np.abs(P0c(eta)).max()))
    if not np.isfinite(g) or abs(eta).max()>20: print('stopped at tau',tau); break
    if len(rows)%20==0: np.savez('c_%s.npz'%tag,rows=np.array(rows)); print(tau,rows[-1][1:],time.time()-T0,flush=True)
rows=np.array(rows); np.savez('c_%s.npz'%tag,rows=rows)
print('time',time.time()-T0)
print('  tau   sup||u-S-z||  slope    sup|eta|_loc slope   sup|zeta|_loc slope   (1+tau)|eta|_inf   sup|P0eta| slope')
prev=None; tt=tau1/1.25
while tt>tauend:
    sel=(rows[:,0]>=tt)&(rows[:,0]<=1.25*tt)
    if sel.sum()==0: break
    r=[tt]+[rows[sel,i].max() for i in (1,2,3,4,5)]
    if prev is None: s=['  -  ']*4
    else: s=['%5.2f'%(np.log(r[i]/prev[i])/np.log((1+prev[0])/(1+r[0]))) for i in (1,2,3,5)]
    print('%6.2f %.3e %s   %.3e %s   %.3e %s   %.4f   %.3e %s'%(r[0],r[1],s[0],r[2],s[1],r[3],s[2],r[4],r[5],s[3])); prev=r; tt/=1.25
