import sympy as sp, random, math, cmath
# (3.5): u_sigma g u_t
a,b,c,d,s,t=sp.symbols('a b c d s t')
U=lambda x: sp.Matrix([[1,x],[0,1]])
M=(U(s)*sp.Matrix([[a,b],[c,d]])*U(t)).applyfunc(sp.expand)
al=a+s*c
print("(3.5) ok:", sp.simplify(M-sp.Matrix([[al,b+s*d+t*al],[c,d+t*c]]))==sp.zeros(2,2))
# imaginary part identity: Im(B)Re(al)-Re(B)Im(al)=Im(B*conj(al)); limit matrix acts as z->(1+s c)^2 z+i f
A,f,z=sp.symbols('A f z')
print("limit map:", sp.simplify((A*z+sp.I*f/A)/(1/A)-(A**2*z+sp.I*f))==0)
# (3.8) isometry and boundary value
random.seed(5)
def ch(p,q): return 1+(abs(p[0]-q[0])**2+(p[1]-q[1])**2)/(2*p[1]*q[1])
err=0
for _ in range(2000):
    x0=complex(random.gauss(0,1),random.gauss(0,1)); p=(complex(random.gauss(0,1),random.gauss(0,1)),math.exp(random.gauss(0,1))); q=(complex(random.gauss(0,1),random.gauss(0,1)),math.exp(random.gauss(0,1)))
    F=lambda w:(( w[0]-x0)/(abs(w[0]-x0)**2+w[1]**2), w[1]/(abs(w[0]-x0)**2+w[1]**2))
    err=max(err,abs(ch(F(p),F(q))/ch(p,q)-1))
print("(3.8) isometry, max rel. error:",err)
# Lemma 3.3(a): distances: points of the half circle at height rho; image under iota
mx=0
for _ in range(20000):
    dd=math.exp(random.uniform(-3,1)); rho=random.uniform(0,min(1,dd/2)); 
    if rho==0: continue
    sh=dd/2-math.sqrt(max(dd*dd/4-rho*rho,0)); mx=max(mx,2*math.asinh(sh/(2*rho)))
print("max distance from (z,rho) to the geodesic point:",mx,"<=1")
# Lemma 3.5 numerics: random pairs with |Im(n nbar')|>=c0, |g|<=kappa -> crossing within C1 kappa
bad=0; worst=0
for _ in range(200000):
    c0=random.uniform(.05,.99); kap=random.uniform(0,1)*c0*c0/16
    a1,a2=random.uniform(-1,1),random.uniform(-1,1); g1,g2=random.uniform(-kap,kap),random.uniform(-kap,kap)
    n1=math.sqrt(1+a1*g1)*cmath.exp(1j*random.uniform(0,2*math.pi)); n2=math.sqrt(1+a2*g2)*cmath.exp(1j*random.uniform(0,2*math.pi))
    if abs((n1*n2.conjugate()).imag)<c0: continue
    # Newton from 0 for g_j(z)=a|z|^2+2Re(conj(n) z)+g
    z=0j
    for _ in range(40):
        F1=a1*abs(z)**2+2*(n1.conjugate()*z).real+g1; F2=a2*abs(z)**2+2*(n2.conjugate()*z).real+g2
        m1=2*(a1*z+n1); m2=2*(a2*z+n2); det=m1.real*m2.imag-m1.imag*m2.real
        z-=complex((F1*m2.imag-F2*m1.imag)/det,(m1.real*F2-m2.real*F1)/det)
    r=abs(z)/(2*math.sqrt(2)/c0*kap) if kap>0 else 0
    worst=max(worst,r); bad+= r>1+1e-9
print("Lemma 3.5: violations",bad," worst ratio |q-w|/(C1 kappa) =",round(worst,3))
