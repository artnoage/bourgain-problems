"""Exact rates at E=lambda=1/2 (PSL_2(Z)=<S>*<R>, T=(S+R)/2), from first-passage generating functions (f: 1->S, g: 1->R, 1->R^2 is g^2):
f=t/(1-t g^2), g=t/(1-t f), t=1/(2 zeta).  Return rate: square-root singularity of (f,g).  Spectral radius of T on l^2:
the l^2-norm of the resolvent is finite iff f^2(g^2+g^4)<1 (free product of finite groups: rapid decay)."""
from mpmath import mp, mpf, findroot, log, sqrt
mp.dps=30
def fg(t):
    f=g=mpf(0)
    for _ in range(200000):
        f2=t/(1-t*g*g); g2=t/(1-t*f2)
        if abs(f2-f)+abs(g2-g)<mpf(10)**-25: return f2,g2
        f,g=f2,g2
        if f>5 or g>5 or f<0 or g<0: return None
    return f,g
# critical t: minimise zeta=K(w): solve jointly F=0, dF=0
F=lambda f,g,t:(f*(1-t*g*g)-t, g*(1-t*f)-t, (1-t*g*g)*(1-t*f)-2*t*g*f*t*g)
sol=findroot(F,(mpf('0.87'),mpf('0.9'),mpf('0.507')))
f,g,tc=sol; print("return probabilities: zeta_c=",1/(2*tc)," rate =",log(2*tc),"  f_c,g_c=",f,g,"  f g=",f*g)
G=lambda f,g,t:(f*(1-t*g*g)-t, g*(1-t*f)-t, f*f*(g*g+g**4)-1)
s2=findroot(G,(mpf('0.82'),mpf('0.86'),mpf('0.506'))); print("l^2 spectral radius: r(T)=",1/(2*s2[2])," rate=",log(2*s2[2])," at f,g=",s2[0],s2[1])
print("claimed lower bound for the rate 2c_0 =",1/mpf(194400)," ratio",log(2*s2[2])*194400)
