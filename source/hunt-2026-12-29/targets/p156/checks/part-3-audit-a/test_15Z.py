# Numerical check of the exponent in Lemma 15Z (not a proof): det(sum_b C_ab(s_i) theta_ib) ~ rho^G
import mpmath as mp, random
mp.mp.dps=120
def G(n,p): return sum(i//p for i in range(n))
random.seed(7)
for (n0,p) in [(4,1),(6,2),(7,3),(9,3),(10,4),(8,2)]:
    # analytic C_ab: random entire functions exp(c*s)*poly
    coef=[[ [mp.mpf(random.uniform(-1,1)) for _ in range(n0+3)] for b in range(p)] for a in range(n0)]
    def C(a,b,s): return sum(coef[a][b][k]*s**k/mp.factorial(k) for k in range(n0+3))*mp.e**(mp.mpf(a-b)/7*s)
    th=[[mp.mpf(random.uniform(-1,1)) for b in range(p)] for i in range(n0)]
    u=[mp.mpf(random.uniform(0,1)) for i in range(n0)]
    slopes=[]; prev=None
    for e in range(1,9):
        rho=mp.mpf(10)**(-e)
        s=[rho*ui for ui in u]
        M=mp.matrix(n0,n0)
        for a in range(n0):
            for i in range(n0):
                M[a,i]=sum(C(a,b,s[i])*th[i][b] for b in range(p))
        d=abs(mp.det(M))
        if prev is not None: slopes.append(float(mp.log10(prev/d)))
        prev=d
    print("n0=%d p=%d G=%d  observed slopes:"%(n0,p,G(n0,p)), [round(x,2) for x in slopes])
