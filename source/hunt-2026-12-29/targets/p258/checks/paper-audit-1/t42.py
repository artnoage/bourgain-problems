# Mechanism of Proposition 4.2 for large m: barrier x+K, ..., x+K^m behind a random prefix; k has thousands of random bits, phases g_i k mod 2 pi exact
import random, math, cmath, sys
random.seed(11)
def Phi(v,n=2000):
    s=0
    for j in range(n):
        t=2*math.pi*(j+.5)/n; s+=1/math.hypot(math.cos(t)-v*math.sin(t),math.sin(t))
    return s/n
def run(K,m,k1,k2,c0,C0,x,samples):
    B=int(m*math.log2(K))+200
    pre=[random.choice([-1,1])*random.uniform(c0,C0)*random.choice([0,1]) for _ in range(x)]
    V=[random.choice([-1,1])*random.uniform(c0,C0) for _ in range(m)]
    g=[K]+[K**i-K**(i-1) for i in range(2,m+1)]
    sig=min(math.sin(k1),math.sin(k2+0.5*min(1,math.pi-k2))); vs=C0/sig
    q0=max(Phi(c0+(vs-c0)*j/50) for j in range(51)); q=(1+q0)/2; c=math.log(1/q)/6
    lo=1e9; bad=0; dips=0; mean=0; hist=[]
    for _ in range(samples):
        a=int(k1/(2*math.pi)*2**60)<<(B-60); b=int(k2/(2*math.pi)*2**60)<<(B-60)
        X=random.randrange(a,b); mask=(1<<B)-1
        k=2*math.pi*(X>>(B-60))/2**60; sk=math.sin(k); E=2*math.cos(k)
        p0,p1=0.0,1.0; lg=0.0
        for v in pre:
            p0,p1=p1,(E-v)*p1-p0
            h=math.hypot(p0,p1); p0/=h; p1/=h
        w=p1-cmath.exp(-1j*k)*p0; w/=abs(w)
        L=0.0; mn=0.0
        for i in range(m):
            ph=2*math.pi*(((g[i]*X)&mask)>>(B-60))/2**60
            z=cmath.exp(1j*ph)*w; z=z-V[i]/sk*z.imag
            r=abs(z); L+=math.log(r); w=z/r; mn=min(mn,L)
        hist.append(L/m); mean+=L/m
        if L<c*m: bad+=1
        if mn<=math.log(q)*m/8: dips+=1
    hist.sort()
    print(f"K={K} m={m} |V| in [{c0},{C0}] q={q:.4f} c={c:.5f}: mean log growth/m={mean/samples:.4f}, smallest={hist[0]:.4f}, fraction with growth<e^(cm): {bad/samples:.5f}, e^(-cm)={math.exp(-c*m):.4f}, fraction with a dip below q^(m/8): {dips/samples:.5f}")
run(50,100,0.6,2.4,1,1,300,4000)
run(50,400,0.6,2.4,1,1,300,3000)
run(50,60,0.6,2.4,3,5,300,4000)
run(4,300,0.6,2.4,1,1,300,3000)
run(50,400,0.6,2.4,0.5,0.5,300,3000)
