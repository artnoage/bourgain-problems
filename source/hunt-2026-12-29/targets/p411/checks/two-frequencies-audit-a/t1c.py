# Lemma 10.3: random and degenerate polynomials; exceptional set from discriminant etc., check sign of s'' on the components, and number of strips
import sympy as sp, numpy as np, random, itertools
t,s=sp.symbols('t s'); random.seed(3)
def check(Q,smin=sp.Integer(0),smax=sp.Integer(1)):
    Q=sp.expand(Q); B=sp.Poly(Q,t,s).total_degree()
    P=sp.Poly(sp.expand(Q*(s-smin)*(s-smax)),t,s)
    fac=[f.as_expr() for f,_ in sp.factor_list(P)[1]]
    tonly=[f for f in fac if not f.has(s)]; R=[f for f in fac if f.has(s)]
    RR=sp.expand(sp.prod(R)); disc=sp.discriminant(RR,s); lead=sp.LC(sp.Poly(RR,s))
    pts=set([0.0,1.0])
    def roots(p):
        p=sp.Poly(p,t,domain='QQ')
        if p.degree()<=0: return []
        p=p.sqf_part()
        return [float((a+b)/2) for (a,b),_ in p.intervals(eps=sp.Rational(1,10**14),inf=0,sup=1) if 0<(a+b)/2<1]
    assert disc!=0
    for p in [disc,lead]+tonly: pts|=set(roots(p))
    n1=len(pts)
    for f in R:
        N=sp.expand(sp.diff(f,t,2)*sp.diff(f,s)**2-2*sp.diff(f,t,s)*sp.diff(f,t)*sp.diff(f,s)+sp.diff(f,s,2)*sp.diff(f,t)**2)
        if sp.rem(sp.Poly(N,s,domain='QQ(t)'),sp.Poly(f,s,domain='QQ(t)')).is_zero: continue
        r=sp.resultant(sp.Poly(f,s),sp.Poly(N,s)); r=sp.expand(r.as_expr() if hasattr(r,'as_expr') else r)
        assert r!=0; pts|=set(roots(r))
    pts=sorted(pts); q=[]
    for p in pts:
        if not q or p-q[-1]>1e-9: q.append(p)
    fR=sp.lambdify((t,s),RR,'mpmath'); worst=0; bad=0
    cf=sp.Poly(RR,s).all_coeffs(); cfn=[sp.lambdify(t,c,'numpy') for c in cf]; maxsets=0
    qf=sp.lambdify((t,s),Q,'numpy')
    for a,b in zip(q[:-1],q[1:]):
        if b-a<1e-3: continue
        T=np.linspace(a,b,43)[1:-1]; br=[]
        for tt in T:
            r=np.roots([float(c(tt)) for c in cfn]); r=np.sort(r[np.abs(r.imag)<1e-7].real); br.append(r)
        k=set(map(len,br))
        if len(k)!=1: bad+=1; continue
        br=np.array(br)
        for j in range(br.shape[1]):
            d=np.diff(br[:,j],2); sc=np.abs(d).max()
            if sc>1e-9 and (d.max()>1e-3*sc and d.min()<-1e-3*sc): bad+=1
        inside=[j for j in range(br.shape[1]) if -1e-9<=br[len(T)//2,j]<=1+1e-9]
        mid=T[len(T)//2]; sets=0
        for j,j2 in zip(inside[:-1],inside[1:]):
            if qf(mid,0.5*(br[len(T)//2,j]+br[len(T)//2,j2]))>=0: sets+=1
        maxsets=max(maxsets,sets+len(inside))
    return B,n1,len(q),maxsets,bad
tests=[]
for B in (1,2,3,4):
    for _ in range(6 if B<4 else 4):
        tests.append(sum(random.randint(-5,5)*t**i*s**j for i in range(B+1) for j in range(B+1-i))+s**B)
deg=[-(s-t**2)**2, -(s*t-sp.Rational(1,4))**2, -(3*s-t-1)**2*(s-t**2)**2, t*(1-2*t)*(s-t), -((s-sp.Rational(1,2))**2+(t-sp.Rational(1,2))**2), (s-t)**2*(s-t**3), (2*t-1)**2*(s-sp.Rational(1,3)), s*(s-1)*(s-t), -(s**2-t)**2+sp.Rational(1,10**6), sp.Rational(1,10**8)-(s*t-sp.Rational(1,5))**2]
for Q in tests+deg:
    B,n1,n2,ms,bad=check(Q); 
    print("deg",B,"|T1|",n1,"|T|",n2,"max sets per strip",ms,"(2B+6=%d)"%(2*B+6),"violations",bad, "" if Q in tests else "  special: "+str(Q))
