import numpy as np
from scipy.integrate import quad
n=np.array([2,1,1])/np.sqrt(6)
def rho(tau):
    """density matrix at C_* (3x3), tau=tan(3 omega/2) > 0"""
    s0=np.real([r for r in np.roots([1,0,12,-16*tau]) if abs(r.imag)<1e-9][0])
    def vec(s,sg):
        Y=np.sqrt((s**3+12*s-16*tau)/(s+4*tau)); t=np.array([-s/4,(s+sg*Y)/2,(s-sg*Y)/2]); return n*(1+1j*t),Y
    out=np.zeros((3,3),complex)
    for i in range(3):
        for j in range(3):
            def f(s):
                r=0
                for sg in (1,-1):
                    v,Y=vec(s,sg); r+=v[i]*np.conj(v[j])
                return 24/np.pi*r/(abs(s)*(16+s*s)*Y)
            # s = s0+u^2 , s=-4tau-u^2
            g=lambda u:2*u*(f(s0+u*u+1e-300)+f(-4*tau-u*u))
            def gg(x,part):
                u=x/(1-x); val=g(u)/(1-x)**2; return getattr(val,part)
            out[i,j]=quad(gg,1e-9,1-1e-9,args=('real',),limit=400)[0]+1j*quad(gg,1e-9,1-1e-9,args=('imag',),limit=400)[0]
    return out
if __name__=="__main__":
    om=(np.arange(40)+.5)/40*np.pi/3   # omega in (0,pi/3)
    tot=np.zeros((3,3),complex); b=0
    for o in om:
        r=rho(np.tan(1.5*o)); tot+=r.real; e=np.linalg.eigvalsh(r); b+=4*np.sum((1+e)**-2)
        print(round(o,3),np.round(e,4),round(4*np.sum((1+e)**-2),4))
    print(np.round(tot.real/40,3)); print('trace bound',b/40-3)
