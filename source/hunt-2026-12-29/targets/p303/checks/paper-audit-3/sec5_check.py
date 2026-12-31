# Second opinion on Section 5: algebraic identities (sympy), number of critical orbits (random points), coin C_* (floating point).
import sympy as sp, numpy as np, mpmath as mp, itertools, sys
r0,r1,r2,w,x,E=sp.symbols('r0 r1 r2 w x E')            # E = e^{i delta}
f0=r0**2*r1**2+r0**2*r2**2+r1**2*r2**2-2*r0*r1*r2
J20=(1-r0**2-r1**2-r2**2)**2-4*f0
print('(5.4):',sp.expand(J20-(1+r0+r1+r2)*(1+r0-r1-r2)*(1-r0+r1-r2)*(1-r0-r1+r2))==0)
al=1-r1*x; be=E*r0*x-r2; ga=r0-E*r2*x; et=E*(x-r1)
q=sp.Poly(sp.expand((x*al-w*et)**2+4*w*x*be*ga),x); D=sp.Poly(sp.discriminant(q.as_expr(),x),w)
degs=sorted(m[0] for m in D.monoms()); print('Disc_3: lowest/highest power of w:',degs[0],degs[-1])
c3=sp.factor(D.coeff_monomial(w**3)); print('coefficient of w^3:',c3)
claim=256*r0*r1*r2*(E*r1-r0*r2)*(E*r2-r0*r1)*(r1*r2-E*r0)
print('ratio to (5.13):',sp.simplify(c3/claim))
k,s0,s1,s2,c=sp.symbols('k s0 s1 s2 c'); e2=s0*s1+s1*s2+s2*s0; S=s0+s1+s2; e3=s0*s1*s2
rr=[k**2+s**2 for s in (s0,s1,s2)]
cosd=c*(k**3-k*e2)+S*(k**2*S-e3)
f=rr[0]*rr[1]+rr[0]*rr[2]+rr[1]*rr[2]-2*cosd
print('(5.9) f:',sp.expand(f-(k**2-e2)*(3*k**2-2*c*k-e2))==0)
J2=(c**2-3*k**2+2*e2)**2-4*(k**2-e2)*(3*k**2-2*c*k-e2)
print('(5.9) J^2:',sp.expand(J2-(c-k)**2*((c-k)*(c+3*k)+4*e2))==0)
# number of critical orbits, types, for random points of O_3
rng=np.random.default_rng(5); cnt={}
def orbits(r,d):
    P=np.poly1d
    # unknown k; sigma_j = +- sqrt(r_j^2-k^2); c=+-sqrt(1-S^2); scan in k with sign choices, normalised sigma_2>0
    out=[]
    ks=np.linspace(-r[0],r[0],4001)[1:-1]
    # use t: k=r0*cos(psi)
    psi=np.linspace(0,np.pi,6001)[1:-1]; ks=r[0]*np.cos(psi)
    for e0,e1,ec in itertools.product((1,-1),(1,-1),(1,-1)):
        def F(kv):
            s=[e0*np.sqrt(np.maximum(r[0]**2-kv**2,0)),e1*np.sqrt(r[1]**2-kv**2),np.sqrt(r[2]**2-kv**2)]
            S=sum(s); ok=np.abs(S)<=1; cc=ec*np.sqrt(np.maximum(1-S*S,0))
            z=(cc-1j*S)*(kv+1j*s[0])*(kv+1j*s[1])*(kv+1j*s[2])*np.exp(1j*d)
            return np.angle(z),ok,s,cc
        a,ok,_,_=F(ks)
        for i in range(len(ks)-1):
            if ok[i] and ok[i+1] and a[i]*a[i+1]<0 and abs(a[i]-a[i+1])<1:
                lo,hi=ks[i],ks[i+1]; fl=a[i]
                for _ in range(60):
                    m=.5*(lo+hi); fm=F(np.array([m]))[0][0]
                    if fm*fl>0: lo=m; fl=fm
                    else: hi=m
                _,_,s,cc=F(np.array([lo])); s=[float(np.ravel(v)[0]) for v in s]
                out.append((lo,s,float(np.ravel(cc)[0]),s[0]*s[1]+s[1]*s[2]+s[2]*s[0]))
    return out
n=0
while n<400:
    r=np.sort(rng.random(3)); d=rng.uniform(-np.pi,np.pi)
    ff=r[0]**2*r[1]**2+r[0]**2*r[2]**2+r[1]**2*r[2]**2-2*r[0]*r[1]*r[2]*np.cos(d)
    if (1-r@r)**2-4*ff<=1e-3: continue
    n+=1; o=orbits(r,d)
    low=sum(1 for v in o if v[1][1]<0); mid=sum(1 for v in o if v[1][1]>0 and v[3]<0); ext=sum(1 for v in o if v[3]>0)
    cnt[(low,mid,ext)]=cnt.get((low,mid,ext),0)+1
print('random points of O_3: (lower saddles, middle saddles, extrema): count',cnt)
