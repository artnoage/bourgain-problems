"""Tests of the geometric steps of Section 4 (exact rational arithmetic where stated).
 A. three translated grids: for every dyadic subscale r of r_max one of the translations 0, r_max/3, 2r_max/3
    keeps a given point at distance >= r/3 from the grid r Z + shift (exact).
 B. widths, colours, disjointness, margin and the constant 2C_*+Lambda sqrt d (random phases, d=2,3; floats).
 C. a point of an open (possibly unbounded) polygon cell that is not crossed by a line H is at least as close
    to the facet lines as to H.
 D. the chain on the cone: if |tau-v_D.h|<=2C_3 r|h| then every velocity v with |v-v_D|<=Lambda sqrt d r/2 is within
    (2C_3+Lambda sqrt d) r of {v.h=tau}."""
from fractions import Fraction as Fr
import random, math, itertools
random.seed(5)
# A
def distgrid(x,r,b):
    y=(x-b)/r; f=y-math.floor(y); return min(f,1-f)*r
worst=Fr(1)
for j in range(0,9):
    r=Fr(1,2**j)
    for num in range(0,3*2**12+1):
        x=Fr(num,3*2**12)
        m=max(distgrid(x,r,b) for b in (Fr(0),Fr(1,3),Fr(2,3)))
        worst=min(worst,m/r); assert m>=r/3
print('A ok: smallest best distance / r =',worst)
# B
def test_B(d,Cstar_factor,trials,rng):
    bad=0; tot=0; margin=9; cover=0
    for _ in range(trials):
        lam,Lam=0.5,1.5
        # phi(xi)=sum_i a_i xi_i^2/2 + eps sum cos(b_i.xi)/|b_i|^2/m : Hessian between lam and Lam
        a_=[rng.uniform(0.8,1.2) for _ in range(d)]
        m=3; bs=[[rng.uniform(-6,6) for _ in range(d)] for _ in range(m)]
        def grad(x):
            g=[a_[i]*x[i] for i in range(d)]
            for b in bs:
                n2=sum(c*c for c in b); s=math.sin(sum(b[i]*x[i] for i in range(d)))
                for i in range(d): g[i]-=0.3/m*b[i]*s/n2
            return g
        ell=2.0**-6; sstar=ell/64
        Cst=Cstar_factor*2*Lam*math.sqrt(d)
        H=[]
        for _ in range(rng.randint(1,4)):
            n=[rng.gauss(0,1) for _ in range(d)]; nn=math.sqrt(sum(c*c for c in n)); H.append(([c/nn for c in n],rng.uniform(-.3,.3)))
        dG=lambda v:min(abs(sum(n[i]*v[i] for i in range(d))-b) for n,b in H)
        pts=[[round(rng.uniform(-.5,.5)/sstar)*sstar for _ in range(d)] for _ in range(400)]
        W=[]
        for c in pts:
            D=dG(grad(c)); r=ell
            while Cst*2*r<=D: r*=2
            W.append((c,r,D))
        rmax=max(r for _,r,_ in W)
        cubes={}
        for c,r,D in W:
            col=[];idx=[]
            for i in range(d):
                best=max((0,1,2),key=lambda k:min(((c[i]-k*rmax/3)/r)%1,1-((c[i]-k*rmax/3)/r)%1))
                y=(c[i]-best*rmax/3)/r; col.append(best); idx.append(math.floor(y)); margin=min(margin,min(y%1,1-y%1))
            par=int(round(math.log2(r/ell)))%2
            cen=[(idx[i]+.5)*r+col[i]*rmax/3 for i in range(d)]
            cubes.setdefault((tuple(col),par),{})[(r,tuple(idx))]=cen
            cover=max(cover,dG(grad(cen))/r/(2*Cst+Lam*math.sqrt(d)))
        for col,cs in cubes.items():
            L=list(cs.items())
            for (k1,c1),(k2,c2) in itertools.combinations(L,2):
                tot+=1
                if all(abs(c1[i]-c2[i])<(k1[0]+k2[0])/2-1e-12 for i in range(d)): bad+=1
    return bad,tot,margin,cover
rng=random.Random(11)
for d in (2,3):
    b,t,m,c=test_B(d,1.01,25,rng); print('B d=%d C_*=1.01*2 Lambda sqrt d: intersecting pairs %d of %d; margin/r >= %.4f; dist(grad(c_D),Gamma)/((2C_*+Lambda sqrt d) r) <= %.3f'%(d,b,t,m,c)); assert b==0 and m>=1/3-1e-9 and c<=1
    b,t,m,c=test_B(d,0.05,25,rng); print('B control with C_* 20 times smaller: intersecting pairs %d of %d'%(b,t))
# C
def cell_test(n):
    k=0
    for _ in range(n):
        h=[]
        for _ in range(3):
            t=random.uniform(0,2*math.pi); h.append((math.cos(t),math.sin(t),random.uniform(-1,1)))
        x=(random.uniform(-1,1),random.uniform(-1,1))
        S=[1 if a*x[0]+b*x[1]>c else -1 for a,b,c in h]
        t=random.uniform(0,2*math.pi); a,b,c=math.cos(t),math.sin(t),random.uniform(-2,2)
        # parametrise the line H, intersect with the open cell
        p=(a*c,b*c); u=(-b,a); lo,hi=-1e18,1e18
        for (A,B,C),s in zip(h,S):
            k0=s*(A*p[0]+B*p[1]-C); k1=s*(A*u[0]+B*u[1])
            if abs(k1)<1e-15:
                if k0<=0: lo,hi=1,0
            elif k1>0: lo=max(lo,-k0/k1)
            else: hi=min(hi,-k0/k1)
        if lo<hi: continue      # crossed
        k+=1
        dG=min(abs(A*x[0]+B*x[1]-C) for A,B,C in h); dH=abs(a*x[0]+b*x[1]-c)
        assert dG<=dH+1e-9
    return k
print('C ok: uncrossed cases tested:',cell_test(200000))
# D
for _ in range(100000):
    d=random.choice((2,3,4)); h=[random.gauss(0,1) for _ in range(d)]; nh=math.sqrt(sum(c*c for c in h))
    vD=[random.gauss(0,1) for _ in range(d)]; r=random.uniform(.001,1); C3=random.uniform(.1,5); Lam=random.uniform(.1,3)
    tau=sum(vD[i]*h[i] for i in range(d))+random.uniform(-1,1)*2*C3*r*nh
    e=[random.gauss(0,1) for _ in range(d)]; ne=math.sqrt(sum(c*c for c in e)); rho=random.random()*Lam*math.sqrt(d)*r/2
    v=[vD[i]+e[i]/ne*rho for i in range(d)]
    assert abs(sum(v[i]*h[i] for i in range(d))-tau)/nh<=(2*C3+Lam*math.sqrt(d))*r+1e-9
print('D ok')
