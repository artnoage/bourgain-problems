# Test of derivation (B): in a strip Theta_- <= y <= Theta_+ with both functions convex, points of which
# no two are joined by a segment inside the strip form a strictly convex chain; so every difference
# vector occurs at most once.  Random strips; greedy choice of points.  Evidence only.
import numpy as np
rng=np.random.default_rng(411)
def conv(a,x):
    # convex piecewise combination on [0,1]
    return a[0]*(x-a[1])**2+a[2]*np.abs(x-a[3])+a[4]*np.exp(3*a[5]*(x-.5))+a[6]*x
def inside(p,q,lo,hi,t):
    x=p[0]+t*(q[0]-p[0]); y=p[1]+t*(q[1]-p[1])
    return np.all((y>=lo(x)-0)&(y<=hi(x)+0))
t=np.linspace(0,1,801)
strips=0; chains=0; bad_slope=0; bad_diff=0; sizes=[]
for trial in range(400):
    a=np.array([rng.uniform(0,3),rng.uniform(0,1),rng.uniform(0,1),rng.uniform(0,1),rng.uniform(0,.5),rng.uniform(-1,1),rng.uniform(-1,1)])
    b=np.array([rng.uniform(0,3),rng.uniform(0,1),rng.uniform(0,1),rng.uniform(0,1),rng.uniform(0,.5),rng.uniform(-1,1),rng.uniform(-1,1)])
    w=10**rng.uniform(-3,-1)
    lo=lambda x:conv(a,x)
    # upper function: lo + small convex positive function
    hi=lambda x:conv(a,x)+w*(0.05+conv(b,x)-min(0,np.min(conv(b,np.linspace(0,1,400)))))
    pts=[]
    for k in range(400):
        x=rng.uniform(0,1); y=lo(x)+rng.uniform(0,1)*(hi(x)-lo(x))
        if all(not inside(p,(x,y),lo,hi,t) for p in pts): pts.append((x,y))
    pts.sort(); strips+=1
    if len(pts)<3: continue
    chains+=1; sizes.append(len(pts))
    P=np.array(pts); s=np.diff(P[:,1])/np.diff(P[:,0])
    if np.any(np.diff(s)<=0): bad_slope+=1
    D=[tuple(P[j]-P[i]) for i in range(len(P)) for j in range(i+1,len(P))]
    D=np.array(sorted(D)); 
    if len(D)>1 and np.min(np.max(np.abs(np.diff(D,axis=0)),axis=1))<1e-13: bad_diff+=1
print("strips",strips,"chains with >=3 points",chains,"largest",max(sizes),"mean",np.mean(sizes))
print("violations: slopes",bad_slope," equal differences",bad_diff)
