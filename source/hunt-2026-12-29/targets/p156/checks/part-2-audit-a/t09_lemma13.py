# Lemma 13 seen from the other side: for a branch zeta(Y) of {v=e} near z_0 and degree d find the polynomial Q, ||Q||=1,
# with the smallest sup over |Y|<=l (complex branches included), and look how fast this inf goes to 0 with l.
import numpy as np
rng=np.random.default_rng(11)
def v(x,y,a): return np.cos(2*np.pi*x)+a*np.cos(2*np.pi*y)
def branch(x0,y0,e,Y,a,sgn):
    # solve cos(2 pi x) = e - a cos(2 pi y): follow the branch continuously from the solution closest to x0
    c=e-a*np.cos(2*np.pi*(y0+Y))
    w=np.arccos(c.astype(complex))/(2*np.pi)
    # all solutions +-w+n ; continuity
    out=np.zeros(len(Y),complex); mid=len(Y)//2
    def cand(w0): return np.array([s*w0+n for s in (1,-1) for n in (-1,0,1,2)])
    k=cand(w[mid]); j=np.argsort(np.abs(k-x0)); out[mid]=k[j[0 if sgn>0 else min(1,len(j)-1)]]
    for rngi in (range(mid+1,len(Y)),range(mid-1,-1,-1)):
        prev=mid; prev2=None
        for i in rngi:
            k=cand(w[i]); 
            pred=out[prev] if prev2 is None else 2*out[prev]-out[prev2]
            out[i]=k[np.argmin(np.abs(k-pred))]; prev2=prev; prev=i
    return out-x0
for a in (0.5,0.9,1.0):
  for d in (1,2,3):
    res=[]
    exps=[(i,j) for i in range(d+1) for j in range(d+1-i)]
    ls=[0.08,0.04,0.02] if d>1 else [0.04,0.01,0.0025]
    mins=[1e9]*len(ls)
    arg=[None]*len(ls)
    crit=[(0,0),(0.5,0.5),(0,0.5),(0.5,0)]
    for it in range(12000):
        r=rng.random()
        if r<0.5:
            c=crit[rng.integers(4)]; x0,y0=[t+rng.normal()*10.0**rng.uniform(-4,-1) for t in c]; e=v(x0,y0,a)
            if r<0.15: x0,y0=c; e=v(x0,y0,a)
            elif r<0.25: x0,y0=c; e=v(x0,y0,a)+rng.normal()*10.0**rng.uniform(-6,-1)
        else: x0,y0=rng.random(2); e=v(x0,y0,a)
        for il,l in enumerate(ls):
            Y=l*np.cos(np.pi*(np.arange(41))/40)[::-1]
            Xb=branch(x0,y0,e,Y,a,1 if rng.random()<0.8 else -1)
            if np.max(np.abs(Xb))>0.3: continue
            A=np.array([Y**i*Xb**j for (i,j) in exps]).T
            u,s,vh=np.linalg.svd(A); q=vh[-1].conj(); q=q/np.max(np.abs(q))
            m=np.max(np.abs(A@q))
            if m<mins[il]: mins[il]=m; arg[il]=(round(float(x0),4),round(float(y0),4),round(float(e),5))
    ex=[np.log(mins[i]/mins[i+1])/np.log(ls[i]/ls[i+1]) for i in range(len(ls)-1)]
    print(f"a={a} d={d}: inf over (z0,e,branch,Q) of sup|Q| on |Y|<=l:",[f"{m:.2e}" for m in mins]," l=",ls," local exponents",[round(t,2) for t in ex]," at",arg[-1])
