import numpy as np, sympy as sp
from lemma4_num import eig,minG,minf
rng=np.random.default_rng(3)
print('--- constant potential V=0.7 on the box: gradient of E_a+E_b-E_{n+1-a}-E_{n+1-b} vanishes exactly (phi_{n+1-k}(x)=+-(-1)^x phi_k(x))')
for n in (50,101,200):
    E,U=eig(np.full(n,0.7)); g,q=minG(U); print(' n=%d: min over quadruples of max|gradient| = %.1e, gap=%.1e, value of f=%.3f, quadruple %s'%(n,g,np.diff(E).min(),E[q[0]]+E[q[1]]-E[q[2]]-E[q[3]],q))
n=50
for eps in (1e-3,1e-2,1e-1):
    G=[minG(eig(0.7+eps*rng.uniform(-.5,.5,n))[1])[0] for _ in range(20)]; print(' perturbation of size %.0e: min G in [%.1e,%.1e]'%(eps,min(G),max(G)))
print('--- exact classification (S^0=C^0=0 on a long interval), equations for the energies')
E,r1,r2,g,b=sp.symbols('E r1 r2 gamma b')
Gam=g*(E-r1)*(E-r2); print(' alternating:',sp.factor(Gam**2-4*g**2*(E-r1)*(E-r2)))
print(' constant V=r1:',sp.factor(Gam**2-4*g**2*(E-r2)**2)); print(' gamma=0:',sp.factor((b/2*(E-r1))**2-b**2))
print('--- explicit constants of Lemma 4 (upper bounds), from the certificate of (3.9)')
from mpmath import mp,mpf,log10
mp.dps=30
def chain(W):
    W=mpf(W); L=W+3; e1,e2,e3,e4=4*L,6*L**2,4*L**3,L**4
    s=mpf(13); t=mpf(1)/2+W*13                       # |S^0|<=13 kappa<=13 kappa_1 ; |C^0(z)|<=t kappa_1
    cs=[1,3*W**2+2*W*W+2*W*e1+W**2+W*e1+e2+2, W**4+W**3*e1+W**2*e2+W*e3+e4, 3*W**2+2*W**2+2*W*e1+W**2+W*e1+e2+2, 1]
    ct=[4*W+e1, 2*W**3+W**2*e1+4*W+e1+e3, 4*W**3+3*W**2*e1+2*W*e2+4*W+e1+e3, 4*W+e1]
    A=s*sum(cs)+t*sum(ct)                            # (3.9): |...|<=A kappa_1
    c0=1/(4*L)                                       # (b1)
    m_b1=max(4*mp.sqrt(A*(4+4*W)/c0), 4*A/c0)        # measure <= m_b1*kappa_2 (b1)
    J=2*13*(1+W**2)                                  # length of the intervals in (a), divided by kappa_2^2
    C5=(5*J+m_b1)/W
    # (b2): S^0..S^3 at y-1,y
    S1=W*13+2*t; dC1=2*W*t+2*13                      # one step of C^1
    S2=2+W*S1+3*dC1; dC2=W*dC1+2*S1; S3=W*S2+2+2*dC2 # in units of kappa_2 (|c|,|c'|<kappa_2)
    D=max(13,S1,S2,S3)
    C4=2*8*(1+L)**3*D                                # (3.10) (inverse Vandermonde: coefficient sum <= (1+L)^{m-1}(2/g)^{m-1})
    T=mp.sqrt((L)**2+2)                              # norm of transfer matrix (Frobenius)
    c=mpf(1)/4*T**(-2*421)
    c3=c/(2*C4)
    return A,C5,C4,c,c3
for W in (0.1,1,4,20):
    A,C5,C4,c,c3=chain(W); print(' W=%g: A=%.1e  C5=%.1e  C4=%.1e  log10 c=%.0f  log10 c3=%.0f'%(W,A,C5,C4,log10(c),log10(c3)))
