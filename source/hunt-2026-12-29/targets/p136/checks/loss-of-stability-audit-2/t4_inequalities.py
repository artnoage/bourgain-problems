"""Own test 4 (auditor 2): ALL inequalities used 'for small eps' in Section 6 (own list, made while re-deriving the text), in natural
logarithms.  x[name] = log(lhs) - log(rhs) must be <= 0.  l = sqrt(L), so log m in [l, l+log 2) is replaced by both ends where it matters.
C_3 := 14 Omega + 4 a_1 R^2 + 2, C_2 := 3 C_3 / r^2 as they come out of the proof."""
import math, random
from math import log, sqrt, inf
def lse(*a):
    M = max(a)
    return M+log(sum(math.exp(max(x-M, -745)) for x in a))
def ineq(l, s, R, lam1, a1):
    L = l*l; le = -L; r = R/4; Om = abs(lam1)+a1*R*R+1
    lm = l                                      # m = ceil(e^l); relative error e^-l
    k = math.ceil(12*l); d = math.ceil(60*l); D = 2*d
    lmu = -lm/4; lLam = (2*s+4)*lm; lom = (2*s+2)*lm; ltau = log(8)-lmu-lLam
    l4m = 2*s*(log(4)+lm); lP = -l4m-log(D)-D*log(L)
    lT = lse(ltau, log(4*R*sqrt(D))-le-lP-lmu)
    beta = r/sqrt(k); lb = log(24*Om*sqrt(k))-lom
    C3 = 14*Om+4*a1*R*R+2; C2 = 3*C3/r**2
    leta = log(C2)+2*(le+lP)+log(D)+l4m+2*ltau
    lepsP = le+lP; lgam_up = lepsP+ltau-log(2); lgam_lo = lepsP+log(1/sqrt(D))-lLam      # (3.6)
    lM = log(R)-lgam_lo                          # M <= R/(2 gamma)+1 <= R/gamma
    x = {}
    x['I1  k<=m'] = log(k)-lm
    x['I2  T<=eps^-9/8'] = lT-9*L/8
    x['I3  T/tau<=eps^-4'] = lT-ltau-4*L
    CsR = 130+4*s+max(0, log(R))
    x['I4  T<=eps^-1 exp(C sqrtL logL), C=130+4s+log+R'] = (lT+le)-CsR*l*log(L)
    x['I5  (T/tau)(2mu)^d<=eps^3'] = lT-ltau+d*(log(2)+lmu)-3*le
    x['I6  (T/tau)(2mu)^(D-1)<=eps^10'] = lT-ltau+(D-1)*(log(2)+lmu)-10*le
    x['I7  2mu<=1'] = log(2)+lmu
    x['I8  (3.3), log log'] = log(log(4)+lse(0, log(8)+lLam+lT-lmu))-(lm+2*lmu-log(128))
    x['I9  r^2<=Lambda'] = 2*log(r)-lLam
    x['I10 2Lambda<=(2m)^(2s+4)'] = log(2)+lLam-(2*s+4)*(log(2)+lm)
    x['I11 k om*<=(3m)^(2s+4)'] = log(k)+lom-(2*s+4)*(log(3)+lm)
    x['I12 2/(Lam sqrt D)<=tau/2'] = log(2)-lLam-0.5*log(D)-(ltau-log(2))
    x['I13 k om* tau<=1/m'] = log(k)+lom+ltau+lm
    x['I14 epsPT<=5R sqrtD/mu'] = lepsP+lT-(log(5*R*sqrt(D))-lmu)
    x['I15 k b*<=1'] = log(k)+lb
    x['I16 sqrt k (4m)^2s b*<=1'] = 0.5*log(k)+l4m+lb
    x['I17 (4m)^2s b*<=1/m'] = l4m+lb+lm
    x['I18 3/m<=mu'] = log(3)-lm-lmu
    x['I19 (1+3/m)^d<=3/2'] = log(3*d)-lm-log(log(1.5))
    x['I20 M(2mu)^d<=1/2'] = lM+d*(log(2)+lmu)+log(2)
    x['I21 gamma<=R/2'] = lgam_up-log(R/2)
    x['I22 2R/m<=beta/4'] = log(2*R)-lm-log(beta/4)
    x['I23 eta T^2<=m^-3'] = leta+2*lT+3*lm
    x['I24 T>=1'] = -lT
    x['I25 4 eta T<=1/(8m)'] = log(4)+leta+lT+log(8)+lm
    x['I26 2 eta(1+2r^2T)T<=1/(8m)'] = log(2)+leta+lse(0, log(2*r*r)+lT)+lT+log(8)+lm
    x['I27 1.01 gamma<=0.005R'] = log(1.01)+lgam_up-log(0.005*R)
    x['I28 r^2 tau/(16m)<=1/(8m)'] = 2*log(r)+ltau-log(2)
    x['I29 Omega<=om*'] = log(Om)-lom
    x['I30 ((1+e)^2/(1-e))^(k-1)<=3/2'] = log(4*k*R*R)-lom-log(log(1.5))
    x['I31 rho_{i,q}<=5beta/4<=R'] = log(5*beta/4)-log(R)
    x['I33 (1+3/m)^D<=2'] = log(3*D)-lm-log(log(2))
    x["I34 |al'|<=Om: 16epsP/R<=1"] = log(16/R)+lepsP
    x['I35 |al-th_i|<=Om tau'] = lse(log(4*a1*R)+lepsP+ltau, log(16/R)+lepsP)-log(0.5)
    x["I36a al_p'<=2k om*"] = lse(log(4*beta**2), log(4/beta)+lepsP-lm)-log(k)-lom
    x["I36b al_p'>=0"] = log(4/beta)+lepsP-lm-lom
    x['I38a eps^10<=Om tau'] = 10*le-log(Om)-ltau
    x['I38b eps^10<=k om* tau'] = 10*le-log(k)-lom-ltau
    x['I39 16beta^2<=k om*'] = log(16*beta**2)-log(k)-lom
    x['I40 360 Om k^(5/2)<=m'] = log(360*Om)+2.5*log(k)-lm
    x['I42a m^(-2k)<=eps^24'] = -2*k*lm-24*le
    x['I42b R Om tau eps^24<=epsP tau^2'] = log(R*Om)+24*le+ltau-lepsP-2*ltau
    x['I44 2R eps^10<=C_3 epsP tau^2'] = log(2*R)+10*le-log(C3)-lepsP-2*ltau
    x['I45 Om^2tau^2+eps^10<=D/m'] = lse(2*log(Om)+2*ltau, 10*le)-log(D)+lm
    x['I46 28D^(3/2)/(m mu)<=1/100'] = log(2800)+1.5*log(D)-lm-lmu
    x['I47 2epsPtau<=0.01R'] = log(2)+lepsP+ltau-log(0.01*R)
    x['I48 2R/m+2epsPtau/m<beta/2'] = lse(log(2*R), log(2)+lepsP+ltau)-lm-log(beta/2)
    z2 = 0.77**2+(1+2*R/beta*math.exp(-lm))**2/16+(1+math.exp(-lm))**2/16
    x['I49 |z|^2<=0.75R^2'] = log(z2)-log(0.75)
    x['I50 M tau<=T'] = lse(log(R)+ltau-log(2)-lgam_lo, ltau)-lT
    return x
random.seed(7)
sets = [(1, 1, 0, 1), (0.1, 5, 3, 1), (3, 0.2, -2, 0.5), (6, 10, 1, 1), (0.01, 1e-3, 0, 1e-6), (10, 1e3, -1e3, 1)]
sets += [(10**random.uniform(-2, 1), 10**random.uniform(-3, 3), random.choice([-1, 1])*10**random.uniform(-3, 3), 10**random.uniform(-6, 0)) for _ in range(60)]
grid = [10**(2+0.05*j) for j in range(0, 141)]     # sqrt L from 1e2 to 1e9
worst_thr = {}
names = None
for (s, R, lam1, a1) in sets:
    data = [ineq(l, s, R, lam1, a1) for l in grid]
    names = list(data[0])
    for n in names:
        bad = [grid[j] for j in range(len(grid)) if data[j][n] > 1e-9+1e-13*grid[j]**2]
        thr = max(bad) if bad else 0
        worst_thr[n] = max(worst_thr.get(n, 0), thr)
        assert data[-1][n] <= 1e-9+1e-13*grid[-1]**2, (n, s, R, lam1, a1)
print("parameter sets:", len(sets), " grid sqrt(L) = 1e2 ... 1e9")
print("largest sqrt(L) on the grid at which the inequality still fails, over all parameter sets (0 = never fails on the grid):")
for n in names: print(f"  {n:58s} {worst_thr[n]:.3g}")
for (s, R, lam1, a1) in sets[:4]:
    ok = [l for l in grid if all(v <= 1e-9+1e-13*l*l for v in ineq(l, s, R, lam1, a1).values())]
    first = min(l for l in ok if all(all(v <= 1e-9+1e-13*x*x for v in ineq(x, s, R, lam1, a1).values()) for x in grid if x >= l))
    print("set", (s, R, lam1, a1), ": all inequalities hold on the grid from sqrt(L) =", f"{first:.4g}")
