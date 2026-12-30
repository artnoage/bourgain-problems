import sys
from findfold import *
from nonreal_pos import node
from multiprocessing import Pool
def f(s):
    try:
        C=cf(par(s)); w,lo,hi=alllevels(C); off=[x for x in w if abs(abs(x)-1)>=1e-12 and abs(x-1)>1e-9]
        if not off: return None
        w1=min(off,key=lambda x:abs(abs(x)-1)); X,Y,e=node(C,w1)
        return s,float(abs(abs(w1)-1)),float(abs(mp.log(abs(X)))+abs(mp.log(abs(Y))))
    except Exception: return None
if __name__=="__main__":
    with Pool(3) as P: R=[x for x in P.map(f,range(3000,4200),chunksize=8) if x]
    print(" ".join(str(x[0]) for x in sorted(R,key=lambda x:x[1]) if x[1]<.05 and x[2]>.3))
