# polynomials g_k(e) of (9.3): formal power series in w=e^{2 pi i z}; check of degree, leading coefficient, reality; three-term recurrence?
from mpmath import mp, mpf, mpc, exp, pi, sqrt, matrix, lu_solve
mp.dps=60
def series_gk(lam,om,K):
    # represent series sum_{k=0}^K w^k * poly_k(e), poly as list of coeffs (complex)
    q=exp(2j*pi*om)
    def zero(): return [[mpc(0)]*(K+2) for _ in range(K+1)]
    def mul(A,B):
        R=zero()
        for i in range(K+1):
            for a in range(K+2):
                if A[i][a]==0: continue
                for j in range(K+1-i):
                    for b in range(K+2-a):
                        if B[j][b]!=0: R[i+j][a+b]+=A[i][a]*B[j][b]
        return R
    def add(A,B,c=1): return [[A[i][a]+c*B[i][a] for a in range(K+2)] for i in range(K+1)]
    def shift(A,s):   # w -> w q^s
        return [[A[i][a]*q**(s*i) for a in range(K+2)] for i in range(K+1)]
    one=zero(); one[0][0]=mpc(1)
    # D(w)=1/(e-lam(w+1/w)) = -(w/lam)/(1-(e/lam)w+w^2)
    X=zero(); X[1][1]=mpc(1)/lam
    if K>=2: X[2][0]=mpc(-1)
    geo=one; P=one
    for _ in range(K):
        P=mul(P,X); geo=add(geo,P)
    W=zero(); W[1][0]=mpc(-1)/lam
    D=mul(W,geo)
    # 1/(T-u) = D/(1-D u) for a series u
    def inv(D,u):
        Y=mul(D,u); g=one; P=one
        for _ in range(K):
            P=mul(P,Y); g=add(g,P)
        return mul(D,g)
    # tau(x)=1/m(x-om), m=T-tau ; tau = shift( 1/(T-tau) , -1)
    tau=zero(); sig=zero()
    for _ in range(K+2):
        tau=shift(inv(D,tau),-1)
        sig=shift(inv(D,sig),1)
    return inv(D,add(tau,sig))
def report(lam,om,K=9):
    G=series_gk(mpf(lam),om,K)
    print('lam',lam,'om',mp.nstr(om,8))
    g=[None]+[G[k] for k in range(1,K+1)]
    for k in range(1,K+1):
        im=max(abs(c.imag) for c in g[k]); hi=max([abs(g[k][a]) for a in range(k,K+2)]+[0])
        lead=g[k][k-1].real*mpf(lam)**k
        assert im<mpf(10)**-40 and hi<mpf(10)**-40 and abs(lead+1)<mpf(10)**-40
    # three-term test: normalised monic p_{k-1}=-lam^k g_k
    p=[[(-mpf(lam)**k*g[k][a]).real for a in range(k)] for k in range(1,K+1)]   # p[n] monic of degree n
    for n in range(2,K-1):
        # p_{n+1}=e p_n - C p_{n-1} - R ; C from the coefficient of e^{n-1}
        ep=[mpf(0)]+p[n]
        diff=[ep[a]-p[n+1][a] for a in range(n+1)]
        C=diff[n-1]
        rest=[diff[a]-C*(p[n-1][a] if a<n else 0) for a in range(n)]
        print('  n',n,'C_n',mp.nstr(C,12),' rest',[mp.nstr(r,5) for r in rest])
    return p
gold=(sqrt(5)-1)/2
for lam in (3,1.5,1.05):
    report(lam,gold)
