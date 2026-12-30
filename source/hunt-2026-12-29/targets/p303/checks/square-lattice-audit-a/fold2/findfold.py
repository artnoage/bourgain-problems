"""random coins of the A_2 stratum (normal form (a,T), Re T_2 = vv^T, sigma = +1): critical levels w; r = number of levels on the circle (the A_2 level counts twice), distance of the A_2 level (w=1) from the others,
distance of the non-real pairs from the circle.  Wanted: a fold point with few real critical points and a non-real pair very close to the circle."""
import random, sys
from nf import *
from crit import alllevels
from multiprocessing import Pool
mp.mp.dps=50
def par(seed):
    rd=random.Random(seed); q=lambda x: mp.mpf(round(x,2))
    return dict(a=q(rd.uniform(.3,.95)),v1=q(rd.uniform(.3,1.8)),v2=q(rd.choice((1,-1))*rd.uniform(.3,1.8)),tau=q(rd.choice((1,-1))*rd.uniform(.2,1.8)),x=(q(rd.uniform(-1.5,1.5)),q(rd.uniform(-1.5,1.5))),y=(q(rd.uniform(-1.5,1.5)),q(rd.uniform(-1.5,1.5))),T00=q(rd.uniform(-2.5,2.5)))
def cf(p): return coin(p['a'],Tmat(p['v1']**2,p['v1']*p['v2'],p['tau'],p['v2']**2,p['x'],p['y'],p['T00']))
def job(seed):
    p=par(seed); C=cf(p)
    try: w,lo,hi=alllevels(C)
    except Exception as e: return None
    d=sorted(abs(x-1) for x in w); on=[x for x in w if abs(abs(x)-1)<1e-12]; off=[abs(abs(x)-1) for x in w if abs(abs(x)-1)>=1e-12]
    # the double zero at w=1 is found up to 1e-20 or so
    near=[x for x in w if abs(x-1)<1e-9]; on=[x for x in on if abs(x-1)>=1e-9]; gap=min([abs(x-y) for i,x in enumerate(on) for y in on[:i]]+[9])
    return seed,len(near),len(on)+len(near),float(d[2]),float(min(off)) if off else 9.,float(gap),lo,hi
if __name__=="__main__":
    with Pool(7) as P: R=[x for x in P.map(job,range(int(sys.argv[1])),chunksize=4) if x]
    from collections import Counter
    print("order at w=1:",Counter(x[1] for x in R)," r (with the double level):",Counter(x[2] for x in R)," lowest/highest exponents",Counter((x[6],x[7]) for x in R))
    G=[x for x in R if x[1]==2 and x[3]>.03 and x[5]>1e-3]
    for r in (8,10,12,14,16):
        g=sorted([x for x in G if x[2]==r],key=lambda x:x[4])[:3]
        for x in g: print("r",r,"seed",x[0],"next level at distance %.3g"%x[3],"non-real pair: | |w|-1 | = %.3g"%x[4],"smallest gap of the other levels %.3g"%x[5])
