# numerical test of Section 8, Step 2 and Step 5 for a toy block: number of zeros of phi in the disc = number for theta=0,
# also when e is (nearly) a critical value of v(.,y); every zero of phi has a site k in V with |v(T^k(x,y))-e|<=3/lambda
import mpmath as mp, random, cmath
mp.mp.dps=60
random.seed(11)
a=mp.mpf(2)
def v(x,y): return mp.cos(2*mp.pi*x)+a*mp.cos(2*mp.pi*y)
def Tk(x,y,k,tau,o1,o2): return x+tau*k*y+k*o1+mp.mpf(tau*k*(k-1))/2*o2, y+k*o2
def phi(x,y,e,lam,b,V,tau,o1,o2,theta=1):
    d=[lam*(v(*Tk(x,y,k,tau,o1,o2))-e) for k in range(b)]
    Vc=[k for k in range(b) if k not in V]
    H=mp.zeros(b)
    for k in range(b):
        H[k,k]=d[k]
        if k+1<b: H[k,k+1]=H[k+1,k]=1
    S=mp.zeros(len(V))
    if Vc:
        A=mp.matrix(len(Vc)); 
        for i,p in enumerate(Vc):
            for jn,q in enumerate(Vc): A[i,jn]=H[p,q]
        B=mp.zeros(len(V),len(Vc))
        for i,p in enumerate(V):
            for jn,q in enumerate(Vc): B[i,jn]=H[p,q]
        G=A**-1; Corr=B*G*B.T
    for i,p in enumerate(V):
        for jn,q in enumerate(V):
            K=(H[p,q] if p!=q else 0)-(Corr[i,jn] if Vc else 0)
            S[i,jn]=(d[p] if p==q else 0)+theta*K
    return mp.det(S)
def winding(f,x0,r,n=720):
    vals=[f(x0+r*mp.expjpi(2*mp.mpf(t)/n)) for t in range(n)]
    tot=mp.mpf(0); mn=min(abs(z) for z in vals)
    for t in range(n): tot+=mp.arg(vals[(t+1)%n]/vals[t])
    return tot/(2*mp.pi), mn
def run(tau,crit,L,offs):
    o1=mp.sqrt(2)-1; o2=(mp.sqrt(5)-1)/2; lam=mp.mpf(10)**L; b=6
    M=2; r1=8; c0=mp.mpf(1)/(20*M*r1)
    y0=mp.mpf(random.random()); k0=random.randrange(0,b)
    # choose x0 such that site k0 is resonant
    xk=mp.mpf(0) if crit else mp.mpf(random.random())
    x0=xk-(Tk(0,y0,k0,tau,o1,o2)[0]); e=v(xk,y0+k0*o2)+offs
    V=[k for k in range(b) if abs(v(*Tk(x0,y0,k,tau,o1,o2))-e)<=lam**(-c0)]
    if k0 not in V: return None
    rx=mp.mpf('0.75')*lam**(-3*c0); 
    ry=lam**(-5*M*c0)/(max(1,abs(tau))*b)
    res=[]
    for y in (y0,y0+ry*mp.expjpi(mp.mpf('0.3')),y0-ry):
        for th in (0,1):
            n,mn=winding(lambda x:phi(x,y,e,lam,b,V,tau,o1,o2,th),x0,rx)
            res.append((th,mp.nstr(n,6),mp.nstr(mn,4)))
    return V,k0,mp.nstr(rx,5),res
for L in (40,200):
    for tau in (0,1):
        for crit,offs in ((False,0),(True,0),(True,mp.mpf(10)**(-L)),(True,-mp.mpf(10)**(-L//2))):
            print("lambda=1e%d tau=%d crit=%s offs=%s"%(L,tau,crit,mp.nstr(offs,3)), run(tau,crit,L,offs))
