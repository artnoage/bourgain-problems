# Numerical test of Lemma 4.3 with 80 digits (illustration only).  Wirtinger calculus: z and zb independent.
import sympy as sp, mpmath as mp, random
mp.mp.dps=80
random.seed(3)
g=lambda: mp.mpf(random.gauss(0,1))
def build(d,pfun,k):
    z=sp.symbols('z0:%d'%d); zb=sp.symbols('zb0:%d'%d); w,wb=sp.symbols('w wb')
    zz=sum(t**2 for t in z); zbzb=sum(t**2 for t in zb); n2=sum(a*b for a,b in zip(z,zb))
    y2=-sum((a-b)**2 for a,b in zip(z,zb))/4
    ay=sp.sqrt(y2); az=sp.sqrt(n2); kap2=zz*zbzb/n2**2
    s=(kap2-sp.Rational(1,16))/(sp.Rational(1,4)-sp.Rational(1,16))
    chi=s**4*(35-84*s+70*s**2-20*s**3)
    N=pfun(z)/zz**k; Nb=pfun(zb)/zbzb**k
    reN=(w*N+wb*Nb)/2; v=-((n2**2-zz*zbzb)/4)/(ay*n2); e=sp.exp(w*wb)
    X=list(z)+[w]; Xb=list(zb)+[wb]
    lev=lambda f: sp.lambdify((z,zb,w,wb),[[sp.diff(f,a,b) for b in Xb] for a in X],'mpmath',cse=True)
    return {'chi':lev(chi*reN),'v':lev(v),'y':lev(ay),'z':lev(az),'ze':lev(az*e)}, sp.lambdify((z,zb,w,wb),kap2,'mpmath')
def mats(parts,kf,z,w):
    a=tuple(z); b=tuple(mp.conj(t) for t in z); k2=mp.re(kf(a,b,w,mp.conj(w)))
    out={key:mp.matrix(f(a,b,w,mp.conj(w))) for key,f in parts.items() if key!='chi'}
    out['N']=mp.matrix(parts['chi'](a,b,w,mp.conj(w))) if mp.mpf(1)/16<k2<mp.mpf(1)/4 else mp.zeros(len(a)+1)
    return mp.sqrt(k2),out
L=lambda Q,v: mp.re(sum(v[i]*Q[i,j]*mp.conj(v[j]) for i in range(len(v)) for j in range(len(v))))
nrm=lambda v: mp.sqrt(sum(abs(t)**2 for t in v))
tests={'d=2,N=x1^3/|x|^2':(2,lambda t:t[0]**3,1),'d=2,N=x1^2x2/|x|^2':(2,lambda t:t[0]**2*t[1],1),
       'd=3,N=x1x2x3/|x|^2':(3,lambda t:t[0]*t[1]*t[2],1)}
for name,(d,p,k) in tests.items():
    parts,kf=build(d,p,k); pts=[]; err=0; Av=0; A=0; ok=True
    for it in range(260):
        sc=mp.mpf(10)**random.uniform(-6,2)
        x=[g() for _ in range(d)]; y=[g()*sc for _ in range(d)]
        z=[mp.mpc(a,b) for a,b in zip(x,y)]; r=nrm(z); z=[t/r for t in z]
        w=2*mp.sqrt(random.random())*mp.expjpi(2*random.random()); pts.append((z,w)+mats(parts,kf,z,w))
    for z,w,kap,M in pts:
        x=[mp.re(t) for t in z]; y=[mp.im(t) for t in z]; ny=nrm(y); n=[t/ny for t in y]
        xn=sum(a*b for a,b in zip(x,n)); R=nrm([a-xn*b for a,b in zip(x,n)])
        for _ in range(6):
            al=mp.mpc(g(),g()); lhs=L(M['v'],[al*t for t in n]+[0]); rhs=2*ny*R**4*abs(al)**2
            err=max(err,abs(lhs-rhs)/abs(rhs))
            a0=[mp.mpc(g(),g()) for _ in range(d)]; an=sum(s*t for s,t in zip(a0,n)); f=mp.mpf(10)**random.uniform(-4,4)
            ap=[(s-an*t)*f for s,t in zip(a0,n)]; a=[al*t+s for s,t in zip(ap,n)]; na=nrm(ap)
            Av=max(Av,(lhs-L(M['v'],a+[0]))/(abs(al)*na+na**2/ny))
            ok&=abs(L(M['y'],a+[0])-na**2/(4*ny))<mp.mpf(10)**-40*(1+na**2/ny)
            ok&=L(M['z'],a+[0])>=nrm(a)**2/4*(1-mp.mpf(10)**-40)
            b=mp.mpc(g(),g()); ok&=L(M['ze'],a+[b])>=abs(b)**2*(1-mp.mpf(10)**-40)
            if .25<=kap<=.5:
                ok&= L(M['v'],[al*t for t in n]+[0])>=2*(mp.sqrt(3)/4)**5*abs(al)**2
                for q in range(8):
                    u=[mp.mpc(g(),g()) for _ in range(d)]; nu=nrm(u); u=[t/nu for t in u]; b=mp.mpc(g(),g())*mp.mpf(10)**random.uniform(-2,2)
                    A=max(A,-L(M['N'],u+[b])/(1+abs(b)))
    print(name,'| (iv) rel.err %s | (ii),(iii),(c1): %s | A needed in (v): %s | A in (i): %s'%(mp.nstr(err,3),ok,mp.nstr(Av,4),mp.nstr(A,4)))
    A=max(1.5*A,1.2*Av); c1=2*(mp.sqrt(3)/4)**5
    for delta in (mp.mpf('0.5'),mp.mpf('0.05')):
        B=A+A*A/(4*delta); C1=B/c1; C3=B+C1**2*A*A/delta+C1*A; C2=max(4*C3,C1); m1=m2=m3=mp.inf
        for z,w,kap,M in pts:
            U=M['N']+C1*M['v']+C2*M['y']+delta*M['z']+delta*M['ze']; U=(U+U.H)/2
            m1=min(m1,min(mp.eigh(U,eigvals_only=True)))
            U=M['N']+delta*M['z']+delta*M['ze']; m2=min(m2,min(mp.eigh((U+U.H)/2,eigvals_only=True)))
            U=M['N']+C2*M['y']+delta*M['z']+delta*M['ze']; m3=min(m3,min(mp.eigh((U+U.H)/2,eigvals_only=True)))
        print('   delta %s C1=%s C2=%s min eig (all terms) %s | without v,|y|: %s | without v only: %s'%tuple(mp.nstr(t,4) for t in (delta,C1,C2,m1,m2,m3)))
