# local decay rate of the linear flow for profiles that vanish at k=0 like |k|^s: expected |eta(tau,y)| ~ tau^{-(s+2)/2}
# (X_N requires s>N-1/2; for s=N-1/2+eps this is tau^{-kappa-eps/2}, kappa=N/2+3/4: so (2.21) is sharp up to eps)
import numpy as np
from waves import waves
y=np.array([0.0,0.5,1.0,2.0]); dk=5e-5; k=np.arange(1,int(6.5/dk)+1)*dk
W={s:[] for s in '+-'}
for part in np.array_split(np.arange(len(k)),26):
    # waves() fixes the branch of the phase at the first k; use sign fix by continuity through delta near 0: recompute with small-k anchor
    kk=np.r_[np.linspace(1e-3,max(k[part[0]],2e-3),400)[:-1] if part[0]>0 else [], k[part]]
    r=waves(kk,y)
    m=len(part)
    for s in '+-': W[s].append((r[s][0][:,-m:],r[s][1][:,-m:]))
P={s:(np.concatenate([a for a,b in W[s]],1),np.concatenate([b for a,b in W[s]],1)) for s in '+-'}
print('continuity check',max(np.max(np.abs(np.diff(P[s][0],axis=1))) for s in '+-'))
taus=np.array([10,20,40,80,160.])
# |eta(tau,y)| traces an ellipse in time (phase e^{-2 i tau}); take the maximum over one period tau in [t,t+pi]
for s_ in (7.6,9.0,3.6):
    for sg in '+-':
        h=k**s_*np.exp(-k*k)*(1+0.5j)
        vals=[]
        for t in taus:
            m=0
            for tt in t+np.pi*np.arange(16)/16:
                e=np.exp(-1j*tt*(1+k*k))*h
                m=max(m,np.max(np.abs((P[sg][0]@e+P[sg][1]@np.conj(e))*dk/np.pi))*(tt/t)**((s_+2)/2))
            vals.append(m)
        v=np.array(vals); sl=-np.diff(np.log(v))/np.diff(np.log(taus))
        print('s=%.1f sector %s: envelope: %s  slopes %s  expected %.2f'%(s_,sg,' '.join('%.2e'%a for a in v),' '.join('%.3f'%a for a in sl),(s_+2)/2))
