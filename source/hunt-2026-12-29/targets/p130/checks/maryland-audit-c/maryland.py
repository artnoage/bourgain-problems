import numpy as np, sys, time
np.set_printoptions(linewidth=170, precision=6, suppress=False)
# d=1 Maryland DNLS on |x|<=X (Dirichlet), i q' = tan(pi(th+al x)) q + eps(q_{x+1}+q_{x-1}) + b |q|^2 q
def setup(X, th, al, eps, b):
    x=np.arange(-X,X+1); V=np.tan(np.pi*(th+al*x))
    H=np.diag(V)+eps*(np.eye(2*X+1,k=1)+np.eye(2*X+1,k=-1))
    lam,U=np.linalg.eigh(H)
    # label eigenfunctions by their centre
    c=np.argmax(np.abs(U),axis=0); assert len(set(c))==len(c)
    o=np.argsort(c); lam=lam[o]; U=U[:,o]*np.sign(U[np.arange(2*X+1),o] if False else np.array([U[i,k] for i,k in enumerate(o)]))
    B=2*np.einsum('x,xi,xj->ij',b,U**2,U**2); B[np.diag_indices(len(b))]=np.einsum('x,xi->i',b,U**4)
    return x,V,H,lam,U,B
# Yoshida 6th order composition (solution A)
w1,w2,w3=-1.17767998417887,0.235573213359357,0.784513610477560
w0=1-2*(w1+w2+w3); ws=[w3,w2,w1,w0,w1,w2,w3]
def evolve(q,lam,U,b,dt,nsteps,cb):
    # linear flow exact in the eigenbasis, nonlinear flow exact
    Es=[U@np.diag(np.exp(-1j*lam*w*dt))@U.T for w in ws]
    # split: N(w/2) L(w) N(w/2) composed
    hs=[ws[0]/2]+[(ws[i]+ws[i+1])/2 for i in range(6)]
    bb=b[:,None]
    for n in range(nsteps):
        cb(n,q)
        q=q*np.exp(-1j*bb*np.abs(q)**2*dt*ws[0]/2)
        for i in range(7):
            q=Es[i]@q
            f=(ws[i]+ws[i+1])/2 if i<6 else ws[6]/2
            q=q*np.exp(-1j*bb*np.abs(q)**2*dt*f)
    cb(nsteps,q)
    return q
