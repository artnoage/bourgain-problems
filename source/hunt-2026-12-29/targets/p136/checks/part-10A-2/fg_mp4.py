"""Large actions, 50 digits: second differences of H_K against (53.3), several random directions."""
import fg_mp, random
from fg_mp import *
fg_mp.NG = 170; fg_mp.NB = 330
random.seed(77)
def setup2():
    fg_mp.CT = [cos((mpf(i)+mpf(1)/2)*pi/fg_mp.NG) for i in range(fg_mp.NG)]
    TS = []; h = mpf(1)/56
    for i in range(-fg_mp.NB, fg_mp.NB+1):
        t = i*h; s = pi/2*mp.sinh(t); a = 1/(1+exp(-2*s)); b = 1/(1+exp(2*s)); w = h*pi/2*mp.cosh(t)*2*a*b
        if w > mpf(10)**(-mp.dps-8): TS.append((a, b, w))
    fg_mp.TS = TS
setup2()
for I in ([mpf(20), mpf(5), mpf(1), mpf(3), mpf(1)/5], [mpf(100), mpf(30), mpf(10)], [mpf(1)/10, mpf(40), mpf(1)/100, mpf(25)]):
    N = len(I); E, aux, J, res = solve(I); A1, E0, H0 = coef(E, aux)
    print("N=%d I=%s residual %s  int u^2/2 - sum 2 pi n I_n = %s" % (N, [mp.nstr(x, 4) for x in I], mp.nstr(res, 3), mp.nstr(E0-sum(2*pi*(k+1)*I[k] for k in range(N)), 3)), flush=True)
    rho = low = None
    for trial in range(3):
        h = [mpf(random.randint(-100, 100))/100 for _ in I]; eps = mpf(10)**(-11)
        v = [coef(*newton(E, [I[k]+sg*eps*h[k] for k in range(N)], J=J)[:2])[2] for sg in (1, -1)]
        dd = (v[0]-2*H0+v[1])/eps**2; f, rho, low, mu = formula(E, aux, h); n2 = sum(x*x for x in h)
        print("   h=%s  second difference %s   (53.3) %s   difference %s   -D2H*(h,h)/|h|^2=%s" % ([mp.nstr(x, 3) for x in h], mp.nstr(dd, 20), mp.nstr(f, 20), mp.nstr(dd-f, 2), mp.nstr(-f/n2, 8)), flush=True)
    print("   -rho_k", [mp.nstr(-x, 10) for x in rho], " bound (53.4)", [mp.nstr(x, 10) for x in low], flush=True)
