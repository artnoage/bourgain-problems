"""Exact check (in high precision) of the scheme identity for DNLS on a small box:
   j_{x->b} + d/dt sum_{j<=K} U_j = J_{K+1} + sum_j G_j   (no truncation: all modes are 'near'),
   antisymmetry J_j^* = -J_j, vanishing of the resonant coefficients, U_j^* = U_j."""
import mpmath as mp, random, itertools, sys
mp.mp.dps=60
def rnd(): return mp.mpf(random.getrandbits(180))/mp.mpf(2)**180
def run(R,p,K,lam,seed):
    random.seed(seed)
    n=2*R+1
    V=[6*rnd()-3 for _ in range(n)]
    H=mp.matrix(n,n)
    for i in range(n):
        H[i,i]=V[i]
        if i+1<n: H[i,i+1]=H[i+1,i]=1
    E,Q=mp.eigsy(H)
    phi=[[Q[y,i] for y in range(n)] for i in range(n)]
    # solution values on the box and the two outer neighbours
    u=[mp.mpc(rnd()-0.5,rnd()-0.5) for _ in range(n)]
    ul=mp.mpc(rnd()-0.5,rnd()-0.5); ur=mp.mpc(rnd()-0.5,rnd()-0.5)
    a=[mp.fsum(phi[i][y]*u[y] for y in range(n)) for i in range(n)]
    e=[phi[i][0]*ul+phi[i][n-1]*ur for i in range(n)]
    # time derivative of u in the box
    def udot(y):
        left=u[y-1] if y>0 else ul
        right=u[y+1] if y<n-1 else ur
        return -1j*(left+right+V[y]*u[y]+lam*abs(u[y])**(2*p)*u[y])
    ud=[udot(y) for y in range(n)]
    ad=[mp.fsum(phi[i][y]*ud[y] for y in range(n)) for i in range(n)]
    # polynomials: dict {(alpha,beta):coef}, alpha,beta tuples of exponents
    def mul(F,G):
        r={}
        for (a1,b1),c1 in F.items():
            for (a2,b2),c2 in G.items():
                k=(tuple(x+y for x,y in zip(a1,a2)),tuple(x+y for x,y in zip(b1,b2)))
                r[k]=r.get(k,mp.mpf(0))+c1*c2
        return r
    def add(F,G,c=1):
        r=dict(F)
        for k,v in G.items(): r[k]=r.get(k,mp.mpf(0))+c*v
        return r
    unit=[tuple(1 if j==i else 0 for j in range(n)) for i in range(n)]
    zero=tuple([0]*n)
    uu=[{(unit[i],zero):phi[i][y] for i in range(n)} for y in range(n)]
    ub=[{(zero,unit[i]):phi[i][y] for i in range(n)} for y in range(n)]
    # h_i
    pw=[]
    for y in range(n):
        F=uu[y]
        for _ in range(p): F=mul(mul(F,uu[y]),ub[y])
        pw.append(F)
    h=[]
    for i in range(n):
        F={}
        for y in range(n): F=add(F,pw[y],phi[i][y])
        h.append(F)
    def swap(F): return {(b,a):c for (a,b),c in F.items()}
    hb=[swap(F) for F in h]
    def ev(F):
        s=mp.mpf(0)
        for (al,be),c in F.items():
            t=c
            for i in range(n):
                if al[i]: t*=a[i]**al[i]
                if be[i]: t*=mp.conj(a[i])**be[i]
            s+=t
        return s
    def da(F,i):
        r={}
        for (al,be),c in F.items():
            if al[i]:
                al2=list(al); al2[i]-=1; r[(tuple(al2),be)]=c*al[i]
        return r
    def db(F,i):
        r={}
        for (al,be),c in F.items():
            if be[i]:
                be2=list(be); be2[i]-=1; r[(al,tuple(be2))]=c*be[i]
        return r
    b=R; x=R-1
    J={}
    for i in range(n):
        for l in range(n):
            c=phi[i][b]*phi[l][x]-phi[l][b]*phi[i][x]
            k=(unit[l],unit[i]); J[k]=J.get(k,0)-1j*c
    jval=2*mp.im(mp.conj(u[b])*u[x])
    out=[abs(ev(J)-jval)]
    dsum=mp.mpf(0); Gsum=mp.mpf(0); res=mp.mpf(0); anti=mp.mpf(0); sym=mp.mpf(0); mind=mp.inf
    for j in range(K+1):
        U={}
        Js=swap(J)
        for k,c in J.items():
            anti=max(anti,abs(c+Js.get(k,0)))
            al,be=k
            if al==be: res=max(res,abs(c)); continue
            f=mp.fsum((al[i]-be[i])*E[i] for i in range(n))
            mind=min(mind,abs(f))
            U[k]=-1j*c/f
        Us=swap(U)
        for k,c in U.items(): sym=max(sym,abs(c-Us.get(k,0)))
        # d/dt U_j by the chain rule with the true derivative of a
        for i in range(n):
            A=ev(da(U,i)); B=ev(db(U,i))
            dsum+=A*ad[i]+B*mp.conj(ad[i])
            Gsum+=-1j*(A*e[i]-B*mp.conj(e[i]))
        Jn={}
        for i in range(n):
            Jn=add(Jn,mul(da(U,i),h[i]),-1j*lam)
            Jn=add(Jn,mul(db(U,i),hb[i]),1j*lam)
        J=Jn
    lhs=jval+dsum; rhs=ev(J)+Gsum
    return dict(R=R,p=p,K=K,j_check=out[0],identity=abs(lhs-rhs),size=abs(lhs),resonant=res,antisym=anti,Usym=sym,min_den=mind,monomials=len(J))
for args in [(1,1,1,mp.mpf('0.7'),1),(1,1,2,mp.mpf('0.7'),2),(1,1,3,mp.mpf('-1.3'),3),(1,2,1,mp.mpf('0.4'),4),(2,1,1,mp.mpf('0.9'),5),(1,2,2,mp.mpf('-0.6'),6)]:
    r=run(*args)
    print({k:(mp.nstr(v,6) if isinstance(v,(mp.mpf,mp.mpc)) else v) for k,v in r.items()})
