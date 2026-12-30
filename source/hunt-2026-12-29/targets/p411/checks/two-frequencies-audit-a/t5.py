# checks for the second derivations
import numpy as np, sympy as sp, math
rng=np.random.default_rng(2)
# (1) det(e-B_s) = P[-M,M] - s1 P[-M+1,M] - s2 P[-M,M-1] + s1 s2 P[-M+1,M-1]
for _ in range(5):
    M=6; n=2*M+1; v=rng.normal(size=n)*3; e=rng.normal()+1j*rng.normal(); s1,s2=rng.random(2)
    H=np.diag(v)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1); D=lambda a,b: np.linalg.det(e*np.eye(b-a)-H[a:b,a:b]) if b>a else 1
    B=H.copy(); B[0,0]+=s1; B[-1,-1]+=s2
    l=np.linalg.det(e*np.eye(n)-B); r=D(0,n)-s1*D(1,n)-s2*D(0,n-1)+s1*s2*D(1,n-1); assert abs(l-r)<1e-9*max(1,abs(l)),(l,r)
print("determinant identity ok")
# (2) measure of {s in [0,1]^2: |a-s1 b-s2 c+s1 s2 d|<eta} <= 16 sqrt(eta) if max coefficient = 1 (random + adversarial)
g=(np.arange(2000)+0.5)/2000; S1,S2=np.meshgrid(g,g); worst=0
cands=[(1,1,1,1),(1,2,2,4),(0.25,0.5,0.5,1),(0,0,0,1),(0.5,1,0.5,1),(1,1,0,0),(0,1,-1,0)]+[tuple(rng.uniform(-1,1,4)) for _ in range(150)]
for c in cands:
    c=np.array(c,float); c/=np.abs(c).max(); q=np.abs(c[0]-S1*c[1]-S2*c[2]+S1*S2*c[3])
    for eta in (1e-1,1e-2,1e-3,1e-4): worst=max(worst,(q<eta).mean()/math.sqrt(eta))
print("sup of measure/sqrt(eta):",worst,"(claimed <=16)")
# (3) wedge identity: a*sigma - xi*Delta = a xi (sigma_f-beta1) + a(D_k-D_{i-1}) - xi (D_i-D_{i-1})
a,xi,b1,sf,Di1,Di,Dk=sp.symbols('a xi beta1 sigma_f D_im1 D_i D_k')
Delta=a*b1+(Di-Di1); sigma=xi*sf+(Dk-Di1)
print("wedge identity:",sp.simplify(a*sigma-xi*Delta-(a*xi*(sf-b1)+a*(Dk-Di1)-xi*(Di-Di1)))==0)
# (4) numerical search for the largest |wedge|/eta: convex f, D in an interval of length eta, equal increments 
worst=0
for _ in range(200000):
    # convex piecewise linear f through slopes; points t0<t1<tk<t2<t3 with t1-t0=t3-t2=a, equal vertical increments of s
    a_=rng.uniform(0.01,0.3); mid=rng.uniform(0,0.99-2*a_); t=np.array([0,a_,a_+mid*rng.random(),a_+mid,2*a_+mid]); eta=1e-3
    D=rng.choice([0,eta],5) if rng.random()<0.7 else rng.uniform(0,eta,5)
    # beta2-beta1=((D1-D0)-(D4-D3))/a must be >=0
    db=((D[1]-D[0])-(D[4]-D[3]))/a_
    if db<0: continue
    b1_=rng.uniform(-1,1); sl=np.sort(rng.uniform(b1_,b1_+db,2)) if rng.random()<0.5 else np.array([b1_+db,b1_+db]) if rng.random()<0.5 else np.array([b1_,b1_])
    f=np.array([0,b1_*a_,0,0,0]); f[2]=f[1]+sl[0]*(t[2]-t[1]); f[3]=f[2]+sl[1]*(t[3]-t[2]); f[4]=f[3]+(b1_+db)*a_
    s=f+D; w=np.array([t[1]-t[0],s[1]-s[0]])
    for k in (2,3,4):
        W=np.array([t[k]-t[0],s[k]-s[0]]); worst=max(worst,abs(w[0]*W[1]-w[1]*W[0])/eta)
print("largest |wedge|/eta found:",worst,"(claimed <=4)")
