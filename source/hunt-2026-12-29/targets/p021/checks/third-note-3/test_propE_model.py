# Independent check of Proposition E: E^+ of the enlarged tree M_kappa is uniformly isomorphic to the space Y_kappa of all functions G on the
# words of length <= k with norm max(sup|G|, sup|G(K d)-G(K)|/kappa):
#   e = a_0 + sum_J (b_J e_J + b'_J e'_J),  c_{J,d} = b_J/d + b'_J/(d-2),  G(K) = a_0 + kappa*sum_{i<|K|} c_{K|i, K_{i+1}}.
# Claim: |e(x) - G(J*(x))| <= C_0 max(|b|,|b'|) for real x.  Computed: operator norm of (b,b') -> (e(x_K)-G(K))_K, exact integer differences.
import numpy as np, itertools
def run(kappa,k,R):
    words=[()]
    for n in range(1,k+1): words+= list(itertools.product((1,-1),repeat=n))
    ell=[R**(k-n) for n in range(k+1)]          # l_n in units of R^-k  (integers)
    X={w:sum(w[i]*ell[i] for i in range(len(w))) for w in words}
    nodes=[w for w in words if len(w)<k]
    XN=np.array([X[w] for w in nodes],dtype=np.int64); LN=np.array([ell[len(w)] for w in nodes],dtype=np.int64)
    idx={w:i for i,w in enumerate(nodes)}
    worst=0; worstint=0
    for K in words:
        d1=(X[K]-XN).astype(float); d2=(X[K]-XN-2*LN).astype(float); y=kappa*LN.astype(float)
        a=y/(d1-1j*y); b=y/(d2-1j*y)
        for i in range(len(K)):
            j=idx[K[:i]]; d=K[i]
            a[j]-=kappa/d; b[j]-=kappa/(d-2)
        s=np.abs(a).sum()+np.abs(b).sum()
        worst=max(worst,s)
    # norm of the projection (A,c) -> G' , G'(Kd) = (1-kappa)G'(K)+kappa A(K)+kappa c : row sums
    g=[1.0]                       # row sum for G'(K), |K|=n
    for n in range(k): g.append((1-kappa)*g[-1]+2*kappa)
    return worst,max(g)
for kappa,k in ((1/4,8),(1/9,8),(1/16,8),(1/4,10),(1/9,10)):
    R=16*k
    if R**k>9e18: 
        print(kappa,k,'skipped (integers too large)'); continue
    w,g=run(kappa,k,R)
    print('kappa=1/%d k=%d R=%d:  max_K sum|coeff(e(x_K)) - coeff(G(K))| = %.3f ;  row sum of G-part of the projection onto Y = %.3f (<=2)'%(round(1/kappa),k,R,w,g))
