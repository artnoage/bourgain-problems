# (1) symbolic check of the Gardner identity; (2) numerical check (not a proof) of |dE_m(u)[d_x f(x,u)]| <= C A^2, BO.
import sympy as sp, numpy as np
t,x,e=sp.symbols('t x eta'); v=sp.Function('v')(t,x)
u=v+e*sp.diff(v,x)+e**2*v**2
K=sp.diff(u,t)+sp.diff(u,x,3)-6*u*sp.diff(u,x)
W=sp.diff(v,t)+sp.diff(v,x,3)-6*v*sp.diff(v,x)-6*e**2*v**2*sp.diff(v,x)
print('Gardner identity:', sp.expand(K-(W+e*sp.diff(W,x)+2*e**2*v*W))==0)

def run(m,N,rng):
    J=8*N                       # modes 0..J-1 on the Hardy space
    n=4*J; xs=2*np.pi*np.arange(n)/n
    a=rng.normal(size=4); 
    u=0.7*np.cos(xs+a[0])+0.4*np.sin(2*xs+a[1])+N**-2.0*np.cos(N*xs+a[2])+0.5*(N+1)**-2.0*np.cos((N+1)*xs+a[3])
    f=np.sin(u)*(1+0.5*np.cos(xs))+u**3*np.sin(2*xs)
    k=np.fft.fftfreq(n,1/n)
    vv=np.real(np.fft.ifft(1j*k*np.fft.fft(f)))
    fu=np.fft.fft(u)/n; fv=np.fft.fft(vv)/n
    def T(c,h):
        H=np.zeros(n,complex); H[:J]=h
        return (np.fft.fft((np.fft.ifft(c*n))*(np.fft.ifft(H*n)))/n)[:J]
    D=np.arange(J)
    L=lambda h: D*h-T(fu,h)
    w=[fu[:J].copy()]
    for j in range(m): w.append(L(w[-1]))
    y=fv[:J].copy()
    for j in range(m): y=L(y)
    d=y.copy()
    for i in range(m):
        h=T(fv,w[m-1-i])
        for j in range(i): h=L(h)
        d-=h
    dE=2*np.real(np.vdot(w[m],d))
    A2=1+np.sum((1+k**2)**m*np.abs(fu)**2)
    return dE/A2, np.sum(np.abs(w[m])**2)/A2
rng=np.random.default_rng(1)
for m in (3,4):
    for N in (8,16,32,64,128):
        r=[run(m,N,rng) for _ in range(6)]
        print(m,N,'max|dE|/A^2=%.3f'%max(abs(q[0]) for q in r),'E/A^2 in [%.3f,%.3f]'%(min(q[1] for q in r),max(q[1] for q in r)))
