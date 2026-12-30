# (26.2): |{t in [0,1]: |beta^2 (v(y)-v(y+eta)+f0-E)| < delta}| <= C delta^c, uniformly as eta, |f0-E| -> 0.
# beta^2 = 1/w(E), w = min(1,max(|E-f0|,|eta|)).
import numpy as np
tp=2*np.pi
def v1(x): return (np.sin(tp*x)+0.4*np.sin(3*tp*x)-0.25*np.sin(5*tp*x))/1.65      # odd and type II
def v2(x): return (np.cos(tp*x)+0.6*np.sin(3*tp*x))/1.6                              # type II only
def dv(v,x,h=1e-6): return (v(x+h)-v(x-h))/(2*h)
t=(np.arange(400000)+0.5)/400000
for name,v in (('odd, type II',v1),('type II, not odd',v2)):
    print(name)
    assert np.max(abs(v(t+0.5)+v(t)))<1e-12
    worst={}
    for eta in (0.5,0.3,0.1,1e-2,1e-4,1e-6):
        # difference computed stably
        D=v(t)-v(t+eta) if eta>1e-3 else -eta*dv(v,t+eta/2)
        mx=np.max(abs(D)); mn=0
        # energies E-f0: 0, multiples, and all critical values of D (most dangerous)
        s=np.sign(np.diff(D)); crit=[D[i+1] for i in range(len(s)-1) if s[i]!=s[i+1]]
        cand=[0.0]+[q*mx for q in np.linspace(-1.2,1.2,49)]+crit
        for e in cand:
            w=min(1,max(abs(e),eta)); V=abs(D-e)/w
            for d in (1e-1,1e-2,1e-3,1e-4):
                m=np.mean(V<d); 
                if m>worst.get((eta,d),(0,0))[0]: worst[(eta,d)]=(m,e/eta)
    for eta in (0.5,0.3,0.1,1e-2,1e-4,1e-6):
        print("  eta=%7.0e "%eta+"  ".join("d=%.0e: %.4f"%(d,worst[(eta,d)][0]) for d in (1e-1,1e-2,1e-3,1e-4)))
