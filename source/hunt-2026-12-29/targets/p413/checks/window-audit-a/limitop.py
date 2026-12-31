# (27.9): norm of H~_t - H~infty_t on a box, times lambda ; f general, eta=eta'/lambda^2, E=f0+s/lambda^2
import numpy as np
gold=(np.sqrt(5)-1)/2
def test(v,dv,lam,f,s,etap,t,L=12):
    om=gold; eta=etap/lam**2; f0=f.get(0,0.); E=f0+s/lam**2
    S=[(i,j) for i in range(-L,L+1) for j in range(-L,L+1)]; idx={p:k for k,p in enumerate(S)}
    n=len(S); A=np.zeros((n,n)); Ai=np.zeros((n,n))
    V=lambda i,j: v(t+i*om)+v(0.5+eta+t+j*om)+f.get(i-j,0.)
    for (i,j),k in idx.items():
        b=lam if i==j else 1.
        A[k,k]=b*b*(V(i,j)-E)
        x=t+min(i,j)*om
        if i==j: Ai[k,k]=-(s+etap*dv(t+i*om))
        elif i-j==1: Ai[k,k]=v(t+(j+1)*om)-v(t+j*om)+f.get(1,0.)-f0
        elif i-j==-1: Ai[k,k]=v(t+i*om)-v(t+(i+1)*om)+f.get(-1,0.)-f0
        else: Ai[k,k]=V(i,j)-E
        for q in ((i+1,j),(i,j+1)):
            if q in idx:
                l=idx[q]; b2=lam if q[0]==q[1] else 1.
                A[k,l]=A[l,k]=b*b2/lam
                Ai[k,l]=Ai[l,k]=1. if (i==j or q[0]==q[1]) else 0.
    return np.linalg.norm(A-Ai,2)*lam
c=lambda t:np.cos(2*np.pi*t); dc=lambda t:-2*np.pi*np.sin(2*np.pi*t)
w=lambda t:(np.cos(2*np.pi*t)+0.4*np.cos(6*np.pi*t+1))/1.4; dw=lambda t:(-2*np.pi*np.sin(2*np.pi*t)-0.4*6*np.pi*np.sin(6*np.pi*t+1))/1.4
for lam in (20.,100.,500.,2500.):
    print("lambda",lam,"  lambda*||H-Hinf||:",[round(test(vv,dd,lam,{0:.7,1:.3,-1:-.5,2:1.1},3.,2.,0.377),3) for vv,dd in ((c,dc),(w,dw))])
