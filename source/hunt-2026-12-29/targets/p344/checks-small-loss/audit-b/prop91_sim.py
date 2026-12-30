# Covering bounds in Prop 9.1 on random/adversarial data. levels 0..J (C_0=1), h>=0, special set S
import numpy as np
rng=np.random.default_rng(3)
def run(J,S,h):
    S=np.array(sorted(S)); cum=np.r_[0,np.cumsum(h)]   # nu([0,k)) = cum[k]
    def nu(x,y):   # levels in [x,y), x integer
        k=int(np.ceil(y-1e-12)); k=min(max(k,x),J); return cum[k]-cum[x]
    tot=cum[-1]; res=[]
    for delta in (0.5,0.03):
        m=0
        for y in range(J):
            p=S[np.searchsorted(S,y,side='right')]; t=(p-y)/4
            if nu(y,y+delta*t)<delta/100*nu(y,y+t)-1e-15: m+=h[y]
        res.append(m/tot)
    m=0
    for y in range(J):
        if any(h[w]>100*nu(y,w)+1e-12 for w in range(y+1,J)): m+=h[y]
    res.append(m/tot)
    return res
worst=np.zeros(3)
for trial in range(300):
    J=int(rng.integers(20,220)); S=set(rng.integers(1,J+1,size=int(rng.integers(0,6))).tolist())|{J}
    typ=trial%5
    if typ==0: h=rng.exponential(size=J)
    elif typ==1: h=np.exp(rng.normal(size=J)*4)
    elif typ==2: h=(1.0+rng.uniform(.05,3))**np.arange(J).astype(float); h/=h.max()
    elif typ==3: h=(rng.random(J)<.1)*np.exp(rng.normal(size=J)*6)+1e-12
    else:
        h=np.zeros(J)
        for p in S:
            for y in range(J):
                if y<p: h[y]+=1.0/(p-y)**rng.uniform(.5,3)
    worst=np.maximum(worst,run(J,S,h))
# adversarial sequences for R3: h(w)=101*nu([0,w))
J=140; h=np.zeros(J); h[0]=1
for w in range(1,J): h[w]=100.5*h[:w].sum() if h[:w].sum()<1e290 else 0
r=run(J,{J},h/h.max()); 
print('max failing mass/total: R2 delta=1/2: %.4f, R2 delta=.03: %.4f (bound .02 each), R3: %.4f (bound .01)'%tuple(worst)); print('geometric 100.5 data',r)
