import mpmath as mp, sys
from p1table import delta,solveP
mp.mp.dps=100; pi=mp.pi; j=mp.mpc(0,1); dl=mp.mpf(1)/4
def I(e,t):
    f=lambda m1,m2,l1,l2: m1**-e[0]*m2**-e[1]*l1**-e[2]*l2**-e[3]
    lg=mp.log
    def neg(x): a,b=lg(x),lg(t+x); return f(a-j*pi,b-j*pi,a+j*pi,b+j*pi)
    def mid(s): a,b=lg(s),lg(t-s); return f(a,b-j*pi,a,b+j*pi)
    def pos(y): a,b=lg(t+y),lg(y); return f(a,b,a,b)
    # y in (0,dl) resp dl-t ; split at decades around t
    pts=lambda T:[mp.mpf(0)]+[p for p in [t*mp.mpf(10)**k for k in range(-40,300,3)] if p<T]+[T]
    q=lambda g,T: mp.quad(g,pts(T))
    sm=[mp.mpf(0)]+[t*mp.mpf(10)**(-k) for k in range(40,0,-2)]+[t/2]
    mm=mp.quad(mid,sm)+mp.quad(lambda y: f(lg(t-y),lg(y)-j*pi,lg(t-y),lg(y)+j*pi),sm)
    return (q(neg,dl)+mm+q(pos,dl-t))/(2*pi)
for e in [(1,0,0,1),(1,0,1,1)]:
    P=[mp.mpmathify(complex(0)) for _ in range(3)]; ex=solveP(delta(*e)); P=[mp.mpc(*[mp.mpf(str(x.evalf(50))) for x in (z.as_real_imag())]) for z in ex]
    Ls=[-40,-50,-60,-75]; ts=[mp.exp(L) for L in Ls]; t0=mp.exp(-200)
    I0=I(e,t0); vals=[(I(e,t)-I0)/t for t in ts]
    p=lambda L: sum(P[k]/mp.mpf(L)**(k+3) for k in range(3))
    for a in range(3): print(e,Ls[a],Ls[a+1],mp.nstr(vals[a]-vals[a+1],8),mp.nstr(p(Ls[a])-p(Ls[a+1]),8),flush=True)
