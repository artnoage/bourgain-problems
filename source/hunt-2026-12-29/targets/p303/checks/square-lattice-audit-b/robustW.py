"""Per.W with a safer identification of the lattice vector: the rounding must agree for two successive resolutions n, 2n"""
import periods as pr, numpy as np
def W(self,w,n=64):
    if abs(w)<1e-9: return 1.0+0j
    o1,o2,e,co=self.lat(w); ae=sorted(abs(e)); rad=np.sqrt(ae[1]*ae[2]); M=np.array([[o1.real,o2.real],[o1.imag,o2.imag]]); prev=None
    while True:
        th=2*np.pi*np.arange(n)/n; X=rad*np.exp(1j*th); s=np.sqrt(np.polyval(co[::-1],X)); fl=np.ones(n)
        for i in range(1,n):
            if abs(s[i]-s[i-1]*fl[i-1])>abs(s[i]+s[i-1]*fl[i-1]): fl[i]=-1
        s=s*fl
        if abs(s[0]-s[-1])<=abs(s[0]+s[-1]):
            v=2j*np.pi*w*np.mean(X/s); c=np.linalg.solve(M,[v.real,v.imag]); k=(round(c[0]),round(c[1]))
            if max(abs(c-np.round(c)))<0.02:
                if prev in (k,(-k[0],-k[1])): return (k[0]*o1+k[1]*o2)/(2j*np.pi*w)
                prev=k
            else: prev=None
        n*=2
        if n>200000: raise ValueError('W')
pr.Per.W=W
