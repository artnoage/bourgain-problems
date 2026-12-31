# int |V(u,eta)| P_w dm = int |V(u, eta o kappa_w)| dm : uniform grid in the straightened variable
import numpy as np
th1=np.pi/5; p=np.exp(1j*th1); al=(np.pi-th1)/np.pi
def psi_of(z):
    x=1j*(1+z)/(1-z); r=np.abs(x); a=np.angle(x)
    a=np.where(a<-1e-7,a+2*np.pi,a); a=np.clip(a,0,np.pi)
    xi=np.exp(1j*th1)*r**al*np.exp(1j*al*a)
    return (p-np.conj(p)*xi)/(1-xi)
V=lambda l,k: 1.0 if abs(l)<=k else 2-abs(l)/k
for M in (2**18,2**20,2**22):
    xi=np.exp(2j*np.pi*(np.arange(M)+0.5)/M)
    for k in (3,6):
        for r in (0.999,0.9998):
            w=r*np.exp(4.4j)
            zz=(xi+w)/(1+np.conj(w)*xi); zz/=np.abs(zz)
            psi=psi_of(zz); pw=psi_of(np.array([w]))[0]
            eta=(psi-pw)/(1-np.conj(pw)*psi)
            best=0
            for u in np.exp(2j*np.pi*np.arange(32)/32):
                S=sum(V(l,k)*(u*np.conj(eta))**l for l in range(0,2*k+1))+sum(V(l,k)*(np.conj(u)*eta)**l for l in range(1,2*k+1))
                best=max(best,np.abs(S).mean())
            L1=np.abs(sum(V(l,k)*xi**l for l in range(-2*k,2*k+1))).mean()
            print(M,k,r,"sup_u = %.7f  ||V||_1 = %.7f"%(best,L1), "ok" if best<=L1+1e-6 else "VIOLATION?")
