# Numerical evidence only (no proof): (9.2) of Lemma 9.1 with the constants of its proof, and the Weyl step of Section 10.2.
import random, math, cmath
import sympy as sp
import numpy as np
random.seed(5)
t,w=sp.symbols('t w')
W0=1.5; R1=3
C=[1.0]
for r in range(1,R1+1): C.append(2**(r+1)*C[-1])     # from the induction in the proof
def test_poly(P):
    fac=[f for f,_ in sp.factor_list(P)[1]]
    P1=sp.prod([f for f in fac if sp.degree(f,w)>=1])
    if sp.degree(P1,w)<1 if P1!=1 else True: return None
    P1=sp.expand(P1)
    ups=sp.expand(sp.LC(sp.Poly(P1,w))*sp.resultant(P1,sp.diff(P1,w),w))
    assert ups!=0
    cuts=[0.0,1.0]
    if sp.degree(ups,t)>=1:
        for z in np.roots([float(c) for c in sp.Poly(ups,t).all_coeffs()]):
            if abs(z.imag)<1e-7 and 0<z.real<1: cuts.append(z.real)
    cuts=sorted(set(cuts))
    Pt,Pw=sp.diff(P1,t),sp.diff(P1,w)
    U=[None,-Pt]
    for r in range(1,R1+1):
        u=U[r]
        U.append(sp.expand(Pw*(Pw*sp.diff(u,t)-Pt*sp.diff(u,w))-(2*r-1)*u*(Pw*sp.diff(Pw,t)-Pt*sp.diff(Pw,w))))
    fU=[None]+[sp.lambdify((t,w),U[r]/Pw**(2*r-1),'numpy') for r in range(1,R1+2)]
    cw=sp.Poly(P1,w).all_coeffs(); fc=[sp.lambdify(t,c,'numpy') for c in cw]
    worst=0.0; pieces=0
    for a,b in zip(cuts[:-1],cuts[1:]):
        if b-a<1e-3: continue
        n=1200
        T=a+(b-a)*(np.arange(1,n)/n)
        roots=[]
        for x in T:
            z=np.roots([float(f(x)) for f in fc]); roots.append(sorted(z[np.abs(z.imag)<1e-9].real))
        k=min(len(r) for r in roots)
        if k==0 or max(len(r) for r in roots)!=k: continue      # numerically unclear number of real zeros: skip
        for i in range(k):
            xi=np.array([r[i] for r in roots])
            der=[xi]+[np.array(fU[r](T,xi))*np.ones_like(T) for r in range(1,R1+2)]
            div=[a,b]
            for g in [xi-W0,xi+W0]+der[1:]:
                s=np.sign(g); idx=np.where(s[:-1]*s[1:]<0)[0]
                div+=[0.5*(T[j]+T[j+1]) for j in idx]
            div=sorted(div)
            for c,d in zip(div[:-1],div[1:]):
                m=(T>c)&(T<d)
                if m.sum()<5 or np.max(np.abs(xi[m]))>W0: continue
                pieces+=1
                dist=np.minimum(T[m]-c,d-T[m])+(b-a)/n       # one grid step of tolerance for the position of the dividing points
                for r in range(1,R1+1):
                    worst=max(worst,float(np.max(np.abs(der[r][m])*dist**r/(C[r]*W0))))
    return worst,pieces
W=0;tot=0;cnt=0
while cnt<60:
    dg=random.choice([2,3,4])
    P=sum(random.randint(-3,3)*t**i*w**j for i in range(dg+1) for j in range(dg+1-i))
    if P==0 or not P.has(w): continue
    res=test_poly(sp.expand(P))
    if res is None: continue
    cnt+=1; W=max(W,res[0]); tot+=res[1]
print('Lemma 9.1, (9.2): polynomials',cnt,'pieces',tot,'max |xi^(r)| dist^r/(C_r w_0) =',round(W,4),'(must be <=1)')
# Weyl step
bad=0; mx=0
for _ in range(300):
    om=random.random(); x=random.random(); y=random.random(); a=random.choice([-3,-2,-1,1,2,3]); b=random.randint(-4,4); L=random.randint(5,400)
    S=sum(cmath.exp(2j*math.pi*((a*(x+j*y+(j*(j-1)//2)*om)+b*(y+j*om))%1.0)) for j in range(L))
    rhs=0
    for k in range(-L+1,L):
        th=(a*k*om)%1.0; th=min(th,1-th)
        rhs+=min(L,1/(2*th)) if th>0 else L
    mx=max(mx,abs(S)**2/rhs); bad+=abs(S)**2>rhs*(1+1e-9)
print('Weyl step of Section 10.2: violations',bad,'of 300, max ratio',round(mx,4))
