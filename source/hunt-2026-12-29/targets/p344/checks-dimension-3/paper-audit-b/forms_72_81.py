# Pointwise check of the differential inequalities in Lemma 7.2 and Lemma 8.1 on first order jets (floating point, illustration only).
# For caloric functions f=(f_1,..,f_n): (d_t-Delta)G(f) = - sum_m Hess G[d_m f, d_m f].  So only the first derivatives matter, and the
# approximate invariances are linear constraints on them.  We compute the smallest eigenvalue of the form (plus the allowed error terms)
# on the constraint space, for random values of the functions.
import numpy as np, sympy as sp
from scipy.linalg import null_space
rng=np.random.default_rng(1)
# ---------- Lemma 7.2 ----------
def lemma72(q,eta,mu1,C,trials=3000):
    q1=(q+2)/2
    a,b=sp.symbols('a b',positive=True); h=sp.symbols('h0:4'); k=sp.symbols('k0:4')
    psi=lambda z: z**sp.Rational(sp.nsimplify(q1/2))*(1+z)**(-sp.nsimplify((q1-q)/2))     # units with alpha=1
    G=psi(a)*psi(b)*(1-eta*sum((x/a)**2 for x in h)-eta*sum((x/b)**2 for x in k))
    V=[a,b,*h,*k]; H=sp.lambdify(V,sp.hessian(G,V)/(psi(a)*psi(b)),'numpy')
    worst=np.inf; worst0=np.inf
    # directions: 0=i, 1=j, 2=k ; variables per direction: 10 derivatives; one extra variable s
    for _ in range(trials):
        A,B=10**rng.uniform(-4,4,2); hv=A*rng.uniform(-1,1,4); kv=B*rng.uniform(-1,1,4)
        if rng.random()<.3: hv[0:]=0; kv[0:]=0
        S=np.array([A,B]+[A]*4+[B]*4)                      # logarithmic scaling of the variables
        M=-np.array(H(A,B,*hv,*kv),float)*np.outer(S,S)
        n=31; Q=np.zeros((n,n))
        for m in range(3): Q[10*m:10*m+10,10*m:10*m+10]=M
        L=np.zeros((2,n))
        L[0,0]=1; L[1,20+1]=1
        for m in range(3): L[0,10*m+2+m+1]=-mu1; L[1,10*m+6+m+1]=-mu1   # d_m h_m, d_m h'_m (m=1,2,3)
        L[0,30]=-mu1*hv[0]/A; L[1,30]=-mu1*kv[0]/B
        N=null_space(L)
        for w in (0,1):                                     # error term with X_j^2 or with Y_j^2
            E=np.zeros(n); E[10+w]=C; E[30]=C*mu1**2
            worst=min(worst,np.linalg.eigvalsh(N.T@(Q+np.diag(E))@N)[0])
        E=np.zeros(n); E[30]=C*mu1**2
        worst0=min(worst0,np.linalg.eigvalsh(N.T@(Q+np.diag(E))@N)[0])
    return worst,worst0
for q,eta,mu1,C in [(1.05,1e-3,1e-5,50),(1.5,1e-3,1e-5,50),(1.9,1e-4,1e-6,200)]:
    w,w0=lemma72(q,eta,mu1,C)
    print(f"Lemma 7.2 q={q} eta={eta} mu1={mu1} C={C}: smallest eigenvalue with the error terms {w:.2e};  without the term min(X_j^2,Y_j^2): {w0:.2e}")
# ---------- Lemma 8.1 ----------
def lemma81(a,eta,mu,C,trials=3000):
    v=sp.symbols('v0:3',positive=True); h=[sp.symbols(f'h{i}_0:3') for i in range(3)]
    V0=sp.prod([x**sp.nsimplify(a) for x in v])
    G=V0*(1-eta*sum((h[i][l]/v[i])**2 for i in range(3) for l in range(3)))
    X=[*v,*h[0],*h[1],*h[2]]; H=sp.lambdify(X,sp.hessian(G,X)/V0,'numpy'); worst=np.inf
    for _ in range(trials):
        vv=10**rng.uniform(-3,3,3); hv=np.array([vv[i]*rng.uniform(-2,2,3) for i in range(3)])*(rng.random()<.8); th=rng.uniform(-4*np.pi,4*np.pi,3)
        S=np.concatenate([vv,np.repeat(vv,3)]); M=-np.array(H(*vv,*hv.ravel()),float)*np.outer(S,S)
        n=37; Q=np.zeros((n,n))
        for m in range(3): Q[12*m:12*m+12,12*m:12*m+12]=M
        L=np.zeros((3,n))
        for i in range(3):
            L[i,12*i+i]=1; L[i,36]=-th[i]
            for l in range(3): L[i,12*l+3+3*i+l]=-mu
        N=null_space(L); E=np.zeros(n); E[36]=C
        worst=min(worst,np.linalg.eigvalsh(N.T@(Q+np.diag(E))@N)[0])
    return worst
for a,eta,mu,C in [(0.4,1e-3,1e-5,1e4),(0.5-2.0**-12,1e-6,1e-9,1e8),(0.5-2.0**-12,1e-3,1e-3,1e8)]:
    print(f"Lemma 8.1 a={a:.6f} eta={eta} mu={mu} C={C:.0e}: smallest eigenvalue {lemma81(a,eta,mu,C):.2e}")
