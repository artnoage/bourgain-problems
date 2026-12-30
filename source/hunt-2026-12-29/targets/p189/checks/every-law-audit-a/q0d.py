# q_0 on the logarithmic grid, refinement h -> 0 (convergence check of q0b.py)
from q0b import q0
for s,p in [(0.1,.5),(0.3,.5),(1,.5),(2,.5),(0.1,.1),(0.3,.1),(1,.1),(2,.1)]:
    r=[]
    for h,L in [(0.02,30),(0.01,30),(0.005,30),(0.0025,30),(0.00125,30),(0.00125,45)]:
        q,N=q0(s,p,h,L); r.append("%.6f"%q)
    print("sigma=%g p=%g  h=.02,.01,.005,.0025,.00125 (L=30), .00125 (L=45):"%(s,p)," ".join(r),flush=True)
