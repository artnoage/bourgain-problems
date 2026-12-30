# Proposition 9 with an arbitrary (random) potential to the left of the block: Monte Carlo in E.
# Also Proposition 10 bookkeeping for concatenated blocks and the band measure of a periodic pattern.
import numpy as np
rng = np.random.default_rng(11)
NS = 400000
k1, k2 = np.pi/4, 3*np.pi/4
def Phi(v, n=20000):
    ph = (np.arange(n)+0.5)*2*np.pi/n
    return np.mean(1/np.sqrt(1-v*np.sin(2*ph)+v*v*np.sin(ph)**2))
def run(lam, K, m, x, left):
    ks = rng.uniform(k1, k2, NS); E = 2*np.cos(ks); w = 2*np.sin(ks)   # dE = w dk
    if left == 'random': VL = lam*rng.choice([-1,0,1], size=x)
    elif left == 'zero': VL = np.zeros(x)
    else: VL = np.full(x, 10.0)
    p0 = np.zeros(NS); p1 = np.ones(NS)
    for n in range(x):
        p0, p1 = p1, (E-VL[n])*p1-p0
        s = np.sqrt(p0*p0+p1*p1); p0/=s; p1/=s
    # block, free propagation by rotation in the zeta coordinate
    z = p1-np.exp(-1j*ks)*p0; prev=0
    R0 = np.sqrt(p0*p0+p1*p1)
    for i in range(1,m+1):
        g=K**i-prev; prev=K**i
        xi=np.exp(1j*((g*ks)%(2*np.pi)))*z
        val=lam*rng.choice([-1,1])
        z=xi-val/np.sin(ks)*xi.imag
    psi=z.imag/np.sin(ks); psi1=(z+np.exp(-1j*ks)*psi).real
    R1=np.sqrt(psi**2+psi1**2)
    return R1/R0, w*(k2-k1)/NS
for lam in (1.0, 4.0):
    q0=max(Phi(v) for v in np.linspace(lam, lam/np.sin(k1), 10))
    print("lambda",lam,"q0",q0)
    for left in ('zero','random','const'):
        for m in (2,4,6,8):
            r,w=run(lam,16,m,300,left)
            L=np.log(r)
            print("  left=%-7s m=%d mean log R ratio/m = %.4f ; int (R(x)/R(b)) dE=%.4f; int (R(x)/R(b))^2 dE = %.3f (<= 2pi); measure{R(b)<R(x)} = %.4f"%(left,m,np.sum(L*w)/np.sum(w)/m,np.sum(w/r),np.sum(w/r**2),np.sum(w[r<1])))
# band measure
print("periodic pattern, measure of the spectrum in I (length %.3f):"%(2*np.cos(k1)-2*np.cos(k2)))
for lam in (1.0,4.0):
    for m in (1,2,3,4,5,6):
        ks=rng.uniform(k1,k2,NS); w=2*np.sin(ks)*(k2-k1)/NS
        z=np.stack([np.ones(NS,dtype=complex),1j*np.ones(NS)]); prev=0; K=16
        for i in range(1,m+1):
            g=K**i-prev; prev=K**i
            xi=np.exp(1j*((g*ks)%(2*np.pi)))*z
            z=xi-lam*rng.choice([-1,1])/np.sin(ks)*xi.imag
        tr=z[0].real+z[1].imag
        print("  lambda=%.1f m=%d band measure %.4f"%(lam,m,np.sum(w[np.abs(tr)<=2])))
