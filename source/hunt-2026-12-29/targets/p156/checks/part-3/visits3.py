"""Visits of the Z^2-orbit T^n(x,y)=(x+n1*w1, y+n2*w2), n in [0,N]^2, to thin neighbourhoods of level curves of
v=cos(2 pi x)+a cos(2 pi y)+b cos(2 pi (x+y)).  Three visits are forced by solving v(T^{n_i} z)=e (i=1,2,3) for (x,y,e)
with Newton's method; then all visits are counted.  Numerical test only, not part of any proof."""
import numpy as np, sys
rng=np.random.default_rng(3)
P=2*np.pi
def v(X,Y,a,b): return np.cos(P*X)+a*np.cos(P*Y)+b*np.cos(P*(X+Y))
def newton(n,w1,w2,a,b):
    m=1+abs(a)+abs(b)
    u=np.array([rng.random(),rng.random(),rng.uniform(-m,m)])
    for _ in range(60):
        X=u[0]+n[:,0]*w1; Y=u[1]+n[:,1]*w2
        f=v(X,Y,a,b)-u[2]
        if np.max(abs(f))<1e-13: return u
        vx=-P*np.sin(P*X)-P*b*np.sin(P*(X+Y)); vy=-P*a*np.sin(P*Y)-P*b*np.sin(P*(X+Y))
        try: s=np.linalg.solve(np.stack([vx,vy,-np.ones(3)],axis=1),f)
        except np.linalg.LinAlgError: return None
        k=np.linalg.norm(s)
        if k>0.2: s*=0.2/k
        u=u-s
    return None
g=(np.sqrt(5)-1)/2; s2=np.sqrt(2)-1; s3=np.sqrt(3)-1; c=2**(1/3)-1
freqs={'golden,sqrt2':(g,s2),'golden,golden':(g,g),'sqrt3,cbrt2':(s3,c)}
trials=int(sys.argv[1]) if len(sys.argv)>1 else 1000
for name,(w1,w2) in freqs.items():
    for a,b in ((0.5,2.0),(2.0,0.3),(0.7,0.4)):
        out=[]
        for N in (30,100,300):
            k=np.arange(N+1); best={2:0,3:0,4:0}; ok=0
            for _ in range(trials):
                n=rng.integers(0,N+1,size=(3,2)).astype(float)
                if len({tuple(r) for r in n})<3: continue
                u=newton(n,w1,w2,a,b)
                if u is None or abs(u[2])>1+abs(a)+abs(b): continue
                ok+=1
                X=(u[0]+k*w1)[:,None]; Y=(u[1]+k*w2)[None,:]
                d=abs(v(X,Y,a,b)-u[2])
                for p in best: best[p]=max(best[p],int((d<=max(N**(-float(p)),1e-10)).sum()))
            out.append((N,ok,best[2],best[3],best[4]))
        print(name,'a=',a,'b=',b,' (N, solved, max visits for delta=N^-2, N^-3, N^-4):',out,flush=True)
