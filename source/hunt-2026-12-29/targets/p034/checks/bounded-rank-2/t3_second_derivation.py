"""Check of the auditor's second derivation of (3.3) (interpolation kernels, no alpha, no Lagrange formula in theta_0, theta_1).

s=s_g, s'=s_{g+1}; V(t) = [s'(1-|t|/s')_+ - s(1-|t|/s)_+]/(s'-s); U(t) = 4(1-3|t|)_+ - 3(1-4|t|)_+ ; B=(s+s')/(s'-s).
D0_z(zeta) = sum_j V(j/M) (conj(x0) zeta)^j - 1 ,   D1_z(zeta) = y zeta^(-gamma) sum_j U(j/M) (conj(x1) zeta)^j ,
P_z = {2 + [s' om_{1/s'} + s om_{1/s}](conj(x0) zeta)/(s'-s) + [4 om_3 + 3 om_4](conj(x1) zeta)}/(B+9),
K^v_z = P_z + Re(v0 D0_z + v1 D1_z)/(B+9),
claim: chi~(z) = (2(B+9))^(a+b) (2k+1)^(-2) sum_{v0,v1} v0^(-a) v1^(-b) int chi d(unit mass at w x prod_i K^v_{z_i}).

(A) exact, coefficients: int zeta^lam K^v_z dzeta is expanded from the definition (integration of monomials over R_M), as a polynomial in
    v0,v0^-1,v1,v1^-1,x0,x1,y with rational coefficients; then the products over i and the means over v0,v1 (exponents mod 2k+1).
(B) floating point: K^v_z >= 1/(B+9) on R_M, mass 1, sum of moduli of the coefficients <= 1, and the claim with measures on H.
"""
from fractions import Fraction as Fr
from collections import defaultdict
import itertools, numpy as np, random, sys
sys.argv=['x']; exec(open('t2_formula33.py').read().split("def runA")[0])      # pos, dist, star, s, classify, tilde, comps, ...
random.seed(11); rng=np.random.default_rng(11)
def T(th,t): return pos(1-th*abs(t))
def V(s0,s1,t): return (s1*T(1/s1,t)-s0*T(1/s0,t))/(s1-s0)
def U(t): return 4*T(Fr(3),t)-3*T(Fr(4),t)
# the shapes of V and U
for k in (1,2,3):
    for g in range(k+1):
        S=s(k); s0,s1=S[g],S[g+1]
        for j in range(0,601):
            t=Fr(j,1200)
            if t<=s0: assert V(s0,s1,t)==1
            if t>=s1: assert V(s0,s1,t)==0
            assert 0<=V(s0,s1,t)<=1 and 0<=U(t)<=1
            if t<=Fr(1,4): assert U(t)==1
            if t>=Fr(1,3): assert U(t)==0
        assert (s0+s1)/(s1-s0)<12*(k+1)
print("shapes of V and U: ok; B < 12(k+1)")

def one(M,lam,s0,s1):
    """int zeta^lam K^v_z dzeta times (B+9): dict (ev0,ev1,e0,e1,ey) -> rational"""
    g=M//2; dens=defaultdict(Fr); dens[(0,0,0,0,0,0)]+=2
    for j in range(-M,M+1):
        t=Fr(j,M)
        c=(s1*T(1/s1,t)+s0*T(1/s0,t))/(s1-s0)
        if c: dens[(j,0,0,-j,0,0)]+=c
        c=4*T(Fr(3),t)+3*T(Fr(4),t)
        if c: dens[(j,0,0,0,-j,0)]+=c
        c=V(s0,s1,t)-(1 if j==0 else 0)
        if c:
            for e in (1,-1): dens[(j,e,0,-j,0,0)]+=c/2            # D0 is real
        c=U(t)
        if c: dens[(j-g,0,1,0,-j,1)]+=c/2; dens[(g-j,0,-1,0,j,-1)]+=c/2
    out=defaultdict(Fr)
    for k,c in dens.items():
        if (k[0]+lam)%M==0: out[k[1:]]+=c
    return {k:c for k,c in out.items() if c}
memo={}
def exact3(k,comp):
    g,a,b,big=classify(k,comp); S=s(k); s0,s1=S[g],S[g+1]; B=(s0+s1)/(s1-s0); fac=[]
    for (M,l) in comp:
        key=(M,l%M,s0,s1)
        if key not in memo:
            memo[key]=one(M,l,s0,s1)
            z=one(M,0,s0,s1); assert z=={(0,0,0,0,0):B+9}
            assert sum(abs(c) for c in memo[key].values())<=B+9 and all(any(q[2:]) for q in memo[key])
        fac.append(memo[key])
    out=defaultdict(Fr)
    for ch in itertools.product(*[f.items() for f in fac]):
        e0=sum(x[0][0] for x in ch); e1=sum(x[0][1] for x in ch)
        if (e0-a)%(2*k+1) or (e1-b)%(2*k+1): continue
        q=Fr(2)**(a+b)
        for x in ch: q*=x[1]
        out[tuple(x[0][2:] for x in ch)]+=q
    out={x:y for x,y in out.items() if y}
    assert out=={tilde(comp,big):1},(k,comp,out)
    return g,a,b
for k,m,Mmax,sample in [(1,1,80,None),(2,1,60,None),(2,2,13,None),(2,2,60,1500),(3,3,40,400)]:
    C=comps(Mmax); seen=set(); cnt=0
    it=itertools.product(C,repeat=m) if sample is None else ([random.choice(C) for _ in range(m)] for _ in range(sample))
    for comp in it: seen.add(exact3(k,list(comp))); cnt+=1
    print("(A) k=%d, %d components, M<=%d: %d elements chi, second formula exact in all cases; classes (g,a,b): %s"%(k,m,Mmax,cnt,sorted(seen))); sys.stdout.flush()

def omv(M,th,u): return sum(max(0.,1-th*abs(j)/M)*u**j for j in range(-M,M+1))
def dens(M,s0,s1,z,v0,v1):
    x0,x1,y=z; R=np.exp(2j*np.pi*np.arange(M)/M); s0=float(s0); s1=float(s1); B=(s0+s1)/(s1-s0); g=M//2
    a1=omv(M,1/s1,np.conj(x0)*R).real; a0=omv(M,1/s0,np.conj(x0)*R).real; b3=omv(M,3.,np.conj(x1)*R).real; b4=omv(M,4.,np.conj(x1)*R).real
    D0=(s1*a1-s0*a0)/(s1-s0)-1; D1=y*R**(-g)*(4*b3-3*b4)
    return (2+(s1*a1+s0*a0)/(s1-s0)+4*b3+3*b4+(v0*D0+v1*D1).real)/(B+9), B
mn=1e9
for M in range(2,41):
    for k in (1,2):
        for g in range(k+1):
            for _ in range(10):
                z=np.exp(2j*np.pi*rng.random(3)); v=np.exp(2j*np.pi*rng.random(2)); d,B=dens(M,s(k)[g],s(k)[g+1],z,*v)
                mn=min(mn,d.min()*(B+9)); assert abs(d.mean()-1)<1e-10
print("(B) density of K^v_z: smallest value times (B+9) = %.4f (>= 1 is claimed), mass 1"%mn)
worst=0; cnt=0
for k,Ms in [(1,(2,)),(1,(3,)),(1,(12,)),(1,(4,7)),(2,(2,3)),(2,(6,9)),(2,(2,2,3)),(2,(3,4,5)),(2,(5,6,7))]:
    n=len(Ms); R=[np.exp(2j*np.pi*np.arange(M)/M) for M in Ms]; z=np.exp(2j*np.pi*rng.random((n,3))); vs=np.exp(2j*np.pi*np.arange(2*k+1)/(2*k+1)); meas={}
    for lam in itertools.product(*[range(M) for M in Ms]):
        sup=[i for i in range(n) if lam[i]]
        if not 0<len(sup)<=k: continue
        g,a,b,big=classify(k,[(Ms[i],lam[i]) for i in sup]); char=1; val=0
        for i in range(n): char=np.multiply.outer(char,R[i]**lam[i])
        for v0 in vs:
            for v1 in vs:
                key=(g,complex(v0),complex(v1))
                if key not in meas:
                    m=1.
                    for i,M in enumerate(Ms): d,B=dens(M,s(k)[g],s(k)[g+1],z[i],v0,v1); m=np.multiply.outer(m,d/M)
                    meas[key]=(m,B)
                m,B=meas[key]; val+=v0**(-a)*v1**(-b)*(char*m).sum()
        val*=(2*(B+9))**(a+b)/(2*k+1)**2; ti=1
        for i,b_ in zip(sup,big): x0,x1,y=z[i]; ti*= y*x1**star(lam[i]-Ms[i]//2,Ms[i]) if b_ else x0**star(lam[i],Ms[i])
        worst=max(worst,abs(val-ti)); cnt+=1
print("(B) measures built on H: %d characters, max error of the second formula %.1e"%(cnt,worst))
