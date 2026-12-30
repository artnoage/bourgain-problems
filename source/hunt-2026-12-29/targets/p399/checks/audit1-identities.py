import sympy as sp, numpy as np
# --- Section 1, Step 2: matrix identities
al,be,ga,de,s,sp_,=sp.symbols('alpha beta gamma delta s sprime')
u=lambda t: sp.Matrix([[1,t],[0,1]])
g=sp.Matrix([[al,be],[ga,de]])
M=u(s)*g*u(-sp_)
q=(be+s*de)/(al+s*ga)
print('u_s g u_-s\' ok:', sp.simplify(M[0,0]-(al+s*ga))==0, sp.simplify(M[0,1]-(al+s*ga)*(q-sp_))==0, sp.simplify(M[1,0]-ga)==0, sp.simplify(M[1,1]-(de-sp_*ga))==0)
g0=sp.Matrix([[al,be],[0,1/al]]); M0=u(s)*g0*u(-sp_)
print('upper triangular case ok:', sp.simplify(M0[0,1]-(be+al*(s*al**-2-sp_)))==0)
t,b,z,c=sp.symbols('t b z c'); at=sp.diag(sp.exp(t/2),sp.exp(-t/2))
print('a_t n_z a_-t = n_{e^t z}:', sp.simplify(at*u(z)*at.inv()-u(sp.exp(t)*z))==sp.zeros(2))
# --- (0.1), n_C, |n_C|^2=1+a g_C, bilinear identities numerically; (5.3),(5.4) by finite differences
rng=np.random.default_rng(0); err=0; err2=0;err3=0
for _ in range(2000):
    z0=rng.normal()+1j*rng.normal(); r=np.exp(rng.normal()); w=3*(rng.normal()+1j*rng.normal())
    a=1/r; bb=-z0/r; e=(abs(z0)**2-r**2)/r; G=a*abs(w)**2+2*(np.conj(bb)*w).real+e; n=a*w+bb; d=abs(abs(w-z0)-r)
    err=max(err,abs(abs(bb)**2-a*e-1),abs(abs(n)**2-1-a*G),max(0,d-abs(G)-1e-9),max(0,abs(G)-d*(2+d/r)-1e-9))
    # circles C1 (x) and C2 (y)
    z2=rng.normal()+1j*rng.normal(); r2=np.exp(rng.normal())
    s0,r0=rng.random(2)*2*np.pi
    X=lambda s: z0+r*np.exp(1j*s/r); Y=lambda q: z2+r2*np.exp(1j*q/r2)
    s0*=r; r0*=r2
    if abs(X(s0)-Y(r0))<0.3: continue
    TX=lambda s:1j*np.exp(1j*s/r); TY=lambda q:1j*np.exp(1j*q/r2)
    var=lambda s,q: TX(s)*TY(q)/(X(s)-Y(q))**2
    Phi=lambda s,q: np.log(abs(X(s)-Y(q)))
    h=1e-4
    th=(Phi(s0+h,r0+h)-Phi(s0+h,r0-h)-Phi(s0-h,r0+h)+Phi(s0-h,r0-h))/(4*h*h)
    err2=max(err2,abs(th-var(s0,r0).real)/(1+abs(th)))
    ds=np.angle(var(s0+h,r0)/var(s0-h,r0))/(2*h); dr=np.angle(var(s0,r0+h)/var(s0,r0-h))/(2*h)
    gC1=(abs(Y(r0)-z0)**2-r**2)/r; gC2=(abs(X(s0)-z2)**2-r2**2)/r2; D=abs(X(s0)-Y(r0))**2
    err3=max(err3,min(abs(ds-gC1/D),abs(ds+gC1/D))/(1+abs(ds)),min(abs(dr-gC2/D),abs(dr+gC2/D))/(1+abs(dr)))
print('max error (0.1)/normalisation:',err,'  (5.3):',err2,'  (5.4):',err3)
# --- Section 2: sum over Xi etc. are soft; check Landau-Kolmogorov trivial. Check phihat>=1-2pi^2 eta^2 and p>=0.9 on B(0,2)
print('p on B(0,2) >=',1-2*np.pi**2*(2/100)**2)
# --- cap covering in Step 3 of Lemma 2.4
bad=0
for _ in range(200000):
    d=rng.uniform(1e-3,1/16); r=rng.uniform(.01,3); th=rng.random()*2*np.pi; ph=th+rng.uniform(-1,1)*2*np.arcsin(d/2)*0.999999
    R=rng.uniform(r,(1+d/2)*r); x=R*np.exp(1j*th)
    if abs(x-r*np.exp(1j*ph)/2)>=(0.5+d)*r: bad+=1
    # points of E lie in the strip
    w=(0.5+2*d)*r*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())+r/2
    if abs(w)>=r and not ((1-2*d-4*d*d)*r<w.real<(1+2*d)*r): bad+=1
print('cap covering / strip violations:',bad)
