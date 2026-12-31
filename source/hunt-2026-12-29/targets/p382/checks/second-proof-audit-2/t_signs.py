# Proposition 9.3 incl. "Signs", theta=0 and theta=1, single words with c_w>0 and c_w<0:
# F_t(w)=int phi1#(w g a_t) phi2(g) dg (3-dim quadrature, k as matrix product) against the 1-dim leading term
import numpy as np
from ps import G,I,mob
def bump(z):
    z=np.asarray(z,float); out=np.zeros_like(z); m=np.abs(z)<1; out[m]=np.exp(1-1/(1-z[m]**2)); return out
def gl(a,b,n):
    x,w=np.polynomial.legendre.leggauss(n); return 0.5*(a+b)+0.5*(b-a)*x,0.5*(b-a)*w
# phi1 lives in d in [-1.6,1.4] (both signs, not symmetric), phi2 in c in [-1.5,1.2]
f1=lambda y,c,d: bump(y/9)*bump((c-0.1)/1.1)*(bump((d-0.9)/0.5)*(1+0.3*y/7)+0.6*bump((d+1.1)/0.5)*(1+0.5*c))
f2=lambda x,c,d: bump(x/9)*bump((d-0.2)/0.9)*(bump((c-0.8)/0.4)*(1+0.2*d)-0.7*bump((c+1.0)/0.5)*(1+0.1*x))
def word(ix):
    M=np.eye(2)
    for i in ix: M=M@G[i]
    return M
def test(ix,t,th):
    w=word(ix); cw=w[1,0]; e=np.exp(t/2)
    f1s=lambda y,c,d: f1(y,c,d)+(-1)**th*f1(y,-c,-d)
    ug,uw=gl(-1.3,1.3,60); dg,dw=gl(-0.8,1.2,40)
    direct=0.
    for a,b in ((0.4,1.2),(-1.5,-0.5)):
        cg,cw_=gl(a,b,80)
        U,C,D=np.meshgrid(ug,cg,dg,indexing='ij'); W=uw[:,None,None]*cw_[None,:,None]*dw[None,None,:]
        x=-w[1,1]/cw+U/(cw*C*e); g11=x*C; g12=x*D-1/C
        k12=(w[0,0]*g12+w[0,1]*D)/e; k21=(w[1,0]*g11+w[1,1]*C)*e; k22=(w[1,0]*g12+w[1,1]*D)/e
        direct+=(f1s(k12/k22,k21,k22)*f2(x,C,D)/(abs(cw)*np.abs(C)*e)*W).sum()
    direct*=2/np.pi**2
    xi=w[0,0]/cw; et=-w[1,1]/cw; X=abs(cw)/e
    P=lambda D: (f1s(xi,ug[:,None],D[None,:])*uw[:,None]).sum(0)
    R=lambda c: (f2(et,c[:,None],dg[None,:])*dw[None,:]).sum(1)
    cc,wc=gl(0.35,1.6,2000)
    lead=2/np.pi**2*np.sign(cw)**th/(abs(cw)*e)*(P(X/cc)*((-1)**th*R(cc)+R(-cc))/cc*wc).sum()
    return cw,direct,lead
for ix in ((0,1,0),(0,3,0,1),(2,1,1),(1,2,3,3),(3,0,0,0,1)):
    w=word(ix); t=2*np.log(abs(w[1,0])/0.75)
    for th in (0,1):
        cw,d,l=test(ix,t,th); print(ix,"c_w",cw,"t",round(t,2),"theta",th,"direct",d,"leading",l,"rel.diff*e^t",(d-l)/abs(l)*np.exp(t))
