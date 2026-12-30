# randomized test of class II in Lemma 9 (logs), of (W1)-(W3), and of the contraction inequality (1.5)
import math, random
random.seed(5)
p=.4; al=1.05
def test(L=6.0,M=60.0,H0=30.0,trials=20000):
    H=lambda n: 0.0 if n<0 else H0*al**n
    lN=lambda n: H(n-1)*math.log(2)/(p*L)         # log N_n
    def lrho(n,j):
        x=-M/2*math.log(j)
        if n is None: return x
        return x+max(0.0,L*(math.log(j)-lN(n)))
    worst=-1e9; cnt=0
    for _ in range(trials):
        n=random.choice([0,1,2,5,10,20,40])
        d=random.choice([4,6,8,10])
        dp=d+random.randint(0,4)
        # labels
        Nst=4*math.sqrt(dp)*math.exp(lN(n+1))
        top=Nst*math.exp(random.random()*4)
        nu3=max(Nst,top*random.random()); nu2=nu3*(1+random.random()*3); nu1=nu2*(1+random.random()*(2*math.sqrt(dp)-1))
        rest=[random.random()*nu3+1 for _ in range(d-3)]
        m=[nu1,nu2,nu3]+rest
        for i in range(d):
            xi=m[i]; B=m[:i]+m[i+1:]
            def W(n0):
                best=-1e9
                for t in (0,3):
                    for k in list(range(n0,n0+80))+[None]:
                        s=sum(lrho(k,b)+t*math.log(b) for b in B)-lrho(k,xi)-t*math.log(xi)
                        best=max(best,s)
                return best
            if cnt<4000:
                lth=-(H(n)-H(n-1))*math.log(2)/p
                worst=max(worst,W(n+1)-W(n)-lth); cnt+=1
    print('class II: max of log W_{n+1}-log W_n-log theta =',round(worst,6),'(must be <=0)')
test()
# contraction inequality for tuple arrays
def contr():
    J=3; Z=[(j,s) for j in range(1,J+1) for s in (1,-1)]
    g={j:random.random()**2*0.9+1e-3 for j in range(1,J+1)}
    fam=[ {j:random.random()+1e-2 for j in g} for _ in range(3)]+[g]
    def W(B,x): 
        r=0
        for f in fam:
            v=1/f[x[0]]
            for b in B: v*=f[b[0]]
            r=max(r,v)
        return r
    import itertools
    def rnd(d): return {t:random.random()**6 for t in itertools.product(Z,repeat=d)}
    def N(k,d):
        best=0
        for i in range(d):
            R={}
            for t,v in k.items():
                B=t[:i]+t[i+1:]; R[t[i]]=R.get(t[i],0)+W(B,t[i])*v
            best=max(best,max(R.values()))
            for ip in range(d):
                if ip==i: continue
                S={}
                for t,v in k.items():
                    o=tuple(t[q] for q in range(d) if q not in (i,ip))
                    S.setdefault(o,{}); S[o][t[i]]=S[o].get(t[i],0)+v
                tot=0
                for o,dd in S.items():
                    w=1
                    for b in o: w*=g[b[0]]
                    tot+=w*max(dd.values())
                best=max(best,tot)
        return best
    d1,d2=3,3
    a=rnd(d1); b=rnd(d2); e=random.randrange(d1); f=random.randrange(d2)
    c={}
    from collections import defaultdict
    byf=defaultdict(list)
    for t,v in b.items(): byf[t[f]].append((t[:f]+t[f+1:],v))
    for t,v in a.items():
        z=(t[e][0],-t[e][1]); r=t[:e]+t[e+1:]
        for q,u in byf[z]:
            c[r+q]=c.get(r+q,0)+v*u
    return N(c,d1+d2-2)/(N(a,d1)*N(b,d2))
print('contraction ratio, max over trials:',max(contr() for _ in range(25)))
