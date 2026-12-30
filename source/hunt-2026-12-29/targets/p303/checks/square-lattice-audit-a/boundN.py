"""Attack on 4.3, 'Near the critical values': sup |N| over the rotated inner contour, uniformly in |delta| -> 0 and in the angle theta in [0,8 pi].
Model with the exact structure of (4.1): M = a+kappa0 int Phi(Y)Phi(Y)^* P^{-1/2} dY, Phi = phi+Y psi, P = sigma+delta Y-Y^3, a = random with Re a >= 1/2 (4x4), so
M = a+kappa0[(phi phi^*+(delta/3) psi psi^*)J_0+(phi psi^*+psi phi^*)J_1] (J_2 = delta J_0/3).  The rank-one property at the critical values is exact.
J_0(s,+-1), J_1(s,+-1) on s+i0: Gauss-Manin system from a direct integral; points s = s_c + rho e^{i alpha}, rho down to 1e-12, alpha in {0,pi} and the upper side."""
import mpmath as mp, numpy as np
from scipy.integrate import solve_ivp
mp.mp.dps=25
def GM(s,dl):
    p=[s,dl,0,-1]; dp=[dl,0,-3]; M=np.zeros((5,5),complex)
    for i in range(2):
        for k,c in enumerate(p): M[i+k,i]+=c
    for i in range(3):
        for k,c in enumerate(dp): M[i+k,2+i]+=c
    x=np.linalg.solve(M,np.eye(5,2)); return np.array([[-(x[i,j]+2*(i+1)*x[3+i,j])/2 for i in range(2)] for j in range(2)])
def direct(s,dl):
    """J_0, J_1 at Im s > 0 (finite part) by integration"""
    f=lambda y: 1/mp.sqrt(s+dl*y-y**3)
    L=mp.mpf(3); pts=[-L,-2,-1,-mp.mpf('.577'),0,mp.mpf('.577'),1,2,L]
    J0=mp.quad(f,pts)+mp.quad(lambda x: 2*(f(1/x**2)+f(-1/x**2))/x**3,[0,1/mp.sqrt(L)])
    g=lambda x: 2*(f(1/x**2)/x**2-(-1j)*x)/x**3+2*(-f(-1/x**2)/x**2+x)/x**3
    J1=mp.quad(lambda y: y*f(y),pts)+mp.quad(g,[mp.mpf(10)**(-6),1/mp.sqrt(L)])+(-1j)*(-2*mp.sqrt(L))-(-2*mp.sqrt(L))
    return np.array([complex(J0),complex(J1)])
def path(X,s,t,dl):
    s=complex(s); t=complex(t)
    if s==t: return X
    r=solve_ivp(lambda u,x: (t-s)*(GM(s+u*(t-s),dl)@x),(0,1),np.asarray(X,complex),method='DOP853',rtol=1e-12,atol=1e-14); return r.y[:,-1]
def approach(X,s,c,rho,al,dl):
    """from s to c+rho e^{i al}: first to c+.3i, then radially down to c+i rho, then along the arc"""
    X=path(X,s,c+.3j,dl); d=.3
    while d>rho*1.0000001: d1=max(d/3,rho); X=path(X,c+1j*d,c+1j*d1,dl); d=d1
    for k in range(4):
        a0=np.pi/2+(al-np.pi/2)*k/4; a1=np.pi/2+(al-np.pi/2)*(k+1)/4; X=path(X,c+rho*np.exp(1j*a0),c+rho*np.exp(1j*a1),dl)
    return X
if __name__=="__main__":
    sc=float(2/(3*mp.sqrt(3))); tab={}
    for dl in (1,-1):
        s0=1j; X0=direct(mp.mpc(0,1),mp.mpf(dl)); Xs=[]
        for t in np.linspace(-6,6,97):
            if dl>0 and min(abs(t-sc),abs(t+sc))<.06: continue
            Xs.append((t,path(path(X0,s0,t+.5j,dl),t+.5j,t+0j,dl)))
        for c in (sc,-sc):
            for k in range(1,13):
                for al in (0,np.pi):
                    if dl>0: Xs.append((c,approach(X0,s0,c,10.0**(-k),al,dl)))
        tab[dl]=Xs
        t=.9+.3j; D=direct(mp.mpc('.9','.3'),mp.mpf(dl)); X=path(X0,s0,t,dl); print("delta sign",dl,": continuation against direct integration %.2g"%max(abs(D-X))," min |J_0| on the tested points %.5g"%min(abs(X[0]) for _,X in Xs)," max |J_0| %.5g"%max(abs(X[0]) for _,X in Xs),flush=True)
    rng=np.random.default_rng(5); phi=np.array([1,0,0,0],complex)
    for trial in range(4):
        G=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); a=0.5*np.eye(4)+0.3*G@G.conj().T+1j*(H+H.conj().T); psi=np.r_[0,rng.normal(size=3)+1j*rng.normal(size=3)]; k0=1j*0.3
        o=lambda x,y: np.outer(x,y.conj()); line=[]
        for ae in (0.5,0.3,0.1,0.03,0.01,0.001):
            sup=0; inf=9e9
            for th in np.linspace(0,8*np.pi,161):
                e=ae*np.exp(1j*th/4)
                for dl in (1,-1):
                    B0=o(phi,phi)+dl*e**4/3*o(psi,psi); B1=o(phi,psi)+o(psi,phi)
                    for t,X in tab[dl]:
                        M=e*a+k0*(B0*complex(X[0])+e*e*B1*complex(X[1])); N=e*np.linalg.inv(M); sup=max(sup,np.linalg.norm(N,2))
            line.append("%.4g"%sup)
        print("trial",trial,"sup |N| for |e| = .5,.3,.1,.03,.01,.001:",line," |delta_0^-1| =","%.4g"%np.linalg.norm(np.linalg.inv(a[1:,1:]),2))
