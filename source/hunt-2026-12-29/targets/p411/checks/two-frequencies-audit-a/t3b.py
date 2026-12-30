import math, numpy as np
exec(open('t3.py').read().split("rng=np.random")[0])
from scipy.optimize import brentq
rng=np.random.default_rng(5)
M=250; n=np.arange(-M,M+1); lam=6.0
def mkv(k): return lambda x: 2*lam*(np.cos(4*np.pi*x)+k*np.cos(2*np.pi*x))
a,b=20,75                       # four resonant sites +-a, +-b at the phase x=0
ca,cb=math.cos(2*math.pi*a*al),math.cos(2*math.pi*b*al); k0=-2*(ca+cb)
def loc(k,c,w=16):              # eigenvalue of the box around site c with largest weight at c
    p=mkv(k)((c+np.arange(-w,w+1))*al); m=len(p); H=np.diag(p)+np.diag(np.ones(m-1),1)+np.diag(np.ones(m-1),-1); E,V=np.linalg.eigh(H); return E[np.argmax(np.abs(V[w]))]
f=lambda k: loc(k,a)-loc(k,b)
grid=np.linspace(k0-0.05,k0+0.05,41); F=[f(k) for k in grid]; ks=None
for i in range(40):
    if F[i]*F[i+1]<0 and abs(F[i]-F[i+1])<5: ks=brentq(f,grid[i],grid[i+1],xtol=1e-15); break
print("k0",k0,"tuned k",ks,"local eigenvalues",loc(ks,a),loc(ks,b),loc(ks,-a),loc(ks,-b))
v=mkv(ks); e=0.5*(loc(ks,a)+loc(ks,b)); L=lyap(v,e); print("L(e)=%.4f"%L)
p=v(n*al)
for T in (8,12,16,20,24,30,40):
    c,ep=count(p,e,L,T); print("T=%d"%T,"disjoint bad windows at x=0, e=local eigenvalue:",c,(ep-M).tolist())
# acceleration of this potential: slope of L(e,y)/2pi near y=0
def lyapc(e,y,N=100000):
    x=(0.1234567+np.arange(N)*al)+1j*y; q=2*lam*(np.cos(4*np.pi*x)+ks*np.cos(2*np.pi*x)); a_,b_=1.0+0j,0.3+0j; lg=0
    for z in q:
        a_,b_=(e-z)*a_-b_,a_; s=abs(a_)+abs(b_)
        if s>1e50: a_/=s;b_/=s;lg+=math.log(s)
    return (lg+math.log(abs(a_)+abs(b_)))/N
Y=[0.0,0.01,0.02,0.04]; Ls=[lyapc(e,y) for y in Y]; print("slopes/(2 pi):",[(Ls[i+1]-Ls[i])/(Y[i+1]-Y[i])/2/math.pi for i in range(3)])
# scan many phases and energies: never more than 2J=4 ?
mx={8:0,12:0,16:0,24:0}
for x in [0.0,al/2,0.5,(7*al)%1/2]+list(rng.random(16)):
    pp=v(x+n*al); ev=eig(pp); E=np.concatenate([ev[::4],rng.uniform(ev[0],ev[-1],20)])
    for ee in E:
        LL=lyap(v,ee,20000)
        for T in mx: mx[T]=max(mx[T],count(pp,ee,LL-0.0,T)[0])
print("maximum over the scan:",mx)
