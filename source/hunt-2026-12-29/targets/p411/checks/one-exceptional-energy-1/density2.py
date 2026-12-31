from density import *
pots=[Pot("non-even: 5cos(2pi x)+0.75 sin(4pi x)",[(1,5.0,0),(2,0,0.75)]),
      Pot("non-even: 6cos(2pi x)+0.8 cos(4pi x)+0.9 sin(4pi x)+0.3 sin(6pi x)",[(1,6.0,0),(2,0.8,0.9),(3,0,0.3)])]
for P in pots:
    print(P.name)
    for M in (4001,16001):
        E,A,norm=sample(P,45,20,M); print("   M=%d E[a+]=%.5f E[a-]=%.5f"%(M,A[A>0].sum()/norm,-A[A<0].sum()/norm),flush=True)
    for p,q in ((34,55),(55,89),(89,144),(144,233)):
        for nx in (200,800):
            if q>200 and nx>200: continue
            lo,hi=bands(P,p,q,nx); print("   q=%d nx=%d |S|=%.5f"%(q,nx,meas(lo,hi)),flush=True)
