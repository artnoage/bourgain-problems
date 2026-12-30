"""Prop. 2.1: numerical look at (2.5) and at the lower bound (2.3).
d N is approximated by the periodic approximant p/q=377/610 (Aubry-Mathieu, averaged over phases)."""
import numpy as np
from numpy.linalg import svd
p,q=377,610
def spec(lam,nph=4):
    out=[]
    for j in range(nph):
        th=(j+.5)/nph/q
        d=2*lam*np.cos(2*np.pi*(th+np.arange(q)*p/q))
        H=np.diag(d)+np.diag(np.ones(q-1),1)+np.diag(np.ones(q-1),-1)
        ph=np.exp(1j*np.pi*(2*j+1)/nph)
        H=H.astype(complex); H[0,-1]+=ph; H[-1,0]+=np.conj(ph)
        out.append(np.linalg.eigvalsh(H))
    s=np.sort(np.concatenate(out))
    s=np.sort(np.concatenate([s,-s]))   # exact symmetry
    return s
rng=np.random.default_rng(3)
for lam in (1.2,2.0,5.0):
    s=spec(lam)
    w=lambda z: np.mean(np.log(np.asarray(z)[...,None]-s),axis=-1)
    dw=lambda z: np.mean(1/(np.asarray(z)[...,None]-s),axis=-1)
    N=lambda x: np.searchsorted(s,x)/len(s)
    # check w(-conj z)=conj(w(z))+i pi
    z=rng.uniform(-5,5,50)+1j*rng.uniform(.5,2,50)
    print("lam",lam,"symmetry defect of w: %.1e"%abs(w(-np.conj(z))-np.conj(w(z))-1j*np.pi).max())
    # identity (2.5) for random parameters
    err=0
    for _ in range(200):
        E=rng.uniform(-.3,.3); mu=rng.uniform(-1,1); be=rng.uniform(-3,3); n1=rng.random(); n2=1-n1; sg=rng.choice([-1,1])
        z=rng.uniform(-5,5)+1j*rng.uniform(1,2)
        w2=np.conj(w(E-np.conj(z)))
        v=w(z)-np.log(lam)-1j*np.pi*(1-n1); v2=w2-np.log(lam)+1j*np.pi*(1-n2)
        c=1j*np.pi*(n2-be-mu*n1); Q=sg*v2+sg*mu*v+c
        rhs=(w(z-E)-w(z))+(1+mu)*(w(z)-np.log(lam)-1j*np.pi*(1-n1+sg*n1))+sg*1j*np.pi*(1-be)
        err=max(err,abs(sg*Q-rhs))
    print("   identity (2.5): max error %.1e"%err)
    # uniform real-linear independence of -w', w-log lam-i pi kappa, i pi on the disc D(x0+iY,1/8)
    r=np.linspace(0,1/8,5)[1:]; ang=2*np.pi*np.arange(12)/12
    disc=np.concatenate([[0],(r[:,None]*np.exp(1j*ang)[None,:]).ravel()])
    best=9; arg=None
    for x0 in np.linspace(-2-2*lam,2+2*lam,41):
        for Y in (1,1.25,1.5,1.75,2):
            zz=x0+1j*Y+disc; W=w(zz); D=dw(zz)
            for ka in np.linspace(-1,1,9):
                for E in (0.0,):
                    A=np.stack([-D,W-np.log(lam)-1j*np.pi*ka,1j*np.pi*np.ones_like(zz)],1)
                    M=np.concatenate([A.real,A.imag],0)/np.sqrt(len(zz))
                    sm=svd(M,compute_uv=False)[-1]
                    if sm<best: best=sm; arg=(x0,Y,ka)
    print("   min smallest singular value (E=0): %.3e at"%best,arg)
    # direct check of sup|Q| >= c max(|E|,|1+mu|,|1-beta|)
    m=9; 
    for _ in range(4000):
        sc=10.0**rng.uniform(-6,0,3); E=sc[0]*rng.choice([-1,1])*.3; a=sc[1]; b=sc[2]*rng.choice([-1,1])
        x0=rng.uniform(-2-2*lam,2+2*lam); Y=rng.uniform(1,2); ka=rng.uniform(-1,1); sg=rng.choice([-1,1])
        zz=x0+1j*Y+disc[::3]
        # difference quotient computed stably
        diff=np.mean(np.log1p(-E/(zz[...,None]-s)),axis=-1)
        Q=diff+a*(w(zz)-np.log(lam)-1j*np.pi*ka)+sg*1j*np.pi*b
        m=min(m,abs(Q).max()/max(abs(E),abs(a),abs(b)))
    print("   min over 4000 random parameter sets of sup|Q|/max(|E|,|1+mu|,|1-beta|): %.3e"%m)
