# Theorem 10: (A) exact rational test of every sum and of the identity behind (ii); (B) LP values of (ii) and (iii).
import itertools, random, sys, numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, vstack
random.seed(5)
def setup(S,L,R,N):
    r=[None]+[Fr(1,S*L*R**k) for k in range(1,N+1)]
    C=list(itertools.product((0,1),repeat=N))
    def d(c,cc):
        for k in range(N):
            if c[k]!=cc[k]: return r[k+1]
        return Fr(0)
    T=S*R**N                      # grid of step 1/T: all window end points are multiples of 1/T
    def win(k,i):                 # s in {0..S-1} with ((i,i+1)/T) in W_k^s
        per=T//R**k               # cells per period; window = per/S cells
        return (i%per)//(per//S)
    return r,C,d,T,win
def exact(S,L,R,N,trials=3):
    r,C,d,T,win=setup(S,L,R,N); g=Fr(2,N); two=2**N
    f={c:sum(r[k+1]*c[k] for k in range(N))/2 for c in C}
    assert max(abs(f[a]-f[b])/d(a,b) for a in C for b in C if a!=b)<=Fr(2,3)
    # |v|, <f,v>
    J=[(k,c,tuple(1 if i==k-1 else c[i] for i in range(N))) for k in range(1,N+1) for c in C if c[k-1]==0]
    assert all(d(c,c2)==r[k] for k,c,c2 in J)
    rate={k:g/two/r[k] for k in range(1,N+1)}
    assert sum(d(c,c2)*rate[k] for k,c,c2 in J)==1
    assert sum((f[c2]-f[c])*rate[k] for k,c,c2 in J)==Fr(1,2)
    # windows: length of each interval L r_k, measure 1/S
    for k in range(1,N+1):
        assert Fr(T//R**k//S,T)==L*r[k]
        for s in range(S): assert Fr(sum(win(k,i)==s for i in range(T)),T)==Fr(1,S)
    for s in range(S):
        # zeta_k at grid points
        z={k:[Fr(0)] for k in range(1,N+1)}
        for k in z:
            for i in range(T): z[k].append(z[k][-1]+g/r[k]*(1-S*(win(k,i)==s))/T)
            assert z[k][-1]==0 and max(map(abs,z[k]))<=S*L*g and max(map(abs,z[k]))==max(s,S-1-s)*L*g
        phi={c:[sum((1 if c[k-1] else -1)*z[k][i] for k in z)/two for i in range(T+1)] for c in C}
        # sum_c |phi| <= 2SL/sqrt N : compare squares
        mx=max(sum(abs(phi[c][i]) for c in C) for i in range(T+1))
        assert mx**2<=Fr(4*S*S*L*L,N)
        for _ in range(trials):
            F={c:[Fr(random.randint(-9,9),7) for i in range(T+1)] for c in C}   # any piecewise linear F
            ii=lambda h,i:(h[i]+h[i+1])/2/T      # exact integral of a linear function over a cell
            Fv=sum(rate[k]*sum(ii(F[c2],i)-ii(F[c],i) for i in range(T)) for k,c,c2 in J)
            Fvs=sum(rate[k]*sum((ii(F[c2],i)-ii(F[c],i)) for i in range(T) if win(k,i)==s) for k,c,c2 in J)
            Fphi=sum((F[c][i+1]-F[c][i])*(phi[c][i]+phi[c][i+1])/2 for c in C for i in range(T)) # d_t F const, phi linear
            assert Fv-S*Fvs+Fphi==0
        vs=sum(d(c,c2)*rate[k]*Fr(sum(win(k,i)==s for i in range(T)),T) for k,c,c2 in J); assert vs==Fr(1,S)
    print('exact ok: S,L,R,N =',S,L,R,N,'  sup_t sum_c|phi_s| =',float(mx),' bound 2SL/sqrt N =',2*S*L/N**.5)
exact(2,1,4,1); exact(2,1,4,2); exact(3,2,5,2); exact(2,1,4,3,1)
def lp(S,L,R,N,mode,s=0,tau=0.,Lam=1.):
    r,C,d,T,win=setup(S,L,R,N); g=2./N; two=2**N; ci={c:i for i,c in enumerate(C)}
    nv=len(C)*(T+1); V=lambda c,i:ci[c]*(T+1)+i
    rows=[];cols=[];vals=[];b=[];k0=0
    def con(a,bb,w):
        nonlocal k0
        for sg in (1.,-1.):
            rows.extend([k0,k0]);cols.extend([a,bb]);vals.extend([sg,-sg]);b.append(w);k0+=1
    for c in C:
        for i in range(T): con(V(c,i),V(c,i+1),Lam/T)
    for a,bb in itertools.combinations(C,2):
        for i in range(T+1): con(V(a,i),V(bb,i),Lam*float(d(a,bb)))
    J=[(k,c,tuple(1 if i==k-1 else c[i] for i in range(N))) for k in range(1,N+1) for c in C if c[k-1]==0]
    obj=np.zeros(nv)
    for k,c,c2 in J:
        rt=g/two/float(r[k])
        for i in range(T):
            w=rt/(2*T)*((1-S*(win(k,i)==s)) if mode=='ii' else 1)
            for e in (i,i+1): obj[V(c2,e)]+=w; obj[V(c,e)]-=w
            if mode=='iii' and win(k,i)==s:
                for e in (i,i+1): con(V(c,e),V(c2,e),tau*float(r[k]))
    A=coo_matrix((vals,(rows,cols)),shape=(k0,nv)).tocsr()
    bd=[(None,None)]*nv; bd[0]=(0,0)
    res=linprog(-obj,A_ub=A,b_ub=np.array(b),bounds=bd,method='highs')
    return -res.fun
print('LP (ii): sup |<F,v>-S<F,v_s>|, Lip F<=1; bound 2SL/sqrt N')
for (S,L,R,N) in ((2,1,4,1),(2,1,4,2),(2,1,4,3),(3,1,4,2),(3,1,4,3),(2,2,4,2),(2,2,4,3)):
    vals=[lp(S,L,R,N,'ii',s) for s in range(S)]
    print('  S,L,R,N=',S,L,R,N,' value %.4f  bound %.4f'%(max(vals),2*S*L/N**.5)); sys.stdout.flush()
print('LP (iii): sup <F,v>, Lip F<=Lam, prohibitions with tau; bound tau+2SL/sqrt(N) Lam')
for (S,L,R,N) in ((2,1,4,1),(2,1,4,2),(2,1,4,3),(3,1,4,3)):
    for tau in (0.,.1):
        print('  S,L,R,N=',S,L,R,N,'tau',tau,' value %.4f'%max(lp(S,L,R,N,'iii',s,tau) for s in range(S)),' bound %.4f'%(tau+2*S*L/N**.5)); sys.stdout.flush()
