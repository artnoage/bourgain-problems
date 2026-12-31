from ycal import *
a=arb('0.6'); T=normal_T(-1, arb('0.8'), arb('0.6'), arb('0.7'), arb('0.5'), (arb('0.0'),arb('0.0')), (arb('0.3')*arb('-0.6'),arb('0.3')*arb('0.8')))
C0=coin(a,T)
F=Fold(C0,'1e-5',verbose=True,checkdirect=True)
for sg in ((0.8,-0.6,0.7,0.5,(0.1,-0.2),(0.2,0.3)),(0.8,0.6,-0.7,-0.5,(0.3,0.2),(0.2,-0.3)),(0.5,1.1,0.9,0.4,(-0.3,0.2),(0.1,0.4))):
    v1,v2,tau,T00,x,y=sg
    T=normal_T(-1, arb(v1),arb(v2),arb(tau),arb(T00),(arb(x[0]),arb(x[1])),(arb(y[0]),arb(y[1])))
    C=coin(arb(0.45),T)
    try:
        F=Fold(C,'1e-5',verbose=True,checkdirect=True)
    except Exception as e: print('ERR',repr(e))
