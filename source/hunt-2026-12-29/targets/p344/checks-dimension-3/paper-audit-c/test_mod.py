"""(5.5): n.grad|U|^2 = mu' sum d_l H_l + s^2 H_0 with |H_l|<=2|U|^2, |H_0|<=5|U|^2, for finite sums of frequencies (one omega).
Sum over all words is closed form: sum_j a_j(z)a_j(z') = 1/(1-a.a').  v-integral by quadrature."""
import numpy as np
rng=np.random.default_rng(8)
v=np.linspace(-60,60,24001); dv=v[1]-v[0]; rho=(1+v**2)**-5.; rho/=rho.sum()*dv; drho=-10*v/(1+v**2)*rho
worst=[0,0,0]
for trial in range(300):
    n=rng.integers(2,9); A=rng.normal(size=(3,3)); B=A@A.T; B/=np.linalg.norm(B,2)/rng.uniform(.2,1)
    mu=rng.uniform(.05,1); beta=rng.uniform(.05,1); i=rng.integers(0,3); gb=rng.normal(size=3)*.1
    z=rng.normal(size=(n,3))*mu*rng.choice([.01,.1,.3]); g0=gb-B@z.mean(0)
    g=z@B.T+g0; al=(g-gb)/mu; f=max(1,8*np.abs(al).max()*np.sqrt(3)/1.0)
    if f>1: z=z/f; g0=gb-B@z.mean(0); g=z@B.T+g0; al=(g-gb)/mu
    w=z[:,i]/beta+2*z@g0+np.einsum('ij,jk,ik->i',z,B,z); w-=w.mean()
    es2=np.abs(w).max()*rng.uniform(1,5)+1e-9           # eps s^2 >= |w|
    c=rng.normal(size=n)+1j*rng.normal(size=n)
    W=1/(1-al@al.T); G=np.exp(2j*np.pi*np.outer(v,w)/es2)       # (v, z)
    R0=(G.T*rho)@G.conj()*dv; R1=(G.T*drho)@G.conj()*dv
    x=rng.normal(size=(200,3))*rng.choice([1,10,100])/mu; ph=np.exp(2j*np.pi*x@z.T)*c
    Q=lambda K: np.einsum('xi,ij,xj->x',ph,K,ph.conj())
    U2=Q(W*R0).real
    dz=z[:,None,:]-z[None,:,:]; nn=np.eye(3)[i]+2*beta*gb
    lhs=Q(2j*np.pi*(dz@nn)*W*R0).real
    rhs=0
    for l in range(3):
        K=-beta*(al[:,None,l]+al[None,:,l])*W*R0; H=Q(K).real
        worst[1]=max(worst[1],(np.abs(H)/U2).max()); rhs=rhs+mu*Q(2j*np.pi*dz[:,:,l]*K).real
    H0=-(beta*es2)*Q(W*R1).real                       # s^2 H_0 with eps<=1
    worst[2]=max(worst[2],(np.abs(H0)/(es2*U2)).max()); rhs=rhs+H0
    worst[0]=max(worst[0],np.abs(lhs-rhs).max()/(np.abs(lhs).max()+1e-12))
print('(5.5): rel. error of the identity %.1e; sup|H_l|/|U|^2=%.3f (<=2); sup|H_0|/|U|^2=%.3f (<=5)'%tuple(worst))
