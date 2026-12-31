#!/usr/bin/env python3
"""Numerical experiments for group (g) of AUDIT-NLS-INTERVAL-DIRICHLET-6.md (see dyn.c).
Theory (second order normal form, f(y) = b y + f2 y^2, mode 1 dominant), quadruple kappa = e_a+e_b-e_c-e_d:
  H_red(x,phi) = Delta0 x - b x^2 + 2 C I_1 sqrt(I_a I_b I_c I_d) cos phi,   I_a,I_b -> +x,  I_c,I_d -> -x
  Delta0 = -(b/2)(I_a+I_b-I_c-I_d) - (b^2/8) sum_j kappa_j sum_{l != j} I_l^2 G_l(j^2) - (b^2/4) sum_j kappa_j I_j sum_{l != j} I_l G_l(j^2) - ...
  C = -3 f2 for (2,11,5,10), (2,9,6,7);  C = -(3/2) f2 for (1,8,4,7);  C = -(3/4) f2 for (1,7,5,5).
"""
import subprocess, sys, numpy as np, json, time
def G(l,j): return 1/(j-l)**2+1/(j+l)**2
def freq6(I,b,j):
    """d/dI_j of -(b/4) sum I^2 + Z(I) of (3.19)"""
    K=len(I); s=-b/2*I[j-1]
    for l in range(1,K+1):
        if l!=j: s+=-(b*b/8)*I[l-1]**2*G(l,j)-(b*b/4)*I[j-1]*I[l-1]*G(l,j)
    return s-3*b*b/32*I[j-1]**2/j**2
def f2freq(I,f2,j,n=512):
    """d/dI_j of the mean over all angles of (f2/3) mean_x |u|^6 : all terms of degree 6 of the f2-part with folded index 0"""
    K=len(I); x=2*np.pi*(np.arange(n)+.5)/n
    c=2*np.sin(np.outer(np.arange(1,K+1),x))**2; t=c*np.asarray(I)[:,None]
    e1=t.sum(0)-t[j-1]; p2=(t**2).sum(0)-t[j-1]**2; e2=(e1**2-p2)/2
    d=36*e2+18*t[j-1]*e1+9*p2+3*t[j-1]**2
    return f2/3*np.mean(c[j-1]*d)
def Delta(I,b,f2,q):
    a,bb,c,d=q
    w=lambda j:freq6(I,b,j)+f2freq(I,f2,j)
    return w(a)+w(bb)-w(c)-w(d)
def coupling(f2,q,n=512):
    """C with H containing C |q_1|^2 (q_a q_b qbar_c qbar_d + c.c.), from (f2/3) mean |u|^6 (the b^2-part vanishes, see normalform.py)"""
    a,b,c,d=q; x=2*np.pi*(np.arange(n)+.5)/n; s=lambda j:np.sin(j*x)
    m1=3 if a==1 else 6     # q_1 q_a q_b in u^3
    m2=6 if c!=d else 3     # q_1 q_c q_d in ubar^3 (1 not in {c,d})
    return f2/3*m1*m2*8*np.mean(s(1)**2*s(a)*s(b)*s(c)*s(d))
def run(K,b,f2,T,I,ph,dt=0.005,every=1):
    args=['./dyn',str(K),repr(b),repr(f2),repr(T),repr(dt),str(every)]
    for x,p in zip(I,ph): args+=[repr(float(x)),repr(float(p))]
    out=subprocess.run(args,capture_output=True,text=True).stdout.splitlines()
    W=np.array([[float(z) for z in l.split()[1:]] for l in out if l.startswith('W')])
    E=[l for l in out if l.startswith('E')][0]
    rmax=np.array([float(z) for z in [l for l in out if l.startswith('RAWMAX')][0].split()[1:]])
    rmin=np.array([float(z) for z in [l for l in out if l.startswith('RAWMIN')][0].split()[1:]])
    return W[:,0],W[:,1:],E,np.maximum(rmax,-rmin)
if __name__=='__main__':
    what=sys.argv[1]
    if what=='E1':
        # random data of the type (1.3), b=1, resonant quadruple (1,8,4,7)
        K=10
        print('# E1: f(y)=y+f2 y^2, modes 1..%d, data (1.3); slow relative variation of I_1,I_4,I_7,I_8 (window averages, max-min over mean)'%K)
        print('#  M     A     f2   T      raw max rel. change (all modes)   slow variation I1 I4 I7 I8       predicted for I8 (4|C|I1 sqrt(Pi)/|Delta0|/I8)   energy error')
        for f2 in (1.0,10.0):
          for M in (2,3,4,6):
            for A in (0.1,0.03,0.01):
                rng=np.random.default_rng(int(1000*M+10000*A))
                I=np.array([A*j**(-M)*rng.uniform(.5,1) for j in range(1,K+1)]); ph=rng.uniform(0,2*np.pi,K)
                T=20000.0
                t,W,E,raw=run(K,1.0,f2,T,I,ph)
                var=(W.max(0)-W.min(0))/W.mean(0)
                D0=Delta(I,1.0,f2,(1,8,4,7))
                C=coupling(f2,(1,8,4,7)); Pi=I[0]*I[7]*I[3]*I[6]
                pred=4*abs(C)*I[0]*np.sqrt(Pi)/abs(D0)/I[7]
                print('%4g %6g %5g %6g   %.3e   %.2e %.2e %.2e %.2e   %.2e   %s'%(M,A,f2,T,raw.max(),var[0],var[3],var[6],var[7],pred,E),flush=True)
    if what=='E2':
        # quadruple (3,11,7,9): 9+121=49+81, 3+11-7-9=-2;  b=-1: scan of I_3 through the resonance; b=+1: no resonance possible
        K=12; Q=(3,11,7,9)
        I1=float(sys.argv[2]); f2=float(sys.argv[3]); small=float(sys.argv[4]); T=float(sys.argv[5])
        C=coupling(f2,Q)
        print('# E2: quadruple',Q,'modes 1..%d, I_1=%g, I_7=I_9=I_11=%g, other modes 1e-10, f2=%g, C=%.4f; T=%g'%(K,I1,small,f2,C,T))
        print('#  b   I_3        Delta0(theory)   slow variation (max-min)/I of I_11, I_7, I_9 | absolute: dI3 dI11     predicted (max-min)/I_11    energy error')
        z=sum(s*G(1,j) for s,j in zip((1,1,-1,-1),Q))/8
        for b in (-1.0,1.0):
          Ires=2*z*I1**2+small
          for fac in ((0.3,0.6,0.8,0.9,1.0,1.1,1.2,1.4,2.0,3.0) if b<0 else (0.3,1.0,3.0)):
            I3=fac*Ires
            I=np.full(K,1e-10); I[0]=I1; I[2]=I3; I[6]=small; I[8]=small; I[10]=small
            ph=np.zeros(K)
            t,W,E,raw=run(K,b,f2,T,I,ph,every=2)
            D0=Delta(I,b,f2,Q)
            x=np.linspace(-min(I3,small)+1e-13,small-1e-13,400001)
            Pi=lambda x:np.sqrt(np.maximum((I3+x)*(small+x)*(small-x)**2,0))
            h0=2*C*I1*Pi(0.0); base=D0*x-b*x*x; cp=2*abs(C)*I1*Pi(x)
            ok=(base-cp<=h0+1e-18)&(h0<=base+cp+1e-18)
            i0=np.argmin(abs(x)); lo=i0
            while lo>0 and ok[lo-1]: lo-=1
            hi=i0
            while hi<len(x)-1 and ok[hi+1]: hi+=1
            pred=(x[hi]-x[lo])/small
            v=lambda j:W[:,j-1].max()-W[:,j-1].min()
            print('%3g %.4e  %+.3e   %.3f %.3f %.3f | dI3 %.2e dI11 %.2e   pred %.3f  %s'%(b,I3,D0,v(11)/small,v(7)/small,v(9)/small,v(3),v(11),pred,E),flush=True)
