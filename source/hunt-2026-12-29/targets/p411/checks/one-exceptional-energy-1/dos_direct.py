"""Direct test of Lemma 4.4 (c) (Auditor 1). Not a proof.
At typical energies e of the one-particle spectrum: all phases x (mod Z om+Z) for which e is an eigenvalue, their velocities a,
and D(e) = sum 1/|a|, against [IDS(e+delta)-IDS(e-delta)]/(2 delta), IDS from Sturm counts in boxes of n sites (ids.c)."""
from phases import *
import subprocess, sys
def ids_diff(P,e,deltas,n,phs):
    K=max(k for k,_,_ in P.c); c=np.zeros(K); s=np.zeros(K)
    for k,ck,sk in P.c: c[k-1]=ck; s[k-1]=sk
    es=[]
    for d in deltas: es+= [e-d,e+d]
    tot=np.zeros(len(deltas))
    for x in phs:
        arg=["./ids",str(n),repr(float(x)),str(K)]
        for k in range(K): arg+=[repr(float(c[k])),repr(float(s[k]))]
        arg+=[str(len(es))]+[repr(float(t)) for t in es]
        r=np.array([int(t) for t in subprocess.run(arg,capture_output=True,text=True).stdout.split()],float)
        tot+=(r[1::2]-r[0::2])/n
    return tot/len(phs)
if __name__=="__main__":
    rng=np.random.default_rng(12311); N=60
    pots=[Pot("AMO 4cos(2pi x)",[(1,4.0,0)]),
      Pot("AMO 6cos(2pi x)",[(1,6.0,0)]),
      Pot("non-even: 5cos(2pi x)+0.75 sin(4pi x)",[(1,5.0,0),(2,0,0.75)]),
      Pot("non-even: 6cos(2pi x)+0.8 cos(4pi x)+0.9 sin(4pi x)+0.3 sin(6pi x)",[(1,6.0,0),(2,0.8,0.9),(3,0,0.3)]),
      Pot("acceleration two: 6cos(4pi x)+0.5 cos(2pi x+1)",[(2,6.0,0),(1,0.5*np.cos(1),-0.5*np.sin(1))])]
    deltas=[1e-2,3e-3,1e-3,3e-4]
    for P in pots:
        print(P.name,flush=True)
        for t in range(6):
            x=rng.random(); n=np.arange(-N,N+1); H=np.diag(P.v(x+n*om))+np.diag(np.ones(2*N),1)+np.diag(np.ones(2*N),-1)
            w,V=np.linalg.eigh(H); c=n[np.argmax(abs(V),axis=0)]; k=rng.choice(np.nonzero(abs(c)<=8)[0]); e=w[k]
            reps,nc=classes(P,e,N,36); D=sum(1/abs(r['a']) for r in reps)
            q=ids_diff(P,e,deltas,10000000,[0.137,0.411,0.703,0.929])
            print("  e=%+.10f  velocities: %s  sum 1/|a| = %.5f | "%(e," ".join("%+.4f(x%d)"%(r['a'],r['mult']) for r in reps),D)+
                  " ".join("d=%g: %.5f"%(d,qq/(2*d)) for d,qq in zip(deltas,q)),flush=True)
