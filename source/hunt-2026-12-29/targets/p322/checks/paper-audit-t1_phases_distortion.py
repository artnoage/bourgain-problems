# Section 2 (phases, (2.4), reflection, Lemma 6) in floating point; Lemma 12 in exact rational arithmetic.
import math, random
from fractions import Fraction as Fr
import numpy as np
random.seed(7); np.random.seed(7)
pi=math.pi
def F(v,E,t):
    k=math.floor(t/pi+0.5); t0=t-k*pi
    x=(E-v)*math.cos(t0)-math.sin(t0); y=math.cos(t0)
    return k*pi+math.atan2(max(y,0.0),x)
def Finv(v,E,s):            # via reflection formula F^{-1}=S F S
    return pi/2-F(v,E,pi/2-s)
def theta(vs,E):
    t=[0.0]
    for v in vs: t.append(F(v,E,t[-1]))
    return t
def phi(vs,E):
    p=[pi/2]
    for v in reversed(vs): p.append(Finv(v,E,p[-1]))
    return p[::-1]
bad=0
for trial in range(4000):
    n=random.randint(1,14); la=random.choice([0.05,0.25,0.7,1.5,3.0])
    vs=[la*random.choice([-1,1]) for _ in range(n)]
    H=np.diag(vs)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
    ev=np.linalg.eigvalsh(H)
    E=random.uniform(-2.2-la,2.2+la)
    th=theta(vs,E); ph=phi(vs,E)
    # (2.4)
    if min(abs(ev-E))>1e-7 and sum(ev>E)!=math.ceil(th[-1]/pi-0.5): bad+=1; print("2.4 fails",trial)
    # inverse
    for v in vs:
        t=random.uniform(-9,9)
        if abs(Finv(v,E,F(v,E,t))-t)>1e-7: bad+=1; print("inverse fails")
    # (2.5) reflection
    thr=theta(vs[::-1],E)
    if max(abs(ph[j]-(pi/2-thr[n-j])) for j in range(n+1))>1e-9: bad+=1; print("2.5 fails")
    # (2.3) at an eigenvalue for all j
    e=random.choice(list(ev)); th=theta(vs,e); ph=phi(vs,e)
    d=[abs(((ph[j]-th[j])/pi)-round((ph[j]-th[j])/pi)) for j in range(n+1)]
    if d[0]>1e-5 : bad+=1; print("2.3 fails",d)
    # Lemma 6
    a=random.uniform(-2-la,2+la); b=a+random.choice([0.01,0.1,0.5,1.5])
    X=int(sum((ev>=a)&(ev<=b)))
    ta,tb=theta(vs,a),theta(vs,b); pa,pb=phi(vs,a),phi(vs,b)
    D=[ta[j]-tb[j] for j in range(n+1)]; Dp=[pb[j]-pa[j] for j in range(n+1)]
    if min(D)<-1e-10 or min(Dp)<-1e-10: bad+=1; print("sign")
    if X>=2 and min(D[j]+Dp[j] for j in range(n+1))<pi-1e-7: bad+=1; print("L6(i) fails")
    if X>=1 and D[n]<(X-1)*pi-1e-7: bad+=1; print("L6(ii) fails")
    # (2.6)
    La=(2+2*la)**2+2
    if abs(a)<=2+la and abs(b)<=2+la:
        for j in range(n):
            if D[j+1]>La*D[j]+(b-a)+1e-9: bad+=1; print("2.6 fails")
print("Section 2: violations =",bad)

# Lemma 12 in exact arithmetic: w(E)=(u_{j+1},u_j); sin(theta(x)-theta(y)) = det(w(y),w(x))/(|w(x)||w(y)|), x<y
def w(vs,E):
    u0,u1=Fr(0),Fr(1)
    for v in vs: u0,u1=u1,(E-v)*u1-u0
    return (u1,u0)
def det(p,q): return p[0]*q[1]-p[1]*q[0]
cnt=0; mx=Fr(0); eq=0; viol=0; mxs=0
while cnt<20000:
    j=random.randint(1,12)
    vs=[Fr(random.randint(-300,300),100) for _ in range(j)]
    a1=Fr(random.randint(-4000,4000),1000)
    s=Fr(1,random.choice([1,3,10,30,100,1000]))
    a=a1+s*random.randint(1,50)/50; b=a+s*random.randint(1,50)/50; b1=b+s*random.randint(1,50)/50
    t1=theta([float(v) for v in vs],float(a1))[-1]; t2=theta([float(v) for v in vs],float(b1))[-1]
    if not t1-t2<pi-1e-6: continue
    W={x:w(vs,x) for x in (a1,a,b,b1)}
    # sines (up to positive norms): S(x,y)=det(w(y),w(x)) for x<y  -> must be >0
    S=lambda x,y: det(W[y],W[x])
    vals=[S(a,b),S(a1,b1),S(a1,a),S(b,b1)]
    if min(vals)<=0: viol+=1; print("sign problem",vs,a1,a,b,b1)
    cr=vals[0]*vals[1]/(vals[2]*vals[3]); Q=(b-a)*(b1-a1)/((a-a1)*(b1-b))
    if cr>Q: viol+=1; print("cross ratio violated")
    if j==1 and cr!=Q: viol+=1; print("j=1 not equal")
    mx=max(mx,cr/Q)
    n2={x:W[x][0]**2+W[x][1]**2 for x in W}
    # Lemma 12: S(a,b)S(a1,b1)/(prod norms) <= Q ; squared
    lhs2=float((vals[0]*vals[1])**2/(n2[a]*n2[b]*n2[a1]*n2[b1])); mxs=max(mxs,lhs2/float(Q)**2)
    if lhs2>float(Q)**2*(1+1e-12): viol+=1; print("Lemma 12 violated")
    cnt+=1
print("Lemma 12: tests",cnt,"violations",viol,"max cross-ratio/Q =",float(mx),"max (lhs/Q)^2 =",mxs)
