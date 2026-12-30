# Lemma 25.2: measure of non-regular points, for eta=0, tiny, close to j*omega; golden mean, tau=1.01
import numpy as np
om=(np.sqrt(5)-1)/2; tau=1.01
J=np.arange(-200000,200001)
dT=lambda x: np.abs(x-np.round(x))
c0=min((dT(k*om)*k**tau) for k in range(1,200000))
print('c0(golden) ~',c0)
def frac_bad(eta,r,c5,ng=20001,Jint=(0.5,1.0)):
    # exact measure of union of intervals within [r/2,r]
    iv=[]
    for sg in (1,-1):
        c=sg*(eta+J*om); c=c-np.round(c)         # s with ||sg*s-eta-j om||<d  <=> |s-c|<d mod 1
        d=c5*r*(1+np.abs(J))**(-tau)
        lo=np.maximum(c-d,Jint[0]*r); hi=np.minimum(c+d,Jint[1]*r)
        m=hi>lo; iv+=list(zip(lo[m],hi[m]))
    iv.sort(); tot=0; cur=-1e9
    for a,b in iv:
        if b>cur: tot+=b-max(a,cur); cur=b
    return tot/((Jint[1]-Jint[0])*r), len(iv)
for eta in [0,1e-9,1e-4,dT(5*om)*0+ (5*om-round(5*om)) + c0*6**-tau, (13*om-round(13*om))+c0*14**-tau]:
    ok=all(dT(eta-j*om)>=0.999*c0*(1+abs(j))**-tau for j in list(range(-3000,0))+list(range(1,3000)))
    print('eta=%.3e (Phi\') holds up to 3000: %s'%(eta,ok),[ '%.1e: %.2e(%d)'%((r,)+frac_bad(eta,r,0.01)) for r in (1e-2,1e-3,1e-4,1e-5)])
