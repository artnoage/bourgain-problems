from phases import *
rng=np.random.default_rng(1)
pots=[Pot("AMO 4cos(2pi x)",[(1,4.0,0)]),
      Pot("non-even: 5cos(2pi x)+0.75 sin(4pi x)",[(1,5.0,0),(2,0,0.75)]),
      Pot("non-even: 6cos(2pi x)+0.8 cos(4pi x)+0.9 sin(4pi x)+0.3 sin(6pi x)",[(1,6.0,0),(2,0.8,0.9),(3,0,0.3)]),
      Pot("acceleration two: 6cos(4pi x)+0.5 cos(2pi x+1)",[(2,6.0,0),(1,0.5*np.cos(1),-0.5*np.sin(1))])]
N=40; margin=18
for P in pots:
    print("==",P.name,flush=True)
    for trial in range(12):
        x0=rng.random()
        n=np.arange(-N,N+1); H=np.diag(P.v(x0+n*om))+np.diag(np.ones(2*N),1)+np.diag(np.ones(2*N),-1)
        w,V=np.linalg.eigh(H); cen=n[np.argmax(abs(V),axis=0)]; k=np.argmin(abs(cen)); e=w[k]
        reps,nc=classes(P,e,N,margin)
        good=[r for r in reps]
        print("e=%+.6f crossings %3d (2(2N+1)=%d) classes %d :"%(e,nc,2*(2*N+1),len(good)),
              "; ".join("z=%.6f a=%+.4f mult %d dev %.1e signs %s"%(r['z'],r['a'],r['mult'],r['dev'],sorted(r['signs'])) for r in good),flush=True)
