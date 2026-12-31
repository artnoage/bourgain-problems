# (c) Step 6 of Prop. 4.5: model with point masses in the place of the gaps g_k, k in E_<. 50 digits.
# Tests: residue identity G(w_<(c)) = G_<(c); G = G_< o (inverse of w_<); size of the Thue-Morse sum against both bounds.
# Evidence only. The masses are NOT those of a KdV solution; they only satisfy the bounds used in Step 6.
import mpmath as mp, random, math
mp.mp.dps=50; random.seed(3)
pi=mp.pi; tau=lambda a: -1 if bin(a).count("1")%2 else 1
r,beta=5,64                                   # r_j, beta_j for all j < 4095, there s_j = 129 j
for j in (30,100,1000,4000):
    lam=math.log2(j+1); n0=2*129*j+1; th=1/(4*lam); tn=mp.mpf(n0)*mp.mpf(th); R=pi*tn
    edge=int((1-th)*n0); edge-= (edge%2==0)
    ks=[edge-2*i for i in range(60)]+[2*i+1 for i in range(60)]; ks+= [-k for k in ks]
    m={k: mp.mpf(random.random())/40 for k in ks}      # masses of v/pi: far larger than allowed by (4.21)
    g={k: mp.mpf(random.uniform(-1,1)) for k in ks}    # masses of Gamma/pi, normalised size 1
    q =lambda z: mp.fsum(m[k]/(pi*k-z) for k in ks); dq=lambda z: mp.fsum(m[k]/(pi*k-z)**2 for k in ks)
    G =lambda z: mp.fsum(g[k]/(pi*k-z) for k in ks); w=lambda z: z+q(z); dw=lambda z: 1+dq(z)
    N=420; nodes=[]
    for i in range(N):
        u=mp.expjpi(mp.mpf(2*i)/N); z=pi*n0+mp.mpf('0.7')*R*u
        nodes.append((w(z),G(z)*dw(z)*mp.mpf('0.7')*R*u/N,abs(q(z)),abs(dq(z)),abs(G(z)*dw(z))))
    GG=lambda x: mp.fsum(c/(W-x) for W,c,_,_,_ in nodes)
    assert max(t[2] for t in nodes)<=0.05 and max(t[3] for t in nodes)<=0.5 and tn>=10 and 2*beta<=0.4*tn
    e1=max(abs(GG(w(c))-G(c)) for c in [pi*(n0+2*a)+mp.mpf(random.uniform(-.1,.1)) for a in (0,1,17,40,63)])
    S=mp.mpf(0); Sinv=mp.mpf(0); e2=mp.mpf(0)
    for a in range(beta):
        x=pi*n0+2*pi*a; z=x
        for _ in range(60): z=x-q(z)                   # contraction, |q'| <= 1/2
        A,B=GG(x),G(z); e2=max(e2,abs(A-B)); S+=tau(a)*A; Sinv+=tau(a)*B
    M=max(t[4] for t in nodes); rho=mp.mpf('0.145')*R; rho2=mp.mpf('0.39')*R
    pre=mp.mpf(2)**(r*(r+1)//2)*mp.factorial(r+1)
    supG=max(abs(G(pi*n0+mp.mpf('0.8')*R*mp.expjpi(mp.mpf(2*i)/200))) for i in range(200))
    print("j=%d theta n0=%.1f  identity err %.1e  inverse err %.1e  |sum|=%.2e  |sum by inverse|=%.2e  bound paper %.2e  bound inverse %.2e"%(j,tn,e1,e2,abs(S),abs(Sinv),mp.mpf('0.7')*R*M*pre*(2*pi/rho)**(r+1)/rho,pre*(2*pi/rho2)**(r+1)*supG))
# Lemma 3.2(b) on g(x)=1/(w-x), exp, and a monomial of degree r+1 (equality case up to rounding)
for rr in range(0,7):
    B=2**(rr+1); w0=mp.mpc(3,2)*B; f=lambda x: 1/(w0-x); d=min(abs(w0-x) for x in range(B)); rh=d/2
    s=abs(mp.fsum(tau(a)*f(a) for a in range(B))); b=mp.mpf(2)**(rr*(rr+1)//2)*mp.factorial(rr+1)*(1/rh)**(rr+1)/rh
    s2=abs(sum(tau(a)*a**(rr+1) for a in range(B))); ex=2**(rr*(rr+1)//2)*math.factorial(rr+1)
    print("Lemma 3.2: r=%d  1/(w-x): %.2e <= %.2e ;  sum tau_a a^(r+1) = %d, 2^(r(r+1)/2)(r+1)! = %d ; lower powers vanish: %s"%(rr,s,b,s2,ex,all(sum(tau(a)*a**k for a in range(B))==0 for k in range(rr+1))))
