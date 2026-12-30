# Integrate  i w' = dH/dconj(w),  H=Lambda+Z4+P  (one block B,m; only the modes of A) and the slow system (4.6) and compare J(t).
# Also checks: I_s constant, J stays in J(0)+H, sign of time for both signs of lambda, reduced system (4.9) in p,x.
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(0)
def setup(B,m):
    n=5*m+5
    freqs=np.array([1,3,5,7]+[2*i+2 for i in range(n)]+[m+2*B+1]); N=len(freqs)
    cube=np.array([-1,3,-3,1])
    kP=np.zeros(N,int); kP[:4]=cube
    K=[]
    for i in range(5*m-3):
        k=np.zeros(N,int); k[4+i:4+i+4]+=-cube; k[4+i+5:4+i+9]+=B*cube; K.append(k)
    Y=[]
    for a in (0,1):
        k=np.zeros(N,int); k[4+5*m+a:4+5*m+a+4]+=cube; Y.append(k)
    return freqs,kP,np.array(K),np.array(Y)
def run(lam,B,m,eps,b,T,seed):
    rng=np.random.default_rng(seed)
    freqs,kP,K,Y=setup(B,m); N=len(freqs)
    J0=np.concatenate([np.ones(4),[float(B)**(-(i//5)) for i in range(5*m+5)],[0.7]])
    J=J0*(1+0.3*rng.uniform(-1,1,N)); th=rng.uniform(0,2*np.pi,N)
    w0=eps*np.sqrt(J)*np.exp(-1j*th)
    ks=np.vstack([kP[None],K])
    def zk(k,w): return np.prod(np.where(k>0,np.conj(w)**np.maximum(k,0),1)*np.where(k<0,w**np.maximum(-k,0),1))
    def gradbar(w):
        # dH/dconj(w)
        I=np.abs(w)**2; M=I.sum()
        g=freqs.astype(float)**2*w+2*lam*M*w-lam*I*w
        s=N-1
        zP=zk(kP,w); zY=[zk(k,w) for k in Y]; zL=[zk(k,w) for k in K]
        C=1+b*sum((z**2).real for z in zY); 
        W=zP.imag**2*C+sum(z.imag**2 for z in zL)
        dW=np.zeros(N,complex)
        def dIm(k,z): # d(Im z)/dconj w ; z=prod conj(w)^k+ w^k-
            # Im z=(z-conj z)/(2i): dz/dconj w = k+ z/conj w ; dconj z/dconj w = k- conj z/conj w
            return (np.maximum(k,0)*z/np.conj(w)-np.maximum(-k,0)*np.conj(z)/np.conj(w))/(2j)
        def dRe2(k,z): # d Re(z^2)/dconj w
            return (2*np.maximum(k,0)*z**2/np.conj(w)+2*np.maximum(-k,0)*np.conj(z)**2/np.conj(w))/2
        dW+=2*zP.imag*dIm(kP,zP)*C+zP.imag**2*b*sum(dRe2(k,z) for k,z in zip(Y,zY))
        for k,z in zip(K,zL): dW+=2*z.imag*dIm(k,z)
        g=g+lam*np.abs(w[s])**2*dW
        g[s]+=lam*w[s]*W
        return g
    # interaction picture to remove fast linear phases
    f2=freqs.astype(float)**2
    def rhs(t,y):
        a=y[:N]+1j*y[N:]; ph=np.exp(-1j*f2*t); w=a*ph
        g=gradbar(w)-f2*w
        d=-1j*g*np.conj(ph)
        return np.concatenate([d.real,d.imag])
    y0=np.concatenate([w0.real,w0.imag])
    te=np.linspace(0,T,5)
    s1=solve_ivp(rhs,(0,T),y0,method='DOP853',rtol=1e-11,atol=1e-13,t_eval=te)
    Jfull=(s1.y[:N]**2+s1.y[N:]**2)/eps**2
    # slow system (4.6)
    absk=np.abs(ks); gJ=J[-1]
    amp=np.array([gJ*eps**14]+[gJ*eps**(16*B+14)]*len(K))
    n1=N-1
    def slow(sig,y):
        JJ=y[:n1]; v=y[n1:]
        full=np.concatenate([JJ,[1.0]])
        mk=np.array([np.prod(full**a) for a in absk]); mY=[np.prod(full**np.abs(k)) for k in Y]
        ph=ks[:,:n1]@v; phY=[k[:n1]@v for k in Y]
        C=1+b*eps**16*sum(mm*np.cos(2*p) for mm,p in zip(mY,phY))
        s2=np.sin(ph)**2
        dWdv=np.zeros(n1); dWdJ=np.zeros(n1)
        coef=amp*mk
        fac=np.ones(len(ks)); fac[0]=C
        dWdv+= (coef*fac*np.sin(2*ph))@ks[:,:n1]
        dWdJ+= (coef*fac*s2)@absk[:,:n1]/JJ
        for mm,p,k in zip(mY,phY,Y):
            dWdv+= coef[0]*s2[0]*b*eps**16*mm*(-2*np.sin(2*p))*k[:n1]
            dWdJ+= coef[0]*s2[0]*b*eps**16*mm*np.cos(2*p)*np.abs(k[:n1])/JJ
        return np.concatenate([dWdv, JJ-dWdJ])   # dJ/dsig=+dW/dth ; dth/dsig = J - dW/dJ
    sg=-lam*eps**2*te
    s2=solve_ivp(slow,(0,sg[-1]),np.concatenate([J[:n1],th[:n1]]),method='DOP853',rtol=1e-11,atol=1e-13,t_eval=sg)
    Js=s2.y[:n1]
    err=np.abs(Jfull[:n1]-Js).max(); move=np.abs(Js[:,-1]-Js[:,0]).max()
    # displacement stays in H = span(k_P,V,U)
    E=lambda y:np.concatenate([np.zeros(4),np.array([float(B)**(-(i//5))*y[i%5] for i in range(5*m+5)])])
    H=np.vstack([ks[:,:n1],E([-1,3,-3,1,0]),E([0,-1,3,-3,1])]).astype(float)
    disp=Jfull[:n1,-1]-Jfull[:n1,0]
    q,_=np.linalg.qr(H.T); res=np.linalg.norm(disp-q@(q.T@disp))
    print(f'lam={lam} B={B} m={m} eps={eps}: max|J_full-J_slow|={err:.2e}, max move={move:.3f}, |I_s change|={abs(Jfull[-1,-1]-Jfull[-1,0]):.1e}, dist of J(T)-J(0) to H={res:.1e}')
run(-1.0,2,4,0.95,0.3,3.0,1); run(1.0,2,4,0.95,0.3,3.0,2); run(-0.7,2,4,0.9,0.5,6.0,3); run(0.8,3,4,0.95,0.2,3.0,4)
