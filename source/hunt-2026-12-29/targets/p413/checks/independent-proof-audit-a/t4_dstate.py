# D-state with eps=0, tau=-1, (s0,c0)=(1,0), s'=0: slopes and gaps of eigenvalues inside a cluster are not flat;
# compare log|R_0[p]| on a small interval with genuine double resonance, and the splitting (3.4) with pieces (Lemma 3.3)
import numpy as np
om=(np.sqrt(5)-1)/2; lam=200.
v=lambda x:np.cos(2*np.pi*x); dv=lambda x:-2*np.pi*np.sin(2*np.pi*x)
def H(J,x): 
    n=len(J); return np.diag(lam*v(x+np.array(J)*om))+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
def eig(J,x): 
    w,U=np.linalg.eigh(H(J,x)); d=lam*dv(x+np.array(J)*om); return w,(U**2*d[:,None]).sum(0)
J=list(range(-12,13))
# double resonance: v(x)=v(x+q om) -> 2x+q om in Z ; q=5
q=5; x0=((-q*om)%1.0)/2
w,_=eig(J,x0); i=np.argsort(abs(w-lam*v(x0)))[:2]; print('resonant pair at x0:',w[i],' splitting',abs(w[i[0]]-w[i[1]]))
zeta=lam*v(x0)
def R0(J,x,rho,cp,ep):
    w,d=eig(J,x); k=[a for a in range(len(w)) if abs(w[a]-zeta)<rho]
    val=1.0
    for a in k:
        val*=(-cp*d[a]-lam*ep)
        for b in k:
            if a!=b: val*=(w[a]-w[b])
    return val,len(k)
rho=8.0
for (cp,ep) in [(1,0),(0.5,0.5*0.7),(0.0,1.0)]:
    xs=x0+np.linspace(-2e-3,2e-3,2001); vals=np.array([R0(J,x,rho,cp,ep) for x in xs])
    lg=np.log(np.abs(vals[:,0])+1e-300)
    print('c\',e\'=',(cp,ep),'cluster size',set(vals[:,1].astype(int)),' max log|R|=%.2f'%lg.max(),' fraction with log|R|<= max-5: %.4f, max-10: %.4f, max-15: %.4f'%tuple(np.mean(lg<=lg.max()-t) for t in (5,10,15)))
# splitting into two pieces around 0 and q
J1=list(range(-2,3)); J2=list(range(q-2,q+3))
for x in (x0,x0+1e-4,x0+1e-3):
    w,_=eig(J,x); k=np.sort(w[abs(w-zeta)<rho]); w1,_=eig(J1,x); w2,_=eig(J2,x); k2=np.sort(np.concatenate([w1[abs(w1-zeta)<rho],w2[abs(w2-zeta)<rho]]))
    print('x-x0=%.0e'%(x-x0),' cluster of J',k,' pieces',k2,' diff',np.max(abs(k-k2)))
