# Visits of the orbit T^j z, j in [0,N]^2, to delta-neighbourhoods (in x) of curves X=xi(s).
# Illustrates (does not prove) Prop KZ: transcendental curves get O(1) visits, invariant/low degree ones many.
import numpy as np
rng=np.random.default_rng(3)
g=(np.sqrt(5)-1)/2; r2=np.sqrt(2)-1; r3=np.sqrt(3)-1
pairs={"golden,golden":(g,g),"golden,2golden":(g,(2*g)%1),"sqrt2,sqrt2":(r2,r2),"sqrt2,sqrt3":(r2,r3)}
curves={
 "0.5+0.3sin(2pi s)": lambda s: 0.5+0.3*np.sin(2*np.pi*s),
 "exp(s)-1 (mod1)": lambda s: np.exp(s)-1,
 "flat: .5+(s-.5)^8": lambda s: .5+(s-.5)**8,
 "flat exp: .5+exp(-1/(s-.5)^2)": lambda s: .5+np.where(np.abs(s-.5)>1e-3,np.exp(-1/np.maximum((s-.5)**2,1e-12)),0),
 "line s": lambda s: s,
 "line 2s": lambda s: 2*s,
 "parabola -s^2": lambda s: -s**2,
 "sin(s)": lambda s: np.sin(s),
}
def count(N,w,xi,z,delta):
    j=np.arange(N+1)
    X=np.sort((z[0]+j*w[0])%1); s=(z[1]+j*w[1])%1
    y=xi(s)%1
    # nearest X mod 1 within delta
    Xe=np.concatenate([X-1,X,X+1])
    lo=np.searchsorted(Xe,y-delta,'left'); hi=np.searchsorted(Xe,y+delta,'right')
    return int(np.sum(hi-lo))
for N in (3000,30000):
    print("N=%d, thresholds N^-2 and N^-2.5; max over 200 starts on the curve + the start z=0"%N)
    for pn,w in pairs.items():
        for cn,xi in curves.items():
            best2=best3=0
            starts=[(0.0,0.0)]
            for _ in range(200):
                s0=rng.random(); starts.append((float(xi(np.array([s0]))[0]%1),s0))
            for z in starts:
                best2=max(best2,count(N,w,xi,z,N**-2.0)); best3=max(best3,count(N,w,xi,z,N**-2.5))
            print("  %-16s %-32s max visits: %6d (N^-2)  %6d (N^-2.5)"%(pn,cn,best2,best3))
