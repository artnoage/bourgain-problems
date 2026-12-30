"""
Every inequality between the parameters that Section 6 needs, evaluated in the log domain with 420 digits.
"for small mu" = for all L >= L_min. For every parameter set we report the first L on a geometric grid after which nothing fails
up to L = 10^120, and the limit behaviour of the exponents. (Illustration/consistency check, not a proof.)
"""
from mpmath import mp, mpf, log, floor, ceil, sqrt, exp
import itertools, sys
mp.dps = 420      # K*L*log L reaches 10^215 and an additive constant has to be resolved

def theta_D(L, D): return L**(mpf(2*D+1)/(D+1)) * log(L)**(-mpf(2*D)/(D+1))

def par2(L, D, p, Cst, g, alpha):
    ex = 1 + mpf(1)/D
    c0 = min(mpf(1), (1/(36*Cst))**(1/ex)/(4*p))
    assert 36*Cst*(4*p*c0)**ex <= 1 + mpf(10)**-150
    K = floor(c0*(L/log(L)**2)**(mpf(D)/(D+1)))
    m = 2*p*K+2; lt = K*ceil(log(L))*L                     # lt = log 1/theta
    r = ceil(2/g*lt); R = 8*(K+1)*r; lg = 10*D/alpha*log(R) if R > 0 else mpf(0)   # lg = log 1/gamma_0
    l = 40*R*ceil(L*L); lT = K*L/4 - log(mpf(8))
    return dict(c0=c0, K=K, m=m, lt=lt, r=r, R=R, lg=lg, l=l, lT=lT)

def checks_thm2(L, D, p, Cst, g, alpha, q=10, C1=1, Cloc=1, lam=1, nu=1):
    P = par2(L, D, p, Cst, g, alpha); K, m, lt, r, R, lg, l, lT, c0 = (P[k] for k in "K m lt r R lg l lT c0".split())
    if K < 1: return {"K>=9": False}, P
    ex = 1 + mpf(1)/D; ln = D*log(2*l+1); lk = L/4; P2 = par2(L+log(mpf(2)), D, p, Cst, g, alpha); lgp0 = log(mpf(2)) - 5*D*log(R)
    c = {}
    c["K>=9"] = K >= 9; c["m<=4pK,m<=L,pK+1<=L"] = m <= 4*p*K and m <= L and p*K+1 <= L
    c["L/4<=R<=L^3/10"] = L/4 <= R <= L**3/10; c["(16/g)K^2L<=R"] = 16/g*K*K*L <= R; c["logR<=3logL"] = log(R) <= 3*log(L)
    c["l/8+2r+R+2<=L^5"] = l/8+2*r+R+2 <= L**5; c["l<=8L^5"] = l <= 8*L**5
    c["C*m^..(logR)^2<=9C*..L<=L/4"] = Cst*m**ex*log(R)**2 <= 9*Cst*(4*p*c0)**ex*L <= L/4*(1+mpf(10)**-150)
    c["R>=C*m^..logR"] = R >= Cst*m**ex*log(R)
    c["(G1) prob"] = log(mpf(6*C1)) + 2*D*log(2*R+1) - 10*D*log(R) <= -5*D*log(R)
    c["Lemma6,8 boxes"] = R-2*K*r >= r and (2*K+1)*r <= R/2 and R-r >= r and l >= 8*(2*R+1)
    qq = floor(l/(8*(2*R+1))); c["q>=L^2"] = qq >= L*L; c["((l+1)^D p0)<=1/e"] = D*log(l+1)+lgp0 <= -1
    c["12Dmn theta<=min"] = log(12*D*m)+ln-lt <= min(-lk-0, -lg)
    c["n<=mu^-1/(32(p+1))"] = ln <= L/(32*(p+1)); c["n^(2p+1),n^(p+3)<=mu^-1/16"] = (2*p+1)*ln <= L/16 and (p+3)*ln <= L/16; c["n^2<=mu^-1/32"] = 2*ln <= L/32
    lvarpi = log(4*(p*K+1)*mpf(lam)) + (2*p+1)*ln - p*L + L/4
    c["varpi<=mu^(p-3/8)<=1/2"] = lvarpi <= -(p-mpf(3)/8)*L <= -log(mpf(2))
    target = -(p+mpf(1)/2)*L - log(mpf(12))
    c["L10 term1"] = log(mpf(4))+2*ln-L+lvarpi <= target
    c["L10 term2"] = lT+log(2*mpf(lam))+(p+3)*ln-L+K*lvarpi <= target
    c["L10 term3"] = lT+log((1+mpf(lam))*(1+mpf(nu))*K)+(p+3)*ln-lt <= target
    c["T_{j+1}>=2T_j"] = P2["lT"]-lT >= log(mpf(2)); c["K monotone"] = P2["K"] >= K; c["T_{j+1}<=T_j^2"] = P2["lT"] <= 2*lT
    c["T>=mu^-2"] = lT >= 2*L; c["logT<=L^(1+D/(D+1))"] = lT <= L**(1+mpf(D)/(D+1)); c["log1/theta>=4ceil(logL)logT"] = lt >= 4*ceil(log(L))*lT
    t1 = 4*D*lT + 4*D*log(l) - 2*lt; t2 = 4*D*lT - L*L
    c["P(B_j)<=T^-q"] = max(t1, t2) + log(mpf(200)*D) + 6*D <= -q*lT
    c["mu^2T large"] = lT-2*L >= log(mpf(100)*D); c["l<=T^2/2"] = log(2*l) <= 2*lT; c["r+1<=T^4"] = log(r+1) <= 4*lT; c["r+2+l/8+R<=l"] = r+2+l/8+R <= l
    c["n mu<=1/8"] = ln-L <= -log(mpf(8)); c["theta(n nu)^1/2"] = -lt+(ln+log(mpf(nu)))/2 <= log(1-1/sqrt(mpf(2)))-L/2
    # Theorem 4, c small
    cc = min(c0/16, mpf(1)/(65*D*(p+1))); Th = theta_D(L, D); lnn = D*log(2*exp(cc*L)+2*l+1)
    c["KL>=(c0/2)Theta"] = K*L >= c0/2*Th
    c["Thm4 n"] = lnn <= L/(32*(p+1)); pr = max(log(mpf(Cloc))+4*lnn-2*lt, lnn-L*L)+log(mpf(2))
    c["Thm4 prob"] = pr <= -2*cc*Th and cc*L+log(mpf(2))-2*cc*Th <= -cc*Th
    c["Thm4 T(s)<=T"] = cc*Th <= lT; c["Thm4 width"] = l/8+2*r+1 <= L**5; c["Thm4 6n^1.5theta"] = log(mpf(6))+1.5*lnn-lt <= log(mpf(3)/4)-(p+mpf(1)/2)*L
    return c, P

def checks_thm3(L, D, p, Cst, g, alpha, C1=1, Cloc=1, C2=100):
    ex = 1+mpf(1)/D; c0 = min(mpf(1), (1/(36*Cst))**(1/ex)/(4*p)); K = floor(c0*(L/log(L)**2)**(mpf(D)/(D+1)))
    if K < 1: return {"K>=3": False}, {}
    m = 2*p*K+2; lt = (K+2)*L; r = ceil(2/g*lt); R = 8*(K+1)*r; n = (2*R+1)**D; ln = log(n); n1 = (2*R+3)**D; a = 5/alpha; lk = L/4
    Th = theta_D(L, D); c = {}
    c["K>=3"] = K >= 3; c["(16/g)K^2L<=R<=(40/g)K^2L<=L^3"] = 16/g*K*K*L <= R <= 40/g*K*K*L <= L**3
    c["R>=(2K+2)r,(2K+1)r<=R/2"] = R >= (2*K+2)*r and (2*K+1)*r <= R/2
    c["Thm1 cond"] = Cst*m**ex*log(R)**2 <= L/4*(1+mpf(10)**-150) and R >= Cst*m**ex*log(R) and m <= 4*p*K and log(R) <= 3*log(L)
    lp0 = log(R**(-2*D) + 6*C1*n**(-3) + Cloc*exp(4*ln-2*lt)); c["p0<=R^(-3D/2)"] = lp0 <= -mpf(3)*D/2*log(R)
    c["KL>=(c0/2)Theta"] = K*L >= c0/2*Th
    lG = log(2*(p*K+1))+(p+1)*ln+p*log(n1)-(p-mpf(1)/4)*L; c["Gamma<=s^(p/2)<=1/2"] = lG <= -p*L/2 <= -log(mpf(2))
    ld = log(exp(log(mpf(2))+(1+a)*ln+(K+1)*lG+1000*0) + exp(log(C2*K)+(mpf(3)/2+a)*ln-lt)) if True else 0
    A3 = 2*exp(mpf(1))*D*(2*R+3)**D; CU = 4*n**(1+a)
    c["2*5^D A3 delta<=s^(K/2)"] = log(2*mpf(5)**D*A3)+ld <= -K*L/2
    c["R-power (3a+7)D"] = log(2*mpf(5)**D*(2*D*(R+1)+2*A3*CU)) <= (3*a+7)*D*log(L) and log(4*CU*A3) <= (3*a+7)*D*log(L)
    c["eta(D(R+1)+1)<=1"] = (D*(R+1)+1) <= 4*CU*A3
    k = ceil(4*L*L); c["X_*<=L^6"] = (k+3)*(2*R+1) <= L**6
    i = L/log(mpf(2)); c["2R_i+1<=3i^3"] = 2*R+1 <= 3*i**3
    c["Theta(L-log2)>=Theta(L)/3"] = theta_D(L-log(mpf(2)), D) >= Th/3
    # (y+i^6)/(3i^3) >= sqrt(y)/3 + i^3/6
    c["AMGM"] = all((y+i**6)/(3*i**3) >= sqrt(y)/3+i**3/6 for y in [mpf(0), i**6/4, i**6/2, i**6, i**5, i**7, i**9, mpf(1)])
    return c, dict(K=K, R=R, Th=Th, c0=c0)

grid = [mpf(10)**(mpf(e)/4) for e in range(4, 4*120+1)]
def threshold(fun, *args):
    last = None; which = set()
    for L in grid:
        c, P = fun(L, *args); f = [k for k, v in c.items() if not v]
        if f: last = L; which = set(f)
    return last, which
print("columns: (D,p,C_*,g,alpha): last L on the grid (10^1 ... 10^120) at which some inequality fails, and which ones fail there")
for D, p, (Cst, g, alpha) in itertools.product((2, 3, 10), (1, 2), [(mpf(1), mpf(1), mpf(1)), (mpf(50), mpf(1)/10, mpf(3)/10)]):
    a = (D, p, Cst, g, alpha); t2, w2 = threshold(checks_thm2, *a); t3, w3 = threshold(checks_thm3, *a)
    print((D, p, int(Cst), float(g), float(alpha)), "Thm 2/4:", mp.nstr(t2, 3), sorted(w2)[:4], "| Thm 3:", mp.nstr(t3, 3), sorted(w3)[:4]); sys.stdout.flush()
    assert t2 < mpf(10)**100 and t3 < mpf(10)**100
print("local exponents d log L / d log(log T) between L=10^e and 10^(e+10), after division by the predicted loglog power; predicted (D+1)/(2D+1)")
for D in (2, 3, 10):
    row = []
    for e in (30, 60, 100, 400, 1000):
        A = par2(mpf(10)**e, D, 1, mpf(1), mpf(1), mpf(1)); B = par2(mpf(10)**(e+10), D, 1, mpf(1), mpf(1), mpf(1))
        raw = (mpf(10)*log(mpf(10)))/(log(B["lT"])-log(A["lT"]))
        ll = mpf(2*D)/(2*D+1)
        cor = (mpf(10)*log(mpf(10)) - ll*(log(log(B["lT"]))-log(log(A["lT"]))))/(log(B["lT"])-log(A["lT"]))
        row.append((mp.nstr(raw, 6), mp.nstr(cor, 8)))
    print("D =", D, "predicted", mp.nstr(mpf(D+1)/(2*D+1), 8), row)
print("constant: L / [ (log T)^((D+1)/(2D+1)) (loglog T)^(2D/(2D+1)) ] stays bounded:")
for D in (2, 3, 10):
    print("D =", D, [mp.nstr((lambda P, L: L/(P["lT"]**(mpf(D+1)/(2*D+1))*log(P["lT"])**(mpf(2*D)/(2*D+1))))(par2(mpf(10)**e, D, 1, mpf(1), mpf(1), mpf(1)), mpf(10)**e), 6) for e in (20, 40, 80, 160, 1000, 10000)])
print("R versus powers of L: log R/log L ->", {D: [mp.nstr(log(par2(mpf(10)**e, D, 1, mpf(1), mpf(1), mpf(1))["R"])/(e*log(mpf(10))), 5) for e in (40, 400, 4000)] for D in (2, 3, 10)}, "predicted", {D: round((3*D+1)/(D+1), 4) for D in (2, 3, 10)})
