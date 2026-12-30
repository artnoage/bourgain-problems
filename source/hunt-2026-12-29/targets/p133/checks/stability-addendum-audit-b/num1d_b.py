# Numerical test (no proof), d = 1: solution with a LARGE flat regular part, computed backwards from tau1.
import numpy as np, sys, time
import scipy.fft as sf
from numpy.fft import fftfreq
from scipy.sparse.linalg import LinearOperator, gmres
W=2
fft=lambda a: sf.fft(a,workers=W); ifft=lambda a: sf.ifft(a,workers=W)
A=float(sys.argv[1]); m=int(sys.argv[2]); tau1=float(sys.argv[3]); L=float(sys.argv[4]); N=int(sys.argv[5]); dt0=float(sys.argv[6]); tauend=float(sys.argv[7]); tag=sys.argv[8]
prof=sys.argv[9] if len(sys.argv)>9 else 'even'
nx=4096; Lx=40.0
x=(np.arange(nx)-nx//2)*(2*Lx/nx); kx=2*np.pi*fftfreq(nx,2*Lx/nx)
if prof=='even': zs=A*x**m*np.exp(-x**2)*(1+0j)
elif prof=='gen': zs=A*x**m*np.exp(-x**2)*(1+0.4*x+0.5j*np.sin(x))
elif prof=='dir': zs=A*x**m*np.exp(-x**2)*(1+0j)+float(sys.argv[10])*x**m*np.exp(-x**2)*(0.7-0.6j)*(1+0.5*x)
y=(np.arange(N)-N//2)*(2*L/N); ky=2*np.pi*fftfreq(N,2*L/N); dy=y[1]-y[0]
Q=3**0.25/np.sqrt(np.cosh(np.clip(2*y,-700,700))); dQ=-Q*np.tanh(2*y); Q1=Q/2+y*dQ; Q5=Q**5
class ZSolver:
    # u_t = i(u_xx+|u|^4u), integrating factor RK4 with small steps
    def __init__(s,z0): s.h=fft(z0.astype(complex)); s.t=0.0
    def to(s,tt,dtm=2e-5):
        n=max(1,int(np.ceil(abs(tt-s.t)/dtm))); d=(tt-s.t)/n
        E=np.exp(-1j*kx**2*d/2); E2=E*E
        def Nl(h):
            u=ifft(h); return fft(1j*np.abs(u)**4*u)
        h=s.h
        for j in range(n):
            a=Nl(h); b=Nl(E*(h+d/2*a)); c=Nl(E*h+d/2*b); e=Nl(E2*h+d*E*c)
            h=E2*h+d/6*(E2*a+2*E*(b+c)+e)
        s.h=h; s.t=tt; return h
def sharp(h,tau):
    lam=1/(1+tau); X=lam*y; c=h/nx; val=np.zeros(N,complex)
    ins=np.abs(X)<18.0; Xi=X[ins]; keep=np.abs(c)>1e-17
    kk=kx[keep]; cc=c[keep]; out=np.zeros(len(Xi),complex)
    for i0 in range(0,len(Xi),1024): out[i0:i0+1024]=np.exp(1j*np.outer(Xi[i0:i0+1024]-x[0],kk))@cc
    val[ins]=out
    return np.exp(-1j-1j*tau)*np.sqrt(lam)*val*np.exp(0.25j*lam*y**2)
def ev(f): return 0.5*(f+np.roll(f[::-1],1))
def Lp(f): return np.real(ifft((ky**2+1)*fft(f)))-5*Q**4*f
def prec(f): return np.real(ifft(fft(f)/(ky**2+1)))
op=LinearOperator((N,N),matvec=lambda f: prec(Lp(ev(f))))
rho,info=gmres(op,prec(y**2*Q),rtol=1e-13,atol=0,restart=80,maxiter=20); rho=ev(rho)
B=np.array([1j*Q,dQ,1j*y*Q,Q1,1j*y**2*Q,rho],dtype=complex)
om=lambda f,g: np.imag(np.sum(f*np.conj(g)))*dy
G=np.array([[om(B[j],B[i]) for j in range(6)] for i in range(6)])
def P0c(f): return np.linalg.solve(G,np.array([om(f,B[i]) for i in range(6)]))
mask=(np.abs(ky)<0.9*np.abs(ky).max())
def Nl(h):
    w=Q+ifft(h); return mask*fft(1j*((np.abs(w)**4)*w-Q5))
Z=ZSolver(zs); 
print('max|z*|',abs(zs).max(),'mass z*',(abs(zs)**2).sum()*(x[1]-x[0]),'mass Q',np.sqrt(3)*np.pi/2,'L',L,'N',N,'dy',dy,'dt',dt0,flush=True)
z1=sharp(Z.to(-1/(1+tau1)),tau1); eta=z1-P0c(z1)@B; h=fft(eta)
wt=np.exp(-np.abs(y)/4)
step=0.25; nsub=max(1,int(round(step/dt0))); d=-step/nsub
E=np.exp(-1j*(ky**2+1)*d/2); E2=E*E
tau=tau1; rows=[]; snap={}; T0=time.time()
while tau>tauend+1e-9:
    for j in range(nsub):
        a=Nl(h); b=Nl(E*(h+d/2*a)); c=Nl(E*h+d/2*b); e=Nl(E2*h+d*E*c)
        h=E2*h+d/6*(E2*a+2*E*(b+c)+e)
    tau-=step
    eta=ifft(h); ze=sharp(Z.to(-1/(1+tau)),tau)
    g=np.sqrt((abs(eta-ze)**2).sum()*dy)
    rows.append((tau,g,(wt*abs(eta)).max(),(wt*abs(ze)).max(),abs(eta).max()*np.sqrt(1+tau),np.abs(P0c(eta)).max()))
    if not np.isfinite(g) or abs(eta).max()>20: print('stopped at tau',tau); break
    if abs(tau-round(tau))<1e-9 and int(round(tau)) in (100,80,60,50,40,30,25,20,16,12,10,8,6,5,4,3): snap[int(round(tau))]=eta.copy()
rows=np.array(rows); np.savez('b_%s.npz'%tag,rows=rows,y=y,**{'eta_%d'%k:v for k,v in snap.items()})
print('time',time.time()-T0)
# sup over windows [tau,1.25 tau]
print('  tau   sup||u-S-z||  slope    sup|eta|_loc slope   sup|zeta|_loc slope   sqrt(1+tau)|eta|_inf   sup|P0eta| slope')
prev=None; tt=tau1/1.25
while tt>tauend:
    sel=(rows[:,0]>=tt)&(rows[:,0]<=1.25*tt)
    if sel.sum()==0: break
    r=[tt]+[rows[sel,i].max() for i in (1,2,3,4,5)]
    if prev is None: s=['  -  ']*4
    else: s=['%5.2f'%(np.log(r[i]/prev[i])/np.log((1+prev[0])/(1+r[0]))) for i in (1,2,3,5)]
    print('%6.2f %.3e %s   %.3e %s   %.3e %s   %.4f   %.3e %s'%(r[0],r[1],s[0],r[2],s[1],r[3],s[2],r[4],r[5],s[3])); prev=r; tt/=1.25
