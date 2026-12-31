# Checks for Part 8 (not needed for the proofs).  Python 3, numpy, sympy.
import numpy as np, sys, math
from fractions import Fraction as Fr
import sympy as sp
from gapmap import fit
from k1test import solve
tau=lambda a:(-1)**bin(a).count('1')

print('--- 1. Section 43: moments, supports (exact integers)')
for nu in range(0,3):
    r=2*nu+5; B=2**(r+1); L=2*B+1; n=lambda i:2**nu*(2*i+1)
    assert B==4**(nu+3)
    used=set(); ok=True
    for j in range(4):
        D=[(n(j*L+a),2*tau(a)) for a in range(B)]; Y=[(n(j*L+B+a),2*tau(a)) for a in range(B)]; b=n(j*L+2*B)
        for S in (D,Y):
            ok&=all(sum(c*m**k for m,c in S)==0 for k in range(r+1)); ok&=sum(c*m**(r+1) for m,c in S)!=0
            ok&=sum(c*c for m,c in S)==4*B
            s={m for m,c in S}; ok&=not(s&used); used|=s
        ok&=b not in used; used.add(b)
        ok&=used=={n(i) for i in range((j+1)*L)}
        # Step 6 of 44.5: for j>=4 supports in [N,9N/8], N>=2^{nu+4}B
    for j in range(4,40):
        for a0 in (0,B):
            N=n(j*L+a0); ok&=N>=2**(nu+4)*B and 8*n(j*L+a0+B-1)<=9*N
    print('nu=%d p=%d r=%d B=%d L=%d: moments 0..r vanish, moment r+1 does not, norms, disjointness, position:'%(nu,nu+2,r,B,L),ok)
print('N_p for p=2: %d..%d (%d modes), C(2)=%d'%(2*64+1,2*127+1,64,25*7*64+31))

print('--- 2. Lemma 43.1(b), test function 1/(x+x1)')
for r in (3,5):
    B=2**(r+1); h=0.3; x0=40.0; x1=0.0
    S=sum(tau(a)*Fr(1)/(Fr(40)+Fr(3,10)*a) for a in range(B)); R=20.0
    bound=2**(r*(r+1)//2)*math.factorial(r+1)*(h/R)**(r+1)*(1/(x0-R))
    print('r=%d |sum|=%.3e  bound=%.3e'%(r,abs(float(S)),bound), abs(float(S))<=bound)

print('--- 3. Riccati recursion for the expansion of w (total derivatives removed by the Euler operator)')
x=sp.symbols('x'); u=sp.Function('u')(x); chi={1:u}
for j in range(1,8): chi[j+1]=sp.expand(-sp.diff(chi[j],x)-sum(chi[i]*chi[j-i] for i in range(1,j)))
def euler(e):
    s=sp.symbols('s0:12'); e=sp.expand(e)
    for k in range(11,0,-1): e=e.subs(sp.diff(u,x,k),s[k])
    e=e.subs(u,s[0]); E=0
    for k in range(9):
        t=sp.diff(e,s[k]).subs({s[i]:(sp.diff(u,x,i) if i else u) for i in range(12)},simultaneous=True)
        E+=(-1)**k*(sp.diff(t,x,k) if k else t)
    return sp.simplify(sp.expand(E.doit()))
ux=sp.diff(u,x); uxx=sp.diff(u,x,2)
print('int chi_3=-int u^2, int chi_5=2H, int chi_7=-2J_2, even ones 0:',[euler(chi[3]+u**2),euler(chi[5]-ux**2-2*u**3),euler(chi[7]+uxx**2+10*u*ux**2+5*u**4),euler(chi[2]),euler(chi[4]),euler(chi[6])])

print('--- 4. Potentials given by Fourier series: actions, H, J_2 from the discriminant (formulas (W3),(W4),(44.J))')
def discriminant(lams,q,N=2000):
    # classical RK4 replaced by order 6 Gauss-type Magnus steps with 2x2 matrices, vectorized in lambda
    h=1.0/N; c=np.array([.5-np.sqrt(15)/10,.5,.5+np.sqrt(15)/10]); lams=np.asarray(lams,float)
    y=np.zeros(lams.shape+(2,2)); y[...,0,0]=1; y[...,1,1]=1
    for k in range(N):
        Q=[q((k+ci)*h)-lams for ci in c]
        def A(Q): 
            M=np.zeros(lams.shape+(2,2)); M[...,0,1]=1; M[...,1,0]=Q; return M
        A1,A2,A3=map(A,Q); al1=h*A2; al2=np.sqrt(15)*h/3*(A3-A1); al3=10*h/3*(A3-2*A2+A1)
        com=lambda X,Y:X@Y-Y@X
        C1=com(al1,al2); C2=-com(al1,2*al3+C1)/60
        Om=al1+al3/12+com(-20*al1-al3+C1,al2+C2)/240
        # exp of traceless 2x2
        d=Om[...,0,0]**2+Om[...,0,1]*Om[...,1,0]; s=np.sqrt(np.abs(d)); 
        ch=np.where(d>=0,np.cosh(s),np.cos(s)); sh=np.where(d>=0,np.sinh(s),np.sin(s)); f=np.where(s>1e-8,sh/np.where(s>1e-8,s,1),1.0)
        E=f[...,None,None]*Om; E[...,0,0]+=ch; E[...,1,1]+=ch
        y=E@y
    return y[...,0,0]+y[...,1,1]
def hill_edges(uh,Nmax=40):
    # eigenvalues of -d^2+u on period 2: matrix in e^{i pi k x}
    K=np.arange(-Nmax,Nmax+1); M=np.diag((np.pi*K)**2).astype(complex)
    for k,cf in uh.items():
        for a in range(len(K)):
            b=a-2*k
            if 0<=b<len(K): M[a,b]+=cf
    return np.sort(np.linalg.eigvalsh(M))
def test_potential(co):
    # u=sum a cos(2 pi k x)+b sin(2 pi k x)
    uh={}
    for k,(a,b) in co.items(): uh[k]=(a-1j*b)/2; uh[-k]=(a+1j*b)/2
    q=lambda t:sum(a*np.cos(2*np.pi*k*t)+b*np.sin(2*np.pi*k*t) for k,(a,b) in co.items())
    X=np.arange(4096)/4096; U=q(X); d1=sum(2*np.pi*k*(-a*np.sin(2*np.pi*k*X)+b*np.cos(2*np.pi*k*X)) for k,(a,b) in co.items())
    d2=sum(-(2*np.pi*k)**2*(a*np.cos(2*np.pi*k*X)+b*np.sin(2*np.pi*k*X)) for k,(a,b) in co.items())
    I2=np.mean(U**2); Hd=np.mean(d1**2/2+U**3); J2=np.mean(d2**2/2+5*U*d1**2+2.5*U**4)
    ev=hill_edges(uh); NG=9; th=(np.arange(48)+.5)*np.pi/48
    lam=np.array([ (ev[2*n-1]+ev[2*n])/2+(ev[2*n]-ev[2*n-1])/2*np.cos(th) for n in range(1,NG+1)])
    De=discriminant(lam,q); I=[];v3=[];v5=[]
    for n in range(1,NG+1):
        a=np.maximum((-1)**n*De[n-1]/2,1.0); v=np.arccosh(a); jac=(ev[2*n]-ev[2*n-1])/2*np.sin(th)*np.pi/48
        I.append(2/np.pi*np.sum(v*jac)); v3.append(np.sum(v**3*jac)); v5.append(np.sum(v**5*jac))
    I=np.array(I);v3=np.array(v3);v5=np.array(v5); n=np.arange(1,NG+1)
    print(' int u^2/2 = %.10f   sum 2 pi n I_n = %.10f'%(I2/2,np.sum(2*np.pi*n*I)))
    print(' H         = %.8f   (W4) %.8f'%(Hd,np.sum((2*np.pi*n)**3*I)-16*np.sum(n*v3)))
    f=np.sum((2*np.pi*n)**5*I)+2.5*I2**2-640/3*np.pi**2*np.sum(n**3*v3)+64*np.sum(n*v5)
    ap=np.sum((2*np.pi*n)**5*I)+2.5*I2**2-40*np.pi**2*np.sum(n**2*I**2)
    print(' J_2       = %.6f   (44.J) %.6f   with -40 pi^2 sum n^2 I_n^2: %.6f ; without the terms after sum(2 pi n)^5 I_n: %.6f'%(J2,f,ap,np.sum((2*np.pi*n)**5*I)))
test_potential({1:(1.0,0.0)})
test_potential({1:(1.2,0.3),2:(-0.7,0.9),3:(0.4,0.5)})

print('--- 5. Finite gap potentials (conformal map): dH/dI_n=8 e_n, symmetry (Lemma 44.1)')
def moments(G):
    M=[]
    for k in range(3):
        s=0
        for n in range(G.g):
            z,v,ph,sg=G.v[n]; h=ph[1]-ph[0]; s+=2/np.pi*np.sum(v*z**(2*k)*G.d[n]*np.sin(ph))*h
        M.append(s)
    l0=-2*M[0]
    def binom(p,j):
        rr=1.0
        for i in range(j): rr*=(p-i)/(i+1)
        return rr
    co=np.zeros(4)
    for j in range(4): co[j]+=binom(.5,j)*(-l0)**j
    for k in range(3):
        for j in range(4):
            if k+1+j<4: co[k+1+j]-=M[k]*binom(-(2*k+1)/2,j)*(-l0)**j
    return -16*co[3]
modes=[1,2,4,5]; I0=np.array([.3,.2,.1,.15]); h=1e-4; dH=[]; Jm=[]
G=fit(modes,I0)
for m in range(4):
    e=np.zeros(4); e[m]=h; Gp=fit(modes,I0+e); Gm=fit(modes,I0-e); dH.append((moments(Gp)-moments(Gm))/(2*h)); Jm.append((Gp.En-Gm.En)/(2*h))
print(' max|dH/dI_n-8e_n| = %.1e (values up to %.0f), asymmetry of de_n/dI_m = %.1e'%(np.abs(np.array(dH)-8*G.En).max(),8*G.En.max(),np.abs(np.array(Jm)-np.array(Jm).T).max()))
c,d,r=solve(modes,I0/10); G=fit(modes,I0/10); print(' r_n from the integral equations of 44.4 and from the conformal map: difference %.1e'%np.abs(r-(G.En-(np.pi*G.n)**3)).max())

print('--- 6. Proposition 44.3 for shorter Thue-Morse chains: max_j |S_j.dV_3|/(kappa^{3/2} rho_j)')
def run(r,M,kap,J,seed=0):
    B=2**(r+1); L=2*B+1; rng=np.random.default_rng(seed); rho=[max(2.0**-j,(j+1.0)**-M) for j in range(J)]; modes=[];I=[]
    for j in range(J):
        for blk in (0,1):
            p=rng.uniform(-1.5,1.5)*rho[j]
            for a in range(B): modes.append(2*(j*L+blk*B+a)+1); I.append(kap*(6*rho[j]+2*tau(a)*p))
    modes.append(2*((J-1)*L+2*B)+1); I.append(kap*rho[-1]); I=np.array(I); c,d,rr=solve(modes,I,q=4)
    xx=rr+.75*I; q=np.array([2*tau(a) for a in range(B)])
    return np.array([max(abs(np.dot(q,xx[(2*j+b)*B:(2*j+b+1)*B]))*8/(kap**1.5*rho[j]) for b in (0,1)) for j in range(J)])
for r,M,J in ((1,3,24),(2,4,16),(3,5,10),(5,7,4),(1,5,24)):
    for kap in (0.02,0.005):
        o=run(r,M,kap,J); print(' r=%d M=%d kappa=%.3f cells=%d: max %.3f at j=%d, last cells'%(r,M,kap,J,o.max(),o.argmax()),' '.join('%.1e'%t for t in o[-3:]),'' if r+2>=M else '  (r+2<M: not covered, grows)',flush=True)

print('--- 7. Sign in 45.5: (6/44)(N(Y_0)+N(Y_1))-(9/44)sum 4^-j N(D_j) >= (2/3)Q, Q=4^nu L^2 B (exact)')
for nu in range(0,4):
    r=2*nu+5; B=2**(r+1); L=2*B+1; n=lambda i:2**nu*(2*i+1); Q=4**nu*L*L*B
    NY=sum(n(B+a)**2+n(L+B+a)**2 for a in range(B)); J=30
    ND=[sum(n(j*L+a)**2 for a in range(B)) for j in range(J)]
    assert all(ND[j]<=(2*j+1)**2*Q for j in range(J))
    val=Fr(6*NY,44)-Fr(9,44)*sum(Fr(ND[j],4**j) for j in range(J)); tail=Fr(9,44)*Q*sum(Fr((2*j+1)**2,4**j) for j in range(J,J+60))
    print(' p=%d: (N(Y_0)+N(Y_1))/Q=%.4f, bracket/Q=%.4f'%(nu+2,NY/Q,float((val-tail)/Q)), val-tail>=Fr(2,3)*Q)
print(' sum 4^-j(2j+1)^2 =',sp.summation(sp.Rational(1,4)**sp.symbols('j')*(2*sp.symbols('j')+1)**2,(sp.symbols('j'),0,sp.oo)))
