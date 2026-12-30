# Test of the critical step of Section 3.6 (hypotheses (H4) and (H1) of Theorem 3) for the first order
# generator F^(1), in the worst case: ALL neighbouring pairs sit exactly at the threshold (3.4),
# and the I_j vary wildly (M_j^2/I_j <= about 1 only).   r=1, R=1, chain.
#   P = sum_j [ (|z_j|^2+|z_{j+1}|^2)/2 (z_j zbar_{j+1}+cc) + |z_j|^2 |z_{j+1}|^2 ]
#   F = (eps/rho) sum_j A_j sin(th_j-th_{j+1})/(v_j-v_{j+1}),  A_j=(J_j+J_{j+1}) sqrt(J_j J_{j+1}), J=I(1+rho y)
# Derivatives with respect to v by complex steps.  Printed: maxima over random data of
#   S4 = tau_k sum_i |d(theta*,y*)_k/dv_i| /(eps^.9 e_k^kap),   A4 = |(theta*-theta0,y*)_k| /(eps^.9 e_k^kap),
#   S1 = tau_j sum_i |d zeta_j/dv_i| /(eps^1.9 e_j^(1+kap)),  H4 = tau_k sum_i |d theta*_k/dv_i|  (to be <= 1/16),
#   H1 = sum_i |d zeta_j/d v_i|  (to be <= 1/4).
import numpy as np
rho=np.exp(-3.0); rng=np.random.default_rng(7)
def rhs(th,y,v,I,eps):
    J=I*(1+rho*y); a,b=J[:-1],J[1:]
    sq=np.sqrt(a*b); A=(a+b)*sq; D=v[:-1]-v[1:]; ph=th[:-1]-th[1:]
    s,c=np.sin(ph)/D,np.cos(ph)/D
    dAa=sq+(a+b)*b/(2*sq); dAb=sq+(a+b)*a/(2*sq)
    dth=np.zeros_like(th); dy=np.zeros_like(y)
    dth[:-1]+=eps*dAa*s; dth[1:]+=eps*dAb*s
    dy[:-1]-=eps/rho*A*c/I[:-1]; dy[1:]+=eps/rho*A*c/I[1:]
    return dth,dy
def flow(th,y,v,I,eps,T,n=60):
    h=T/n
    for _ in range(n):
        a1,b1=rhs(th,y,v,I,eps); a2,b2=rhs(th+h/2*a1,y+h/2*b1,v,I,eps)
        a3,b3=rhs(th+h/2*a2,y+h/2*b2,v,I,eps); a4,b4=rhs(th+h*a3,y+h*b3,v,I,eps)
        th=th+h/6*(a1+2*a2+2*a3+a4); y=y+h/6*(b1+2*b2+2*b3+b4)
    return th,y
def data(N,mode):
    if mode==0: base=np.arange(1,N+1.)**(-1.5)*rng.uniform(.3,1)           # power law
    else: base=10**(-np.cumsum(rng.uniform(0,1.0,N)))*0.9                   # fast decay
    x=rng.uniform(0,1,N)
    if mode==2: x=rng.integers(0,2,N)*1.0
    I=base**(1+x)
    ext=np.arange(N)
    M=np.array([I[max(0,j-2):j+3].max() for j in range(N)])
    q=M**2/I
    e=np.array([(2.0**(-np.abs(ext-j))*q).max() for j in range(N)])
    return I,e
N=14; th_=0.75; kap=1-th_
print('   eps    mode      S4        A4        S1        H4        H1     max I-quotient of neighbours')
for eps in (1e-3,1e-5,1e-7,1e-9):
    for mode in (0,1,2):
        mx=np.zeros(5); qu=0
        for rep in range(400):
            I,e=data(N,mode); s=min(1.0,1/e.max()**1.0); I=I*s
            M=np.array([I[max(0,j-2):j+3].max() for j in range(N)]); q=M**2/I
            e=np.array([(2.0**(-np.abs(np.arange(N)-j))*q).max() for j in range(N)])
            nu=eps**.1*e**th_; tau=np.minimum(eps**.2,0.1*nu)
            v=np.cumsum(np.r_[0.5,rng.choice([-1,1],N-1)*np.maximum(nu[:-1],nu[1:])])
            th0=rng.uniform(0,2*np.pi,N)
            G=np.zeros((N,N)); GY=np.zeros((N,N)); Z=np.zeros((N,N)); hh=1e-40
            for i in range(N):
                vc=v.astype(complex); vc[i]+=1j*hh
                t,y=flow(th0.astype(complex),np.zeros(N,complex),vc,I,eps,-1.0)
                G[:,i]=np.abs(t.imag)/hh; GY[:,i]=np.abs(y.imag)/hh
                zc=np.zeros(N,complex); zc[:-1]+=eps*rho*I[1:]*y[1:]; zc[1:]+=eps*rho*I[:-1]*y[:-1]
                Z[:,i]=np.abs(zc.imag)/hh
            S4=(tau*np.maximum(G.sum(1),GY.sum(1))/(eps**.9*e**kap)).max()
            A4=(np.maximum(np.abs(t.real-th0),np.abs(y.real))/(eps**.9*e**kap)).max()
            S1=(tau*Z.sum(1)/(eps**1.9*e**(1+kap))).max()
            mx=np.maximum(mx,[S4,A4,S1,(tau*G.sum(1)).max(),Z.sum(1).max()])
            qu=max(qu,(I[1:]/I[:-1]).max(),(I[:-1]/I[1:]).max())
        print(f'{eps:7.0e}   {mode}   '+' '.join(f'{m:9.2e}' for m in mx)+f'   {qu:9.1e}',flush=True)
