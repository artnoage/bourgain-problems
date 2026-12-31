"""Second half of Problem 8: the two quantities used in the short argument, for the sequence p_n = j log N_j / N_j (N_j = 2^(2^(j^2))) and for a second nonincreasing sequence.
(1) block (n, n'] with P_{n'} >= 2 P_n: sizes; (2) the union bound for relations with coefficients -1,0,1 in one colour class; exact expected number for a small case by dynamic programming."""
import math, numpy as np, itertools, random
random.seed(5); rng=np.random.default_rng(5)
# (2) the bound  sum_k (p_k/r)^2 * 2 (e^{2Q(k)/r}-1)  against the exact expected number of relations (up to sign) in a random subset of a small block set
def exact_expected(ms,p):
    # expected number of sigma in {-1,0,1}^V, sigma != 0, sum sigma m = 0, weighted with prod p over the support; divided by 2 (sign)
    tot=sum(ms); size=2*tot+1; v=np.zeros(size); v[tot]=1.0
    for m,q in zip(ms,p):
        w=v.copy(); w[m:]+=q*v[:-m]; w[:-m]+=q*v[m:]; v=w
    return (v[tot]-1)/2
for (n,n1,c,r) in ((200,420,3.0,4),(300,700,5.0,6),(150,600,4.0,5),(500,900,8.0,10)):
    ms=list(range(n+1,n1+1)); p=[min(1,c/m)/r for m in ms]
    ex=exact_expected(ms,p); Q=np.concatenate([[0],np.cumsum(p)[:-1]]); bd=sum(q*q*2*(math.exp(2*x)-1) for q,x in zip(p,Q))
    print(f'block ({n},{n1}] r={r}: exact expected number of relations {ex:.4e} <= bound {bd:.4e}: {ex<=bd}')
# (3) Schur step on a finite example: l^1 norm of f_j - f_{j+1} is 2, sup norm of the same function for blocks which are Sidon (lacunary) stays bounded below
for q in (2,3):
    F1=[q**i for i in range(5,13)]; F2=[q**i for i in range(13,21)] if q==2 else [q**i for i in range(13,17)]
    M=1<<22 if q==2 else 3**17*2+1
    if q==3: M=3**15
    x=rng.random(400000); g=sum(np.exp(2j*np.pi*((m*x)%1)) for m in F1)/len(F1)-sum(np.exp(2j*np.pi*((m*x)%1)) for m in F2)/len(F2)
    print(f'powers of {q}: sup |f_1-f_2| over random points >= {np.abs(g).max():.2f} (l^1 norm 2)')
