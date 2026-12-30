# N5: numerical look at (40) (quartic term p=2, rho=1) for a random potential, value part and derivative part at one point v.
import numpy as np
rng=np.random.default_rng(7)
def setup(N,Kb=None,amp=1.0,seed=3):
    rng=np.random.default_rng(seed)
    nb=Kb or (N+80)
    # quadrature: midpoint rule on (0,pi) with X points: exact for cos(mx), |m|<2X
    X=4*nb+8
    x=(np.arange(X)+0.5)*np.pi/X; w=np.pi/X
    phi=np.sqrt(2/np.pi)*np.sin(np.outer(np.arange(1,nb+1),x))
    i=np.arange(1,N+1)
    kap=amp*np.exp(-0.5*i)            # analytic potential
    v=rng.uniform(-1,1,N)*kap; vp=rng.uniform(-1,1,N)*kap
    V=1.5*np.sign(np.sin(3*x))-2*(v@np.cos(2*np.outer(i,x)))-2*(vp@np.cos(np.outer(2*i-1,x)))   # V_1 a bounded step function
    H=np.diag(np.arange(1,nb+1)**2.0)+(phi*V*w)@phi.T
    lam,U=np.linalg.eigh(H)
    psi=(U.T@phi)
    sg=np.sign(U.T@np.arange(1,nb+1)); psi*=sg[:,None]
    return x,w,lam,psi,i
for N in (12,24,48,72):
    x,w,lam,psi,i=setup(N)
    P=psi[:N]; X=len(x)
    A=(P[:,None,:]*P[None,:,:]).reshape(N*N,X)
    G=np.abs((A*w)@A.T).reshape(N,N,N,N)
    j=np.arange(1,N+1.0)
    out=[];out0=[]
    W=(j[:,None,None]*j[None,:,None]*j[None,None,:])**(-1.5)
    mx=np.maximum(np.maximum(j[:,None,None],j[None,:,None]),j[None,None,:])
    for k in range(1,N+1):
        L=np.maximum(1,mx/k)**1.5
        T=W*G[k-1]*k**(-1.5)
        out.append(4*k**3*np.sum(T*L)); out0.append(4*k**3*np.sum(T))
    print('N',N,'(40) sup_k value part: with Lambda %.4f (k=%d), without %.4f'%(max(out),1+int(np.argmax(out)),max(out0)))
# derivative part for small N
for N in (8,16,24):
    x,w,lam,psi,i=setup(N)
    nb=len(lam); P=psi[:N]
    j=np.arange(1,N+1.0)
    tot=np.zeros((N,N,N,N))
    for par in range(2):
        for ii in i:
            f=-2*np.cos((2*ii-par)*x)
            Mx=(psi*f*w)@psi.T            # <psi_b, f psi_j>
            D=lam[None,:]-lam[:,None]     # lam_j-lam_b, index (b,j)
            np.fill_diagonal(D,1.0); C=Mx/D; np.fill_diagonal(C,0.0)
            dP=(C.T@psi)[:N]
            A=(P[:,None,:]*P[None,:,:]).reshape(N*N,-1)
            dA=(dP[:,None,:]*P[None,:,:]+P[:,None,:]*dP[None,:,:]).reshape(N*N,-1)
            tot+=np.abs((dA*w)@A.T+(A*w)@dA.T).reshape(N,N,N,N)
    W=(j[:,None,None]*j[None,:,None]*j[None,None,:])**(-1.5)
    mx=np.maximum(np.maximum(j[:,None,None],j[None,:,None]),j[None,None,:])
    out=[4*k**3*np.sum(W*tot[k-1]*k**(-1.5)*np.maximum(1,mx/k)**1.5) for k in range(1,N+1)]
    print('N',N,'(40) derivative part at one point: %.4f (k=%d)'%(max(out),1+int(np.argmax(out))))
