"""|∫∫ a(y) b(x) e^{iM<xi(y),H u(x)>} dmu dmu| <= mu(Y)mu(X) I^{1/4},  I = double integral over differences >= 0 (used for (3.10))."""
import numpy as np
rng=np.random.default_rng(5); worst=0; mn=1
for t in range(400):
    a,b=rng.integers(2,40,2); M=10**rng.uniform(0,3)
    p=rng.dirichlet(np.ones(a)); q=rng.dirichlet(np.ones(b))
    x=rng.uniform(-1,1,(a,4)); y=rng.uniform(-1,1,(b,4))
    if t%2: x[:,2:]=0; y[:,:2]=0          # orthogonal planes: no cancellation
    H=np.linalg.qr(rng.normal(size=(4,4)))[0] if t%4<2 else np.eye(4)
    K=np.exp(1j*M*(x@H@y.T))
    # best a,b by alternating maximisation
    B=np.exp(2j*np.pi*rng.random(b))
    for _ in range(50):
        A=np.exp(-1j*np.angle(K@(q*B))); B=np.exp(-1j*np.angle((p*A)@K))
    S=abs((p*A)@K@(q*B))
    G=K@np.diag(q)@K.conj().T; I=np.real(p@(abs(G)**2)@p); mn=min(mn,I)
    worst=max(worst,S/I**.25)
print('max S/I^(1/4) =',worst,' min I =',mn)
