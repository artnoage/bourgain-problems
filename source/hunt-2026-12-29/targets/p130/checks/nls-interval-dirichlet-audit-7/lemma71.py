# Lemma 7.1: attack on the choice of the modes i, i' (cases (1) and (2)). 1/d_ij = 1/max(i,j) + |i-j|^-8 (i != j).
# Reported: the largest values found of Sigma_i/|k_i|, Sigma_i'/|k_i|, (1/i+1/i') sum|k_j|/j /|k_i|, and of i/(w'/2).
import random, math
random.seed(7)
def Sig(k,i):
    return sum(abs(c)*(1/max(i,j)+abs(i-j)**-8.0) for j,c in k.items() if j!=i)
def case1(k,w,wp,K):
    rho=lambda j: j**.5 if j<=w else w**.5*(1+j-w)**-4.0
    i=max((j for j in k if j<wp), key=lambda j:(abs(k[j])*rho(j)))
    assert abs(k[i])*rho(i)>=1-1e-9 and i<wp/2
    best=None
    lo=math.ceil(w/2)
    for ip in range(lo,w):
        if ip in k: continue
        s8=sum(abs(c)*abs(ip-j)**-8.0 for j,c in k.items())
        if s8<=1:
            best=ip; break
    assert best is not None
    ip=best
    H=sum(abs(c)/j for j,c in k.items())
    a=abs(k[i])
    return Sig(k,i)/a, Sig(k,ip)/a, (1/i+1/ip)*H/a
def case2(k,N):
    i=max(k,key=lambda j:abs(k[j])*j**.5)
    a=abs(k[i]); ip=None
    for j in range(max(1,math.ceil(i/100)),N+1):
        if j==i: continue
        c=k.get(j,0)
        if c*k[i]<=0 or abs(c)<=a/2: ip=j;break
    assert ip is not None, k
    H=sum(abs(c)/j for j,c in k.items())
    d=abs(k[i]-k.get(ip,0))
    assert d>=a/2 and abs(k.get(ip,0))<=d
    return Sig(k,i)/a, Sig(k,ip)/a, (1/i+1/ip)*H/a
def fix(k,js):                       # make sum zero by changing single coefficients
    s=sum(k.values())
    j=random.choice(js); k[j]=k.get(j,0)-s
    return {a:b for a,b in k.items() if b}
def rnd1(w,wp,K):
    while True:
        k={}; t=random.random(); m=random.randint(1,max(2,int(K**random.random())))
        for _ in range(m):
            u=random.random()
            if t<.25:   j=random.randint(1,w-1)
            elif t<.5:  j=max(1,min(2*wp,w+int(random.choice([-1,1])*random.expovariate(.3))))
            elif t<.75: j=max(1,int(math.exp(random.random()*math.log(2*wp))))
            else:       j=max(1,min(2*wp,int(w*random.random()**2)+1 if u<.5 else w+random.randint(0,6)))
            k[j]=k.get(j,0)+random.choice([-1,1])*random.choice([1,1,1,2,3,int(1+K**random.random()/4)])
        k={a:b for a,b in k.items() if b}
        if not k: continue
        k=fix(k,list(k))
        if sum(map(abs,k.values()))<=K and k and min(k)<w: return k
def profile(w,wp,K,i0,sgn):          # extremal profiles |k_j| = floor(|k_i| rho(i)/rho(j)), as many as K allows
    rho=lambda j: j**.5 if j<=w else w**.5*(1+j-w)**-4.0
    out=[]
    for amp in sorted({a for a in (1,2,5,20,K//8) if a>=1}):
        k={i0:amp}; tot=amp
        for j in sorted(range(1,min(wp,w+12)),key=lambda j:abs(j-i0)):
            if j==i0: continue
            c=int(amp*rho(i0)/rho(j))
            c=min(c,(K-tot)//2)
            if c<=0: continue
            k[j]=sgn(j)*c; tot+=c
            if tot>=K-1: break
        k=fix(k,[max(k)+3]) if sum(k.values()) else {a:b for a,b in k.items() if b}
        if k and sum(map(abs,k.values()))<=K and min(k)<w: out.append(k)
    return out
print("case (1): w >= 32K, w' = 4w")
for K in (4,16,64,256,1024):
    w=32*K; wp=4*w; M=[0,0,0]
    for _ in range(4000 if K<=64 else 1200):
        r=case1(rnd1(w,wp,K),w,wp,K); M=[max(x,y) for x,y in zip(M,r)]
    for i0 in (1,2,5,w//2,w-2,w-1,w,w+1,w+2,w+3):
        for sgn in (lambda j:1,lambda j:-1,lambda j:(-1)**j):
            for k in profile(w,wp,K,i0,sgn):
                r=case1(k,w,wp,K); M=[max(x,y) for x,y in zip(M,r)]
    print("  K=%5d  max Sigma_i/|k_i| = %.3f   max Sigma_i'/|k_i| = %.3f   max (1/i+1/i')H/|k_i| = %.3f"%(K,*M))
print("case (2): all modes 1..N active")
for N in (2,3,5,8,20,100,500,2000):
    M=[0,0,0]
    for _ in range(6000 if N<=100 else 1500):
        k={}
        t=random.random()
        if t<.4:
            for _ in range(random.randint(1,min(N,40))): k[random.randint(1,N)]=random.randint(-9,9)
        elif t<.7:
            c=random.randint(1,9)
            for j in range(1,N+1): k[j]=int(c*(N/j)**.5)*random.choice([1,1,1,-1])
        else:
            c=random.randint(1,50); i0=random.randint(1,N)
            for j in range(1,N+1): k[j]=c if j>=i0/100 else -int(c*(i0/j)**.5)
        k={a:b for a,b in k.items() if b}
        if not k: continue
        k=fix(k,list(range(1,N+1)))
        if not k: continue
        r=case2(k,N); M=[max(x,y) for x,y in zip(M,r)]
    print("  N=%5d  max Sigma_i/|k_i| = %.3f   max Sigma_i'/|k_i| = %.3f   max (1/i+1/i')H/|k_i| = %.3f"%(N,*M))
