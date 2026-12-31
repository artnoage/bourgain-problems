# floating point checks of Remark 1.8(3) and Remark 2.1(b); exact (sympy) check of the formula for L(v_eta;e)
import numpy as np, sympy as sp
# --- Remark 1.8 (3): |f1|+|f2| <= 1 in Q = {x>0, 0<y<1}
x=np.concatenate([np.linspace(1e-6,5,2001),np.linspace(5,200,2001)])[:,None]; y=np.linspace(0,1,401)[None,:]
z=x+1j*y
m=abs(z/(z+1))**3
F=m*(np.exp((1j*z**2).real)+np.exp((-1j*(z-1j)**2).real))
print("Remark 1.8(3): max(|f1|+|f2|) on a grid of Q =",F.max(),"; on lower side",F[:,0].max(),"; upper side",F[:,-1].max())
yy=np.linspace(0,1,2001); zz=1j*yy; mm=abs(zz/(zz+1))**3*(np.exp((1j*zz**2).real)+np.exp((-1j*(zz-1j)**2).real)); print("   side x=0:",mm.max())
# means of a bounded analytic function over the two sides
def f(z): return np.exp(1j*3*np.log(z+2))*(z/(z+1))+np.exp(1j*np.pi*z/7)
for R in (1e2,1e3,1e4):
    t=(np.arange(2000000)+.5)/2000000*R; print("   R=%g  |mean lower - mean upper| = %.2e"%(R,abs(f(t).mean()-f(t+1j).mean())))
# --- Remark 2.1 (b)
J=14
def Fj(w):
    out=[]; prod=np.ones_like(w)
    for j in range(1,J+1):
        t=np.exp(1j*np.pi*w/2**j); out.append(prod*((1-t)/2)**2); prod=prod*((1+t)/2)**2
    return np.array(out),prod
rng=np.random.default_rng(1)
w=np.concatenate([rng.uniform(-3e4,3e4,400000)+0j, rng.uniform(-300,300,400000)+1j*10**rng.uniform(-4,2,400000)])
F_,pr=Fj(w); print("Remark 2.1(b): max sum|F_j| + |psi_1..psi_J| =",(abs(F_).sum(0)+abs(pr)).max())
M=np.array([[Fj(np.array([2.0**i+0j]))[0][j-1,0] for j in range(1,J+1)] for i in range(1,9)])
print("   F_j(2^i)-delta_ij, i<=8, j<=14: max",abs(M-np.eye(8,J)).max())
# --- exact: Levi form of v_eta in the direction e
t,s,R,eta=sp.symbols('t s R eta',positive=True)
S2=s**2+eta**2; r2=R**2+t**2+s**2+eta**2
v=-s**2*R**2/(sp.sqrt(S2)*r2)
L=(sp.diff(v,t,2)+sp.diff(v,s,2))/4
p=-2*R**4*eta**2+R**4*s**2-12*R**2*eta**4-14*R**2*eta**2*s**2-4*R**2*eta**2*t**2-2*R**2*s**4+2*R**2*s**2*t**2-2*eta**6+9*eta**4*s**2-4*eta**4*t**2+24*eta**2*s**4+2*eta**2*s**2*t**2-2*eta**2*t**4+13*s**6+6*s**4*t**2+s**2*t**4
rhs=2*R**4*sp.sqrt(S2)/r2**3+eta**2/S2**sp.Rational(3,2)*R**2*p/(4*S2*r2**3)
print("exact identity L(v_eta;e):",sp.simplify(sp.together((L-rhs)*sp.sqrt(S2)))==0)
# eta=0
v0=-s*R**2/(R**2+t**2+s**2); print("eta=0: ",sp.simplify((sp.diff(v0,t,2)+sp.diff(v0,s,2))/4-2*s*R**4/(R**2+t**2+s**2)**3)==0)
