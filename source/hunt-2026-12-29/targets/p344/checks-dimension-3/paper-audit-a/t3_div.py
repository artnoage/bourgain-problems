# (4.7) of Lemma 4.4 and (5.5): numerically with exponential sums (finitely many frequencies), derivative computed analytically.
import numpy as np, itertools
rng=np.random.default_rng(3)
def test(trial):
    B=rng.normal(size=(3,3)); B=(B+B.T)/2; B/=np.linalg.norm(B,2)*rng.uniform(1,10)
    i=rng.integers(3); beta=rng.uniform(0.05,1); mu=rng.uniform(0.1,1); sw=rng.uniform(0.01,1)
    n=6
    # frequencies near a point zc with small g and w, chosen freely; g0 so that g small
    zc=rng.normal(size=3)
    Z=zc+0.02*rng.normal(size=(n,3))
    g0=-B@zc
    G=Z@B+g0                                  # labels
    W=Z[:,i]/beta+2*Z@g0+np.einsum('ij,jk,ik->i',Z,B,Z); W=W-W.mean()
    a=np.column_stack([G/mu,W/sw])            # letters 1..4, must be <1/4 or so
    sc=np.abs(a).max()
    if sc>0.24:                               # rescale mu, sw so that letters are <=1/8 (only existence of the series matters)
        mu=mu*np.abs(G).max()/mu/0.12; sw=np.abs(W).max()/0.12; a=np.column_stack([G/mu,W/sw])
    c=rng.normal(size=n)+1j*rng.normal(size=n)
    x=rng.normal(size=3)*3
    ph=np.exp(2j*np.pi*Z@x)
    # sums over all words: sum_j a_j(z) a_j(z') = 1/(1-sum_l a_l(z)a_l(z'))
    A=1/(1-a@a.T)
    f=c*ph
    M=np.outer(f,f.conj())                    # M[z,z']
    v=(M*A).sum().real
    dz=Z[:,None,:]-Z[None,:,:]
    def d(l,KK): return (2j*np.pi*dz[:,:,l]*M*KK).sum()
    lhs=d(i,A).real
    # H_l=-2 beta Re sum_j <G_{lj},G_j>,  H_4=-4 pi beta Im sum_j <G_{4j},G_j>
    H=[]; rhs=0
    for l in range(3):
        KK=a[:,l][:,None]*A                   # letter on the first entry
        Hl=(-2*beta*(M*KK).sum()).real; H.append(Hl)
        rhs+=mu*(-2*beta)*(d(l,KK)).real
    KK=a[:,3][:,None]*A; H4=-4*np.pi*beta*(M*KK).sum().imag
    rhs+=sw*H4
    return abs(lhs-rhs)/(abs(lhs)+1e-9), max(abs(h) for h in H)/v, abs(H4)/v
r=np.array([test(t) for t in range(2000)])
print('Lemma 4.4: max rel. error of the identity %.2e, max|H_l|/v=%.3f (<=2), max|H_4|/v=%.3f (<=12.57)'%tuple(r.max(axis=0)))

# (5.5): with modulation in v, density rho(v)=c(1+v^2)^-5
from numpy.polynomial.legendre import leggauss
vv=np.linspace(-60,60,240001); dv=vv[1]-vv[0]
rho=(1+vv**2)**-5; rho/=rho.sum()*dv; drho=-10*vv/(1+vv**2)*rho
print('max |rho\'|/rho = %.4f (<=5)'%(np.abs(drho/rho).max()))
def test2(trial):
    B=rng.normal(size=(3,3)); B=(B+B.T)/2; B/=np.linalg.norm(B,2)*rng.uniform(1,10)
    i=rng.integers(3); beta=rng.uniform(0.05,1); eps=rng.uniform(0.1,1); s=rng.uniform(0.1,1)
    n=5; zc=rng.normal(size=3); Z=zc+0.02*rng.normal(size=(n,3)); g0=-B@zc+0.01*rng.normal(size=3)
    G=Z@B+g0; W=Z[:,i]/beta+2*Z@g0+np.einsum('ij,jk,ik->i',Z,B,Z); W=W-W.mean(); 
    es2=np.abs(W).max()*rng.uniform(1,3)      # plays the role of eps s^2
    gb=G.mean(axis=0)+0.001*rng.normal(size=3); mu=np.abs(G-gb).max()/0.12
    a=(G-gb)/mu
    A=1/(1-a@a.T)
    c=rng.normal(size=n)+1j*rng.normal(size=n); x=rng.normal(size=3)*3
    f=c*np.exp(2j*np.pi*Z@x); M=np.outer(f,f.conj())
    D=(W[:,None]-W[None,:])/es2
    Rh=(np.exp(2j*np.pi*D[...,None]*vv)*rho).sum(-1)*dv      # int e(v(w-w')/es2) rho
    Rd=(np.exp(2j*np.pi*D[...,None]*vv)*drho).sum(-1)*dv
    dz=Z[:,None,:]-Z[None,:,:]
    u=(M*A*Rh).sum().real
    nn=np.eye(3)[i]+2*beta*gb
    lhs=(2j*np.pi*(dz@nn)*M*A*Rh).sum().real
    rhs=0; H=[]
    for l in range(3):
        KK=a[:,l][:,None]*A*Rh; H.append((-2*beta*(M*KK).sum()).real)
        rhs+=mu*(-2*beta*(2j*np.pi*dz[:,:,l]*M*KK).sum()).real
    s2H0=-beta*es2*(M*A*Rd).sum().real        # = s^2 H_0 with es2=eps s^2, H_0 = -eps beta int |U|^2 rho'
    rhs+=s2H0
    return abs(lhs-rhs)/(abs(lhs)+1e-9), max(abs(h) for h in H)/u, abs(s2H0)/(es2*u)
r=np.array([test2(t) for t in range(60)])
print('(5.5): max rel. error %.2e, max|H_l|/|U|^2=%.3f (<=2), max|s^2H_0|/(eps s^2|U|^2)=%.3f (<=5)'%tuple(r.max(axis=0)))
