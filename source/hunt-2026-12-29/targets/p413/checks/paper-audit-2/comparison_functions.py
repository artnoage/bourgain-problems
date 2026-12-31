"""Sanity test (no proof) of the elementary inequalities used in the second derivation of
Proposition 6.1, Steps 4-7 (AUDIT-PAPER-2.md, Section 7.1).

(A1) units d=1, xi*=0: V0 = average over s in S'' of the Green function of {|z|<4}, S'' in [-ell/2,ell/2]
     claims: 0<=V0<=Lam=log(28/|S''|);  V0>=1 for |z|<=1;  V0<=4 L_a on B_a, L_a=log(8/max(|xi_a|,ell));
             Green function G'' of {|z|<16} is <=4 on Z_* for all real poles |xi_a|<=5
     second case, units t_E=1: V0' for {|z|<1/2}, S'' in [0,varrho]: V0'<=log(3.3/|S''|), V0'>=1 for |z|<=1/8
(A2) G+ = Green function of the half disc: <=log 9 on |z-z2|=h/8 and >=h/(10 rho1) on K_2
(A3) V2(z) = (2/3)[ (1-x^4)/2 * log(rc/|z|)/T - Re(rho^2 z^-2 - rho^2 rc^-4 z^2) ],  x=rho/rc, T=log(rc/rho)
     G2 = Green function of the annulus {rho/2<|z|<2rc}
"""
import numpy as np
rng=np.random.default_rng(1)
ok=True
def rep(name,val,cond):
    global ok
    ok&=bool(cond); print(f"{name}: {val}   {'ok' if cond else 'FAILS'}")

# ---------------------------------------------------------------- (A1)
def avg_log(z,iv):
    """average of log|z-s| over the union iv of real intervals"""
    tot=0;L=0
    for a,b in iv:
        F=lambda s:((s-z)*np.log(s-z)-(s-z)).real if s!=z else 0.0
        tot+=F(b)-F(a); L+=b-a
    return tot/L,L
def randset(lo,hi):
    p=np.sort(rng.uniform(lo,hi,2*rng.integers(1,6))); return [(p[i],p[i+1]) for i in range(0,len(p),2)]
def V0(z,iv,R):
    """average over s of log|(R^2-z s)/(R(z-s))|; the smooth part by the midpoint rule"""
    m,L=avg_log(z,iv); num=0
    for a,b in iv:
        s=a+(b-a)*(np.arange(20)+.5)/20; num+=np.mean(np.log(np.abs(R*R-z*s)))*(b-a)
    return num/L-np.log(R)-m,L
w1=w2=w3=-9.;m1=9.
for _ in range(20000):
    ell=10**rng.uniform(-10,-1.5); iv=randset(-ell/2,ell/2)
    z=complex(rng.uniform(-ell,ell),0) if rng.uniform()<.3 else 4*np.sqrt(rng.uniform())*np.exp(2j*np.pi*rng.uniform())*10**(-rng.uniform(0,1)*rng.integers(0,8))
    if z.imag==0: z+=1e-300j
    v,L=V0(z,iv,4.); w1=max(w1,v-np.log(28/L))
    z1=z/max(1,abs(z)); m1=min(m1,V0(z1,iv,4.)[0])
    xa=rng.choice([-1,1])*4*10**(-rng.uniform(0,10)); da=1e-3*ell**2
    zz=xa+da*np.exp(2j*np.pi*rng.uniform())
    if abs(zz)<4: w2=max(w2,V0(zz,iv,4.)[0]/np.log(8/max(abs(xa),ell)))
for _ in range(200000):
    xa=rng.uniform(-5,5); z=.5j+np.exp(2j*np.pi*rng.uniform())/8
    w3=max(w3,np.log(abs((256-z*xa)/(16*(z-xa)))))
rep("(A1) max V0-log(28 d/|S''|)",round(w1,4),w1<=0)
rep("(A1) min V0 on |z-xi*|<=d",round(m1,4),m1>=1)
rep("(A1) max V0/L_a on B_a",round(w2,4),w2<=4)
rep("(A1) max G'' on Z_*",round(w3,4),w3<=4)
w1=-9.;m1=9.
for _ in range(20000):
    vr=10**rng.uniform(-6,-1.5); iv=randset(0,vr)
    z=.5*np.sqrt(rng.uniform())*np.exp(2j*np.pi*rng.uniform())*10**(-rng.uniform(0,6))
    if rng.uniform()<.3: z=complex(rng.uniform(0,vr),1e-300)
    v,L=V0(z,iv,.5); w1=max(w1,v-np.log(3.3/L)); z1=z/max(1,8*abs(z)); m1=min(m1,V0(z1,iv,.5)[0])
rep("(A1) second case: max V0-log(3.3 t_E/|S''|)",round(w1,4),w1<=0)
rep("(A1) second case: min V0 on |z|<=t_E/8",round(m1,4),m1>=1)

# ---------------------------------------------------------------- (A2)
def Gplus(z,w,r):
    p=4*z.imag*w.imag
    return .5*np.log1p(p/abs(z-w)**2)+.5*np.log1p(-p*r*r/abs(r*r-z*w)**2)
mn=9e9;mx=0
for _ in range(200000):
    r=1.; rho1=r*10**rng.uniform(-8,-2); th=rng.choice([np.pi/6,5*np.pi/6]) if rng.uniform()<.2 else rng.uniform(np.pi/6,5*np.pi/6)
    h=rho1*10**rng.uniform(-6,-1); z2=complex(rng.uniform(-1.1,1.1)*rho1,h/2); z1=rho1*np.exp(1j*th)
    mn=min(mn,Gplus(z1,z2,r)*rho1/h); mx=max(mx,Gplus(z2+h/8*np.exp(2j*np.pi*rng.uniform()),z2,r))
rep("(A2) min G+ rho1/h on K_2",round(mn,4),mn>=.1)
rep("(A2) max G+ on |z-z2|=h/8, compared with log 9",round(mx,4),mx<=np.log(9)+1e-12)

# ---------------------------------------------------------------- (A3)
def V2(z,rho,rc):
    x=rho/rc; T=np.log(rc/rho)
    return (2/3)*(0.5*(1-x**4)*np.log(rc/abs(z))/T-np.real(rho**2/z**2-rho**2*z**2/rc**4))
for x in [1e-2,3e-3,1e-3,1e-5,1e-10]:
    rc=1.0; rho=x*rc; T=np.log(rc/rho)
    th=np.linspace(0,2*np.pi,20001)
    inner=V2(rho*np.exp(1j*th),rho,rc); outer=V2(rc*np.exp(1j*th),rho,rc)
    onK2=np.abs(np.sin(th))>=0.5
    a=inner[onK2].max()<=1+1e-12; b=inner[~onK2].max()<=1e-12; c=np.abs(outer).max()<1e-10
    xi=np.linspace(rc/4,rc/2,101); d=(V2(xi,rho,rc)*T).min()
    rep(f"(A3) rho1/rc={x:.0e}: V2<=1 on K_2 {a}, V2<=0 off K_2 {b}, V2=0 on |z|=rc {c}, min T' V2(xi_1)",round(d,4),a and b and c and d>=.2)

def green_num(z,w,r1,r2):
    """Green function of the annulus: G(z,w)=log(1/|z-w|)+ harmonic part, harmonic part by Fourier series."""
    # |zeta|=r2>a: log|r2 e^{it}-w| = log r2 - sum_{n>=1} (a/r2)^n cos n(t-phi)/n
    # |zeta|=r1<a: log|r1 e^{it}-w| = log a  - sum_{n>=1} (r1/a)^n cos n(t-phi)/n
    a=abs(w); phi=np.angle(w); r=abs(z); t=np.angle(z)-phi
    L=np.log(r2/r1)
    h=(np.log(r2)*np.log(r/r1)+np.log(a)*np.log(r2/r))/L
    n=np.arange(1,4000)
    f2=-(a/r2)**n/n; f1=-(r1/a)**n/n
    k=(r1/r2)**n
    A=(f2-k*f1)/(1-k*k); B=(f1-k*f2)/(1-k*k)
    h=h+np.sum((A*(r/r2)**n+B*(r1/r)**n)*np.cos(n*t))
    return -np.log(abs(z-w))+h
z,w=0.3+0.1j,-0.05+0.02j
rep("(A3) test of the numerical Green function (symmetry, boundary values)",True,
    abs(green_num(z,w,0.005,2.0)-green_num(w,z,0.005,2.0))<1e-9 and max(abs(green_num(2.0*np.exp(1j*s),w,0.005,2.0)) for s in (0.3,1.7,4.0))<1e-6)
worst=worst2=-9.
for x in [1e-2,1e-3,1e-5,1e-8]:
    rc=1.0; rho=x*rc; T=np.log(rc/rho)
    for _ in range(400):
        xi1=rng.uniform(rc/4,rc/2)
        a=np.exp(rng.uniform(np.log(0.9*rho),np.log(1.1*rc)))*rng.choice([-1,1])
        if abs(a-xi1)<1e-3: continue
        ja=max(0.0,np.log(abs(a)/rho))
        g=green_num(complex(a),complex(xi1),rho/2,2*rc)
        if abs(a)<=rc/8: worst=max(worst,g*T/(1+ja))
        else: worst2=max(worst2,g-np.log(2.3*rc/abs(a-xi1)))
rep("(A3) max G2(xi_1,xi_a) T'/(1+j_a), |xi_a|<=rc/8",round(worst,3),worst<=4.1)
rep("(A3) max G2(xi_1,xi_a)-log(2.3 rc/|xi_1-xi_a|), |xi_a|>rc/8",round(worst2,3),worst2<=0)
print("ALL OK" if ok else "PROBLEM")
