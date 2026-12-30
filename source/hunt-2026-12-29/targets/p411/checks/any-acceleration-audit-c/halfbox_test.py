"""D: Lemma 9.4 (ii),(iii). Local eigenvalue E_b(t) of site 0 (box [-q,q], |phi(0)|^2 >= 1/20): losses n*L-log|(P_[1,n],P_[1,n-1])| of the half box [1,n], n up to 400, high precision.
Lemma 8.5/9.x: also the decay rate of phi."""
import mpmath as mp, numpy as np, random, sys
mp.mp.dps=80
gold=(mp.sqrt(5)-1)/2
def lyap(coef,e,om,n=20000,M=8):
    s=0
    for j in range(M):
        x=j/M; a=np.array([1.0,0.3]); 
        for k in range(1,n+1):
            v=sum(2*l*np.cos(2*np.pi*(m*(x+k*om))+ph) for m,l,ph in coef)
            a=np.array([(e-v)*a[0]-a[1],a[0]]); nn=np.hypot(*a); s+=np.log(nn); a/=nn
    return s/(n*M)
random.seed(11)
for trial in range(8):
    coef=random.choice([[(1,random.uniform(1.3,2.0),0.0)],[(1,random.uniform(.3,1),0.0),(2,random.uniform(1.3,2),random.uniform(0,6.28))],[(1,.5,0.0),(3,random.uniform(1.3,2),1.0)]])
    x=random.random(); q=60; om=float(gold)
    v=lambda k: sum(2*l*np.cos(2*np.pi*(m*(x+k*om))+ph) for m,l,ph in coef)
    H=np.diag([v(k) for k in range(-q,q+1)])+np.diag(np.ones(2*q),1)+np.diag(np.ones(2*q),-1)
    w,U=np.linalg.eigh(H); i=int(np.argmax(np.abs(U[q])))
    # refine the eigenvalue in high precision by Newton on P_[-q,q]
    vm=lambda k: mp.fsum([2*mp.mpf(l)*mp.cos(2*mp.pi*(m*(mp.mpf(x)+k*gold))+mp.mpf(ph)) for m,l,ph in coef])
    V=[vm(k) for k in range(-q,q+1)]; Q2=400; VR=[vm(k) for k in range(1,Q2+1)]
    e=mp.mpf(w[i])
    for _ in range(12):
        pm,p,dm,d=mp.mpf(0),mp.mpf(1),mp.mpf(0),mp.mpf(0)
        for a in V: pm,p,dm,d=p,(e-a)*p-pm,d,p+(e-a)*d-dm
        e-=p/d
    L=lyap(coef,float(e),om)
    pm,p=mp.mpf(0),mp.mpf(1); worst=-1e9; loss=[]
    for n in range(1,Q2+1):
        pm,p=p,(e-VR[n-1])*p-pm; loss.append(float(n*L-mp.log(mp.sqrt(p*p+pm*pm))))
    lo=[loss[j] for j in (9,29,59,119,199,399)]
    print('coef',[(m,round(l,2)) for m,l,_ in coef],'e=%.4f |phi(0)|=%.3f L=%.4f  left edge loss of [1,n], n=10,30,60,120,200,400:'%(float(e),abs(U[q,i]),L),['%.2f'%z for z in lo],' max=%.2f'%max(loss)); sys.stdout.flush()
