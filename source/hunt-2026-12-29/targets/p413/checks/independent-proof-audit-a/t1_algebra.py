# exact-identity checks for Sections 1, 3 (numerical, double precision)
import numpy as np
rng=np.random.default_rng(1)
def lap(n): 
    return np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
pots={
 'cos (I,II,even)':(lambda x:np.cos(2*np.pi*x), lambda x:-2*np.pi*np.sin(2*np.pi*x), {1:[(1,0.5),(-1,0.5)], -1:[(1,0.0),(-1,0.0)]}),
 'shifted cos':(lambda x:np.cos(2*np.pi*(x-0.13)), lambda x:-2*np.pi*np.sin(2*np.pi*(x-0.13)), {1:[(1,0.5),(-1,0.76)], -1:[(1,0.0),(-1,0.26)]}),
 'sin+sin2 (I only)':(lambda x:0.5*(np.sin(2*np.pi*x)+np.sin(4*np.pi*x)), lambda x:0.5*(2*np.pi*np.cos(2*np.pi*x)+4*np.pi*np.cos(4*np.pi*x)), {1:[(-1,0.0)], -1:[(1,0.0)]}),
 'cos+sin3 (II only)':(lambda x:0.5*(np.cos(2*np.pi*x)+np.sin(6*np.pi*x)), lambda x:0.5*(-2*np.pi*np.sin(2*np.pi*x)+6*np.pi*np.cos(6*np.pi*x)), {1:[(1,0.5)], -1:[(1,0.0)]}),
}
om=(np.sqrt(5)-1)/2; lam=40.
def h(v,J,x): 
    n=np.array(J); return lap(len(J))+np.diag(lam*v(x+n*om))
maxerr=0; err33=0; err30=0; err34=0
for name,(v,dv,sym) in pots.items():
    for tau in (1,-1):
        for (s0,c0) in sym[tau]:
            xs=rng.uniform(-1,2,200)
            assert np.max(abs(v(xs)+tau*v(s0*xs+c0)))<1e-12,(name,tau,s0)
            for trial in range(40):
                eps=10.**(-rng.uniform(1,4)); sp,cp,ep=rng.uniform(-1,1,3)
                s=s0+eps*sp; c=c0+eps*cp; x=rng.uniform(-1,2)
                Tx=s0*(s*x+c-c0)
                assert abs(Tx-(x+eps*s0*(sp*x+cp)))<1e-12
                a=rng.integers(-20,0); L=rng.integers(5,25); J=list(range(a,a+L)); sJ=sorted([s0*j for j in J])
                e1=np.linalg.eigvalsh(h(v,J,s*x+c)); e2=np.sort(-tau*np.linalg.eigvalsh(h(v,sJ,Tx)))
                maxerr=max(maxerr,np.max(abs(e1-e2)))
                # (3.3): cluster = a random subset? use the full spectrum of a short interval as p
                J2=list(range(a,a+4)); E=np.linalg.eigvalsh(h(v,J2,x)); ET=np.linalg.eigvalsh(h(v,J2,Tx)); nu=4
                pT=lambda z:np.prod(z-lam*eps*ep-ET); K=np.array([ (pT(z))/eps for z in E])   # p(x;E_a)=0
                lhs=np.prod(K); rhs=eps**(-nu)*np.prod([[Ea-Eb-lam*eps*ep for Eb in ET] for Ea in E])
                err33=max(err33,abs(lhs-rhs)/abs(rhs))
                # limit eps->0 : K(x;E_a)= [-s0(s'x+c')E_a' - lam e'] prod_{a'!=a}(E_a-E_a')
                eps2=1e-6; Tx2=x+eps2*s0*(sp*x+cp)
                w,U=np.linalg.eigh(h(v,J2,x)); dE=np.array([U[:,i]@(lam*dv(x+np.array(J2)*om)*U[:,i]) for i in range(4)])
                R0=np.prod(-s0*(sp*x+cp)*dE-lam*ep)*np.prod([w[i]-w[j] for i in range(4) for j in range(4) if i!=j])
                w2=np.linalg.eigvalsh(h(v,J2,Tx2)); Re=np.prod([(w[i]-w2[i]-lam*eps2*ep)/eps2 for i in range(4)])*np.prod([w[i]-w2[j]-lam*eps2*ep for i in range(4) for j in range(4) if i!=j])
                err30=max(err30,abs(R0-Re)/abs(R0))
                # (3.4) split
                A=[0,2];Bb=[1,3]
                f=lambda I1,I2:np.prod([[E[i]-ET[j]-lam*eps*ep for j in I2] for i in I1])
                R=lambda I:eps**(-len(I))*f(I,I)
                err34=max(err34,abs(R([0,1,2,3])-R(A)*R(Bb)*f(A,Bb)*f(Bb,A))/abs(R([0,1,2,3])))
print('unitary equivalence (3.2): max eigenvalue error',maxerr)
print('(3.3) rel err',err33,' eps->0 limit rel err (finite difference)',err30,' (3.4) rel err',err34)
