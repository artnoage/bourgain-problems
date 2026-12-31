"""Illustration for Section 4 of the report (floating point, NOT part of any proof).
For a finite set W of lattice points of a convex lattice polygon P compute upper and lower bounds for
   N(W,P) = min { ||mu|| : mu complex measure on T^2, mu^ = 1_W on P cap Z^2 }.
Upper bound: a measure on a grid (it satisfies the conditions exactly up to rounding).
Lower bound: dual trigonometric polynomial with spectrum in P, normalised by its grid maximum, times cos(pi d1/G1)cos(pi d2/G2)
(d_i = half width of P; estimate of Ehlich and Zeller).
"""
import numpy as np, sys, math

def lattice_points(poly):
    # poly: vertices of convex polygon, counterclockwise
    xs=[p[0] for p in poly]; ys=[p[1] for p in poly]
    pts=[]
    n=len(poly)
    for x in range(min(xs),max(xs)+1):
        lo,hi=-10**18,10**18
        for i in range(n):
            (x1,y1),(x2,y2)=poly[i],poly[(i+1)%n]
            # left of edge: (x2-x1)*(y-y1)-(y2-y1)*(x-x1)>=0
            a=x2-x1; c=(y2-y1)*(x-x1)
            # a*(y-y1)>=c
            if a>0: lo=max(lo, y1+(-((-c)//a)))
            elif a<0: hi=min(hi, y1+ ((-c)//(-a)) if True else 0)
            else:
                if -c<0: lo,hi=1,0
        for y in range(lo,hi+1): pts.append((x,y))
    return pts

def check_pts(poly,pts):
    n=len(poly)
    S=set(pts)
    xs=[p[0] for p in poly]; ys=[p[1] for p in poly]
    T=set()
    for x in range(min(xs),max(xs)+1):
        for y in range(min(ys),max(ys)+1):
            if all((poly[(i+1)%n][0]-poly[i][0])*(y-poly[i][1])-(poly[(i+1)%n][1]-poly[i][1])*(x-poly[i][0])>=0 for i in range(n)):
                T.add((x,y))
    assert S==T,(len(S),len(T))

def goodsize(n):
    m=1
    while True:
        k=n
        for p in (2,3,5):
            while k%p==0: k//=p
        if k==1: return n
        n+=1

def norm(P,W,over=4,iters=4000,tol=2e-3,gamma=None,verbose=False):
    P=np.array(P); W=np.array(W)
    mn=P.min(0); P=P-mn; W=W-mn
    wid=P.max(0)
    G1=goodsize(max(4,over*(wid[0]+1))); G2=goodsize(max(4,over*(wid[1]+1)))
    G=G1*G2
    mask=np.zeros((G1,G2),bool); mask[P[:,0],P[:,1]]=True
    tgt=np.zeros((G1,G2)); tgt[W[:,0],W[:,1]]=1/math.sqrt(G)
    fft=lambda m: np.fft.fft2(m)/math.sqrt(G)
    ifft=lambda m: np.fft.ifft2(m)*math.sqrt(G)
    def proj(m):
        h=fft(m); h[mask]=tgt[mask]; return ifft(h)
    fac=math.cos(math.pi*(wid[0]/2)/G1)*math.cos(math.pi*(wid[1]/2)/G2)
    z=proj(np.zeros((G1,G2),complex))
    if gamma is None: gamma=np.abs(z).max()*0.3
    best_u=np.inf; best_l=0
    for k in range(iters):
        a=np.abs(z); s=np.maximum(a-gamma,0)
        x=np.where(a>0,z*(s/np.where(a>0,a,1)),0)
        y=proj(2*x-z)
        z=z+y-x
        if k%50==49:
            u=np.abs(proj(x)).sum(); u2=np.abs(y).sum()
            best_u=min(best_u,u,u2)
            d=(z-(y-x)-x)/gamma      # subgradient of the l1 norm at x
            h=fft(d); hh=np.where(mask,h,0); p=ifft(hh); sup=np.abs(p).max()
            val=abs((hh*tgt).sum())/sup
            best_l=max(best_l,val*fac)
            if verbose and k%500==499: print(k+1,best_u,best_l)
            if best_u-best_l/fac<tol*best_u: break
    return best_u,best_l,(G1,G2),k+1

if __name__=="__main__":
    print("parabola polygons conv{(k,k^2): 0<=k<n}, W = all n vertices")
    for n in (3,4,5,6,7,8,9,10,11,12):
        poly=[(k,k*k) for k in range(n)]
        pts=lattice_points(poly); check_pts(poly,pts)
        u,l,g,it=norm(pts,poly,over=4 if n<=10 else 3)
        print(f"n={n:2d}  lattice points={len(pts):4d}  {l:.4f} <= N <= {u:.4f}   grid {g}, iterations {it}",flush=True)
