# numerical sanity check of Theorem G(i) (p=1,d=2, flat version): Lambda = middle-thirds Cantor set in R x {0}
import numpy as np
def psi(t):
    s=np.clip((t-0.1)/0.1,0,1); return s*s*(3-2*s)
def opnorm(A,it=60):
    v=np.random.default_rng(0).normal(size=A.shape[1])+0j
    for _ in range(it):
        w=A@v; v=A.conj().T@w; n=np.linalg.norm(v); v/=n
    return np.sqrt(n)
k=4
for n in [3,4,5]:
    h=3.0**(-n)
    left=np.array([0.0])
    for j in range(n):
        left=np.concatenate([left, left+2*3.0**(-j-1)])
    # Lambda(h) = [a-h, a+h+3^-n] for each level-n interval [a,a+3^-n]
    pts=np.concatenate([np.arange(a-h+h/(2*k), a+2*h, h/k) for a in np.sort(left)])
    pts=np.unique(np.round(pts/(h/k)*2)/2*(h/k))
    dx=h/k
    X,Y=np.meshgrid(pts,pts,indexing='ij'); D=np.abs(X-Y)
    A1=np.where(D>0.1,(2*np.pi*h)**-0.5*np.exp(2j/h*np.log(np.maximum(D,1e-9)))*psi(D)*dx,0)
    N1=opnorm(A1)
    t=np.arange(-h+h/(2*k),h,h/k)
    P=np.array([(a,b) for a in pts for b in t])
    D2=np.sqrt((P[:,None,0]-P[None,:,0])**2+(P[:,None,1]-P[None,:,1])**2)
    A2=np.where(D2>0.1,(2*np.pi*h)**-1*np.exp(2j/h*np.log(np.maximum(D2,1e-9)))*psi(D2)*dx*dx,0)
    N2=opnorm(A2)
    print(n,h,N1,N2,N2/(h**0.5*N1))
