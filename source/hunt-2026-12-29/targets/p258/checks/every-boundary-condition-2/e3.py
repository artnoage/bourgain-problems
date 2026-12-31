# (E3), the inequality of S2, and Lemma 3.4 at real energies, for the exactly computable shift-invariant measures of periodic potentials
# (sieve by p<=5: period 900; sieve by 2,3: period 36; random periodic words). 40-digit arithmetic is not needed: norms are renormalised.
import numpy as np
rng=np.random.default_rng(5)
def sieve(Q,ps):
    v=np.ones(Q)
    for p in ps: v[np.arange(0,Q,p*p)]=0
    return v
def ells(v,z,ns):
    # mean over all starting points of log||M_n||, n in ns (operator norm), z real or complex scalar
    Q=len(v); M=np.tile(np.eye(2,dtype=complex),(Q,1,1)); lg=np.zeros(Q); out={}
    idx=np.arange(Q)
    for n in range(1,max(ns)+1):
        t=z-v[(idx+n)%Q]
        a=t[:,None]*M[:,0,:]-M[:,1,:]
        M=np.stack([a,M[:,0,:]],axis=1)
        s=np.sqrt((abs(M)**2).sum(axis=(1,2)))
        if n%8==0 or n in ns:
            M=M/s[:,None,None]; lg=lg+np.log(s)
        if n in ns:
            out[n]=np.mean(lg+np.log(np.linalg.norm(M,2,axis=(1,2))))
    return out
def L(v,z):
    M=np.eye(2,dtype=complex);lg=0
    for x in v:
        M=np.array([[z-x,-1],[1,0]])@M; s=np.linalg.norm(M); M/=s; lg+=np.log(s)
    r=max(abs(np.linalg.eigvals(M)))
    return (lg+np.log(r))/len(v)
tests=[('period 36, lambda=1',1.0*sieve(36,(2,3))),('period 36, lambda=3',3.0*sieve(36,(2,3))),('period 900, lambda=0.5',0.5*sieve(900,(2,3,5))),
       ('zero potential',np.zeros(1)),('period 2, values 0,1.5',np.array([0,1.5])),('random period 17',rng.uniform(-2,2,17))]
for name,v in tests:
    ns=(1,2,3,5,8,16,64,256)
    worst=1e9;worst2=1e9;arg=None
    Es=np.concatenate([rng.uniform(-3,max(v)+3,30),[0,1,-1,2,-2,v[-1],v[-1]+2]])
    for E in Es:
        l0=ells(v,E,ns)
        for r in (1,0.3,0.1,1e-2,1e-3,1e-5,1e-8):
            Lz=L(v,E+1j*r); lz=None
            for n in ns:
                s=n*Lz-(l0[n]-5*np.log(2/r))
                if s<worst: worst=s;arg=(E,r,n)
            if r>=1e-3:
                lz=ells(v,E+1j*r,ns)
                for n in ns:
                    worst2=min(worst2,n*Lz+np.log(15*r**-4)-lz[n])
    print('%-26s (E3): min of n L(E+ir)-l_n(E)+5 log(2/r) = %.3f at (E,r,n)=(%.3f,%g,%d);   S2: min of n L(z)+log(15|Im z|^-4)-l_n(z) = %.3f'%(name,worst,*arg,worst2))
# Lemma 3.4 at real energies (band edges, inside bands, in gaps) for period 2 and period 36: k_nu from the Floquet eigenvalues
def dos_log(v,E,m=4000):
    Q=len(v); s=0
    th=(np.arange(m)+0.5)*np.pi/m
    if Q==1:
        ev=v[0]+2*np.cos(th); return np.mean(np.log(abs(E-ev)))
    tot=0
    for t in th[::max(1,m//400)]:
        H=np.zeros((Q,Q),complex)
        for i in range(Q): H[i,i]=v[i]
        for i in range(Q-1): H[i,i+1]+=1;H[i+1,i]+=1
        H[0,Q-1]+=np.exp(-1j*t);H[Q-1,0]+=np.exp(1j*t)
        tot+=np.mean(np.log(abs(E-np.linalg.eigvalsh(H))))
    return tot/len(th[::max(1,m//400)])
print('Lemma 3.4 (Thouless at real E):')
v=np.zeros(1)
for E in (0,1.3,2,-2,2.5): print('  V=0, E=%g: int log|E-x|dk = %.5f, L=%.5f'%(E,dos_log(v,E,400000),L(v,E)))
v=1.0*sieve(36,(2,3))
for E in (0,0.5,1,2,3,-2,2.7,-1.95): print('  period 36, E=%g: int log|E-x|dk = %.4f, L=%.4f'%(E,dos_log(v,E),L(v,E)))
