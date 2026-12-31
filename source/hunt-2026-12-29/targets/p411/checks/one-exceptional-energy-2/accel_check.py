# numerical acceleration: slope of y -> L(e, y) for small y > 0 (in units of 2 pi), at energies in the spectrum. Evidence only.
import numpy as np
om=2**(1/3)-1
def lyap(v,e,y,n=200000,x0=0.123):
    x=(x0+np.arange(n)*om)%1.0+1j*y; w=e-v(x)
    a,b=1.0+0j,0.3+0j; s=0.0
    for k in range(n):
        a,b=w[k]*a-b,a
        if k%20==0:
            r=abs(a)+abs(b); s+=np.log(r); a/=r; b/=r
    return (s+np.log(abs(a)+abs(b)))/n
def states(v,x,r=12):
    n=np.arange(-r,r+1); H=np.diag(v(x+n*om))+np.diag(np.ones(2*r),1)+np.diag(np.ones(2*r),-1)
    w,U=np.linalg.eigh(H); k=np.where(np.argmax(np.abs(U),axis=0)==r)[0]; return w[k]
rng=np.random.default_rng(1)
V={'lam=3,beta=.3':(lambda x:6*np.cos(2*np.pi*x)+.6*np.sin(4*np.pi*x),None),
   '12(cos2pix+cos4pix), -12<e<-1':(lambda x:12*(np.cos(2*np.pi*x)+np.cos(4*np.pi*x)),(-12,-1)),
   '12(cos2pix+cos4pix), 1<e<23':(lambda x:12*(np.cos(2*np.pi*x)+np.cos(4*np.pi*x)),(1,23))}
for name,(v,rg) in V.items():
    out=[]
    while len(out)<4:
        for e in states(v,rng.random()):
            if (rg is None or rg[0]<e<rg[1]) and len(out)<4:
                L=[lyap(v,e,y) for y in (0.0,0.004,0.008)]
                out.append((round(e,3),round(L[0],3),round((L[2]-L[1])/(0.004*2*np.pi),3)))
    print(name,'(e, L(e), slope/2pi):',out)
