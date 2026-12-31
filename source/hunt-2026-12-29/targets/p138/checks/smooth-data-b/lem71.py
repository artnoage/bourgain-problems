# Lemma 7.1 combinatorics: (1) number of modes with w/2<=<j><w ; (2) existence of i' ; random and adversarial k
import random, math
br=lambda j:max(1,abs(j))
for w in range(2,3000):
    c=sum(1 for j in range(-w,w+1) if w/2<=br(j)<w)
    K=w/32
    assert c>K, (w,c)
print('(1) ok up to w=3000')
random.seed(1)
def claim2(N,k):
    supp=[j for j in range(-N,N+1) if k[j]!=0]
    m=max(abs(k[j])*br(j)**.5 for j in supp)
    ok=True
    for i in supp:
        if abs(abs(k[i])*br(i)**.5-m)<1e-9:
            good=[ip for ip in range(-N,N+1) if ip!=i and br(ip)>=br(i)/100 and (k[i]*k[ip]<=0 or abs(k[ip])<=abs(k[i])/2)]
            if not good: ok=False
            else:
                for ip in good:
                    assert abs(k[i]-k[ip])>=abs(k[i])/2 and abs(k[ip])<=abs(k[i]-k[ip])
    return ok
bad=0;T=0
for N in (1,2,3,5,10,40):
    for t in range(4000):
        mx=random.choice((1,2,5,30))
        k={j:random.randint(-mx,mx) if random.random()<random.choice((0.1,0.5,1)) else 0 for j in range(-N,N+1)}
        s=sum(k.values()); j=random.randint(-N,N); k[j]-=s
        if all(v==0 for v in k.values()): continue
        T+=1
        if not claim2(N,k): bad+=1
print('(2) random tests',T,'bad',bad)
# adversarial: N large: k_j = c for |j|>=N/100, minus large on small modes, constrained by |k_j|<=k_i (i/j)^(1/2)
for N in (150,400,1000,5000,20000):
    # i=N, k_i=1 (scaled); others > 1/2 ; low modes as negative as allowed
    pos=sum(0.5 for j in range(-N,N+1) if br(j)>=N/100 and j!=N)+1
    neg=sum((N/br(j))**.5 for j in range(-N,N+1) if br(j)<N/100)
    print('N',N,'pos sum',round(pos,2),'max neg',round(neg,2),'contradiction margin',round(pos/neg,3))
