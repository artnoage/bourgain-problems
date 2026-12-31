#!/usr/bin/env python3
"""Numerical check (not a proof) of the frequency modulation for even functions.
(A) constant solution: exact Bogoliubov frequencies against (N.3),(N.4).
(B) standing wave bifurcating from sqrt2 cos x : linearization in the even sector.
    Prediction for |q_1|^2=I, all other actions ->0, f(y)=b y + f2 y^2:
      omega_j = j^2 + 2 b m - (b^2/8) I^2 G_1(j^2) + (f2-part),   j>=2,   G_1(t)=2(t+1)/(t-1)^2
      omega_0 =       2 b m - (b^2/4) I^2          + (f2-part)
"""
import numpy as np
from mpmath import mp, mpf, sqrt as msqrt
mp.dps = 50
quads = [(2,11,5,10),(1,8,4,7),(1,7,5,5),(3,11,7,9),(3,14,6,13),(2,14,10,10),(4,13,8,11),(4,19,11,16)]
quads0 = [(0,5,3,4),(0,10,6,8),(0,13,5,12)]
def kz(a,b,c,d): return mpf(1)/a**2+mpf(1)/b**2-mpf(1)/c**2-mpf(1)/d**2
print("(A) constant solution, f=y+f2 y^2, exact formula omega_j=f(I)+sqrt(j^4+2 j^2 I f'(I))")
for f2 in (mpf(0),mpf(3)):
    for I in (mpf(10)**-3,mpf(10)**-5):
        f1=1+2*f2*I
        w=lambda j: (I+f2*I*I)+msqrt(mpf(j)**4+2*mpf(j)**2*I*f1)
        w0=(I+f2*I*I)   # frequency of the mode 0
        r=[]
        for q in quads:
            a,b,c,d=q
            s=w(a)+w(b)-w(c)-w(d)
            r.append(float(s/(-kz(*q)*I**2/2)))
        r0=[]
        for (z,b,c,d) in quads0:
            s=w0+w(b)-w(c)-w(d)
            r0.append(float(s/(-I)))
        print("  f2=%s I=%s  (kappa.omega)/(-I^2 kappa.z/2) for a>=1:"%(f2,mp.nstr(I,3)),["%.5f"%x for x in r])
        print("              (kappa.omega)/(-b I_0) for a=0      :",["%.5f"%x for x in r0])
print()
print("(B) standing wave of the mode 1 in the even sector")
def standing(I,b,f2,K,Nx=512):
    # even functions, modes 0..K ; u = sum q_j e_j real ; solve  j^2 q_j + (f(u^2)u)_j = w q_j, |q|^2=I
    x=(np.arange(Nx)+0.5)*np.pi/Nx
    E=np.array([np.ones(Nx) if j==0 else np.sqrt(2)*np.cos(j*x) for j in range(K+1)])
    J=np.arange(K+1.0)
    q=np.zeros(K+1); q[1]=np.sqrt(I); w=1+1.5*b*I
    for it in range(60):
        u=q@E; y=u*u
        F=J*J*q+E@((b*y+f2*y*y)*u)/Nx-w*q
        G=np.array([q@q-I])
        Jm=np.diag(J*J-w)+(E*((3*b*y+5*f2*y*y)))@E.T/Nx
        M=np.zeros((K+2,K+2)); M[:K+1,:K+1]=Jm; M[:K+1,K+1]=-q; M[K+1,:K+1]=2*q
        dx=np.linalg.solve(M,-np.concatenate([F,G]))
        q+=dx[:K+1]; w+=dx[K+1]
        if np.abs(dx).max()<1e-15: break
    return q,w,E,J,Nx
def freqs(I,b,f2,K=48):
    q,w,E,J,Nx=standing(I,b,f2,K)
    u=q@E;y=u*u
    # u=e^{-iwt}(phi+p+ir): p'= L- r , r'=-L+ p
    Lm=np.diag(J*J-w)+(E*(b*y+f2*y*y))@E.T/Nx
    Lp=np.diag(J*J-w)+(E*(3*b*y+5*f2*y*y))@E.T/Nx
    # eigenvalues lam^2 of Lm Lp ; the sign of the frequency (Krein) : lam_j ~ j^2-w
    ev,V=np.linalg.eig(Lm@Lp)
    ev=ev.real; out={}
    for j in range(0,20):
        if j==1: continue
        idx=np.argmax(np.abs(V[j,:])/np.linalg.norm(V,axis=0)); lam=np.sqrt(ev[idx])
        out[j]=w+(lam if j>1 else -lam)
    return w,out
G1=lambda t: 2*(t+1)/(t-1)**2
for (b,f2) in ((1.,0.),(-1.,0.),(1.,1.)):
    for I in (0.02,0.01,0.005):
        w,o=freqs(I,b,f2)
        # f2-part from the degree-6 averages: f2(2m^3-3m S4+4/3 S6)+3 f2 sum I_aI_lI_{a+l}+(3/4) f2 I_a^2 I_{2a}
        def pred2(j):
            if j==0: return -b*b/4+f2*(6-3*0.5)     # 2m^3 ->6m^2 ; -3 m sum|u|^4 -> -3*(1/2)I^2
            p=-b*b/8*G1(j*j)+f2*(6-1.5)
            if j==2: p+=0.75*f2
            return p
        rows=[]
        for j in (0,2,3,4,5,7,10,11):
            meas=(o[j]-j*j-2*b*I)/I**2
            rows.append("%d: %.5f/%.5f"%(j,meas,pred2(j)))
        print("  b=%g f2=%g I_1=%g  (omega_j-j^2-2bI)/I^2 measured/predicted  "%(b,f2,I)+"  ".join(rows))
        qs=[]
        for (a,B,c,d) in ((2,11,5,10),(3,11,7,9),(3,14,6,13),(4,13,8,11)):
            s=(o[a]+o[B]-o[c]-o[d])/I**2
            pr=-b*b/8*(G1(a*a)+G1(B*B)-G1(c*c)-G1(d*d))+(0.75*f2 if a==2 else 0)
            qs.append("(%d,%d;%d,%d): %.5f/%.5f"%(a,B,c,d,s,pr))
        print("        quadruples  "+"  ".join(qs))
        s=(o[0]+o[5]-o[3]-o[4])/I**2
        pr=pred2(0)+pred2(5)-pred2(3)-pred2(4)
        print("        (0,5;3,4): %.5f/%.5f"%(s,pr))
