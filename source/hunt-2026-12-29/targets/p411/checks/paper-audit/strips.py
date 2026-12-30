# Lemma 7.1: in a convex strip Theta_- <= y <= Theta_+ (both convex, thickness < eta, no segment of length >= eta)
# check: no 4 different lattice points forming p2-p1=p4-p3 ; count of points vs L^{0.78}
import numpy as np
from collections import Counter
om=(np.sqrt(5)-1)/2
rng=np.random.default_rng(3)
def longest_segment(tm,tp,J,m=400):
    # longest segment inside the strip: for each pair of abscissae a<b choose best heights; crude: sample chords tangent to tp from above
    xs=np.linspace(J[0],J[1],m); lo=tm(xs); hi=tp(xs)
    best=0
    # for slope s: segment y=s x + c inside strip on interval: need lo<=s x+c<=hi. scan slopes = derivative of tp
    d=np.gradient(hi,xs)
    for i in range(0,m,4):
        for sl in (d[i],):
            c=(hi-sl*xs).min()          # line touching tp from below
            ok=(lo-sl*xs)<=c+1e-15
            k=i
            if not ok[i]: continue
            a=i
            while a>0 and ok[a-1]: a-=1
            b=i
            while b<m-1 and ok[b+1]: b+=1
            best=max(best,(xs[b]-xs[a])*np.hypot(1,sl))
    return best
bad=0; tot=0; mx=0
for trial in range(4000):
    L=int(rng.integers(20,200))
    ks=np.arange(1,2*L+1); eta=np.abs(ks*om-np.round(ks*om)).min()
    # curvature so large that no segment of length eta: strip of thickness t under parabola curvature kappa has chord 2 sqrt(2 t/kappa)
    kap=rng.uniform(0.5,8); x0=rng.uniform(0,1); y0=rng.uniform(0,0.5); sl=rng.uniform(-1,1)
    t=eta**2*kap/8*rng.uniform(0.3,0.95)
    tm=lambda x: y0+sl*(x-x0)+kap/2*(x-x0)**2
    tp=lambda x: tm(x)+t*(1+0.2*(x-x0)**2)
    th=rng.uniform(0,1,2)
    n=np.arange(-L,L+1)
    X=(th[0]+n*om)%1; Y=(th[1]+n*om)%1
    # collect lattice points in strip
    pts=[]
    Ys=np.sort(Y)
    for x in X:
        a,b=tm(x),tp(x)
        if b<0 or a>1: continue
        i=np.searchsorted(Ys,a); 
        while i<len(Ys) and Ys[i]<=b:
            pts.append((x,Ys[i])); i+=1
    pts=np.array(pts); 
    if len(pts)<3: continue
    tot+=1; mx=max(mx,len(pts))
    D=(pts[:,None,:]-pts[None,:,:]).reshape(-1,2)
    D=D[(np.abs(D).sum(1)>1e-12)]
    c=Counter(map(tuple,np.round(D,9)))
    if max(c.values())>2: bad+=1
print("strips with >=3 points:",tot,"max points",mx,"violations of 'at most two points per difference vector':",bad)
