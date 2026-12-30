"""P6: the least-squares functional J_{M,gamma}(0;H_0,E) on lines theta+te, U=0 (and a small U), moderate M.
gamma = 0.2 log lam (much larger than gamma_3, which would need astronomically large M)."""
import numpy as np, sys
om=(np.sqrt(5)-1)/2
def J(M,gam,E,l1,l2,t1,t2,U=None,b=0.95):
    # g supported in Q_M ; (H-E)g lives on Q_{M+1}
    n=np.arange(-M,M+1); m=len(n)
    h1=np.diag(2*l1*np.cos(2*np.pi*(t1+n*om)))+np.diag(np.ones(m-1),1)+np.diag(np.ones(m-1),-1)
    h2=np.diag(2*l2*np.cos(2*np.pi*(t2+n*om)))+np.diag(np.ones(m-1),1)+np.diag(np.ones(m-1),-1)
    I=np.eye(m)
    T0=np.kron(h1,I)+np.kron(I,h2)-E*np.eye(m*m)
    if U is not None: T0=T0+np.diag(U)
    # boundary rows: sites (+-(M+1),n2): value g(+-M,n2); same for second coordinate
    A=T0.T@T0
    e=np.zeros(m); e[0]=1; e2=np.zeros(m); e2[-1]=1
    P=np.outer(e,e)+np.outer(e2,e2)
    A=A+np.kron(P,I)+np.kron(I,P)
    k2=np.exp(-2*gam*M-2*M**b)
    c=T0[M*m+M]    # T^T delta_0
    x=np.linalg.solve(A+k2*np.eye(m*m),c)
    return max(1-c@x,0.0)
def frac(M,gam,E,l1,l2,th,e,nt,U=None,rng=None):
    ts=(np.arange(nt)+rng.random())/nt
    bad=0; js=[]
    for t in ts:
        j=J(M,gam,E,l1,l2,th[0]+t*e[0],th[1]+t*e[1],U)
        js.append(j); bad+= j>0.25*np.exp(-2*gam*M)
    return bad/nt,np.median(js)
if __name__=="__main__":
    rng=np.random.default_rng(5)
    nt=120
    for l1,l2 in ((4.0,4.0),(2.5,2.5),(4.0,3.0)):
        gam=0.2*np.log(min(l1,l2))
        for M in (6,10,14):
            m=2*M+1
            nn=np.arange(-M,M+1); d=(nn[:,None]==nn[None,:]).ravel()
            for E in (0.0,0.05,0.5,2.0):
                for th,e,nm in (((0.1,0.6),(1,1),"th2=th1+1/2,e=(1,1)"),((0.137,0.411),(1,-1),"generic,e=(1,-1)"),((0.137,0.411),(1,0.3),"generic,e=(1,.3)")):
                    f0,md=frac(M,gam,E,l1,l2,th,e,nt,None,rng)
                    fU,_=frac(M,gam,E,l1,l2,th,e,nt,1e-6*d,rng)
                    print("lam=(%.1f,%.1f) M=%2d E=%.2f %-22s frac bad(U=0)=%.3f  (U=1e-6 on diagonal)=%.3f  median J/thr=%.2g"%(l1,l2,M,E,nm,f0,fU,md/(0.25*np.exp(-2*gam*M))),flush=True)
