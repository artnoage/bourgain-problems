"""zeros zeta(e) of P_{[-n,n]}(.,e) near the middle, followed along a path of complex e; compare with theta_±(e)."""
from qp import *
import sys
lam=1.7
v=Pot({1:lam,2:lam*(0.10-0.12j),3:lam*0.03j})
om=GOLD
y0=0.15
path=[0.3+0.05j,0.3+0.1j,0.35+0.15j,0.2+0.2j,-0.1+0.3j,-0.5+0.25j,-0.8+0.12j,-0.8+0.06j,-1.0+0.04j]
th=[]
for e in path:
    tp,tm,wd=thetas(v,om,e,y0,K=2048,nit0=6000,nit=300)
    th.append((tp,tm)); print('e=',e,'theta+ =',np.round(tp,10),'theta- =',np.round(tm,10),'winds',np.round(wd,6))
n=60
# find zeros at first e by scanning real parts at heights Im theta_±
def zeros_at(e,ht):
    zs=[]
    for x in np.arange(0,1,0.004):
        z,r=newton_zero(v,om,e,x+1j*ht,-n,n)
        if r<1e-12 and abs(z.imag-ht)<0.05:
            z=z.real%1+1j*z.imag
            if all(abs(z-q)>1e-8 for q in zs): zs.append(z)
    return np.array(sorted(zs,key=lambda q:q.real))
e=path[0]
for name,idx in (('+',0),('-',1)):
    ht=th[0][idx].imag
    zs=zeros_at(e,ht)
    print('type',name,'height',ht,'number of zeros in a period:',len(zs),'(N=%d)'%(2*n+1),' max|Im zeta - y|=',np.max(np.abs(zs.imag-ht)))
    dev=np.sort(np.abs(zs.imag-ht)); print('   sorted deviations of heights: median %.2e, 90%% %.2e, max %.2e'%(np.median(dev),dev[int(.9*len(dev))],dev[-1]))
    # follow the zero with the smallest height deviation
    i=int(np.argmin(np.abs(zs.imag-ht))); z=zs[i]
    c0=z-th[0][idx]
    print('   start zero',z,' c=',c0)
    for k in range(1,len(path)):
        # continuation in small steps
        S=40
        for s in range(1,S+1):
            ee=path[k-1]+(path[k]-path[k-1])*s/S
            z,r=newton_zero(v,om,ee,z,-n,n)
        d=z-th[k][idx]-c0
        d=(d.real+0.5)%1-0.5+1j*d.imag
        # the branch constant of W is fixed on a component only up to a real constant; report
        print('   e=',path[k],' zeta-theta-c = %.3e %+.3ei'%(d.real,d.imag))
