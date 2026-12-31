"""Lemma 3.3 (claim): M_+(vartheta(C)+tau,C) for NON-unitary C near C_0, tau real, by the deformed torus; is the inverse bounded as tau->0?"""
import numpy as np
from crit import haar, coords, Phi, data, crit
from logcoef import adj3
class CC:
    def __init__(s,C0,H,phi0):
        w=np.linalg.matrix_power
        from scipy.linalg import expm
        s.C=C0@expm(1j*H); s.phi=phi0+np.trace(H); C=s.C
        s.d=np.diag(C).copy(); A=adj3(C[None])[0]; s.m=np.diag(A).copy(); s.det=np.linalg.det(C)
    def e(s,b): return np.stack([-b[...,0]-b[...,1],b[...,0],b[...,1]],-1)
    def f(s,th,b):         # p~ and derivatives
        E=np.exp(1j*s.e(b)); u=s.d*np.exp(1j*th)*E; v=s.m*np.exp(2j*th)/E; w=-2j*np.exp(1j*(3*th+s.phi)/2)
        p=1-u.sum(-1)+v.sum(-1)-np.exp(3j*th)*s.det
        gj=-1j*u-1j*v; hj=u-v; pth=-1j*u.sum(-1)+2j*v.sum(-1)-3j*np.exp(3j*th)*s.det
        g=np.stack([gj[...,1]-gj[...,0],gj[...,2]-gj[...,0]],-1)/w
        H=np.empty(b.shape[:-1]+(2,2),complex); H[...,0,0]=hj[...,1]+hj[...,0]; H[...,1,1]=hj[...,2]+hj[...,0]; H[...,0,1]=H[...,1,0]=hj[...,0]
        return p/w, g, H/w, (pth-1.5j*p)/w
    def bc(s,th,b):
        b=np.array(b,complex)
        for _ in range(50): _,g,H,_=s.f(th,b); b=b-np.linalg.solve(H,g)
        return b
    def vth(s,th,b):
        for _ in range(50): b=s.bc(th,b); p,_,_,t=s.f(th,b); th=th-p/t
        return th,b
def Mdef(co,base,th1,bs,XX,bet,tau,s0,thC,bC,N):
    b=co.bc(thC+tau,bC)-bs; D=b+1j*s0*XX; P=bet+D; kk=np.fft.fftfreq(N,1/N)
    D1=np.fft.ifft(1j*kk[:,None,None]*np.fft.fft(D,axis=0),axis=0); D2=np.fft.ifft(1j*kk[None,:,None]*np.fft.fft(D,axis=1),axis=1)
    jac=(1+D1[...,0])*(1+D2[...,1])-D1[...,1]*D2[...,0]; th=thC+tau
    E=np.exp(1j*co.e(P)); X=np.eye(3)-np.exp(1j*th)*E[...,:,None]*co.C; A=adj3(X); p=(X[...,0,:]*A[...,:,0]).sum(-1)
    return (A*(jac/p)[...,None,None]).mean((0,1))
if __name__=="__main__":
    rng=np.random.default_rng(3)
    for want in (True,False):
        while True:
            C0=haar(rng); Z=crit(C0); Z=Z[~np.isnan(Z[:,0])]; om=np.sort(Z[:,7]); gap=np.diff(np.append(om,om[0]+2*np.pi)).min()
            sel=[z for z in Z if (z[6]>.1)==want and abs(z[6])>.1 and abs(z[4]-z[0])>.3]
            if gap>.1 and sel: break
        z=sel[0]; rho,gam,phi,delta=data(C0); th1=(-2*z[7]-phi)/3; bs=(np.angle(z[0]+1j*z[1:4])-gam+(th1+phi)/2)[1:]
        base=CC(C0,np.zeros((3,3)),phi); N=700; s0=.12
        g=2*np.pi*(np.arange(N)/N-.5); bet=bs+np.stack(np.meshgrid(g,g,indexing='ij'),-1)
        _,gr,_,c=base.f(th1,bet.astype(complex)); XX=(c.real[...,None]*gr.real)
        G=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); G/=np.linalg.norm(G)
        print("extremum" if want else "saddle","Phi=%.2f"%Phi(*coords(C0)))
        for h in (0,.01,.03):
            co=CC(C0,h*G,phi); thC,bC=co.vth(th1,bs)
            out=[]
            for tau in (.03,.01,.003,.001,-.001,-.003,-.01,-.03):
                M=Mdef(co,base,th1,bs,XX,bet,tau,s0,thC,bC,N); out.append((np.linalg.norm(M,2),np.linalg.norm(np.linalg.inv(M),2)))
            print("  |H|=%.2f (non-Hermitian) |C*C-1|=%.3f vartheta(C)=%.4f%+.4fi"%(h,np.linalg.norm(co.C.conj().T@co.C-np.eye(3)),np.real(thC),np.imag(thC)))
            print("     ||M||  :"," ".join("%.2f"%o[0] for o in out)); print("     ||M^-1||:"," ".join("%.3f"%o[1] for o in out))
