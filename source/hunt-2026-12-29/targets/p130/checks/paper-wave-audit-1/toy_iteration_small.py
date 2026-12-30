# Toy run of the whole scheme (Sections 5, 8, 9) for the modes j=1 and j=3 of the wave equation with a small divisor 3*w1-w3:
# level A: threshold tauA, the resonant terms are postponed; level B: threshold tauB, they are removed.
# Then the torus u=Psi_l(z_0) is computed by integrating the flows; checked: equation of motion, frequencies, exact actions.
import math, cmath, time, sys
import numpy as np
from scipy.integrate import solve_ivp
from ukjm import Alg
A=[0.03,1e-6]; modes=[1,3]; lam=[1.004,3.0]
al=Alg(A); N=2; z0=al.z0; e=[(1,0),(0,1)]
Dmax=14; tol=1e-22
def size(q,c):     # size of a term near the torus (|h| ~ 0.02)
    k,m=q; x=abs(c)
    for j in range(N): x*=(A[j]+0.02)**abs(k[j])*((A[j]+0.02)**2)**m[j]
    return x
def cut(F): return {q:c for q,c in F.items() if sum(map(abs,q[0]))+2*sum(q[1])<=Dmax and size(q,c)>tol}
def br(F,G): return cut(al.br(F,G))
# quartic term: y=sum (2 lam)^{-1/2}(z+zb) phi_j ; int phi_a phi_b phi_c phi_d
def I4(a,b,c,d):
    M=64; x=(np.arange(M)+.5)*math.pi/M
    return float((np.sin(a*x)*np.sin(b*x)*np.sin(c*x)*np.sin(d*x)).sum()*math.pi/M*(2/math.pi)**2)
lin=[{(e[j],z0):1.0,((-1,0) if j==0 else (0,-1),z0):1.0} for j in range(N)]
P={}
sq={(a,b):al.mul(lin[a],lin[b]) for a in range(N) for b in range(N)}
for a in range(N):
    for b in range(N):
        for c in range(N):
            for d in range(N):
                w=0.25*I4(modes[a],modes[b],modes[c],modes[d])/math.sqrt(16*lam[a]*lam[b]*lam[c]*lam[d])
                if abs(w)>1e-15: P=al.add(P,al.scale(w,al.mul(sq[a,b],sq[c,d])))
P={q:c for q,c in P.items() if q!=(z0,z0) and abs(c)>1e-18}
om=list(lam); E=al.P(P,lambda d:d<=1); Q=al.P(P,lambda d:d>=2)
H0={(z0,e[j]):lam[j] for j in range(N)}; H=al.add(H0,P)
dot=lambda k:sum(a*b for a,b in zip(k,om))
def norm01(E):   # entries p=0,1 (maximum over k of sum_b [b] ...), rho=1
    g=al.entries(al.maj(E),1.0,pmax=1); return max([0]+[x for (p,k),x in g.items() if p==0]),max([0]+[x for (p,k),x in g.items() if p==1])
Fs=[]
def step(om,E,Q,tau):
    dot=lambda k:sum(a*b for a,b in zip(k,om))
    inR=lambda k:k!=z0 and abs(dot(k))>=tau
    solve=lambda G:{q:1j/dot(q[0])*c for q,c in G.items() if inR(q[0])}
    E0=al.P(E,lambda d:d==0); F0=solve(E0)
    Y=al.add(E,al.P(br(Q,F0),lambda d:d==1)); F=solve(Y); YR={q:c for q,c in Y.items() if inR(q[0])}
    W=br(E,F); X=br(al.add(E,Q),F); Z=YR
    for l in range(2,7):
        X=br(X,F); Z=br(Z,F)
        W=al.add(W,al.scale(1/math.factorial(l),X),al.scale(-1/math.factorial(l),Z))
        if not X and not Z: break
    sig=[Y.get((z0,e[j]),0) for j in range(N)]
    En=cut(al.add({q:c for q,c in Y.items() if not inR(q[0]) and q[0]!=z0},al.P(W,lambda d:d<=1)))
    Qn=cut(al.add(Q,al.P(br(Q,F),lambda d:d>=2),al.P(W,lambda d:d>=2)))
    return [om[j]+sig[j].real for j in range(N)],En,Qn,F,sig
print("lam=",lam," 3*lam1-lam3=%.4f"%(3*lam[0]-lam[1]))
print("start: |E|_(p=0,1) = %.2e %.2e"%norm01(E))
t0=time.time()
for lev,(tau,ns) in enumerate([(0.1,3),(0.001,3)]):
    for i in range(ns):
        om,E,Q,F,sig=step(om,E,Q,tau); Fs.append(F)
        res={q:c for q,c in E.items() if q[0] in ((3,-1),(-3,1))}
        print("level %d step %d: om=(%.10f,%.10f) |E|=(%.2e,%.2e) resonant part (%.2e,%.2e) terms E %d Q %d F %d  t=%.0fs"%((lev,i,om[0],om[1])+norm01(E)+(norm01(res) if res else (0,0))+(len(E),len(Q),len(F),time.time()-t0)))
        sys.stdout.flush()
# flows
def flow(F,y,tmax=1.0):
    d={a:al.d(a,F) for a in al.letters}
    def rhs(t,y):
        z=list(y[:N]); zb=list(y[N:])
        return np.array([-1j*al.ev(d[(j,-1)],z,zb) for j in range(N)]+[1j*al.ev(d[(j,1)],z,zb) for j in range(N)])
    return solve_ivp(rhs,(0,tmax),y,method='DOP853',rtol=1e-13,atol=1e-16).y[:,-1]
def z00(th): return np.array([A[j]*cmath.exp(-1j*th[j]) for j in range(N)]+[A[j]*cmath.exp(1j*th[j]) for j in range(N)])
def u(th):
    y=z00(th)
    for F in reversed(Fs): y=flow(F,y)
    return y
th0=[0.7,2.1]; T=37.3
a=u(th0); b=u([th0[j]+T*om[j] for j in range(N)]); c=flow(H,a,T)
print("reality defect of u: %.1e"%np.abs(np.conj(a[:N])-a[N:]).max())
print("|u(th0+T om) - flow_H^T(u(th0))| = %.2e ; |u-z0| = %.2e ; with unperturbed freq. shift the error would be %.1e"%(np.abs(b-c).max(),np.abs(a-z00(th0)).max(),np.abs(u([th0[j]+T*lam[j] for j in range(N)])-c).max()))
M=24
for j in range(N):
    pts=[]
    for q in range(M):
        th=[1.3,0.4]; th[j]=2*math.pi*q/M; pts.append(u(th))
    pts=np.array(pts); act=0
    for l in range(N):
        f=np.fft.fft(pts[:,l])/M; g=np.fft.fft(pts[:,N+l])/M; n=np.fft.fftfreq(M,1/M)
        dz=np.fft.ifft(1j*n*f)*M; dzb=np.fft.ifft(1j*n*g)*M
        act+=np.mean(0.5j*(pts[:,N+l]*dz-pts[:,l]*dzb))
    print("action over cycle %d: %.12e  prescribed A_j^2 = %.12e  diff %.1e"%(j+1,act.real,A[j]**2,abs(act-A[j]**2)))
