import math, sys, time
from plane_norms import *
def farey_polygon(prims):
    vec=set()
    for (a,b) in prims:
        for (x,y) in ((a,b),(b,a)):
            for s in (1,-1):
                for t in (1,-1): vec.add((s*x,t*y))
    vec=sorted(vec,key=lambda v: math.atan2(v[1],v[0]))
    p=(0,0); poly=[]
    for v in vec:
        poly.append(p); p=(p[0]+v[0],p[1]+v[1])
    assert p==(0,0)
    return poly
fam=[[(1,0)],[(1,0),(1,1)],[(1,0),(1,1),(1,2)],[(1,0),(1,1),(1,2),(1,3)],[(1,0),(1,1),(1,2),(1,3),(2,3)],
     [(1,0),(1,1),(1,2),(1,3),(2,3),(1,4)],[(1,0),(1,1),(1,2),(1,3),(2,3),(1,4),(3,4)]]
print("convex lattice polygons with the primitive vectors as edges, W = all vertices")
for pr in fam:
    poly=farey_polygon(pr); pts=lattice_points(poly); check_pts(poly,pts)
    t=time.time(); u,l,g,it=norm(pts,poly,over=4,iters=6000)
    print(f"n={len(poly):2d}  lattice points={len(pts):4d}  {l:.4f} <= N <= {u:.4f}  grid {tuple(int(x) for x in g)}, it {it}, {time.time()-t:.0f}s",flush=True)
print("parabola polygons, more iterations")
for n in (4,6,8,12,16,20):
    poly=[(k,k*k) for k in range(n)]
    pts=lattice_points(poly)
    t=time.time(); u,l,g,it=norm(pts,poly,over=5 if n<=12 else 3,iters=12000 if n<=12 else 5000)
    print(f"n={n:2d}  lattice points={len(pts):4d}  {l:.4f} <= N <= {u:.4f}  grid {tuple(int(x) for x in g)}, it {it}, {time.time()-t:.0f}s",flush=True)
