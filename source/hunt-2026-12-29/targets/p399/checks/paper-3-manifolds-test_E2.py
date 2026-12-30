"""(7.10)/(E2): || T_{I,J} ||^2 <= C (h rho b')^{1/2}, uniformly in the radius rho of the small circle and the length b' of the arc on S_2."""
import numpy as np
def nrm(rho,z1,I,z2,r2,J,T):
    LI=I[1]-I[0]; LJ=J[1]-J[0]
    nI=int(min(2500,60+8*T*LI/(2*np.pi)*2)); nJ=int(min(2500,60+8*T*LJ/(2*np.pi)*2))
    a,wa=np.polynomial.legendre.leggauss(nI); b,wb=np.polynomial.legendre.leggauss(nJ)
    s=I[0]+(a+1)/2*LI; r=J[0]+(b+1)/2*LJ; x=z1+rho*np.exp(1j*s/rho); y=z2+r2*np.exp(1j*r/r2)
    K=np.sqrt(wa*LI/2)[:,None]*np.exp(1j*T*np.log(np.abs(x[:,None]-y[None,:])))*np.sqrt(wb*LJ/2)[None,:]
    return np.linalg.norm(K,2)
res=[]
for T in [300,1000,3000]:
    h=2/T
    for rho in [.003,.01,.03,.06]:
        for bp in [.03,.1,.3]:
            m=0
            for th in np.linspace(0,np.pi,7):       # position of the arc on S_2 (unit circle, centre at distance 1.7)
                v=nrm(rho,0,(0,2*np.pi*rho),1.7*np.exp(0.3j),1.0,(th,th+bp),T); m=max(m,v*v/np.sqrt(h*rho*bp))
            res.append(m)
print("max of ||T||^2/(h rho b')^{1/2} over all cases:",round(max(res),3)," min over cases:",round(min(res),3))
