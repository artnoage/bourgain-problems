"""Formal check of the repair for r<16, all four slots filled, at least one by a non-real pair.
coordinates: S=(a1,c1,a2,c2), b=(b1,b2), z=(z1,z2), t.  t = a_j+c_j+2b_j+2z_j ; sum_j[(nu-mu_j)(a_j+c_j+2b_j)] + sum m_S S = 2 nu t ; x^2 = tZ - z1^2-z2^2 - 1/2 sum S^2.
For every pattern: chamber cone C* = {x in T_- : (x,S)>=0 for S in Sigma_-^+}; extreme rays (exact).  flow: a ray with e^2<0.  corner: b_j = E^(j) = 0, all others > 0, x^2>0."""
import itertools, sys
from fractions import Fraction as Fr
import numpy as np
V9=['a1','c1','a2','c2','b1','b2','z1','z2','t']; IX={v:i for i,v in enumerate(V9)}
def vec(**k):
    v=[Fr(0)]*9
    for a,b in k.items(): v[IX[a]]+=Fr(b)
    return v
def nullspace(M):
    M=[r[:] for r in M]; n=len(M[0]); piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; q=M[r][c]; M[r]=[x/q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0: f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==len(M): break
    free=[c for c in range(n) if c not in piv]; out=[]
    for f in free:
        v=[Fr(0)]*n; v[f]=Fr(1)
        for i,c in enumerate(piv): v[c]=-M[i][f]
        out.append(v)
    return out
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def Q(x,y=None):
    if y is None: y=x
    s=(x[8]*(y[6]+y[7])+y[8]*(x[6]+x[7]))/2-x[6]*y[6]-x[7]*y[7]-sum(x[i]*y[i] for i in range(4))/2
    return s
def relations(mu,m,nu):
    R=[vec(a1=1,c1=1,b1=2,z1=2,t=-1),vec(a2=1,c2=1,b2=2,z2=2,t=-1)]
    k1=nu-mu[0]; k2=nu-mu[1]
    R.append(vec(a1=k1+m[0],c1=k1+m[1],b1=2*k1,a2=k2+m[2],c2=k2+m[3],b2=2*k2,t=-2*nu)); return R
def walls(mu,typ):
    """list of (name, functional). typ: string of 4 letters R/E for a1,c1,a2,c2.  z_j>0 always (type D': automatic, but keep)"""
    W=[('b1',vec(b1=1)),('b2',vec(b2=1)),('h1',vec(z1=1)),('h2',vec(z2=1))]
    for i,s in enumerate(('a1','c1','a2','c2')):
        W.append((s,vec(**{s:1})))
        if typ[i]=='E': W.append(('n-'+s,vec(z1=1,z2=1,**{s:-1})))
    return W
def rays(B,W):
    """extreme rays of {x=sum c_i B_i : W(x)>=0}; brute force"""
    d=len(B); F=[[dot(w,b) for b in B] for _,w in W]; out=[]; seen=set()
    for sub in itertools.combinations(range(len(W)),d-1):
        N=nullspace([F[i] for i in sub])
        if len(N)!=1: continue
        for sg in (1,-1):
            c=[sg*x for x in N[0]]; vals=[dot(f,c) for f in F]
            if all(v>=0 for v in vals) and any(v>0 for v in vals):
                key=tuple(v/sum(vals) for v in vals)
                if key not in seen: seen.add(key); out.append([sum(ci*b[i] for ci,b in zip(c,B)) for i in range(9)])
    return out
def maxQ(R):
    """max of Q(sum c_i r_i), c>=0, sum c=1 (numerically, several starts), returns (val, c)"""
    n=len(R); G=np.array([[float(Q(a,b)) for b in R] for a in R]); best=(-1e9,None); rng=np.random.default_rng(0)
    L=np.array([float(sum(r[:8])) for r in R]); G=G/np.outer(L,L)
    for s in range(30):
        c=rng.dirichlet(np.ones(n))
        for it in range(400):
            g=G@c; i=int(np.argmax(g)); d=-c.copy(); d[i]+=1; a=d@G@d; b=c@G@d
            st=1.0 if a>=0 else min(1.0,max(0,-b/a)); c=c+st*d
            if b<1e-12: break
        v=c@G@c
        if v>best[0]: best=(v,c/L)
    return best
def corner_ok(B,W,names,j,wall):
    """witness on the face b_j=0, wall=0 with all others >0 and Q>0"""
    F=dict(W); sub=[F['b%d'%j],F[wall]]; Bf=nullspace([[dot(w,b) for b in B] for w in sub])
    if not Bf: return None
    Bf=[[sum(ci*b[i] for ci,b in zip(c,B)) for i in range(9)] for c in Bf]; W2=[(n,w) for n,w in W if n not in ('b%d'%j,wall)]
    R=rays(Bf,W2)
    if not R: return None
    s=[sum(r[i] for r in R) for i in range(9)]
    if not all(dot(w,s)>0 for n,w in W2): return None
    v,c=maxQ(R)
    if v<=1e-9: return None
    c=[Fr(float(x)).limit_denominator(1000)+Fr(1,2000) for x in c]
    for k in range(12):
        x=[sum(ci*r[i] for ci,r in zip(c,R)) for i in range(9)]
        if Q(x)>0 and all(dot(w,x)>0 for n,w in W2): return x
        c=[Fr(float(q)).limit_denominator(1000)+Fr(1,2000*2**(k+1)) for q in maxQ(R)[1]]
    return None
def analyse(mu,m,nu,typ):
    B=nullspace(relations(mu,m,nu)); assert len(B)==6
    W=walls(mu,typ); R=rays(B,W)
    if not R: return 'empty',None
    s=[sum(r[i] for r in R) for i in range(9)]
    if not all(dot(w,s)>0 for _,w in W): return 'empty',None
    v,c=maxQ(R)
    if v<=1e-12: return 'empty',None
    fl=[r for r in R if Q(r)<0]
    co=[]
    for i,sl in enumerate(('a1','c1','a2','c2')):
        if typ[i]!='E': continue
        j=1 if i<2 else 2
        for (jj,wl) in ((j,sl),(3-j,'n-'+sl)):
            x=corner_ok(B,W,None,jj,wl)
            if x is not None: co.append(('b%d'%jj,wl,x))
    return ('flow' if fl else 'noflow'),co
if __name__=="__main__":
    M=int(sys.argv[1]); from collections import Counter; C=Counter(); 
    for mu in ((0,0),(1,0),(1,-1),(1,1)):
        for m in itertools.product(range(-M,M+1),repeat=4):
            if mu[0]==mu[1] and ((m[0],m[1])>(m[2],m[3])): continue
            if m[0]>m[1] or m[2]>m[3]: continue
            q=sum(x*x for x in m); s=mu[0]+mu[1]; rhs=2-mu[0]**2-mu[1]**2
            # q/2 = rhs + 2 nu s
            if s==0:
                if q!=2*rhs: continue
                nus=[Fr(k,2) for k in range(-2*M-2,2*M+3)]
            else: nus=[(Fr(q,2)-rhs)/(2*s)]
            for nu in nus:
                mb=[nu-mu[j]-Fr(m[2*j]+m[2*j+1],2) for j in (0,1)]
                if any(x.denominator!=1 for x in mb): continue
                for typ in itertools.product('RE',repeat=4):
                    if 'E' not in typ: continue
                    if any(typ[i]=='E' and abs(m[i]-mu[i//2])!=1 for i in range(4)): continue
                    r,co=analyse(mu,m,nu,typ)
                    if r=='empty': continue
                    C[r,bool(co)]+=1
                    print(mu,"nu",nu,"m",m,''.join(typ),"mb",tuple(int(x) for x in mb),r,[(a,b,'(%s)'%','.join('%.2f'%float(y) for y in x)) for a,b,x in co][:2],len(co),"" if (r=='flow' or co) else "<<<<<<<<")
    print(C)
