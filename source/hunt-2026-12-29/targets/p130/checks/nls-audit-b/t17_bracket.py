# Own direct bracket estimate (derived independently of Lemmas 4.1-4.3):
#   [[ {G,F} ]]_sigma <= 7 delta^{-1-s} [[G]]_{sigma+delta} [[F]]_{sigma+delta},   0<delta<=1, no dimension enters.
exec(open('t2_norms.py').read().split("bad=0; T=0")[0])
random.seed(99); mp.mp.dps=200
bad=0; mx=mp.mpf(0); cnt=0
for trial in range(400):
    N=random.choice([1,2,3,4])
    kind=random.random()
    if kind<.5: S=rsys(N)
    else:
        M=random.choice([20,100,300]); I=[mp.mpf(random.uniform(.5,1))*mp.mpf(k+1)**(-M) for k in range(N)]
        if random.random()<.4: I=I[::-1]
        S=Sys(N,I,[mp.mpf(k+1) for k in range(N)],[mp.mpf(random.uniform(1,50)) for k in range(N)])
    d=mp.mpf(random.choice([1,.3,.05])); sig=mp.mpf(random.choice([0,.5]))
    F=rs(N,random.choice([1,3,8]),3,20); G=rs(N,random.choice([1,3,8]),3,20)
    a,b=S.ham(F,sig+d),S.ham(G,sig+d)
    if a==0 or b==0: continue
    # unbalanced sizes: make single monomials comparable in the quasi-norm (hardest case for the inequality)
    F={k:v/abs(v)*(1/S.ham({k:mp.mpf(1)},mp.mpf(0)))**10 if S.ham({k:mp.mpf(1)},mp.mpf(0))>0 else v for k,v in F.items()}
    G={k:v/abs(v)*(1/S.ham({k:mp.mpf(1)},mp.mpf(0)))**10 if S.ham({k:mp.mpf(1)},mp.mpf(0))>0 else v for k,v in G.items()}
    a,b=S.ham(F,sig+d),S.ham(G,sig+d)
    B=S.pb(G,F)
    if not B: continue
    r=S.ham(B,sig)/(7*d**(-1-s)*a*b); cnt+=1; mx=max(mx,r)
    if r>1: bad+=1; print("VIOLATION",mp.nstr(r,5))
print("bracket estimate:",cnt,"tests, violations",bad,", max ratio",mp.nstr(mx,5))
