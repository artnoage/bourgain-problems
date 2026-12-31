# Test of Lemma 3.1 (b),(c),(d),(e), (3.5), (3.7) for a torsion-free group that is NOT free:
# genus-2 surface group (Bolza surface), Fuchsian, limit set = unit circle, infinity in the outer domain.
import numpy as np, math, sys, time
s2=math.sqrt(2)
a0=1+s2; al=math.sqrt(s2-1); b0=(2+s2)*al
gens=[]
for k in range(8):
    # g_k, k=0..7; g_{k+4}=g_k^{-1}
    gens.append((complex(a0,0), b0*complex(math.cos(k*math.pi/4),math.sin(k*math.pi/4))))
# element = (a,b) meaning z->(a z+b)/(conj b z+conj a)
def mul(x,y):
    a,b=x; c,d=y
    return (a*c+b*np.conj(d), a*d+b*np.conj(c))
tmin=float(sys.argv[1]) if len(sys.argv)>1 else 2e-5
Bmax2=1/tmin
# enumeration by breadth first search in the Cayley graph, with cutoff on |b|^2 (with a margin factor, to be safe)
marg=60.0
key=lambda x:(round(x[0].real*1e4),round(x[0].imag*1e4),round(x[1].real*1e4),round(x[1].imag*1e4))
def canon(x):
    a,b=x
    # PSU(1,1): sign
    if a.real<-1e-9 or (abs(a.real)<1e-9 and a.imag<0): return (-a,-b)
    return (a,b)
t=time.time()
A=np.array([1+0j]); B=np.array([0+0j])
seen=set([key((1+0j,0j))])
els=[(1+0j,0j)]
front=[(1+0j,0j)]
while front:
    new=[]
    fa=np.array([x[0] for x in front]); fb=np.array([x[1] for x in front])
    for g in gens:
        na=fa*g[0]+fb*np.conj(g[1]); nb=fa*g[1]+fb*np.conj(g[0])
        ok=np.abs(nb)**2<=Bmax2*marg
        for aa,bb in zip(na[ok],nb[ok]):
            x=canon((complex(aa),complex(bb)))
            k=key(x)
            if k in seen: continue
            seen.add(k); new.append(x)
    els+=new; front=new
E=np.array(els[1:])
np.save('oct.npy',E)
print('elements',len(E),'time',time.time()-t)
