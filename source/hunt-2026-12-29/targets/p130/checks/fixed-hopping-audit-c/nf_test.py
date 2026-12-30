# Small Anderson-DNLS system, polynomial algebra in (u, ubar, h) with the conventions (4.9), (4.10), (5.2)-(5.9), (6.6).
# Tests: (i) {N,F_B}=Z4-P ; (ii) (N+P)o phi^1_{F_B} = N+Z4+T_{1,6}+O(8) ; (iii) J_j o phi^{-1}(u0) = xi'_j + O ; (iv) frequencies.
import mpmath as mp, random, itertools, sys
mp.mp.dps=60
random.seed(5)
n=3
W=mp.mpf(3)
V0=[W*mp.mpf(random.random()) for _ in range(n)]
b=[1+mp.mpf(random.random()) for _ in range(n)]
H=mp.matrix(n,n)
for i in range(n):
    H[i,i]=V0[i]
    if i+1<n: H[i,i+1]=1;H[i+1,i]=1
E,Q=mp.eigsy(H)
lam=[E[i] for i in range(n)]
phi=[[Q[x,j] for x in range(n)] for j in range(n)]   # phi[j][x]
# polynomials: dict {(a,a',c):coef}
def add(P,k,v):
    P[k]=P.get(k,mp.mpc(0))+v
def unit(j): return tuple(1 if i==j else 0 for i in range(n))
def tadd(a,b): return tuple(x+y for x,y in zip(a,b))
zero=(0,)*n
P={}
for x in range(n):
    for i in range(n):
        for j in range(n):
            add(P,(unit(i),unit(j),unit(x)),phi[i][x]*phi[j][x])
for i,j,k,l in itertools.product(range(n),repeat=4):
    c=sum(b[x]*phi[i][x]*phi[j][x]*phi[k][x]*phi[l][x] for x in range(n))/2
    add(P,(tadd(unit(i),unit(j)),tadd(unit(k),unit(l)),zero),c)
Z4={k:v for k,v in P.items() if k[0]==k[1]}
S=[[phi[j][x]**2 for x in range(n)] for j in range(n)]
G=[sum(b[x]*phi[j][x]**4 for x in range(n)) for j in range(n)]
B=[[(1 if i==j else 2)*sum(b[x]*S[i][x]*S[j][x] for x in range(n)) for j in range(n)] for i in range(n)]
# check (5.6)
Z4b={}
for j in range(n):
    for x in range(n): add(Z4b,(unit(j),unit(j),unit(x)),S[j][x])
for i in range(n):
    for j in range(n): add(Z4b,(tadd(unit(i),unit(j)),tadd(unit(i),unit(j)),zero),B[i][j]/2)
print("(5.6) max diff:",mp.nstr(max(abs(Z4.get(k,0)-Z4b.get(k,0)) for k in set(Z4)|set(Z4b)),5))
FB={}
for k,v in P.items():
    if k[0]!=k[1]:
        d=sum((k[0][j]-k[1][j])*lam[j] for j in range(n))
        FB[k]=1j*v/d
def bracket(G_,H_):   # {G,H} of (4.9)
    R={}
    for (a,ap,c),g in G_.items():
        for (e,ep,f),h in H_.items():
            for j in range(n):
                t=0
                if a[j] and ep[j]: t+=a[j]*ep[j]
                if ap[j] and e[j]: t-=ap[j]*e[j]
                if t:
                    A=list(tadd(a,e));A[j]-=1
                    Ap=list(tadd(ap,ep));Ap[j]-=1
                    add(R,(tuple(A),tuple(Ap),tadd(c,f)),-1j*t*g*h)
    return R
def lin(*args):
    R={}
    for c,Pp in args:
        for k,v in Pp.items(): add(R,k,c*v)
    return R
N={(unit(j),unit(j),zero):lam[j] for j in range(n)}
ad=lambda F_,G_: bracket(G_,F_)
D=lin((1,ad(FB,N)),(-1,Z4),(1,P))
print("(i)  {N,F_B}-(Z4-P): max coef",mp.nstr(max(abs(v) for v in D.values()),5))
real=max(abs(FB[k]-mp.conj(FB[(k[1],k[0],k[2])])) for k in FB)
print("     F_B real:",mp.nstr(real,5))
def ev(Pp,u,h):
    s=mp.mpc(0)
    for (a,ap,c),v in Pp.items():
        t=v
        for j in range(n):
            if a[j]: t*=u[j]**a[j]
            if ap[j]: t*=mp.conj(u[j])**ap[j]
            if c[j]: t*=h[j]**c[j]
        s+=t
    return s
def dubar(Pp,j):
    R={}
    for (a,ap,c),v in Pp.items():
        if ap[j]:
            q=list(ap);q[j]-=1
            add(R,(a,tuple(q),c),v*ap[j])
    return R
def flow(Pp,u,h,t,steps):
    ds=[dubar(Pp,j) for j in range(n)]
    f=lambda w:[-1j*ev(ds[j],w,h) for j in range(n)]
    dt=mp.mpf(t)/steps
    w=list(u)
    # Gauss-Legendre-free: classical RK of order 8 replaced by Taylor via Richardson of RK4
    for _ in range(steps):
        k1=f(w);k2=f([w[i]+dt/2*k1[i] for i in range(n)]);k3=f([w[i]+dt/2*k2[i] for i in range(n)]);k4=f([w[i]+dt*k3[i] for i in range(n)])
        w=[w[i]+dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]) for i in range(n)]
    return w
T16=lin((mp.mpf(1)/2,ad(FB,P)),(mp.mpf(1)/2,ad(FB,Z4)))
u1=[mp.mpc(random.gauss(0,1),random.gauss(0,1)) for _ in range(n)]
h1=[mp.mpf(random.gauss(0,1)) for _ in range(n)]
J=[{(unit(j),unit(j),zero):mp.mpf(1)} for j in range(n)]
adJ=[]
for j in range(n):
    L=[J[j]]
    for r in range(3): L.append(ad(FB,L[-1]))
    adJ.append(L)
def xiprime(j,u,h,K):
    return sum((-1)**r/mp.factorial(r)*ev(adJ[j][r],u,h) for r in range(K+1))
print("(ii),(iii) residuals for u=eps*u1, h=eps^2*h1; the exponents are measured from successive eps")
prev=None
for e in (1,2,3):
    eps=mp.mpf(10)**(-e)/2
    u=[eps*z for z in u1];h=[eps**2*z for z in h1]
    w=flow(FB,u,h,1,40)
    HP=lin((1,N),(1,P))
    lhs=ev(HP,w,h)
    r0=abs(lhs-ev(N,u,h)-ev(Z4,u,h))
    r1=abs(lhs-ev(N,u,h)-ev(Z4,u,h)-ev(T16,u,h))
    wm=flow(FB,u,h,-1,40)
    rj=[max(abs(abs(wm[j])**2-xiprime(j,u,h,K)) for j in range(n)) for K in range(4)]
    cur=[r0,r1]+rj
    print(mp.nstr(eps,3),[mp.nstr(c,4) for c in cur], "orders:",[mp.nstr(mp.log(prev[i]/cur[i])/mp.log(10),4) for i in range(len(cur))] if prev else "")
    prev=cur
