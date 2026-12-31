"""Oscillation of |u_3|^2 through the term b u_1^2 conj(u_{-1}); prediction: amplitude |b||u_1|^2|u_-1||u_3|/4, frequency ~8."""
import numpy as np
def run(A,r3,c2,T=3.0,h=2e-4,N=8,b=1.0):
    n=np.arange(-N,N+1); u=np.zeros(2*N+1,complex)
    u[N+1]=A**.5; u[N-1]=A**.5*np.exp(.7j); u[N+3]=(A*r3)**.5*np.exp(.3j)
    M=64; e1=np.exp(-1j*n*n*h/2); e2=e1*e1
    def F(u):
        f=np.zeros(M,complex); f[n%M]=u; g=np.fft.ifft(f)*M; y=abs(g)**2
        return (np.fft.fft((b*y+c2*y*y)*g)/M)[n%M]
    p=[]
    for s in range(int(T/h)):
        k1=F(u);k2=F(e1*(u-1j*h/2*k1));k3=F(e1*u-1j*h/2*k2);k4=F(e2*u-1j*h*e1*k3)
        u=e2*u-1j*h/6*(e2*k1+2*e1*(k2+k3)+k4); p.append(abs(u[N+3])**2)
    p=np.array(p); return (p.max()-p.min())/2, .25*abs(b)*A*A**.5*(A*r3)**.5
for A,r3 in [(1e-2,1e-2),(1e-3,1e-2),(1e-3,1e-3),(1e-4,1e-3),(1e-4,1e-5)]:
    for c2 in (0.,1.):
        a,pr=run(A,r3,c2); print('A=%g a3/a1=%g c2=%g  half oscillation of |u_3|^2 = %.4e  predicted %.4e  ratio %.4f'%(A,r3,c2,a,pr,a/pr))
