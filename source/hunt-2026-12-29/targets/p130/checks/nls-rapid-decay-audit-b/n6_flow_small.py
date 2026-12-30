# N6: the normalization flow, the map Xi, its symplecticity and the exactness of the actions, tested on a 2-mode system
# with a non-symmetric potential (all sign conventions of ADDENDUM-NLS-RAPID-DECAY.md: bracket, F, (11), (16), H o Xi = N + P', formula (e)).
import numpy as np, itertools, cmath
N=2; DEG=8
# modes: eigenfunctions of -d^2+V, V=0.9cos x+0.5cos 2x -0.3 cos 3x (Galerkin)
nb=40; X=400; x=(np.arange(X)+0.5)*np.pi/X; w=np.pi/X
phi=np.sqrt(2/np.pi)*np.sin(np.outer(np.arange(1,nb+1),x)); V=0.9*np.cos(x)+0.5*np.cos(2*x)-0.3*np.cos(3*x)
lam,U=np.linalg.eigh(np.diag(np.arange(1,nb+1)**2.0)+(phi*V*w)@phi.T); psi=U.T@phi
lam=lam[:N]; psi=psi[:N]*np.sign(U.T@np.arange(1,nb+1))[:N,None]
mu=0.35
# polynomials: dict (a1,a2,b1,b2)->coeff, q1^a1 q2^a2 qb1^b1 qb2^b2
def addto(P,k,c):
    P[k]=P.get(k,0)+c
P0={}
for j in itertools.product(range(N),repeat=4):
    c=mu*0.5*np.sum(psi[j[0]]*psi[j[1]]*psi[j[2]]*psi[j[3]])*w     # g(s)=s^2/2
    k=[0,0,0,0]; k[j[0]]+=1;k[j[1]]+=1;k[2+j[2]]+=1;k[2+j[3]]+=1
    addto(P0,tuple(k),c)
D=lambda g: sum(lam[j]*(g[2+j]-g[j]) for j in range(N))
e=lambda g: sum((j+1)**2*(g[2+j]-g[j]) for j in range(N))
fast=lambda g: abs(e(g))>=3
def bracket(A,B,deg=DEG):
    R={}
    for ga,ca in A.items():
        for gb,cb in B.items():
            if sum(ga)+sum(gb)-2>deg: continue
            for j in range(N):
                c=-1j*(ga[j]*gb[2+j]-ga[2+j]*gb[j])
                if c:
                    g=[ga[i]+gb[i] for i in range(4)]; g[j]-=1; g[2+j]-=1
                    addto(R,tuple(g),c*ca*cb)
    return R
mons=[g for g in itertools.product(range(DEG+1),repeat=4) if 4<=sum(g)<=DEG and g[0]+g[1]==g[2]+g[3]]
idx={g:i for i,g in enumerate(mons)}
def tovec(P):
    v=np.zeros(len(mons),complex)
    for g,c in P.items(): v[idx[g]]+=c
    return v
def todict(v): return {g:v[i] for i,g in enumerate(mons) if v[i]!=0}
sg=np.array([np.sign(D(g)) if fast(g) else 0 for g in mons]); aD=np.array([abs(D(g)) if fast(g) else 0 for g in mons])
def F_of(v): return -1j*sg*v
def rhs(v): return -aD*v+tovec(bracket(todict(v),todict(F_of(v))))
# time stepping (RK4), store P at the half steps
S=60; h=1.0/S; traj=[tovec(P0)]
v=traj[0]
def rk(v,h):
    k1=rhs(v);k2=rhs(v+h/2*k1);k3=rhs(v+h/2*k2);k4=rhs(v+h*k3); return v+h/6*(k1+2*k2+2*k3+k4)
for s in range(2*S):
    v=rk(v,h/2); traj.append(v)
P1=traj[-1]
A=np.array(mons)
def ev(v,q):   # value and derivatives d/dq_j, d/dqb_j
    z=np.array([q[0],q[1],np.conj(q[0]),np.conj(q[1])])
    pw=np.array([[z[i]**n for n in range(DEG+1)] for i in range(4)])
    f=np.prod([pw[i][A[:,i]] for i in range(4)],axis=0); val=np.sum(v*f)
    d=[]
    for i in range(4):
        B=A.copy(); B[:,i]=np.maximum(B[:,i]-1,0)
        d.append(np.sum(v*A[:,i]*np.prod([pw[m][B[:,m]] for m in range(4)],axis=0)))
    return val,np.array(d)
def XF(ti,q):  # -i dF/dqb
    _,d=ev(F_of(traj[ti]),q); return -1j*d[2:]
def Xi(q):     # integrate dx/dtau=-X_F(tau)(x) from tau=1 down to 0
    xx=np.array(q,complex)
    for s in range(S,0,-1):
        i=2*s; k1=XF(i,xx);k2=XF(i-1,xx+h/2*k1);k3=XF(i-1,xx+h/2*k2);k4=XF(i-2,xx+h*k3)
        xx=xx+h/6*(k1+2*k2+2*k3+k4)
    return xx
H0=lambda q,v: sum(lam[j]*abs(q[j])**2 for j in range(N))+ev(v,q)[0].real
print('size of removed coefficient qb2^2 q1^2:',abs(P0.get((2,0,0,2),0)),'->',abs(P1[idx[(2,0,0,2)]]),' fast?',fast((2,0,0,2)),' D=',D((2,0,0,2)))
print('coefficients of (1,1,0,2) [e=%d]:'%e((1,1,0,2)),abs(P0.get((1,1,0,2),0)),'->',abs(P1[idx[(1,1,0,2)]]),' exp(-|D|)=',np.exp(-abs(D((1,1,0,2)))))
base=np.array([0.8*cmath.exp(0.4j),0.6*cmath.exp(-1.1j)])
prev=None
for sc in (1.0,0.5,0.25):
    q=sc*base; y=Xi(q); err=H0(y,traj[0])-H0(q,P1); 
    print('scale',sc,'(N+P)(Xi(q))-(N+P\')(q) =',err,' |Xi(q)-q| =',np.abs(y-q).max(), '' if prev is None else ' ratio exponent %.2f'%(np.log2(abs(prev/err)))); prev=err
# symplecticity: Jacobian of Xi in real coordinates preserves -i dq^dqb
q=0.7*base; ep=1e-5
def real(z): return np.array([z[0].real,z[1].real,z[0].imag,z[1].imag])
def cplx(r): return np.array([r[0]+1j*r[2],r[1]+1j*r[3]])
J=np.array([(real(Xi(cplx(real(q)+ep*np.eye(4)[i])))-real(Xi(cplx(real(q)-ep*np.eye(4)[i]))))/(2*ep) for i in range(4)]).T
Om=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
print('symplectic defect',np.abs(J.T@Om@J-Om).max())
# exactness (e): q'=I^{1/2}e^{-i theta}(1+perturbation), q=Xi(q'); action integral of q equals the one of q'
I=np.array([0.5,0.2]); M=64
for other in (0.3,2.0):
    for j in range(2):
        th=np.arange(M)*2*np.pi/M; pts=[]; pp=[]
        for t in th:
            T=np.array([other,other]); T[j]=t
            g=np.array([0.05*np.exp(1j*(T[0]-T[1])),0.08*np.exp(2j*T[0])+0.03j*np.cos(T[1])])
            qp=np.sqrt(I)*np.exp(-1j*T)*(1+g); pp.append(qp); pts.append(Xi(qp))
        pts=np.array(pts);pp=np.array(pp)
        fr=np.fft.fftfreq(M,1.0/M)
        act=lambda Z: -np.mean(np.imag(np.sum(np.conj(Z)*np.fft.ifft(1j*fr[:,None]*np.fft.fft(Z,axis=0),axis=0),axis=1)))
        print('other angle',other,'j',j+1,'action integral of q:',act(pts),' of q\':',act(pp))
