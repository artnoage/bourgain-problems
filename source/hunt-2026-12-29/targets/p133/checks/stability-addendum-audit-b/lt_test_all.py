# Numerical illustration (no proof) of Theorem F(c), Step 1, d=1: size of (L_t f)^sharp on |y|<1 and of its P_0-part,
# for the numerically computed solution u with the large regular part z* (file given as argument), t_1 = -0.2.
import numpy as np, sys
d=np.load(sys.argv[1]); y=d['y']; N=len(y); dy=y[1]-y[0]; ky=2*np.pi*np.fft.fftfreq(N,dy)
Q=3**0.25/np.sqrt(np.cosh(np.clip(2*y,-700,700))); dQ=-Q*np.tanh(2*y); Q1=Q/2+y*dQ
fft,ifft=np.fft.fft,np.fft.ifft
from scipy.sparse.linalg import LinearOperator, gmres
ev=lambda f: 0.5*(f+np.roll(f[::-1],1))
Lp=lambda f: np.real(ifft((ky**2+1)*fft(f)))-5*Q**4*f
prec=lambda f: np.real(ifft(fft(f)/(ky**2+1)))
op=LinearOperator((N,N),matvec=lambda f: prec(Lp(ev(f))))
rho,info=gmres(op,prec(y**2*Q),rtol=1e-13,atol=0,restart=80,maxiter=20); rho=ev(rho)
B=np.array([1j*Q,dQ,1j*y*Q,Q1,1j*y**2*Q,rho],dtype=complex)
om=lambda f,g: np.imag(np.sum(f*np.conj(g)))*dy
G=np.array([[om(B[j],B[i]) for j in range(6)] for i in range(6)])
P0c=lambda f: np.linalg.solve(G,np.array([om(f,B[i]) for i in range(6)]))
t1=-0.2; L=0.2; tau1=1/L-1
D=lambda f: ifft(1j*ky*fft(f))
ins=np.abs(y)<1
def Lt(g,tau,gam,withQ):
    # (L_t r)^sharp for r = f (withQ=False) or r = S (withQ=True); g = eta
    th,mu1,a,w,be=gam; lam=1/(1+tau); t=-lam; s=t-t1
    ga=(th,mu1-4*be*s,a+2*s*w,w,be); sig=2*mu1*s-4*be*s**2
    gy=D(g); gyy=D(gy)
    dx=gy/lam-0.5j*y*g; xd=y*gy-0.5j*lam*y**2*g
    lap=(gyy-1j*lam*(y*gy+g/2)-lam**2*y**2*g/4)/lam**2
    if withQ: nl=(np.abs(g)**4*g)/lam**2
    else: nl=(np.abs(Q+g)**4*(Q+g)-Q**5)/lam**2
    return ga[0]*1j*g+ga[1]*(g/2+xd)-ga[2]*dx+ga[3]*1j*lam*y*g+ga[4]*1j*lam**2*y**2*g+sig*1j*(lap+nl)
for name,gam in (('phase',(1,0,0,0,0)),('scaling',(0,1,0,0,0)),('translation',(0,0,1,0,0)),('Galilei',(0,0,0,1,0)),('i|x|^2',(0,0,0,0,1))):
    print(name); print('  tau  |t|^-2*max_{|y|<1}|eta|  ||(L_t f)^#||_{L2(|y|<1)}  |P0 coeff (L_t f)^#|   P0 coefficients of (L_t S)^# [iQ,dQ,iyQ,Q1,iy^2Q,rho]')
    for k in (5,6,8,10,12,16,20,25,30,40,50):
        key='eta_%d'%k
        if key not in d.files: continue
        eta=d[key]; r=Lt(eta,k,gam,False); rS=Lt(Q.astype(complex),k,gam,True)
        print('%5d   %.3e   %.3e   %.3e   '%(k,(1+k)**2*np.abs(eta[ins]).max(),np.sqrt((np.abs(r[ins])**2).sum()*dy),np.abs(P0c(r)).max()),np.array2string(P0c(rS),precision=4,suppress_small=True))
