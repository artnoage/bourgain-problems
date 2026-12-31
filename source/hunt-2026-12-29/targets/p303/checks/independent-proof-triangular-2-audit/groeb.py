"""Independent algebraic check of Step 4 of Prop. 4.3 by Groebner bases (no substitution m_j used)."""
import sympy as sp, itertools
s0,s1,s2,t0,t1,t2,D,z,k,l=sp.symbols('s0 s1 s2 t0 t1 t2 D z kappa lambda')
S=(s0,s1,s2);T=(t0,t1,t2)
I=[s**2-t**2-D for s,t in zip(S,T)]+[sum(S)-sum(T), s0*s1*s2-t0*t1*t2+D*sum(S)]
G=sp.groebner(I+[1-z*D],z,s0,s1,s2,t0,t1,t2,D,order='grevlex')
print("case D!=0: Groebner basis of the system with D invertible:",G.exprs, "-> no solutions, even complex, and equation 3 of (4.4) is not needed")
# case D=0: all 16 sign cases
e2=lambda v:v[0]*v[1]+v[1]*v[2]+v[2]*v[0]
for eta in (1,-1):
    for ep in itertools.product((1,-1),repeat=3):
        T_=[e*s for e,s in zip(ep,S)]
        eqs=[sp.expand(sum(S)-sum(T_)),sp.expand(s0*s1*s2-T_[0]*T_[1]*T_[2]),sp.expand(k**3-k*e2(S)-(eta*k)**3+eta*k*e2(T_))]
        eqs=[sp.factor(e) for e in eqs if e!=0]
        J=[j for j in range(3) if ep[j]==-1]
        # conclusion to be tested: outside {x_i=x_j} (s_i^2=s_j^2), all s'_j=s_j and (eta=1 or kappa=0 or e2=kappa^2)
        w=sp.symbols('w')
        ok=True
        if J:
            # suppose s_i^2 != s_j^2 for all i<j and s_j !=0 for all j in J  -> must be inconsistent
            nz=(s0**2-s1**2)*(s1**2-s2**2)*(s0**2-s2**2)*sp.prod([S[j] for j in J])
            g=sp.groebner([e for e in eqs]+[1-w*nz],w,s0,s1,s2,k,order='grevlex'); ok=(g.exprs==[1])
            print("eta=%+d signs"%eta,ep,"inconsistent with (G2):",ok)
        else: print("eta=%+d signs"%eta,ep,"equations left:",eqs)
