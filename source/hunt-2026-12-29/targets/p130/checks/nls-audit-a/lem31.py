# Lemma 3.1(a),(b): numerical test of the norm inequalities with random sparse Hamiltonians (floats)
import random, math
random.seed(3)
N=4
def e(j): return tuple(int(i==j) for i in range(N))
def rnd(nm,dmin,dmax,seedpow):
    F={}
    for _ in range(nm):
        d=random.randint(dmin,dmax); a=[0]*N;b=[0]*N
        for _ in range(d):
            j=random.randrange(N)
            if random.random()<.5:a[j]+=1
            else:b[j]+=1
        F[(tuple(a),tuple(b))]=random.choice([1,-1,1j,-1j])*10**random.uniform(-seedpow,0)
    return F
def norm(F,M,rho):
    best=0
    for k in range(N):
        s=0
        for (a,b),c in F.items():
            d=a[k]+b[k]
            if d:
                Pi=math.prod((i+1)**(a[i]+b[i]) for i in range(N))
                s+=d*abs(c)*rho**(sum(a)+sum(b)-2)*Pi**(-M/2)
        best=max(best,(k+1)**M*s)
    return best
def br(G,F):
    H={}
    for (a,b),c in G.items():
        for (a2,b2),c2 in F.items():
            for j in range(N):
                w=a[j]*b2[j]-b[j]*a2[j]
                if w:
                    k=(tuple(a[i]+a2[i]-(i==j) for i in range(N)),tuple(b[i]+b2[i]-(i==j) for i in range(N)))
                    H[k]=H.get(k,0)-1j*w*c*c2
    return H
worst=0; worstb=0
for t in range(400):
    M=random.choice([0,3,4,7.5]); rho=random.choice([.5,1,2,5]); de=random.choice([.05,.3,1.])
    G=rnd(random.randint(1,12),2,6,2); F=rnd(random.randint(1,12),3,6,2)
    r=norm(br(G,F),M,math.exp(-de)*rho)/(norm(G,M,rho)*norm(F,M,rho)/de)
    worst=max(worst,r)
    if t<60:
        s=de/34/norm(F,M,rho); F={k:c*s for k,c in F.items()}
        T=G;tot=0
        for n in range(1,4):
            T={k:c/n for k,c in br(T,F).items()}; tot+=norm(T,M,math.exp(-de)*rho)
        worstb=max(worstb,tot/(34/de*norm(F,M,rho)*norm(G,M,rho)))
print("max of delta*|{G,F}|/(|G||F|) =",round(worst,3)," (claim: <=6)")
print("max of Lie series / bound of (b) =",round(worstb,3)," (claim: <=1; 3 terms)")
