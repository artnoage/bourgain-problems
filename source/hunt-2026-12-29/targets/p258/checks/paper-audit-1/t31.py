# Lemma 3.1 (exact, by residues of a rational function with rational coefficients) and Corollary 3.2 (measure of the loss set by real roots of a polynomial)
import random, itertools
from mpmath import mp, mpf, polyroots, pi, mpc
import sympy as sp
mp.dps = 60
random.seed(7)
def polys(V, b):
    # coefficient lists, highest power first, psi[0..b+1]
    psi=[[mpf(0)],[mpf(1)]]
    for n in range(1,b+1):
        p=psi[n]; q=psi[n-1]
        r=p+[mpf(0)]                      # E*psi_n
        r=[r[i]-(V[n]*p[i-1] if i>=1 else 0) for i in range(len(r))]
        k=len(r)-len(q)
        r=[r[i]-(q[i-k] if i>=k else 0) for i in range(len(r))]
        psi.append(r)
    return psi
def ev(p,x):
    s=mpf(0)
    for c in p: s=s*x+c
    return s
def der(p):
    n=len(p)-1
    return [c*(n-i) for i,c in enumerate(p[:-1])] or [mpf(0)]
def add(p,q):
    n=max(len(p),len(q)); p=[mpf(0)]*(n-len(p))+p; q=[mpf(0)]*(n-len(q))+q
    return [a+b for a,b in zip(p,q)]
def mul(p,q):
    r=[mpf(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return r
def scal(c,p): return [c*x for x in p]
def carmona(V,a,b):
    psi=polys(V,b)
    num=mul(psi[a],psi[a]); den=add(mul(psi[b],psi[b]),mul(psi[b+1],psi[b+1]))
    roots=polyroots(den,maxsteps=500,extraprec=400)
    d=der(den)
    s=mpc(0)
    for z in roots:
        if z.imag>0: s+=ev(num,z)/ev(d,z)
    return (2j*pi*s)
def lossmeasure(V,a,b,delta):
    psi=polys(V,b)
    Ra=add(mul(psi[a],psi[a]),mul(psi[a+1],psi[a+1])); Rb=add(mul(psi[b],psi[b]),mul(psi[b+1],psi[b+1]))
    f=add(Rb,scal(-delta**2,Ra))
    roots=sorted([z.real for z in polyroots(f,maxsteps=1000,extraprec=600) if abs(z.imag)<mpf(10)**(-25)])
    m=mpf(0)
    for u,v in zip(roots[:-1],roots[1:]):
        if ev(f,(u+v)/2)<=0: m+=v-u
    return m
worst=0
for trial in range(12):
    B=random.randint(1,9)
    V=[0]+[mpf(random.randint(-300,300))/100 for _ in range(B+1)]
    for b in range(1,B+1):
        for a in range(1,b+1):
            I=carmona(V,a,b); worst=max(worst,abs(I-pi))
print("Lemma 3.1: max |integral - pi| over all 1<=a<=b<=9, 12 random potentials:", mp.nstr(worst,5))
r=[]
for trial in range(12):
    B=random.randint(1,8)
    V=[0]+[mpf(random.randint(-300,300))/100 for _ in range(B+1)]
    for b in range(1,B+1):
        for a in range(0,b):
            for delta in (mpf('0.9'),mpf('0.5'),mpf('0.2'),mpf('0.05'),mpf('0.01'),mpf(1),mpf(2)):
                m=lossmeasure(V,a,b,delta)
                r.append((m/(2*pi*delta**2),a,b,float(delta)))
r.sort(reverse=True)
print("Cor 3.2: largest ratio measure/(2 pi delta^2):",[ (mp.nstr(x[0],6),)+x[1:] for x in r[:5]])
print("cases a=0:",mp.nstr(max(x[0] for x in r if x[1]==0),6),"  cases b=a+1:",mp.nstr(max(x[0] for x in r if x[2]==x[1]+1),6))
