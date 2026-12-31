import glob,re,sys
from math import sqrt
for tag in ("N3M2","N4M1"):
    for e in ("1e-2","1e-3","1e-4","1e-5","1e-6"):
        w=[]
        for f in glob.glob("res/%s_%s_*.txt"%(tag,e)):
            for l in open(f):
                p=l.split()
                if len(p)==4: w.append(float(p[1]))
        if not w: continue
        w.sort(); n=len(w); E=float(e)
        print("%s eps=%s n=%d median=%.2e (=%.1f eps)  90%%=%.2e max=%.2e | fraction osc > c*sqrt(eps): "%(tag,e,n,w[n//2],w[n//2]/E,w[int(.9*n)],w[-1]),
          "  ".join("c=%g: %.3f"%(c,sum(x>c*sqrt(E) for x in w)/n) for c in (1,3,10,30)),
          "| osc>0.01: %.3f osc>0.1: %.3f"%(sum(x>.01 for x in w)/n,sum(x>.1 for x in w)/n))
