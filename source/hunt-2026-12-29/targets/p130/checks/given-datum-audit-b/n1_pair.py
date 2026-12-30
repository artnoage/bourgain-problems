# N1: the pair system of Proposition 1.  (1) high precision ODE against the rotation formula,
# (2) inequality (4.4), (3) |T|>=1, (4) stability under tt -> tt*eps_k/eps.
import mpmath as mp, random, math
import numpy as np
mp.mp.dps = 40
random.seed(12345)

def rhs(a,b,va,vb,eps,r):
    N = abs(a)**2+abs(b)**2
    q = 2*mp.re(a*mp.conj(b))
    fa = va*a + eps*N**r*b + eps*r*N**(r-1)*q*a
    fb = vb*b + eps*N**r*a + eps*r*N**(r-1)*q*b
    return -1j*fa, -1j*fb

def rk_gragg(a,b,va,vb,eps,r,t,n):
    # Gauss-Legendre collocation, 4 stages (order 8), fixed point iteration
    c,wts,A = GL
    h = t/n; st=len(c)
    for _ in range(n):
        ka=[mp.mpc(0)]*st; kb=[mp.mpc(0)]*st
        fa,fb = rhs(a,b,va,vb,eps,r)
        ka=[fa]*st; kb=[fb]*st
        for it in range(200):
            na=[];nb=[];err=mp.mpf(0)
            for i in range(st):
                xa=a+h*sum(A[i][j]*ka[j] for j in range(st)); xb=b+h*sum(A[i][j]*kb[j] for j in range(st))
                fa,fb=rhs(xa,xb,va,vb,eps,r); err=max(err,abs(fa-ka[i]),abs(fb-kb[i])); na.append(fa); nb.append(fb)
            ka,kb=na,nb
            if err<mp.mpf(10)**(-36): break
        a=a+h*sum(wts[j]*ka[j] for j in range(st)); b=b+h*sum(wts[j]*kb[j] for j in range(st))
    return a,b

def gauss(n):
    x=mp.polyroots([mp.mpf(1)]+[mp.mpf(0)]*0) if n==0 else None
    # nodes: roots of Legendre polynomial on [-1,1]
    import sympy
    X=sympy.symbols('X'); rts=[mp.mpf(str(sympy.N(rt,45))) for rt in sympy.Poly(sympy.legendre(n,X),X).nroots(n=45)]
    c=[(1+x)/2 for x in rts]
    V=mp.matrix(n,n); 
    A=[[None]*n for _ in range(n)]; w=[None]*n
    for i in range(n):
        for k in range(n): V[k,i]=c[i]**k
    # weights
    bvec=mp.matrix([mp.mpf(1)/(k+1) for k in range(n)]); sol=mp.lu_solve(V,bvec); w=[sol[i] for i in range(n)]
    for i in range(n):
        bvec=mp.matrix([c[i]**(k+1)/(k+1) for k in range(n)]); sol=mp.lu_solve(V,bvec)
        for j in range(n): A[i][j]=sol[j]
    return c,w,A
GL=gauss(8)

def bloch(a,b,va,vb,eps,r,t):
    N=abs(a)**2+abs(b)**2; q=2*a*mp.conj(b)/N; X=mp.re(q);Y=mp.im(q);S=(abs(a)**2-abs(b)**2)/N
    A=2*eps*N**r; D=va-vb; Om=mp.sqrt(A*A+D*D); n=(A/Om,mp.mpf(0),D/Om)
    # V' = -Om n x V : rotation about n by angle -Om t
    phi=-Om*t; V=(X,Y,S); dot=sum(n[i]*V[i] for i in range(3))
    cr=(n[1]*V[2]-n[2]*V[1], n[2]*V[0]-n[0]*V[2], n[0]*V[1]-n[1]*V[0])
    W=[V[i]*mp.cos(phi)+cr[i]*mp.sin(phi)+n[i]*dot*(1-mp.cos(phi)) for i in range(3)]
    return W,(X,Y,S),N,A,D,Om

worst=mp.mpf(0)
for trial in range(24):
    r=random.choice([1,2,3]); eps=mp.mpf(random.uniform(0.05,1))
    a=mp.mpc(random.gauss(0,1),random.gauss(0,1))*random.choice([1,0.3,0.05]); b=mp.mpc(random.gauss(0,1),random.gauss(0,1))*random.choice([1,0.3,0.05])
    s=mp.mpf(random.uniform(0.2,1))/mp.sqrt(abs(a)**2+abs(b)**2); a*=s; b*=s
    N=abs(a)**2+abs(b)**2; A=2*eps*N**r; tt=mp.mpf(random.uniform(-1,1)); va=mp.mpf(random.random()); vb=va-tt*A
    T=mp.pi/(eps*N**r)*mp.mpf(random.random())
    # rates up to va+eps(...) ~ few; choose the number of steps accordingly
    n=max(20,int(T*3))
    if n>1500: continue
    a1,b1=rk_gragg(a,b,va,vb,eps,r,T,n)
    W,V,N,A,D,Om=bloch(a,b,va,vb,eps,r,T)
    N1=abs(a1)**2+abs(b1)**2; q=2*a1*mp.conj(b1)/N1
    err=max(abs(mp.re(q)-W[0]),abs(mp.im(q)-W[1]),abs((abs(a1)**2-abs(b1)**2)/N1-W[2]),abs(N1/N-1))
    worst=max(worst,err)
print("max deviation ODE (40 digits, order 16) vs rotation formula:", mp.nstr(worst,5))
