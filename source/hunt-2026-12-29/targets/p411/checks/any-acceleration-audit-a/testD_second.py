# Second derivation of Prop 4.1 Step 1: g1 = (A x 1 + 1 x B - E')^{-1} delta_0 on the box, E' = E + tiny shift avoiding all sums e+b
from mpmath import mp, mpf, matrix, eigsy, cos, pi, sqrt, exp, log, norm, sin
import random
mp.dps=60
om=(sqrt(mpf(5))-1)/2
def box(v,x,M):
    H=matrix(2*M+1)
    for i in range(2*M+1):
        H[i,i]=v(x+(i-M)*om)
        if i>0: H[i,i-1]=1;H[i-1,i]=1
    return H
def run(v,x,y,E,M,label):
    ea,Va=eigsy(box(v,x,M));eb,Vb=eigsy(box(v,y,M))
    n=2*M+1;o=M
    c=mpf('0.02')
    # shift E' avoiding all sums by e^{-3cM}... here simply maximise the distance on a grid
    best=(0,E)
    for k in range(-25,26):
        Ep=E+exp(-2*c*M)*k/25*0+exp(-mpf(M)*mpf('0.35'))*k/25
        d=min(abs(ea[i]+eb[j]-Ep) for i in range(n) for j in range(n))
        if d>best[0]: best=(d,Ep)
    d,Ep=best
    # coefficients and Green function g1 = sum psi_e(0) psi'_b(0)/(e+b-E') psi_e x psi'_b
    G=matrix(n)
    # w_e = (B-(E'-e))^{-1} delta_0
    for i in range(n):
        a0=Va[o,i]
        w=[sum(Vb[o,j]*Vb[k,j]/(eb[j]-Ep+ea[i]) for j in range(n)) for k in range(n)]
        for p in range(n):
            f=a0*Va[p,i]
            for k in range(n): G[p,k]+=f*w[k]
    bd=max(max(abs(G[0,k]),abs(G[n-1,k]),abs(G[k,0]),abs(G[k,n-1])) for k in range(n))
    ng=sqrt(sum(G[p,k]**2 for p in range(n) for k in range(n)))
    # residual of (H0-E)g1-delta_0 on the full lattice = (E'-E)g1 inside + boundary values outside
    bdn=sqrt(sum(G[0,k]**2+G[n-1,k]**2+G[k,0]**2+G[k,n-1]**2 for k in range(n)))
    res=sqrt(((Ep-E)*ng)**2+bdn**2)
    quart=max(abs(G[p,k]) for p in range(n) for k in range(n) if abs(p-o)>=3*M/4 or abs(k-o)>=3*M/4)
    print(label,"M",M,"|E'-E|=%.1e"%float(abs(Ep-E)),"min|e+b-E'|=%.1e"%float(d),"||g||=%.2e"%float(ng),"boundary max=%.1e"%float(bd),"max for |n|>=3M/4: %.1e"%float(quart),"residual=%.1e"%float(res),"rate=%.3f"%float(-log(res)/M),flush=True)
lam=mpf(3)
v=lambda x:2*lam*cos(2*pi*x)
for M in (10,16,22,28): run(v,mpf('0.1234'),mpf('0.777'),mpf('1.3'),M,'generic')
# resonance of site 0 with a far site for particle 1: x with 2x+k om = tiny
for M in (16,22,28):
    k=14; x=(-k*om/2+mpf(10)**-12)%1
    run(v,x,mpf('0.777'),mpf('1.3'),M,'particle 1 hybridised with site 14')
