# grid check for vortex_spec.py: second grid (other length, other number of points)
import numpy as np
src=open('vortex_spec.py').read().split("for m,lm in")[0]
for L,N in [(16.,110),(30.,200)]:
    ns={}
    s=src.replace("L=22.,N=140","L=%g,N=%d"%(L,N)).replace("L2=22.**2","L2=%g**2"%L)
    exec(s,ns)
    print("grid L=%g N=%d"%(L,N))
    for m,lm in [(1,5),(2,8)]: ns['report'](m,lm)
