# exact count of real critical orbits via the zeros of Disc_3 (Lemma 5.3): w0 with |w0|=1 and a double root x0 of q_w0 with |x0|=1
import numpy as np, sympy as sp, mpmath as mp
mp.mp.dps=40
r0,r1,r2,w,x,E=sp.symbols('r0 r1 r2 w x E')
al=1-r1*x; be=E*r0*x-r2; ga=r0-E*r2*x; et=E*(x-r1)
qe=sp.expand((x*al-w*et)**2+4*w*x*be*ga)
D=sp.Poly(sp.discriminant(qe,x),w); cf=[sp.lambdify((r0,r1,r2,E),D.coeff_monomial(w**k),'mpmath') for k in range(3,10)]
qc=[sp.lambdify((r0,r1,r2,E,w),sp.Poly(qe,x).coeff_monomial(x**k),'mpmath') for k in range(5)]
rng=np.random.default_rng(5); cnt={}; n=0
while n<400:
    r=np.sort(rng.random(3)); d=rng.uniform(-np.pi,np.pi)
    ff=r[0]**2*r[1]**2+r[0]**2*r[2]**2+r[1]**2*r[2]**2-2*r[0]*r[1]*r[2]*np.cos(d)
    if (1-r@r)**2-4*ff<=1e-3: continue
    n+=1; R=[mp.mpf(float(t)) for t in r]; e=mp.expj(mp.mpf(float(d)))
    c=[g(*R,e) for g in cf]
    ws=mp.polyroots(c[::-1],maxsteps=500,extraprec=200)
    real=0
    for z in ws:
        if abs(abs(z)-1)>mp.mpf(10)**(-15): continue
        xs=mp.polyroots([g(*R,e,z) for g in qc][::-1],maxsteps=2000,extraprec=400,error=False)
        pr=min(((abs(xs[i]-xs[j]),i,j) for i in range(4) for j in range(i)),key=lambda t:t[0])
        xm=(xs[pr[1]]+xs[pr[2]])/2
        if abs(abs(xm)-1)<mp.mpf(10)**(-8): real+=1
    cnt[real]=cnt.get(real,0)+1
print('number of real critical orbits (400 random points of O_3):',cnt)
