"""Klein-Gordon lattice: check of (1.3)/(4.1) of [K], and of the scheme identity of [K, Lemma 4]
   (no truncation), antisymmetry under a<->abar, no resonant monomials, U real."""
import random, math, sys
import numpy as np
eps=1.0
def G_terms(seed):
    rg=random.Random(seed)
    # monomials z_{-1}^a z_0^b z_1^c with degree 3..4
    T=[]
    for a in range(5):
        for b in range(5):
            for c in range(5):
                if 3<=a+b+c<=4: T.append((rg.uniform(-1,1),(a,b,c)))
    return T
def Gval(T,z): return sum(c*z[0]**a*z[1]**b*z[2]**d for c,(a,b,d) in T)
def Gder(T,z,k):
    s=0
    for c,e in T:
        if e[k]:
            f=list(e); f[k]-=1
            s+=c*e[k]*z[0]**f[0]*z[1]**f[1]*z[2]**f[2]
    return s
def energy_identity(seed):
    rg=random.Random(seed); T=G_terms(seed)
    n=12
    q=[0,0,0]+[rg.uniform(-.5,.5) for _ in range(n)]+[0,0,0]
    p=[0,0,0]+[rg.uniform(-.5,.5) for _ in range(n)]+[0,0,0]
    N=len(q); V=[2.5+2*rg.random() for _ in range(N)]; F=[rg.uniform(-1,1) for _ in range(N)]
    Q=lambda y: q[y] if 0<=y<N else 0.0
    P=lambda y: p[y] if 0<=y<N else 0.0
    # gradient of calG
    def dG(y):  # d/dq_y of sum_w G_w ; G_w(z)=G(q_{w-1},q_w,q_{w+1})
        s=0
        for k,w in ((0,y+1),(1,y),(2,y-1)):
            s+=Gder(T,(Q(w-1),Q(w),Q(w+1)),k)
        return s
    qd=[p[y] for y in range(N)]
    pd=[-(V[y]*q[y]+eps*(Q(y-1)+Q(y+1)))-dG(y) for y in range(N)]
    Qd=lambda y: qd[y] if 0<=y<N else 0.0
    # note: outside [3,n+3) data vanish but derivatives need not; weights/energy densities use all sites
    lhs=0
    for x in range(N):
        ed=p[x]*pd[x]+V[x]*q[x]*qd[x]+eps/2*(qd[x]*(Q(x-1)+Q(x+1))+q[x]*(Qd(x-1)+Qd(x+1)))
        for k,y in ((0,x-1),(1,x),(2,x+1)): ed+=Gder(T,(Q(x-1),Q(x),Q(x+1)),k)*Qd(y)
        lhs+=F[x]*ed
    def der(w,y): # d G_w / d q_y
        k=y-w+1
        return Gder(T,(Q(w-1),Q(w),Q(w+1)),k) if 0<=k<=2 else 0.0
    def cur(x,b): return eps/2*(Q(b)*P(x)-Q(x)*P(b))+P(x)*der(b,x)-P(b)*der(x,b)
    rhs=sum((F[x+1]-F[x])*cur(x,x+1) for x in range(N-1))
    return lhs,rhs
for s in range(4):
    l,r=energy_identity(s); print('energy current identity',s,l,r,abs(l-r))

def scheme(R,K,seed):
    rg=random.Random(seed); T=G_terms(seed+100)
    n=2*R+1; off=2   # sites -2..n+1 stored with offset
    tot=n+4
    q=np.array([rg.uniform(-.3,.3) for _ in range(tot)]); p=np.array([rg.uniform(-.3,.3) for _ in range(tot)])
    V=np.array([2.5+3*rg.random() for _ in range(tot)])
    Hm=np.diag(V[off:off+n])+eps*(np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1))
    E,ph=np.linalg.eigh(Hm); om=np.sqrt(E)     # ph[y,i]
    def GG(w,k): return Gder(T,(q[off+w-1],q[off+w],q[off+w+1]),k)
    def dG(y): return GG(y+1,0)+GG(y,1)+GG(y-1,2)
    pd=np.array([-(V[off+y]*q[off+y]+eps*(q[off+y-1]+q[off+y+1]))-dG(y) for y in range(n)])
    qb=q[off:off+n]; pb=p[off:off+n]
    Qm=ph.T@qb; Pm=ph.T@pb; Qmd=ph.T@pb; Pmd=ph.T@pd
    a=(np.sqrt(om)*Qm+1j*Pm/np.sqrt(om))/math.sqrt(2)
    ad=(np.sqrt(om)*Qmd+1j*Pmd/np.sqrt(om))/math.sqrt(2)
    interior=[w for w in range(n) if w-1>=0 and w+1<n]
    # e_i
    e=np.zeros(n)
    for i in range(n):
        s=eps*(ph[0,i]*q[off-1]+ph[n-1,i]*q[off+n])
        for y in range(n):
            for k,w in ((0,y+1),(1,y),(2,y-1)):
                if w not in interior: s+=ph[y,i]*GG(w,k)
        e[i]=s
    # polynomials in 2n variables: exponent tuple of length 2n (a_1..a_n, abar_1..abar_n)
    Z=2*n
    def mul(F,H):
        r={}
        for k1,c1 in F.items():
            for k2,c2 in H.items():
                k=tuple(x+y for x,y in zip(k1,k2)); r[k]=r.get(k,0)+c1*c2
        return r
    def addto(F,H,c=1):
        for k,v in H.items(): F[k]=F.get(k,0)+c*v
    def unit(j): return tuple(1 if l==j else 0 for l in range(Z))
    qpol=[];ppol=[]
    for y in range(n):
        F={};H={}
        for i in range(n):
            c=ph[y,i]/math.sqrt(2*om[i]); F[unit(i)]=c; F[unit(n+i)]=c
            d=-1j*math.sqrt(om[i]/2)*ph[y,i]; H[unit(i)]=d; H[unit(n+i)]=-d
        qpol.append(F);ppol.append(H)
    one={tuple([0]*Z):1.0}
    cache={}
    def mono(ys):  # product of qpol for sorted tuple of sites
        ys=tuple(sorted(ys))
        if ys in cache: return cache[ys]
        r=one if not ys else mul(mono(ys[:-1]),qpol[ys[-1]])
        cache[ys]=r; return r
    def Gderpol(w,k):
        r={}
        for c,ex in T:
            if ex[k]:
                f=list(ex); f[k]-=1
                ys=(w-1,)*f[0]+(w,)*f[1]+(w+1,)*f[2]
                addto(r,mono(ys),c*ex[k])
        return r
    grad=[{} for _ in range(n)]
    for w in interior:
        for k,y in ((0,w-1),(1,w),(2,w+1)): addto(grad[y],Gderpol(w,k))
    h=[]
    for i in range(n):
        F={}
        for y in range(n): addto(F,grad[y],ph[y,i])
        h.append(F)
    vals=np.concatenate([a,np.conj(a)])
    def ev(F):
        s=0
        for k,c in F.items():
            t=c
            for l,ex in enumerate(k):
                if ex: t*=vals[l]**ex
            s+=t
        return s
    def d(F,l):
        r={}
        for k,c in F.items():
            if k[l]:
                k2=list(k);k2[l]-=1; r[tuple(k2)]=c*k[l]
        return r
    swap=lambda F:{k[n:]+k[:n]:c for k,c in F.items()}
    # current
    b=R;x=R-1
    J={}
    addto(J,mul(qpol[b],ppol[x]),eps/2); addto(J,mul(qpol[x],ppol[b]),-eps/2)
    addto(J,mul(ppol[x],Gderpol(b,0)))      # d/dq_x G_b, x=b-1 -> k=0
    addto(J,mul(ppol[b],Gderpol(x,2)),-1)   # d/dq_b G_x, b=x+1 -> k=2
    jval=eps/2*(q[off+b]*p[off+x]-q[off+x]*p[off+b])+p[off+x]*GG(b,0)-p[off+b]*GG(x,2)
    chk=abs(ev(J)-jval)
    dsum=0;Rsum=0;res=0;anti=0;sym=0;imU=0;mind=1e9;maxdeg=0
    for j in range(1,K+1):
        Js=swap(J);U={}
        for k,c in J.items():
            anti=max(anti,abs(c+Js.get(k,0)))
            al=k[:n];be=k[n:]
            if al==be: res=max(res,abs(c)); continue
            f=sum((al[i]-be[i])*om[i] for i in range(n)); mind=min(mind,abs(f))
            U[k]=-1j*c/f; imU=max(imU,abs(U[k].imag))
        Us=swap(U)
        for k,c in U.items(): sym=max(sym,abs(c-Us.get(k,0)))
        Jn={}
        for i in range(n):
            A=d(U,i);B=d(U,n+i); va=ev(A);vb=ev(B)
            dsum+=va*ad[i]+vb*np.conj(ad[i])
            Rsum+=-1j*(va-vb)*e[i]/math.sqrt(2*om[i])
            D=dict(A); addto(D,B,-1)
            addto(Jn,mul(D,h[i]),-1j/math.sqrt(2*om[i]))
        J=Jn
    lhs=jval+dsum;rhs=ev(J)+Rsum
    return dict(R=R,K=K,j_check=chk,identity=abs(lhs-rhs),size=abs(lhs),im=abs(complex(dsum).imag),resonant=res,antisym=anti,Usym=sym,U_imag_coeff=imU,min_den=mind,monomials=len(J),maxdeg=max(sum(k) for k in J))
print(scheme(2,1,1)); print(scheme(2,1,2)); sys.stdout.flush()
if len(sys.argv)>1: print(scheme(2,2,3))
