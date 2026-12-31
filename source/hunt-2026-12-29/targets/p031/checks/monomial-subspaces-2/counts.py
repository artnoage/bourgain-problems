# brute force: (4.1), Lemma 5, counting in Lemma 7 Step 1, choice of Q in Step 2
import numpy as np, math
from math import gcd
from lcb import tau, omega
from lemma6_norms import logG, xoftau
rng=np.random.default_rng(7)
def sparse_number(S,k):
    t=np.sort(tau(np.array(sorted(S)),k)); 
    if len(t)==0: return 0
    j=np.searchsorted(t,t+1+1e-12,side='right'); return int((j-np.arange(len(t))).max())     # closed intervals of length 1
def window_number(S,k):
    S=np.array(sorted(S)); 
    if len(S)==0: return 0
    # maximum over x of |S cap J_1(x)| : candidates on a fine grid + the points of S
    xs=np.unique(np.concatenate([np.linspace(0,k,6000),S,k*np.sin(np.linspace(0,math.pi/2,6000))**2]))
    w=omega(xs,k); return int((np.searchsorted(S,xs+w,side='right')-np.searchsorted(S,xs-w,side='left')).max())
bad=0; mx=0
for tr in range(3000):
    k=int(np.exp(rng.uniform(0,np.log(3e4)))); n=int(rng.integers(1,min(k+1,60)+1))
    mode=rng.integers(0,3)
    if mode==0: S=set(rng.integers(0,k+1,size=n).tolist())
    elif mode==1: S=set(int(round(k*math.sin(t)**2)) for t in rng.uniform(0,math.pi/2,size=n))
    else: 
        a=int(rng.integers(0,k+1)); S=set(min(k,a+i) for i in range(n))
    z=window_number(S,k); s=sparse_number(S,k)
    if s>max(z,2): bad+=1
    # Lemma 5: sum G(j,u) <= C z
    Sx=np.array(sorted(S)); us=xoftau(np.linspace(1e-3,math.pi/2*math.sqrt(k)-1e-3,400),k)
    g=max(np.exp(logG(Sx,u,k)).sum() for u in us); mx=max(mx,g/s)
print("(4.1): violations",bad,"of 3000;  Lemma 5: max of sum G / z =",round(mx,3),"(bound sum_i max e^{-s^2/2} =",round(2+2*sum(math.exp(-i*i/2) for i in range(1,30)),3),")")
# Lemma 7 Step 1
bad=0;cnt=0; ex=0
for tr in range(4000):
    b=int(rng.integers(2,12)); q=int(rng.integers(1,12)); k=int((b*q)**2*np.exp(rng.uniform(0,3)))+1
    if math.sqrt(k)<b*q: continue
    a=int(rng.integers(0,q)); D=set(range(a,k+1,q)); R0=len(D); l=int(rng.integers(0,4)); QQ=int(rng.integers(2,20))
    Ds=[]; 
    for i in range(l):
        qi=int(rng.integers(QQ,4*QQ)); ai=a+q*int(rng.integers(0,qi)); Ds.append((qi*q,ai%(qi*q)))
    # sparse Z
    z=int(rng.integers(1,4)); T=math.pi/2*math.sqrt(k); Z=set()
    for i in range(int(T)+1):
        for _ in range(z//2 if z>1 else (1 if i%2==0 else 0)): Z.add(min(k,int(round(k*math.sin(min(math.pi/2,(i+rng.random())/math.sqrt(k)))**2))))
    zz=sparse_number(Z,k)
    sets=[set(range(r,k+1,m))&D for (m,r) in Ds]
    Nm=0;Np=0
    for mask in range(1<<l):
        I=[i for i in range(l) if mask>>i&1]; DI=set(D)
        for i in I: DI&=sets[i]
        c=len(I)
        if c>0 and len(DI)>(1/QQ+2/b)*R0+1e-9: bad+=1
        if c%2: Nm+=len(DI); Np+=len(DI&Z)
        else: Np+=len(DI); Nm+=len(DI&Z)
    A=set(D)-Z
    for s in sets: A-=s
    if Np-Nm!=len(A): bad+=1
    if Nm>2**l*(1/QQ+2/b+6*zz/b)*R0+1e-9: bad+=1
    if len(A)<R0-l*(1/QQ+2/b)*R0-6*zz/b*R0-1e-9: bad+=1
    if not(R0>=k/q-1 and k/q-1>=k/(2*q) and len(Z)<=3*zz*math.sqrt(k)+1e-9): bad+=1
    cnt+=1
print("Lemma 7 Step 1: violations",bad,"in",cnt,"random cases")
bad=0
for tr in range(20000):
    l=int(rng.integers(1,6)); QQ=int(rng.integers(2,15)); qs=[int(rng.integers(1,2000)) for _ in range(l)]
    Q=1; steps=0
    while True:
        i=[x for x in qs if 2<=x//gcd(x,Q)<QQ]
        if not i: break
        Q=Q*i[0]//gcd(Q,i[0]); steps+=1
    if steps>l or Q>QQ**l or any(not(x//gcd(x,Q)==1 or x//gcd(x,Q)>=QQ) for x in qs): bad+=1
print("Lemma 7 Step 2, choice of Q: violations",bad,"of 20000")
