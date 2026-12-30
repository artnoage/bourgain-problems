"""P1: (3.7), (3.9) for the almost Mathieu operator with frequency p/q (convergent of omega).

On Z/qZ the matrix h(x) has q eigenvalues E_1<...<E_q.  (3.9) says N(E(x+a w)) = 1-2||x+a w||,
so E(x+a p/q) must be the eigenvalue whose rank is the rank of 1-2||x+a p/q|| among a in Z/q.
We take a=0, i.e. Psi_x := eigenvector of that rank, and test
   S(x) = sup_n |Psi_x(n)| kappa(x)^2 exp(gamma_2 |n|),   gamma_2 = (1/2) log lam,
   kappa(x) = min_m ||2x-m w|| (1+|m|)^tau.
A wrong label formula would put the centre of Psi_x at a random place and S would be astronomically large.
"""
import numpy as np, sys
tau=1.01
def convergents(a):
    pm1,pm=1,0; qm1,qm=0,1; out=[]
    for ak in a:
        pn=ak*pm+pm1; qn=ak*qm+qm1
        out.append((pn,qn)); pm1,pm=pm,pn; qm1,qm=qm,qn
    return out
def dist(x): 
    x=np.asarray(x,dtype=float); return np.abs(x-np.round(x))
def run(lam,p,q,xs,tag):
    n=np.arange(-(q//2),q-q//2)
    ang=((n*p)%q)/q
    m=np.arange(-(q//2)+1,q//2)
    mang=((m*p)%q)/q
    g2=0.5*np.log(lam); L=np.log(lam)
    res=[]
    for x in xs:
        H=np.diag(2*lam*np.cos(2*np.pi*(x+ang)))
        i=np.arange(q-1); H[i,i+1]=1; H[i+1,i]=1; H[0,q-1]=1; H[q-1,0]=1
        w,v=np.linalg.eigh(H)
        lab=1-2*dist(x+ang)
        rank=np.argsort(np.argsort(lab))
        j=rank[q//2]          # a=0
        psi=np.abs(v[:,j])
        kap=np.min(dist(2*x-mang)*(1+np.abs(m))**tau)
        mm=m[np.argmin(dist(2*x-mang)*(1+np.abs(m))**tau)]
        # floating point: only |psi|>1e-13 is meaningful
        ok=psi>1e-13
        S=np.max(psi[ok]*np.exp(g2*np.abs(n[ok])))*kap**2
        S1=np.max(psi[ok]*np.exp(g2*np.abs(n[ok])))
        cen=n[np.argmax(psi)]
        # decay rate far away from 0 and -mm
        res.append((x,kap,mm,cen,S1,S,w[j]))
    res=np.array(res)
    print("%s lam=%.2f p/q=%d/%d  #x=%d  max S=%.3g  max over x of sup|Psi|e^{g2|n|}=%.3g   max|centre|=%d"%(tag,lam,p,q,len(xs),res[:,5].max(),res[:,4].max(),np.abs(res[:,3]).max()))
    return res
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for a,name in (([1]*15,"golden"),([1,1,8,1,1,1,12,1,1,2],"larger a_k")):
        c=convergents(a); p,q=c[-1]
        if q>1700: p,q=c[-2]
        for lam in (1.2,1.5,2.0,4.0):
            xs=rng.random(60)
            run(lam,p,q,xs,name+" random")
            # near resonances 2x = m w + eta
            xs=[]
            for m in range(-12,13):
                for e in (1e-1,1e-2,1e-3,1e-4,1e-6,1e-8):
                    xs.append((((m*p)%q)/q+e)/2)
            r=run(lam,p,q,np.array(xs),name+" near-resonant")
