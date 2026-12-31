# Second derivation: regularised function v_eta = -|x^y|^2/(s_eta rho^2), s_eta=(|y|^2+eta^2)^{1/2}, rho^2=|z|^2+eta^2.
# Exact Levi matrix in the frame z=(t+is,R,0) (d=3), then numerical constant A1 in
#   L(v_eta;a) >= 2 R^4 s_eta |al|^2/rho^6 - A1 |al||a'|/rho - 4 A1 L(s_eta;a),  L(s_eta;a)=(|a'|^2/s_eta+|al|^2 eta^2/s_eta^3)/4,
# and positivity of Phi_eta = C2 s_eta + C1 v_eta + delta rho.
import sympy as sp, numpy as np
x=sp.symbols('x1:4',real=True); y=sp.symbols('y1:4',real=True)
t,R,s=sp.symbols('t R s',real=True); eta=sp.symbols('eta',positive=True)
X=sum(a*a for a in x); Y=sum(b*b for b in y); XY=sum(a*b for a,b in zip(x,y))
se=sp.sqrt(Y+eta**2); r2=X+Y+eta**2
v=-(X*Y-XY**2)/(se*r2)
pt={x[0]:t,x[1]:R,x[2]:0,y[0]:s,y[1]:0,y[2]:0}
dz=lambda f,j:(sp.diff(f,x[j])-sp.I*sp.diff(f,y[j]))/2
dzb=lambda f,j:(sp.diff(f,x[j])+sp.I*sp.diff(f,y[j]))/2
L=[[sp.simplify(dzb(dz(v,j),k).subs(pt)) for k in range(3)] for j in range(3)]
LS=[[sp.simplify(dzb(dz(se,j),k).subs(pt)) for k in range(3)] for j in range(3)]
print("L(s_eta):",[sp.factor(LS[j][j]) for j in range(3)], LS[0][1],LS[0][2],LS[1][2])
S=sp.sqrt(s**2+eta**2)
print("L11 - 2R^4 s_eta/rho^6, times s_eta^3/eta^2 :", sp.factor(sp.simplify((L[0][0]-2*R**4*S/(R**2+t**2+s**2+eta**2)**3)*S**3/eta**2)))
print("L13,L23:",L[0][2],L[1][2])
f=sp.lambdify((t,R,s,eta),[L[0][0],L[0][1],L[1][1],L[2][2]],'numpy')
rng=np.random.default_rng(0)
m=4000000
p=rng.normal(size=(4,m))*10**(-5*rng.random((4,m))); p/=np.sqrt((p**2).sum(0)); T,RR,SS,E=p[0],abs(p[1]),abs(p[2]),abs(p[3])
a,b,c,d=[np.asarray(q) for q in f(T,RR,SS,E)]
s1=np.sqrt(SS**2+E**2)
main=2*RR**4*s1
# deficits
d11=(main-a.real)*s1**3/E**2          # L11 >= main - d11*eta^2/s_eta^3
d12=2*abs(b)/(1+E**2/s1**3)           # mixed terms 2|L12| <= d12 (1/rho + eta^2/s_eta^3)
d22=-c.real*s1; d33=-d.real*s1
print("sup d11 %.4f, sup d12 %.4f, sup -L22 s %.4f, sup -L33 s %.4f"%(np.nanmax(np.where(E>1e-3*s1,d11,-1)),d12.max(),d22.max(),d33.max()))
A1=2*max(np.nanmax(np.where(E>1e-3*s1,d11,-1)),d12.max(),d22.max(),d33.max())
c1=2*(np.sqrt(3)/4)**5; C1=1/c1
print("A1 =",A1," C1 =",C1)
for delta in (1.0,0.1,0.01):
    C2=4*A1*C1+4*C1**2*A1**2/delta+4
    # Levi matrix of Phi_eta in the frame:  rho-term: delta*( I/(2rho) - conj(z)z^T/(4rho^3) ), z=(t+is,R,0)
    z=np.array([T+1j*SS,RR+0j,0*RR+0j])
    H=np.zeros((m//4,3,3),complex); k=slice(0,m//4)
    H[:,0,0]=(C1*a.real+C2*E**2/(4*s1**3)+delta*(0.5-abs(z[0])**2/4))[k]
    H[:,1,1]=(C1*c.real+C2/(4*s1)+delta*(0.5-abs(z[1])**2/4))[k]
    H[:,2,2]=(C1*d.real+C2/(4*s1)+delta*0.5)[k]
    H[:,0,1]=(C1*b-delta*np.conj(z[0])*z[1]/4)[k]; H[:,1,0]=np.conj(H[:,0,1])
    # Schur complement for the (al,a') block, exact enough in double precision
    schur=H[:,0,0].real-abs(H[:,0,1])**2/H[:,1,1].real
    low=(2*C1*RR**4*s1)[k]
    print("delta %g C2 %.4g : min H22 %.3g, min H33 %.3g, min (Schur complement) %.3g, min(Schur - 2C1R^4 s/rho^6) %.3g"%(delta,C2,H[:,1,1].real.min(),H[:,2,2].real.min(),schur.min(),(schur-low).min()))
