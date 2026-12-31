# Illustration of Lemma 4.3 / second derivation for psi(z) = z + z^2 (double precision, NOT a proof)
# psi(e^{it}) = 2 cos(t/2) e^{3it/2}; outer boundary: |t| <= 2pi/3 (star-shaped curve rho(th)=2cos(th/3), |th|<=pi), reentrant corner at -1
import numpy as np
np.set_printoptions(precision=3, linewidth=160, suppress=True)
psi=lambda z: z+z*z
# ---- boundary of L, sample points clustered at the corner -1 (th=+-pi)
def bd(th): return 2*np.cos(th/3)*np.exp(1j*th)
s=np.linspace(-1,1,12001)[1:-1]
th=np.pi*np.tanh(14*np.arctanh(s)/np.pi*0.35)         # clustering at +-pi
th=np.unique(np.concatenate([th,np.linspace(-np.pi,np.pi,6001)]))
Zb=bd(th)
# ---- polynomial approximation: Re g_n = -log|z| on dL, Vandermonde with Arnoldi
def arnoldi_fit(n,Z,rhs):
    m=len(Z); Q=np.zeros((m,n+1),complex); H=np.zeros((n+1,n),complex); Q[:,0]=1
    for k in range(n):
        v=Z*Q[:,k]
        for _ in range(2):
            c=Q[:,:k+1].conj().T@v/m; v=v-Q[:,:k+1]@c; H[:k+1,k]+=c
        H[k+1,k]=np.linalg.norm(v)/np.sqrt(m); Q[:,k+1]=v/H[k+1,k]
    A=np.hstack([Q.real,-Q.imag[:,1:]])
    c,*_=np.linalg.lstsq(A,rhs,rcond=None)
    return H, c[:n+1]+1j*np.concatenate([[0],c[n+1:]])
def arnoldi_eval(H,c,z):
    sh=z.shape; z=z.ravel(); n=H.shape[1]; W=np.zeros((len(z),n+1),complex); W[:,0]=1
    for k in range(n):
        W[:,k+1]=(z*W[:,k]-W[:,:k+1]@H[:k+1,k])/H[k+1,k]
    return (W@c).reshape(sh)
def make_p(n):
    H,c=arnoldi_fit(n,Zb,-np.log(abs(Zb)))
    raw=lambda z: z*np.exp(arnoldi_eval(H,c,z)-1j*np.imag(arnoldi_eval(H,c,np.zeros(1,complex))[0]))
    M=abs(raw(Zb)).max()
    return (lambda z: raw(z)/M), M
def vk(k,l): l=abs(l); return 1.0 if l<=k else (2-l/k if l<=2*k else 0.0)
# ---- quadrature on T: graded near zeta0 through kappa_w: int G P_w dm = mean of G(kappa_w(e^{is}))
def nodes(w,N=2**15):
    e=np.exp(2j*np.pi*(np.arange(N)+.5)/N); return (e+w)/(1+np.conj(w)*e)
def test(p,zeta0,r,k,q):
    w=r*zeta0; Z=nodes(w); F=p(psi(Z)); a=p(psi(np.array([w])))[0]
    eta=(F-a)/(1-np.conj(a)*F)
    Q=q(Z); c0=q(np.array([zeta0]))[0]
    M=np.array([[vk(k,l)*np.mean(Q*eta**i*np.conj(eta)**l) for i in range(k+1)] for l in range(2*k+1)])
    D=M.copy()
    for i in range(k+1): D[i,i]-=c0
    # norm of b: sup_u int |V(u,eta)| P_w dm
    us=np.exp(2j*np.pi*np.arange(48)/48); nb=0
    for u in us:
        S=1.0+0j
        for l in range(1,2*k+1): S=S+vk(k,l)*(u**l*np.conj(eta)**l+np.conj(u)**l*eta**l)
        nb=max(nb,np.mean(abs(S)))
    # sup over coefficient-unimodular test polynomials of ||b(q g(phi)) - c0 g||/||g||, random
    rng=np.random.default_rng(1); G=0; uu=np.exp(2j*np.pi*np.arange(512)/512)
    VV=uu[:,None]**np.arange(2*k+1)
    for _ in range(300):
        g=rng.normal(size=k+1)+1j*rng.normal(size=k+1)
        G=max(G,abs(VV@(D@g)).max()/abs(VV[:,:k+1]@g).max())
    return abs(D).max(),G,nb,np.mean((1-abs(eta)**2))
q=lambda z: 1+z/2
if __name__=="__main__":
    t=np.linspace(-np.pi,np.pi,7201)
    print("n = degree of g_n; p_n = z exp(g_n)/max_L|z exp(g_n)|, |p_n|<=1 on L")
    P={}
    for n in (20,60,200,400):
        p,M=make_p(n); P[n]=p
        A=abs(p(psi(np.exp(1j*t)))); E=abs(t)<2*np.pi/3-1e-9
        print(f"n={n:4d} max|z exp g_n|={M:.5f}  min_E|p(psi)|={A[E].min():.4f}  max over |t|>2pi/3+0.2: {A[abs(t)>2*np.pi/3+.2].max():.4f}  max_T={A.max():.6f}")
    for k in (3,8):
        print(f"--- k={k}, q=1+z/2")
        for z0,name in ((1+0j,"zeta0=1 in E"),(np.exp(1.5j),"zeta0=e^{1.5i} in E"),(-1+0j,"zeta0=-1 not in E"),(np.exp(2.5j),"zeta0=e^{2.5i} not in E")):
            for r in (.9,.99,.999):
                for n in (60,400):
                    d,G,nb,om=test(P[n],z0,r,k,q)
                    print(f"{name:24s} r={r:<6} n={n:4d}: max entry dev={d:.4f}  sampled ||b(q g(phi))-c0 g||/||g||={G:.4f}  ||b||~{nb:.4f}  int(1-|eta|^2)P_w={om:.4f}")
