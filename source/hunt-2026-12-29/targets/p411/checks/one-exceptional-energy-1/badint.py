"""(H3'): maximal number of pairwise disjoint intervals in [-M,M] with loss >= T at (x,e) (one phase), Auditor 1. Not a proof.
loss(X) = |X| L(e) - log||M_X(x,e)||.  Energies: eigenvalues of h(x0); phases: x0 + random shift, random x, and the most
resonant phases (x0 - k om close to the other class)."""
from phases import *
def lyap(P,e,y=0.0,n=200000,x=0.1234):
    xs=x+om*np.arange(n); z=xs+1j*y
    v=sum(c*np.cos(tp*k*z)+d*np.sin(tp*k*z) for k,c,d in P.c)
    a,b=1.0+0j,0.3+0j; s=0.0
    for t in (e-v):
        a,b=t*a-b,a; m=max(abs(a),abs(b)); a/=m;b/=m; s+=np.log(m)
    return s/n
def maxdisjoint(P,x,e,L,M,T):
    n=np.arange(-M,M+1); t=e-P.v(x+n*om); K=len(n)
    # mats[a] = M_[a,b] for all a<=b, updated in b
    A=np.zeros((K,2,2)); lg=np.zeros(K); last=-1; cnt=0
    for b in range(K):
        B=np.array([[t[b],-1.0],[1.0,0.0]])
        A[b]=np.eye(2); lg[b]=0
        A[:b+1]=np.einsum('ij,ajk->aik',B,A[:b+1])
        nr=np.sqrt((A[:b+1]**2).sum((1,2))); A[:b+1]/=nr[:,None,None]; lg[:b+1]+=np.log(nr)
        a=np.arange(b+1); loss=(b-a+1)*L-lg[:b+1]
        if last+1<=b and np.max(loss[last+1:])>=T: cnt+=1; last=b      # greedy: optimal for disjoint intervals
    return cnt
if __name__=="__main__":
    rng=np.random.default_rng(3)
    pots=[Pot("non-even: 5cos(2pi x)+0.75 sin(4pi x)",[(1,5.0,0),(2,0,0.75)]),
          Pot("acceleration two: 6cos(4pi x)+0.5 cos(2pi x+1)",[(2,6.0,0),(1,0.5*np.cos(1),-0.5*np.sin(1))])]
    M=50
    for P in pots:
        print(P.name)
        for T in (6.0,10.0):
            hist={}
            for trial in range(40):
                x0=rng.random(); N=40; n=np.arange(-N,N+1); H=np.diag(P.v(x0+n*om))+np.diag(np.ones(2*N),1)+np.diag(np.ones(2*N),-1)
                w,V=np.linalg.eigh(H); cen=n[np.argmax(abs(V),axis=0)]; k=np.argmin(abs(cen)); e=w[k]; L=lyap(P,e,n=20000)
                cand=[x0+rng.integers(-30,31)*om for _ in range(3)]+[rng.random() for _ in range(3)]
                for x in cand:
                    c=maxdisjoint(P,x,e,L,M,T); hist[c]=hist.get(c,0)+1
            print("   T=%g histogram of the maximal number of disjoint bad intervals:"%T,dict(sorted(hist.items())),flush=True)
        # slopes of L(e,.) for energies of the spectrum
        for trial in range(3):
            x0=rng.random(); N=40; n=np.arange(-N,N+1); H=np.diag(P.v(x0+n*om))+np.diag(np.ones(2*N),1)+np.diag(np.ones(2*N),-1)
            w,V=np.linalg.eigh(H); cen=n[np.argmax(abs(V),axis=0)]; e=w[np.argmin(abs(cen))]
            ys=[0,0.01,0.02,0.03,0.04]; Ls=[lyap(P,e,y,n=100000) for y in ys]
            print("   e=%+.5f L=%.4f slopes/(2 pi) on [0,.01],[.01,.02],..: "%(e,Ls[0])," ".join("%.3f"%((Ls[i+1]-Ls[i])/(ys[i+1]-ys[i])/tp) for i in range(4)),flush=True)
