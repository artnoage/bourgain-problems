# Lemma 4.4 (a) / Section 5: number of phases x in [0,1) for which e is a local eigenvalue with maximum of |psi| at the site 0, and signs of the velocities.
# v = 2 lam cos 2 pi x + 2 beta sin 4 pi x.  Second potential: acceleration 2 in the middle of the spectrum (v = 2 lam (cos 2 pi x + c cos 4 pi x)).
import numpy as np
om=2**(1/3)-1
def states(v,x,r):
    n=np.arange(-r,r+1); H=np.diag(v(x+n*om))+np.diag(np.ones(2*r),1)+np.diag(np.ones(2*r),-1)
    w,U=np.linalg.eigh(H); A=np.abs(U); k=np.where(np.argmax(A,axis=0)==r)[0]
    return [(w[j],(U[:,j]**2)@dv(x+n*om)) for j in k]
def count(v,ngrid,r,energies):
    E=[];S=[]
    for i in range(ngrid):
        for (e,a) in states(v,(i+0.5)/ngrid,r): E.append(e); S.append(a)
    E=np.array(E);S=np.array(S)
    # each point stands for an x-interval of length 1/ngrid; at energy e a branch with slope a is hit iff |E-e| <= |a|/(2 ngrid)
    out=[]
    for e in energies:
        hit=np.abs(E-e)<=np.abs(S)/(2*ngrid)*1.0000001
        out.append((int(np.sum(hit&(S>0))),int(np.sum(hit&(S<0)))))
    return out
rng=np.random.default_rng(5)
for name,v,dv,es in [
 ('lam=3,beta=.3 (acceleration 1)',lambda x:6*np.cos(2*np.pi*x)+.6*np.sin(4*np.pi*x),lambda x:-12*np.pi*np.sin(2*np.pi*x)+2.4*np.pi*np.cos(4*np.pi*x),None),
 ('v=12(cos 2pi x+cos 4pi x), e in [-12,-1] (two maxima, two minima)',lambda x:12*(np.cos(2*np.pi*x)+np.cos(4*np.pi*x)),lambda x:12*(-2*np.pi*np.sin(2*np.pi*x)-4*np.pi*np.sin(4*np.pi*x)),(-12,-1))]:
    r=9; ng=40000
    # energies: local eigenvalues at random phases (so they are in the spectrum up to a small error)
    en=[]
    while len(en)<400:
        x=rng.random(); st=states(v,x,r)
        for (e,a) in st:
            if es is None or es[0]<e<es[1]: en.append(e)
    c=count(v,ng,r,en[:400])
    from collections import Counter
    print(name,'-> (number with positive velocity, number with negative velocity): frequency',Counter(c).most_common(8))
