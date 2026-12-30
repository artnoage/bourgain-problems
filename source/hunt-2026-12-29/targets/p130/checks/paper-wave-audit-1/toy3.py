# End-to-end toy test with N=3 modes and a true potential V=-2 sum v_i cos 2ix (Sections 2, 3, 5, 8, 9 together).
# lambda_j(v), psi_j(v) come from the fixed point of Lemma 2.1, Omega(v) from quadrature. The four-wave divisor
# l1+l3-2*l2 = O(v) is small: it is postponed at level A and removed at level B.
# The torus u=Psi(z_0) is mapped to (y,p) by (3.2) and compared with a direct integration of the Galerkin system (3.1).
import math, cmath, time, sys
import numpy as np
from scipy.integrate import solve_ivp
import sec2_test as s2
from ukjm import Alg
np.random.seed(5)
N=3; e=[tuple(int(i==j) for i in range(N)) for j in range(N)]
A=[4e-3,3e-3,2e-3]
if len(sys.argv)>1 and sys.argv[1]=='tiny': A=[4e-3,1e-7,2e-3]
v=np.zeros(s2.Lm+1,dtype=complex); v[1:9]=[3.9e-4,-3.1e-4,0.5e-4,2e-5,-1e-5,3e-6,-2e-6,1e-6]
W=s2.Wmat(v,s2.Lm); lam=[]; eta=[]
for j in range(1,N+1):
    L,et=s2.fixpoint(W,j); lam.append(cmath.sqrt(L).real); et=et.real; eta.append(et/np.sqrt((et**2).sum()))
MQ=2048; x=(np.arange(MQ)+.5)*math.pi/MQ; ls=np.arange(1,s2.Lm+1)
S=np.sqrt(2/math.pi)*np.sin(np.outer(ls,x)); psi=[et@S for et in eta]; dx=math.pi/MQ
print("orthonormality defect %.1e"%max(abs((psi[a]*psi[b]).sum()*dx-(a==b)) for a in range(N) for b in range(N)))
Om4=np.zeros((N,)*4)
for a in range(N):
    for b in range(N):
        for c in range(N):
            for d in range(N): Om4[a,b,c,d]=(psi[a]*psi[b]*psi[c]*psi[d]).sum()*dx
al=Alg(A); z0=al.z0; neg=lambda k:tuple(-t for t in k)
Dmax=12; r=max(A)*0.3; tol=1e-26
def size(q,c):
    k,m=q; t=abs(c)
    for j in range(N): t*=(A[j]+r)**abs(k[j])*((A[j]+r)**2)**m[j]
    return t
def cut(F): return {q:c for q,c in F.items() if sum(map(abs,q[0]))+2*sum(q[1])<=Dmax and size(q,c)>tol}
def br(F,G): return cut(al.br(F,G))
lin=[{(e[j],z0):1.0,(neg(e[j]),z0):1.0} for j in range(N)]
sq={(a,b):al.mul(lin[a],lin[b]) for a in range(N) for b in range(N)}
P={}
for a in range(N):
    for b in range(N):
        for c in range(N):
            for d in range(N):
                w=0.25*Om4[a,b,c,d]/math.sqrt(16*lam[a]*lam[b]*lam[c]*lam[d]); P=al.add(P,al.scale(w,al.mul(sq[a,b],sq[c,d])))
P={q:c for q,c in P.items() if q!=(z0,z0) and size(q,c)>tol}
om=list(lam); E=al.P(P,lambda d:d<=1); Q=al.P(P,lambda d:d>=2)
def norm01(E):
    g=al.entries(al.maj(E),1.0,pmax=1); return max([0]+[t for (p,k),t in g.items() if p==0]),max([0]+[t for (p,k),t in g.items() if p==1])
Fs=[]
def step(om,E,Q,tau):
    dot=lambda k:sum(a*b for a,b in zip(k,om))
    inR=lambda k:k!=z0 and abs(dot(k))>=tau
    solve=lambda G:{q:1j/dot(q[0])*c for q,c in G.items() if inR(q[0])}
    F0=solve(al.P(E,lambda d:d==0))
    Y=al.add(E,al.P(br(Q,F0),lambda d:d==1)); F=solve(Y); YR={q:c for q,c in Y.items() if inR(q[0])}
    Wt=br(E,F); X=br(al.add(E,Q),F); Z=YR
    for l in range(2,7):
        X=br(X,F); Z=br(Z,F)
        Wt=al.add(Wt,al.scale(1/math.factorial(l),X),al.scale(-1/math.factorial(l),Z))
        if not X and not Z: break
    sig=[Y.get((z0,e[j]),0) for j in range(N)]
    En=cut(al.add({q:c for q,c in Y.items() if not inR(q[0]) and q[0]!=z0},al.P(Wt,lambda d:d<=1)))
    Qn=cut(al.add(Q,al.P(br(Q,F),lambda d:d>=2),al.P(Wt,lambda d:d>=2)))
    return [om[j]+complex(sig[j]).real for j in range(N)],En,Qn,F
res4=(1,-2,1)
print("lam =",["%.10f"%t for t in lam]," l1+l3-2*l2 = %.4e"%(lam[0]+lam[2]-2*lam[1]))
print("start |E|_(p=0,1) = %.2e %.2e"%norm01(E)); t0=time.time()
for lev,(tau,ns) in enumerate([(0.05,2),(1e-5,4)]):
    for i in range(ns):
        om,E,Q,F=step(om,E,Q,tau); Fs.append(F)
        rs={q:c for q,c in E.items() if q[0] in (res4,neg(res4))}
        print("level %d step %d: |E|=(%.2e,%.2e) resonant part (%.2e,%.2e) terms E %d Q %d F %d  t=%.0fs"%((lev,i)+norm01(E)+(norm01(rs) if rs else (0,0))+(len(E),len(Q),len(F),time.time()-t0))); sys.stdout.flush()
print("omega-lambda =",["%.6e"%(om[j]-lam[j]) for j in range(N)])
def comp(F):   # compile a polynomial for fast evaluation of its gradient in (z,zb)
    out=[]
    for a in al.letters:
        D=al.d(a,F); K=np.array([q[0] for q in D]).reshape(-1,N); M=np.array([q[1] for q in D]).reshape(-1,N); C=np.array(list(D.values()),dtype=complex)
        out.append((np.maximum(K,0),np.maximum(-K,0),M,C))
    return out
def grad(cp,y):
    z=y[:N]; zb=y[N:]; J=z*zb-np.array(A)**2; g=[]
    for Kp,Km,M,C in cp: g.append((C*np.prod(z**Kp*zb**Km*J**M,axis=1)).sum() if len(C) else 0)
    return g            # order of letters: (0,+),(0,-),(1,+),...
def flow(cp,y,tmax=1.0):
    def rhs(t,y):
        g=grad(cp,y); return np.array([-1j*g[2*j+1] for j in range(N)]+[1j*g[2*j] for j in range(N)])
    return solve_ivp(rhs,(0,tmax),y,method='DOP853',rtol=1e-13,atol=1e-20).y[:,-1]
cps=[comp(F) for F in Fs]
def z00(th): return np.array([A[j]*cmath.exp(-1j*th[j]) for j in range(N)]+[A[j]*cmath.exp(1j*th[j]) for j in range(N)])
def u(th):
    y=z00(th)
    for cp in reversed(cps): y=flow(cp,y)
    return y
lamv=np.array(lam)
def toyp(y): z,zb=y[:N],y[N:]; return np.concatenate([((z+zb)/np.sqrt(2*lamv)).real,(-1j*np.sqrt(lamv/2)*(z-zb)).real])
def galerkin(yp,T):
    def rhs(t,yp):
        y=yp[:N]; return np.concatenate([yp[N:],-lamv**2*y-np.einsum('abcd,b,c,d->a',Om4,y,y,y)])
    return solve_ivp(rhs,(0,T),yp,method='DOP853',rtol=1e-13,atol=1e-20).y[:,-1]
th0=np.array([0.7,2.1,4.0]); T=4000.0
a=u(th0); b=toyp(u(th0+T*np.array(om))); c=galerkin(toyp(a),T); d=toyp(u(th0+T*lamv))
print("reality defect %.1e ; |u-z0|_max = %.2e"%(np.abs(np.conj(a[:N])-a[N:]).max(),np.abs(a-z00(th0)).max()))
print("T=%g: |(y,p)(th0+T om) - Galerkin flow| per mode:"%T,["%.1e"%t for t in np.abs(b-c)[:N]]," (with om replaced by lambda:",["%.1e"%t for t in np.abs(d-c)[:N]],")")
M=16
for j in range(N):
    pts=[]
    for q in range(M):
        th=np.array([1.3,0.4,2.2]); th[j]=2*math.pi*q/M; pts.append(toyp(u(th)))
    pts=np.array(pts); act=0; n=np.fft.fftfreq(M,1/M)
    for l in range(N): act+=np.mean(pts[:,N+l]*np.fft.ifft(1j*n*np.fft.fft(pts[:,l])).real)
    print("action over cycle %d: %.14e   A_j^2 = %.14e   relative defect %.1e"%(j+1,act,A[j]**2,abs(act/A[j]**2-1)))
print("total time %.0fs"%(time.time()-t0))
