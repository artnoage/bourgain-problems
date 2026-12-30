import numpy as np
from waves import waves
dy=0.01; Y=26.0; y=np.arange(0,Y+dy/2,dy); dk=0.02; K=16.0; k=np.arange(dk,K+dk/2,dk)
W=waves(k,y)
Q=3**0.25*np.cosh(2*y)**-0.5; w=np.cosh(2*y)**-2.0; dQ=-np.tanh(2*y)*Q
wy=np.full(len(y),dy); wy[0]=dy/2     # trapezoid on half line (even integrand)
wk=np.full(len(k),dk)                 # integrand even in k and zero at k=0
def F(sg,f):   # f of parity sg on y>=0 ; full line integral = 2 * half line
    p,q=W[sg][0],W[sg][1]
    return 2*((f*wy)@p-(np.conj(f)*wy)@q)
def G(sg,h):   # h on k>0
    p,q=W[sg][0],W[sg][1]
    return (p@(h*wk)+q@(np.conj(h)*wk))/np.pi
om=lambda f,g: 2*np.sum((f*np.conj(g)).imag*wy)
# rho: L_+ rho = y^2 Q (even): solve by finite differences of high order -> use shooting via Green's function / spectral
import numpy.linalg as la
def solve_rho():
    # Fourier (periodic) collocation on [-L,L)
    L=26.0;n=2048; x=-L+2*L*np.arange(n)/n; kk=np.fft.fftfreq(n,2*L/n)*2*np.pi
    from scipy.sparse.linalg import gmres,LinearOperator
    ww=np.cosh(2*x)**-2.0; q=3**0.25*np.cosh(2*x)**-0.5
    inv=1/(1+kk**2)
    ap=lambda f: f-np.fft.ifft(inv*np.fft.fft(15*ww*f)).real
    rhs=np.fft.ifft(inv*np.fft.fft(x*x*q)).real
    M=np.eye(n)
    # dense
    Fm=np.fft.ifft(inv[:,None]*np.fft.fft(np.diag(15*ww),axis=0),axis=0).real
    r=la.lstsq(np.eye(n)-Fm,rhs,rcond=1e-12)[0]
    r=(r+np.roll(r[::-1],1))/2
    from numpy.fft import fft,ifft
    c=fft(r)/n
    return lambda yy: np.array([np.sum(c*np.exp(1j*kk*(t+L))).real for t in yy])
rho=solve_rho()(y)
LQ=Q/2+y*dQ
Ne=[1j*Q,LQ+0j,1j*y*y*Q,rho+0j]; No=[dQ+0j,1j*y*Q]
def P0(f,basis):
    n=len(basis); M=np.array([[om(a,b) for b in basis] for a in basis])  # omega(n_i,n_j)
    v=np.array([om(f,b) for b in basis])      # omega(f,n_j)=sum c_i omega(n_i,n_j)
    c=np.linalg.solve(M.T,v); return sum(ci*b for ci,b in zip(c,basis))
print('rho check <rho,Q> - |yQ|^2/2:',2*np.sum(rho*Q*wy)-np.sum(y*y*Q*Q*wy))
for sg,basis in (('+',Ne),('-',No)):
    print('F on root space, sector',sg,[float(np.max(np.abs(F(sg,b)))) for b in basis])
tests={'+':[np.exp(-y**2/2)*(1+0.3j)+1j*y**2*np.exp(-y**2),(1-2j)*np.exp(-(y-2)**2)+(1-2j)*np.exp(-(y+2)**2),1/np.cosh(y)**2*np.exp(1j*0.7*y**2/4)],
       '-':[y*np.exp(-y**2/2)*(1+0.3j),(0.4+1j)*(np.exp(-(y-3)**2)-np.exp(-(y+3)**2)),np.sinh(y)/np.cosh(y)**3*(1-1j)]}
for sg,basis in (('+',Ne),('-',No)):
    for f in tests[sg]:
        h=F(sg,f); g=G(sg,h); r=f-P0(f,basis)
        print('sector',sg,'max|GFf-(1-P0)f|=%.3e'%np.max(np.abs(g-r)),' |P0f|max=%.3f'%np.max(np.abs(f-r)),' tail |h(K)|=%.1e'%abs(h[-1]))
        h2=F(sg,g); print('      max|FGh-h|=%.3e'%np.max(np.abs(h2-h)))
