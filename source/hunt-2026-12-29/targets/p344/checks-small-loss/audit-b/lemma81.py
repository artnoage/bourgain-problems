# Lemma 8.1: Monte Carlo for log-uniform type densities; the parallelepiped is an axis box here (families are box-adapted)
import numpy as np, math
rng=np.random.default_rng(1)
def sample_iso(d,u,N):
    i=rng.integers(0,u+1,size=N)
    return rng.random((N,d))*(2.0**(-i))[:,None]
def sample_aniso(d,u,N):
    # density <= 2^{ud}: side lengths 2^{-i_k}, independent scales i_k in 0..u
    i=rng.integers(0,u+1,size=(N,d))
    return rng.random((N,d))*(2.0**(-i))
def sample_shear(d,u,N):
    # thin sheets: x_1 log-uniform, x_2 = slope * x_1 + small
    i=rng.integers(0,u+1,size=N); j=rng.integers(0,u+1,size=N)
    X=rng.random((N,d)); X[:,0]*=2.0**(-i); X[:,1]=0.5*X[:,0]+0.5*X[:,1]*2.0**(-j)*X[:,0]
    return X
def relvol(S,box):
    # S: (M,d+1,d) points, box: half sizes; volume of simplex / volume of box
    d=S.shape[2]
    A=(S[:,1:,:]-S[:,:1,:])/box
    return np.abs(np.linalg.det(A))/math.factorial(d)
for name,samp in (('iso',sample_iso),('aniso',sample_aniso)):
  for d in (2,3):
    for u in (1,2,4,8,16,32):
        N=400000
        best=None
        X=samp(d,u,N*(d+1)).reshape(N,d+1,d)
        # boxes [0,2^{-m}]^d, all points inside required
        for m in range(0,u+1):
            box=np.full(d,2.0**(-m))
            inside=(X<=box).all(axis=(1,2))
            mass=(X.reshape(-1,d)<=box).all(axis=1).mean()
            if mass<0.25: break
            v=relvol(X[inside],box) if inside.any() else np.zeros(1)
            pr=(v>=0.003).sum()/N
            val=pr*(1+u)**d
            if best is None or val>best[0]: best=(val,m,mass,pr)
        print(name,'d',d,'u',u,'best m',best[1],'mass %.2f'%best[2],'P(fat)=%.2e'%best[3],'P*(1+u)^d=%.3f'%best[0])
