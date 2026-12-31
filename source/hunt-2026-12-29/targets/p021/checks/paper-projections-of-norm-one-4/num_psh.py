# Numerical test of Lemma 4.3 (illustration only).  Wirtinger calculus with sympy: z and zb independent.
import sympy as sp, numpy as np, sys
rng=np.random.default_rng(1)
def build(d,pfun,k):
    z=sp.symbols('z0:%d'%d); zb=sp.symbols('zb0:%d'%d); w,wb=sp.symbols('w wb')
    zz=sum(t**2 for t in z); zbzb=sum(t**2 for t in zb); n2=sum(a*b for a,b in zip(z,zb))
    y2=-sum((a-b)**2 for a,b in zip(z,zb))/4
    ay=sp.sqrt(y2); az=sp.sqrt(n2)
    kap2=zz*zbzb/n2**2
    s=(kap2-sp.Rational(1,16))/(sp.Rational(1,4)-sp.Rational(1,16))
    chi_in=s**4*(35-84*s+70*s**2-20*s**3)      # C^3 smoothstep in kappa^2, 0 at kappa=1/4, 1 at kappa=1/2
    N=pfun(z)/zz**k; Nb=pfun(zb)/zbzb**k       # real coefficients
    reN=(w*N+wb*Nb)/2
    wedge2=(n2**2-zz*zbzb)/4
    v=-wedge2/(ay*n2)
    e=sp.exp(w*wb)
    X=list(z)+[w]; Xb=list(zb)+[wb]
    def lev(f):
        M=[[sp.diff(f,a,b) for b in Xb] for a in X]
        return sp.lambdify((z,zb,w,wb),M,'numpy',cse=True)
    parts={'chi':lev(chi_in*reN),'one':lev(reN),'v':lev(v),'y':lev(ay),'z':lev(az),'ze':lev(az*e)}
    vals=sp.lambdify((z,zb,w,wb),[kap2],'numpy')
    return parts,vals
def mats(parts,vals,zz,ww):
    a=tuple(zz); b=tuple(np.conj(zz)); 
    k2=vals(a,b,ww,np.conj(ww))[0].real
    out={}
    for key,f in parts.items():
        if key in('chi','one'): continue
        out[key]=np.array(f(a,b,ww,np.conj(ww)),dtype=complex)
    if k2>=0.25: out['N']=np.zeros_like(out['v'])+np.array(parts['one'](a,b,ww,np.conj(ww)),dtype=complex)
    elif k2<=1/16: out['N']=np.zeros_like(out['v'])
    else: out['N']=np.array(parts['chi'](a,b,ww,np.conj(ww)),dtype=complex)
    return np.sqrt(k2),out
tests={'d=2,N=x1^3/|x|^2':(2,lambda t:t[0]**3,1),'d=2,N=x1^2x2/|x|^2':(2,lambda t:t[0]**2*t[1],1),
       'd=3,N=x1x2x3/|x|^2':(3,lambda t:t[0]*t[1]*t[2],1)}
for name,(d,p,k) in tests.items():
    parts,vals=build(d,p,k)
    # 1. formula (iv) and lower bound (v)
    err=0; worst=0
    pts=[]
    for it in range(4000):
        x=rng.normal(size=d); y=rng.normal(size=d)*10**rng.uniform(-4,1)
        z=x+1j*y; z/=np.linalg.norm(z); w=2*np.sqrt(rng.uniform())*np.exp(2j*np.pi*rng.uniform())
        pts.append((z,w))
    for z,w in pts[:2000]:
        kap,M=mats(parts,vals,z,w)
        x=z.real;y=z.imag; ny=np.linalg.norm(y); n=y/ny
        R=np.linalg.norm(x-x.dot(n)*n)
        L=lambda Q,a,b=0: (np.append(a,b)@Q@np.conj(np.append(a,b))).real
        al=rng.normal()+1j*rng.normal()
        lhs=L(M['v'],al*n); rhs=2*ny*R**4*abs(al)**2
        err=max(err,abs(lhs-rhs)/(abs(rhs)+1e-3*abs(al)**2))
        a=rng.normal(size=d)+1j*rng.normal(size=d); a=al*n+(a-(a@n)*n)*10**rng.uniform(-3,3)
        ap=a-al*n
        lower=(L(M['v'],al*n)-L(M['v'],a))/(abs(al)*np.linalg.norm(ap)+np.linalg.norm(ap)**2/ny)
        worst=max(worst,lower)
        # (ii),(iii)
        assert abs(L(M['y'],a)-np.linalg.norm(ap)**2/(4*ny))<1e-6*(1+np.linalg.norm(ap)**2/ny)
        assert L(M['z'],a)>=np.linalg.norm(a)**2/4*(1-1e-9)
        b=rng.normal()+1j*rng.normal()
        assert L(M['ze'],a,b)>=abs(b)**2*(1-1e-9)-1e-9*np.linalg.norm(a)**2
    print(name,'| rel. error of (iv):',err,'| smallest A in (v) needed:',worst)
    # 2. constants as in the proof
    A=0
    for z,w in pts:
        kap,M=mats(parts,vals,z,w)
        if .25<=kap<=.5:
            Q=-M['N']; # want Q <= A(|a|^2+|a||b|)
            for _ in range(20):
                a=rng.normal(size=d)+1j*rng.normal(size=d); a/=np.linalg.norm(a); b=(rng.normal()+1j*rng.normal())*10**rng.uniform(-2,2)
                vv=np.append(a,b); A=max(A,(vv@Q@vv.conj()).real/(1+abs(b)))
    A=max(1.3*A,1.3*worst); c1=2*(np.sqrt(3)/4)**5
    for delta in (0.5,0.1):
        C1=(A+A*A/(4*delta))/c1; C3=(A+A*A/(4*delta))+C1**2*A*A/delta+C1*A; C2=max(4*C3,C1)
        mn=1e9; mn2=1e9
        for z,w in pts:
            kap,M=mats(parts,vals,z,w)
            U=M['N']+C1*M['v']+C2*M['y']+delta*M['z']+delta*M['ze']
            ev=np.linalg.eigvalsh((U+U.conj().T)/2); mn=min(mn,ev[0])
            U0=M['N']+delta*M['z']+delta*M['ze']; mn2=min(mn2,np.linalg.eigvalsh((U0+U0.conj().T)/2)[0])
        print('   delta',delta,'A=%.3g C1=%.3g C2=%.3g'%(A,C1,C2),' min eigenvalue of Levi matrix:',mn,' (without C1,C2 terms:',mn2,')')
