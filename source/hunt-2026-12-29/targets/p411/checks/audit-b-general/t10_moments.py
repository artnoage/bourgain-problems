# check: 4th and 5th central moments of nu in terms of v^ = v - int v
import numpy as np
om=(np.sqrt(5)-1)/2; rng=np.random.default_rng(3)
for trial in range(3):
    K=3; c={k:(rng.normal()+1j*rng.normal())*0.8/k for k in range(1,K+1)}
    v=lambda x: sum(2*(ck*np.exp(2j*np.pi*k*x)).real for k,ck in c.items())
    x=np.arange(4096)/4096; I=lambda f: np.mean(f)
    V=v(x); Vp=v(x+om); Vm=v(x-om)
    m4=I(V**4)+8*I(V**2)+4*I(V*Vp)+6
    m5=I(V**5)+10*I(V**3)+5*I(V**2*(Vp+Vm))
    # direct: average of <delta_0, h^j delta_0> over x (window -3..3 suffices)
    s4=s5=0; Nx=2000
    for x0 in (np.arange(Nx)+.5)/Nx:
        n=np.arange(-3,4); h=np.diag(v(x0+n*om))+np.diag(np.ones(6),1)+np.diag(np.ones(6),-1)
        h2=h@h; h4=h2@h2; s4+=h4[3,3]; s5+=(h4@h)[3,3]
    print('4th: %.10f %.10f   5th: %.10f %.10f'%(m4,s4/Nx,m5,s5/Nx))
# example: non-symmetric v near cos with int v^3=0 and nonconstant omega-dependence of 5th moment
def tm(a,b,g):   # v = cos1 + a cos2 + b sin2 + g sin3
    x=np.arange(4096)/4096; V=np.cos(2*np.pi*x)+a*np.cos(4*np.pi*x)+b*np.sin(4*np.pi*x)+g*np.sin(6*np.pi*x); return V
b,g=0.05,0.05
from scipy.optimize import brentq
a=brentq(lambda a: np.mean(tm(a,b,g)**3),-0.1,0.1); V=tm(a,b,g)
c=np.fft.fft(V)/4096; d=np.fft.fft(V**2)/4096
print('a=%.8f  int v^3=%.2e int v^5=%.4e  Re(conj d_k c_k), k=1..4:'%(a,np.mean(V**3),np.mean(V**5)),[float('%.3e'%(np.conj(d[k])*c[k]).real) for k in range(1,5)])
