# Smallest Lyapunov exponent (per unit of n1+n2, divided by 2 => per site of the diagonal) of the strip |n1-n2|<=W
# by the recursive Green's function method; layers c=n1+n2. Compare with Remark (3) (W=1): L=max(0,log|mu|) for energies in the spectrum.
import numpy as np, sys
om=(np.sqrt(5)-1)/2
def lyap(E,lam,f,W,phi,th1,ncell=6000,eps=1e-12):
    # layer c: j=n1-n2 with j=c mod 2
    J=[np.array([j for j in range(-W,W+1) if (j-c)%2==0]) for c in (0,1)]
    def V(c):
        j=J[c%2]; n1=(c+j)//2; n2=(c-j)//2
        return lam*np.cos(2*np.pi*(th1+n1*om))+lam*np.cos(2*np.pi*(th1+phi+n2*om))+np.array([f.get(int(x),0.) for x in j])
    B=[None,None]
    for c in (0,1):  # B[c]: layer c+1 -> c
        a=J[c]; b=J[(c+1)%2]
        B[c]=(np.abs(a[:,None]-b[None,:])==1).astype(float)
    z=E+1j*eps
    G=np.linalg.inv(np.diag(z-V(0)).astype(complex)); P=np.eye(len(J[0]),dtype=complex); lg=0.; 
    P=G.copy(); n=np.linalg.norm(P); P/=n; lg=np.log(n); lg0=0; burn=400
    for c in range(1,2*ncell):
        b=B[(c-1)%2]                      # layer c -> c-1
        G=np.linalg.inv(np.diag(z-V(c)).astype(complex)-b.T@G@b)
        P=P@b@G; n=np.linalg.norm(P); P/=n; lg+=np.log(n)
        if c==burn: lg0=lg
    return -(lg-lg0)/(ncell-burn/2)       # per step n->n+1 along the diagonal
if __name__=="__main__":
    lam=20.; th1=0.1234
    for u in (14.,50.):
        thr=2*u/(lam**2*np.sin(np.pi*om)**2)
        print('u=%g, predicted threshold |E-u|=%.4f (W=1)'%(u,thr))
        ds=[-0.4,-0.2,-0.15,-0.12,-0.1,-0.09,-0.08,-0.07,-0.06,-0.04,-0.02,-0.01] if u==14 else [0.01,0.02,0.04,0.08,0.12,0.2,0.25,0.28,0.3,0.35,0.4]
        for d in ds:
            E=u+d; mu=(E-u)*lam**2*np.sin(np.pi*om)**2/(2*E)
            print('  E-u=%7.3f  |mu|=%.3f log|mu|=%7.3f '%(d,abs(mu),np.log(abs(mu))),' '.join('W=%d: %.4f'%(W,lyap(E,lam,{0:u},W,.5,th1)) for W in (1,3,5)))
