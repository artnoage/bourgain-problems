# Illustration of Lemma 4.3 for psi(z)=z+z^2, part b: chi_n analytic near L ("lightning": poles in U clustered at the corner -1),
# |chi_n|<=1 on L.  Shows the ORDER of the choices: first r (Lebesgue/density point), then j=n. Double precision, NOT a proof.
import numpy as np
from num_lemma43 import bd, vk, nodes, psi, q
def basis_setup(npol,npoles):
    j=np.arange(1,npoles+1); sig=np.exp(-4*(np.sqrt(npoles)-np.sqrt(j)))*1.5
    return npol,-1-sig,sig
s=np.linspace(-1,1,4001)[1:-1]
d=np.exp(np.linspace(np.log(1e-13),np.log(np.pi),3000))
th=np.unique(np.concatenate([np.pi-d,-(np.pi-d),np.linspace(-3,3,1501)]))
Zb=bd(th)
def fit(npol,npoles):
    npol,poles,sig=basis_setup(npol,npoles)
    # Arnoldi for the polynomial part
    m=len(Zb); Q=np.zeros((m,npol+1),complex); H=np.zeros((npol+1,npol),complex); Q[:,0]=1
    for k in range(npol):
        v=Zb*Q[:,k]
        for _ in range(2):
            c=Q[:,:k+1].conj().T@v/m; v=v-Q[:,:k+1]@c; H[:k+1,k]+=c
        H[k+1,k]=np.linalg.norm(v)/np.sqrt(m); Q[:,k+1]=v/H[k+1,k]
    R=sig/(Zb[:,None]-poles) if npoles else np.zeros((m,0))
    B=np.hstack([Q,R]); A=np.hstack([B.real,-B.imag[:,1:]])
    c,*_=np.linalg.lstsq(A,-np.log(abs(Zb)),rcond=1e-14)
    K=B.shape[1]; c=c[:K]+1j*np.concatenate([[0],c[K:]])
    def g(z):
        sh=np.shape(z); z=np.ravel(z).astype(complex); W=np.zeros((len(z),npol+1),complex); W[:,0]=1
        for k in range(npol): W[:,k+1]=(z*W[:,k]-W[:,:k+1]@H[:k+1,k])/H[k+1,k]
        B=np.hstack([W,sig/(z[:,None]-poles) if npoles else np.zeros((len(z),0))])
        return (B@c).reshape(sh)
    g0=g(np.zeros(1))[0].imag
    M=abs(Zb*np.exp(g(Zb))).max()
    return (lambda z: z*np.exp(g(z)-1j*g0)/M), M
def test(p,zeta0,r,k):
    w=r*zeta0; Z=nodes(w,2**14); F=p(psi(Z)); a=p(psi(np.array([w])))[0]
    eta=(F-a)/(1-np.conj(a)*F); Q=q(Z); c0=q(np.array([zeta0]))[0]
    M=np.array([[vk(k,l)*np.mean(Q*eta**i*np.conj(eta)**l) for i in range(k+1)] for l in range(2*k+1)])
    for i in range(k+1): M[i,i]-=c0
    us=np.exp(2j*np.pi*np.arange(48)/48); nb=0
    for u in us:
        S=1.0+0j
        for l in range(1,2*k+1): S=S+vk(k,l)*(u**l*np.conj(eta)**l+np.conj(u)**l*eta**l)
        nb=max(nb,np.mean(abs(S)))
    rng=np.random.default_rng(1); G=0; uu=np.exp(2j*np.pi*np.arange(512)/512); VV=uu[:,None]**np.arange(2*k+1)
    for _ in range(300):
        g=rng.normal(size=k+1)+1j*rng.normal(size=k+1); G=max(G,abs(VV@(M@g)).max()/abs(VV[:,:k+1]@g).max())
    arg=np.angle(Z); E=abs(arg)<2*np.pi/3
    return abs(M).max(),G,nb,np.mean((1-abs(eta)**2)*E),np.mean(~E),abs(a)
t=np.linspace(-np.pi,np.pi,20001); E=abs(t)<2*np.pi/3
fits=[(6,0),(20,6),(30,20),(40,60)]
P=[]
for f in fits:
    p,M=fit(*f); P.append(p); A=abs(p(psi(np.exp(1j*t))))
    print(f"degree {f[0]}, {f[1]} poles: M-1={M-1:.2e}, max_E(1-|chi_n(psi)|)={1-A[E].min():.2e}, max_T|chi_n(psi)|={A.max():.8f}, |.| at t=2.5: {abs(p(psi(np.exp(2.5j)))):.4f}, at t=pi: {abs(p(psi(np.array([-1+0j]))))[0]:.1e}")
for k in (3,8):
    print(f"--- k={k}, q(z)=1+z/2; columns: max entry of b(q eta^i)-c0 z^i; sampled operator norm; ||b||; int_E(1-|eta|^2)P_w; harmonic measure of T\\E from w; |F(w)|")
    for z0,name in ((1+0j,"1 (in E)"),(np.exp(1.5j),"e^{1.5i} (in E)"),(np.exp(2.0j),"e^{2i} (in E)"),(np.exp(2.5j),"e^{2.5i} (not in E)"),(-1+0j,"-1 (not in E)")):
        for r in (.9,.99,.999,.9999):
            for n in ((1,2,3) if z0==1 else (3,)):
                a=test(P[n],z0,r,k)
                print(f"zeta0={name:20s} r={r:<7} fit {fits[n]}: "+" ".join(f"{x:.5f}" for x in a))
