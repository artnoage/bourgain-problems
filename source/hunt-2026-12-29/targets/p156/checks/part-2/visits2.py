"""Visits of orbits of T(x,y)=(x+tau*y+w1, y+w2) to thin neighbourhoods of level curves of v=cos(2 pi x)+a cos(2 pi y).
Three visits are forced by solving v(T^{j_i} z)=e (i=1,2,3) for (x,y,e) with Newton's method; then all visits are counted.
Numerical test only, not part of any proof."""
import numpy as np, sys
rng=np.random.default_rng(1)
P=2*np.pi
def orbit(x,y,tau,w1,w2,j):
    return x+tau*j*y+j*w1+tau*j*(j-1)/2*w2, y+j*w2
def v(x,y,a): return np.cos(P*x)+a*np.cos(P*y)
def F(u,js,tau,w1,w2,a):
    X,Y=orbit(u[0],u[1],tau,w1,w2,js); return v(X,Y,a)-u[2]
def J(u,js,tau,w1,w2,a):
    X,Y=orbit(u[0],u[1],tau,w1,w2,js)
    vx=-P*np.sin(P*X); vy=-P*a*np.sin(P*Y)
    return np.stack([vx,vx*tau*js+vy,-np.ones(3)],axis=1)
def newton(js,tau,w1,w2,a):
    u=np.array([rng.random(),rng.random(),rng.uniform(-1-abs(a),1+abs(a))])
    for _ in range(60):
        f=F(u,js,tau,w1,w2,a)
        if np.max(abs(f))<1e-13: return u
        try: s=np.linalg.solve(J(u,js,tau,w1,w2,a),f)
        except np.linalg.LinAlgError: return None
        n=np.linalg.norm(s); lim=0.1/(1+tau*js.max())
        if n>0.2: s*=0.2/n
        u=u-s
    return u if np.max(abs(F(u,js,tau,w1,w2,a)))<1e-11 else None
g=(np.sqrt(5)-1)/2
maps={'skew':(1,0.0,g),'skew2':(1,0.0,np.sqrt(2)-1),'rot':(0,np.sqrt(2)-1,np.sqrt(3)-1),'rot2':(0,2**(1/3)-1,4**(1/3)-1)}
trials=int(sys.argv[1]) if len(sys.argv)>1 else 3000
for name,(tau,w1,w2) in maps.items():
    for a in (0.5,2.0,1.0):
        out=[]
        for N in (100,400,1600):
            jj=np.arange(N+1); best={2:0,2.5:0,3:0}; ok=0
            for _ in range(trials):
                js=np.sort(rng.choice(N+1,3,replace=False)).astype(float)
                u=newton(js,tau,w1,w2,a)
                if u is None or abs(u[2])>1+abs(a): continue
                ok+=1
                X,Y=orbit(u[0],u[1],tau,w1,w2,jj); d=abs(v(X,Y,a)-u[2])
                for p in best: best[p]=max(best[p],int((d<=max(N**(-float(p)),1e-9)).sum()))
            out.append((N,ok,best[2],best[2.5],best[3]))
        print(name,'a=',a,' (N, solved, max visits for delta=N^-2, N^-2.5, N^-3):',out,flush=True)
