# Lemma S.3 / (S.12): sup of (E-(M0/4) log max<o_i>)/r and of (E-(M0/4) sum log<o_i>)/r, scaled parameters and real ones.
# The largest E for given (w,w') is attained for slope C_*(1+t)^al on [log w', log w].
import mpmath as mp, random, math
mp.mp.dps=50
def Emax(lw1,lw,Cs,al):
    return Cs*((1+lw)**(al+1)-(1+lw1)**(al+1))/(al+1)
random.seed(3)
def test(M0,Cs,al,samples=60000):
    best=-mp.inf; arg=None
    C2=None
    for it in range(samples):
        r=random.choice([4,5,6,8,10,16,30,100,1000,10**4,10**6,10**9])
        lo=mp.mpf(random.choice([random.uniform(0,3),random.uniform(0,30),random.uniform(0,300),10**random.uniform(0,12)]))   # log max |o|
        # |c|>=max|o|: log w' = lo + extra
        extra=mp.mpf(random.choice([0,0,random.uniform(0,2),random.uniform(0,50),float(lo),float(lo)*random.random(),10**random.uniform(0,10)]))
        lc=lo+extra
        k=random.choice([1,2,r-2,max(1,(r-2)//2)])       # number of letters equal to o (the others are 0)
        lw=lc+mp.log1p(k*mp.exp(-extra))                 # |n|=|c|+k|o|
        E=Emax(lc,lw,Cs,al)
        v=(E-mp.mpf(M0)/4*lo)/r                          # with (S.12): only the largest o counts
        if v>best: best=v; arg=(r,mp.nstr(lo,5),mp.nstr(extra,5),k)
    return best,arg
for (M0,Cs,al) in [(8,8,0.0),(8,8,0.5),(8,80,0.5),(8,8,0.9),(8,80,0.9),(10**15,10**15,0.5),(10**15,10**17,0.5),(10**15,10**15,0.9)]:
    b,a=test(M0,mp.mpf(Cs),mp.mpf(al),20000)
    print("M0=%g C_*=%g al=%g: sup (E-(M0/4)log o)/r = %s at (r,log o,log(c/o),k)=%s"%(M0,Cs,al,mp.nstr(b,6),a))
# al=1 (excluded): the quotient must be unbounded if C_* is large
for lo in (10,100,1000,10**4,10**5):
    M0=8;Cs=80;al=mp.mpf(1);r=4
    lw=lo+mp.log(3); E=Emax(mp.mpf(lo),lw,mp.mpf(Cs),al)
    print("alpha=1, n=3c,o1=o2=c, log c=%d: E-(M0/4)(log o1+log o2)=%s"%(lo,mp.nstr(E-mp.mpf(M0)/2*lo,6)))
