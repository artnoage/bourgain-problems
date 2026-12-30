"""Monte Carlo / quadrature checks for (A.4), Step 1 of A.3 at distance exactly 4, the bound of e(E), and exponents near the edge and for large |E|."""
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(3)

def exponents(W,E,draw,n=20000,burn=200):
    J=np.zeros((W,W))
    for i in range(W): J[i,(i+1)%W]=1; J[(i+1)%W,i]=1
    Q=np.linalg.qr(rng.normal(size=(2*W,W)))[0]
    s=np.zeros(W)
    for k in range(n+burn):
        V=draw(W)
        top=(E-V)[:,None]*Q[:W]-J@Q[:W]-Q[W:]
        Q,R=np.linalg.qr(np.vstack([top,Q[:W]]))
        if k>=burn: s+=np.log(np.abs(np.diag(R)))
    return s/n

# --- (A.4)
D0=1.0
C9=2*np.sqrt(8*D0)
worst=0
for t in range(200):
    n=6
    A=np.triu((rng.random((n,n))<0.5).astype(float),1); A=A+A.T
    base=rng.random(n)*rng.choice([1,5]); E=rng.normal()*3
    M=20000
    x,y=0,1
    vals=np.zeros(M)
    # condition on the others: two-site compression
    B=A+np.diag(base-E)
    S=[0,1];R=[2,3,4,5]
    m=-(B[np.ix_(S,R)]@np.linalg.solve(B[np.ix_(R,R)],B[np.ix_(R,S)]))+A[np.ix_(S,S)]
    c=rng.normal()*2
    vx=rng.random(M)+c; vy=rng.random(M)+c-0.5   # uniform laws of length 1: densities <= 1
    a=vx-E+m[0,0]; b=vy-E+m[1,1]; o=m[0,1]
    g=np.abs(o/(a*b-o*o))
    worst=max(worst,np.mean(np.sqrt(g)))
print("(A.4): max of the conditional 1/2-moments %.3f <= C_9 = %.3f"%(worst,C9))

# --- Step 1 of A.3 at distance exactly 4: rho uniform on [4,5], E_*=0
zeta=4*np.log(5/4)
print("zeta(E_*) = %.4f"%zeta)
def box(l,keep=1.0):
    P=[(i,j) for i in range(-l,l+1) for j in range(-l,l+1) if (i,j)==(0,0) or max(abs(i),abs(j))==l or rng.random()<keep]
    ix={p:k for k,p in enumerate(P)}
    A=np.zeros((len(P),len(P)))
    for (i,j),k in ix.items():
        for q in ((i+1,j),(i,j+1)):
            if q in ix: A[k,ix[q]]=A[ix[q],k]=1
    return P,ix,A
for l in (1,2,3,5,8):
    for keep in (1.0,0.85):
        P,ix,A=box(l,keep)
        M=2000 if l<5 else 300
        acc=np.zeros(len(P))
        for t in range(M):
            v=4+rng.random(len(P))
            acc+=np.abs(np.linalg.solve(A+np.diag(v),np.eye(len(P))[:,ix[(0,0)]]))
        acc/=M
        mx=max(acc[ix[p]] for p in P if max(map(abs,p))==l)
        ser=0.25*sum(2*m*zeta**m for m in range(l+1,4000))
        kap=(l+1)*zeta**(l+1)/(1-zeta)**2
        print("l=%d keep=%.2f: max_u E|G_B(0,u)| = %.3e <= series %.3e <= kappa_l %.3e"%(l,keep,mx,ser,kap))

# --- bound of e(E) in A.4 (Cauchy density: unbounded support, moments of order beta<1 only)
rho=lambda v:1/(np.pi*(1+v*v))
D=1/np.pi
def e(E):
    f=lambda t: (rho(E+t*t)+rho(E-t*t))*2          # v=E+-t^2, |v-E|^{-1/2}dv = 2dt
    return quad(f,0,1,limit=500)[0]+sum(quad(f,2.0**k,2.0**(k+1),limit=500)[0] for k in range(0,20))
for E in (0,10,100,1000,10000):
    best=1e9
    for R in np.logspace(-1,8,60):
        for eta in np.logspace(-12,0,40):
            if eta<R:
                p=(np.arctan(E+R)-np.arctan(E-R))/np.pi
                best=min(best,4*D*eta**.5+eta**-.5*p+R**-.5)
    print("Cauchy density, E=%g: e(E)=%.4g, best value of the bound in A.4: %.4g, q(E)=%.3g"%(E,e(E),best,48*2*np.sqrt(8*D)*e(E)))

# --- exponents: edge, both sides of the distance 4, rho uniform on [4,5], E_*=0
print("rho uniform on [4,5]: gamma_W(E) (E=-0.5: dist 4.5; 0: dist 4; 0.5,1: dist < 4)")
for W in (3,6,12,18):
    print("W=%2d "%W," ".join("E=%4.1f: %.4f;"%(E,exponents(W,E,lambda w:4+rng.random(w),n=6000)[-1]) for E in (-0.5,0,0.25,0.5,1.0)))
print("log(1/zeta(0)) = %.4f"%np.log(1/zeta))
# --- large energies, rho uniform on [0,1] : gamma_W(E) ~ log|E|
print("rho uniform on [0,1], large |E|: gamma_W(E) and log(1/q(E))")
for E in (10.,100.,1e4,1e6):
    q=48*2*np.sqrt(8)*quad(lambda v:abs(v-E)**-.5,0,1)[0]
    print("E=%g"%E," ".join("W=%d: %.3f;"%(W,exponents(W,E,lambda w:rng.random(w),n=500)[-1]) for W in (3,8))," log(1/q)=%.3f"%np.log(1/q))
