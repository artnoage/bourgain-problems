# Own test of (B3), (B4), (39.3), the product formula of 40.5 and (40.17):
# matrix of L_u = -i d/dx - Pi(u .) on the Hardy space, u a random real trigonometric polynomial.
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(7)
def test(deg,amp,M):
    a=amp*(rng.normal(size=deg)+1j*rng.normal(size=deg))/np.arange(1,deg+1)
    uh=lambda n: a[n-1] if 1<=n<=deg else (np.conj(a[-n-1]) if -deg<=n<=-1 else 0)
    L=np.diag(np.arange(M).astype(complex))
    for i in range(M):
        for j in range(max(0,i-deg),min(M,i+deg+1)): L[i,j]-=uh(i-j)
    lam,V=eigh(L)
    K=M-6*deg                       # eigenvalues far from the cut are exact
    lam=lam[:K]
    gam=np.diff(lam)-1              # gamma_n = lambda_n-lambda_{n-1}-1, n=1..
    n=np.arange(1,len(gam)+1)
    S=np.cumsum(gam[::-1])[::-1]
    e0=max(abs(lam[k]-(k-(S[k] if k<len(S) else 0))) for k in range(len(lam)))
    u2=2*sum(abs(a)**2)
    e1=abs(u2-2*sum(n*gam))/u2
    # Hamiltonian: 1/2 <|D|u,u> - 1/3 <u^3>
    N=8*deg; x=2*np.pi*np.arange(N)/N
    u=sum(2*np.real(a[k-1]*np.exp(1j*k*x)) for k in range(1,deg+1))
    Hbo=sum(np.arange(1,deg+1)*abs(a)**2)-np.mean(u**3)/3
    e2=abs(Hbo-(sum(n**2*gam)-sum(S**2)))/abs(Hbo)
    # product formula
    one=np.zeros(M,complex); one[0]=1
    e3=0
    for eta in (0.01,-0.013,0.02):
        lhs=np.linalg.solve(np.eye(M)+eta*L,one)[0].real
        rhs=1/(1+eta*lam[0])*np.prod(1-eta*gam/(1+eta*lam[1:]))
        e3=max(e3,abs(lhs-rhs))
    # E_k
    v=one.copy(); E=[1.0]
    for k in range(4):
        v=L@v; E.append(v[0].real)
    e4=[abs(E[1]),abs(E[2]-u2/2),abs(E[3]-Hbo)]
    lhs=E[4]-E[2]**2/2; rhs=sum(n**3*gam)-3*sum((n-.5)*S**2)+sum(S**3)
    print(f"deg {deg} amp {amp}: gamma={np.round(gam[:5],4)}  err: (39.3) {e0:.1e} (B4) {e1:.1e} (B3) {e2:.1e} product {e3:.1e} E1,E2,E3 {max(e4):.1e} (40.17) {abs(lhs-rhs)/abs(rhs):.1e}")
for deg,amp in ((1,.4),(2,.7),(3,1.0),(4,1.5),(5,2.0)): test(deg,amp,260)
