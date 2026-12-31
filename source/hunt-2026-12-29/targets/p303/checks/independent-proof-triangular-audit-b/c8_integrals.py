# Numerical check (30 digits) of (8.4),(8.5),(8.8),(8.9),(8.10),(8.12) at small complex w, with branch tracking on |x|=1/2;
# positions of branch points; winding number of 8.4; F as a hypergeometric function.  Auditor B.
from mpmath import mp, mpf, mpc, quad, sqrt, exp, pi, polyroots, hyp2f1, linspace, log, taylor
import pickle
mp.dps = 30
As, f, T, y, Y = pickle.load(open('exact60.pkl','rb'))
def ser(c, w): return sum(mpf(a.numerator)/a.denominator*w**n for n, a in enumerate(c))
def Fser(w): return 1+2*ser(f, w)
def Tser(w): return ser(T, w)
I = mpc(0,1)
def yy(x, w):
    # branch near 1/(3+x): sqrt of ((x-w)(3+x)^2/q) close to 1, times 1/(3+x)
    q = x*(3+x)**2-w*(1+3*x)**2
    z = (x-w)*(3+x)**2/q
    return sqrt(z)/(3+x)
def oint(g, N=256):
    # trapezoidal rule on |x|=1/2 (exponentially convergent): (1/2 pi i) int g dx = mean of g(x) x
    s = mpf(0)
    for k in range(N):
        x = exp(2*pi*I*k/N)/2; s += g(x)*x
    return s/N
def mean_torus(w, Phi, N=128):
    """mean of Phi(x0,x1,x2) over |x0|=1/2, |x1|=|x2|=sqrt(2|w|), x0x1x2=w ; direct double sum"""
    r = sqrt(2*abs(w)); s = mpf(0)
    ang = [exp(2*pi*I*k/N) for k in range(N)]
    for k in range(N):
        x0 = ang[k]/2
        for j in range(N):
            x1 = r*ang[j]; x2 = w/(x0*x1); s += Phi(x0, x1, x2)
    return s/N**2
U = lambda x: (1+x)/(1-x)
for w in (mpf('0.01'), mpc('-0.012','0.009'), mpc('0','0.02')):
    rts = polyroots([1, 6-9*w, 9-6*w, -w], maxsteps=200, extraprec=100)
    print("w =", mp.nstr(w,5), " roots of q:", [mp.nstr(r, 6) for r in rts], " moduli", [mp.nstr(abs(r),5) for r in rts])
    # is the argument of the square root away from the negative axis on the circle?
    mx = max(abs((lambda x: (x-w)*(3+x)**2/(x*(3+x)**2-w*(1+3*x)**2)-1)(exp(2*pi*I*k/400)/2)) for k in range(400))
    print("   max |(x-w)(3+x)^2/q - 1| on |x|=1/2:", mp.nstr(mx,5))
    G00 = mpf(3)/2*(1-oint(lambda x:(1+x)*yy(x,w)/x)); G0 = mpf(3)/2*(1-oint(lambda x:(1-x)*yy(x,w)/x)); F = mpf(3)/2*(1-oint(lambda x:(1-x)**2/(1+x)*yy(x,w)/x))
    print("   G00-1 =", mp.nstr(abs(G00-1),3), "  F-series:", mp.nstr(abs(F-Fser(w)),3), "  T-series:", mp.nstr(abs(1-G0-Tser(w)),3))
    F8 = 1+6*oint(lambda x: yy(x,w)/(1+x)); F9 = 3*(1-w)*oint(lambda x: yy(x,w)/(x-w)); T8 = 3*oint(lambda x: yy(x,w)/x)-1
    print("   (8.8),(8.9):", mp.nstr(abs(F8-F),3), mp.nstr(abs(F9-F),3), mp.nstr(abs(T8-(1-G0)),3), "  2F1:", mp.nstr(abs(hyp2f1(mpf(1)/3,mpf(2)/3,1,-4*w/(1-w)**2)-F),3))
    # image circle in the t plane
    ts = [((lambda x: (x-w)/((1-w)*(1+x)))(exp(2*pi*I*k/400)/2)) for k in range(401)]
    def wind(vals): 
        s = mpf(0)
        for a, b in zip(vals, vals[1:]): s += log(b/a).imag
        return s/(2*pi)
    Xi = -4*w/(1-w)**2
    def hh(k):
        x = exp(2*pi*I*k/400)/2; t = ts[k]
        dt = (1+w)/((1-w)*(1+x)**2); return dt*(x-w)/((1-w)*yy(x,w))
    hs = [hh(k) for k in range(401)]
    print("   h^2 ok:", mp.nstr(max(abs(hs[k]**2-(ts[k]**2*(3-2*ts[k])**2-2*Xi*ts[k])) for k in range(401)),3),
          " winding of t:", mp.nstr(wind(ts),6), " of t-3/2:", mp.nstr(wind([t-mpf(3)/2 for t in ts]),6),
          " of (a+h)/(a-h):", mp.nstr(wind([(ts[k]*(3-2*ts[k])+hs[k])/(ts[k]*(3-2*ts[k])-hs[k]) for k in range(401)]),6),
          " max|h/(t(3-2t))-1|:", mp.nstr(max(abs(hs[k]/(ts[k]*(3-2*ts[k]))-1) for k in range(401)),4))
w = mpc('0.004','0.003')
Lf = lambda a,b,c: (4*U(a)+U(b)+U(c))/6
print("direct torus means at w =", mp.nstr(w,4))
mp.dps = 20
print("  <1/L>      - series:", mp.nstr(abs(mean_torus(w, lambda a,b,c: 1/Lf(a,b,c))-Fser(w)),3))
print("  <u0/L>     - series:", mp.nstr(abs(mean_torus(w, lambda a,b,c: U(a)/Lf(a,b,c))-(1-Tser(w))),3))
print("  <u0^2/L>   - 1     :", mp.nstr(abs(mean_torus(w, lambda a,b,c: U(a)**2/Lf(a,b,c))-1),3))
print("  <u1^2/L>-(4-3F)    :", mp.nstr(abs(mean_torus(w, lambda a,b,c: U(b)**2/Lf(a,b,c))-(4-3*Fser(w))),3))
print("  <u1u2/L>-(3F-2)    :", mp.nstr(abs(mean_torus(w, lambda a,b,c: U(b)*U(c)/Lf(a,b,c))-(3*Fser(w)-2)),3))
