# Exact value of q_0 for Bernoulli {0,s}, s>=2 (J and U_s generate the discrete group Z_2*Z; L^2(S^1), even functions, is weakly equivalent
# to the regular representation; X=|M|^2 and JXJ are free, q_0^2 = max supp(mu_X free-times mu_X)), against the grid values and their extrapolation
import numpy as np
from scipy.optimize import minimize_scalar, least_squares
from q0b import q0
def exact(p):
    k=(1-2*p)**2
    def chi(y):
        if k<1e-14: return 1-(1+y)**-2.
        return ((1+k)-np.sqrt((1-k)**2+4*k/(1+y)**2))/(2*k)
    f=lambda ly: -chi(np.exp(ly))**2*(1+np.exp(ly))/np.exp(ly)
    grid=np.linspace(-12,12,4001); i=int(np.argmin([f(g) for g in grid]))
    r=minimize_scalar(f,bounds=(grid[max(i-1,0)],grid[min(i+1,4000)]),method='bounded',options=dict(xatol=1e-12))
    return (-r.fun)**-0.5,np.exp(r.x)
if __name__=="__main__":
    for p in (.5,.1): print("s>=2, p=%g: exact q_0 = %.7f (critical y=%.4f);  sqrt(27/32)=%.7f"%(p,*exact(p),np.sqrt(27/32)))
    hs=[.02,.01,.005,.0025,.00125,.000625,.0003125,.00015625]
    for s,p in [(2,.5),(2,.1),(5,.5),(20,.5),(1,.5),(1,.1)]:
        q=np.array([q0(s,p,h,16)[0] for h in hs]); L=np.log(1/np.array(hs))
        fit=least_squares(lambda a:(a[0]-a[1]/(L+a[2])**2-q)*1e6,[q[-1]+.004,1.,6.],x_scale=[1e-3,1,1])
        print("s=%g p=%g grid values:"%(s,p)," ".join("%.6f"%x for x in q)," extrapolated %.5f (fit residual %.1e)"%(fit.x[0],np.abs(fit.fun).max()*1e-6),flush=True)
