# Pointwise check of the "second derivation" of (8.7) and of (8.5) in the resonant model  eta*h0+eta^2*h1  (modes |n|<=M, all resonant sextuples, random coefficients).
# With e=J-J*, claim:  d/dt[ 1/2|e|^2 -(eta/lam) sum_{k!=0} h1^k + (eta/lam) sum_{k in N} rho_k h1^k ] - i eta^2 sum_{k not in N}(k.J*)h1^k = O(eta^3/r)  (exactly divisible by eta^3)
# and for the text:   d/dt (Q+eta Q1) - eta^2 E_high = eta^3 {Q1,h1}.
import itertools, random
from mpmath import mp, mpf, mpc
mp.dps=40
random.seed(3)
M=7; modes=list(range(-M,M+1)); n=len(modes); lam=mpf('0.7')
by={}
for t in itertools.combinations_with_replacement(range(n),3):
    by.setdefault((sum(modes[i] for i in t),sum(modes[i]**2 for i in t)),[]).append(t)
H=[]   # (A,B,c): c * v_A * conj(v_B)   both orientations
H0=[]
for l in by.values():
    for A in l:
        for B in l:
            if A<B:
                c=mpc(random.uniform(-1,1),random.uniform(-1,1)); H.append((A,B,c)); H.append((B,A,c.conjugate()))
        H0.append((A,mpf(random.uniform(-1,1))))
print("modes",n,"harmonics",len(H),"trivial monomials",len(H0))
def kap(A,B):
    k=[0]*n
    for i in B: k[i]+=1
    for i in A: k[i]-=1
    return k
K=[kap(A,B) for A,B,c in H]
def J(v): return [abs(z)**2 for z in v]
def mono(v,A,B,c):
    x=c
    for i in A: x*=v[i]
    for i in B: x*=v[i].conjugate()
    return x
def field(v,eta):
    # dv/dt=-i d/dvbar (eta h0+eta^2 h1)
    Jv=J(v); m=sum(Jv); g=[eta*(2*lam*m-lam*Jv[i])*v[i] for i in range(n)]
    for A,B,c in H:
        for j in range(3):
            x=c
            for i in A: x*=v[i]
            for jj in range(3):
                if jj!=j: x*=v[B[jj]].conjugate()
            g[B[j]]+=eta**2*x
    for A,c in H0:
        for i in set(A):
            e=A.count(i); x=c*e*v[i]
            y=1
            for q in set(A):
                y*=Jv[q]**(A.count(q)-(1 if q==i else 0))
            g[i]+=eta**2*x*y
    return [-1j*z for z in g]
dot=lambda a,b: sum(x*y for x,y in zip(a,b))
def test(eta,seed):
    random.seed(seed)
    v=[mpc(random.gauss(0,1),random.gauss(0,1))/(1+abs(m))**1.5 for m in modes]
    Jv=J(v); r=mpf('0.02')
    # J*: project J on the orthogonal complement of two harmonics (after a small random change of J), so that some k.J*=0 exactly
    Js=[x+mpf(random.uniform(-1,1))*r/8 for x in Jv]
    S=[]
    for k in random.sample(K,2):
        kk=[mpf(x) for x in k]
        for s in S:
            p=dot(kk,s)/dot(s,s); kk=[x-p*y for x,y in zip(kk,s)]
        if dot(kk,kk)>mpf(10)**-20: S.append(kk)
    # move v such that J is r/8-near J*
    for s in S:
        p=dot(Js,s)/dot(s,s); Js=[x-p*y for x,y in zip(Js,s)]
    v=[ (z/abs(z))*mp.sqrt(max(mpf('1e-6'),y+mpf(random.uniform(-1,1))*r/8)) for z,y in zip(v,Js)]
    Js=[mpf(y) for y in Js]
    Jv=J(v)
    N=[abs(dot(k,Js))>12*r for k in K]
    def E(v):
        Jv=J(v); e=[x-y for x,y in zip(Jv,Js)]
        s=dot(e,e)/2
        a=mpc(0);b=mpc(0)
        for (A,B,c),k,nn in zip(H,K,N):
            x=mono(v,A,B,c); a+=x
            if nn: b+=x*dot(k,Js)/dot(k,Jv)
        return s-(eta/lam)*a+(eta/lam)*b
    def QQ(v):
        Jv=J(v); b=mpc(0)
        for (A,B,c),k,nn in zip(H,K,N):
            if nn: b+=mono(v,A,B,c)*dot(k,Js)/dot(k,Jv)
        return dot(Js,Jv)-(eta/lam)*b
    f=field(v,eta); h=mpf(10)**-12
    vp=[z+h*w for z,w in zip(v,f)]; vm=[z-h*w for z,w in zip(v,f)]
    d1=(E(vp)-E(vm))/(2*h); d2=(QQ(vp)-QQ(vm))/(2*h)
    src=mpc(0)
    for (A,B,c),k,nn in zip(H,K,N):
        if not nn: src+=1j*eta**2*dot(k,Js)*mono(v,A,B,c)
    return d1-src, d2+src, src, sum(N), sum(1 for k in K if abs(dot(k,Js))<mpf(10)**-25), r
for seed in range(1,5):
    out=[]
    for eta in ['1e-2','1e-3','1e-4']:
        eta=mpf(eta); a,b,src,nn,nz,r=test(eta,seed)
        out.append("eta=%s: |defect E|/eta^3*r=%s |defect Q|/eta^3*r=%s (source/eta^2=%s)"%(mp.nstr(eta,3),mp.nstr(abs(a)/eta**3*r,6),mp.nstr(abs(b)/eta**3*r,6),mp.nstr(abs(src)/eta**2,5)))
    print("seed",seed,"#N=",nn,"of",len(K),"#exactly resonant:",nz); print("   "+"\n   ".join(out))
