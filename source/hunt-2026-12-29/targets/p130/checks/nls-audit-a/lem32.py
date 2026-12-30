# Lemma 3.2: worst case of D0 = n1^2 -+ ... under n2...nr < n1^{5/4}, r <= n1^{1/4}
# (a) structured worst case for many n1, (b) exhaustive for small n1 with r<=5 (without the condition r<=n1^{1/4})
import math, itertools
def maxsq(P,cap,cnt):          # max of sum of squares of <=cnt integers >=1, each <=cap, with product < P (strict)
    # convexity: take greedily as large as possible; exhaustive small search over the first two
    best=0
    m1=min(cap,math.ceil(P)-1)
    for a in range(m1,max(0,m1-60),-1):
        rest=P/a; s=a*a
        c=cnt-1
        while c>0:
            b=min(cap,max(1,math.ceil(rest)-1)); 
            if b<1: b=1
            s+=b*b; rest=rest/b; c-=1
        best=max(best,s)
    return best
def worst(n1,r):
    B=n1**1.25; w=1e99; arg=None
    # n2=n1 (sign +)
    if B/n1>1:
        v=2*n1*n1-maxsq(B/n1,n1,r-2); 
        if v<w: w=v;arg=n1
    cand=set(range(max(1,n1-200),n1))|{int(x) for x in [n1/2,n1/2-1,n1/2+1,n1**0.625,n1**0.625+1,n1/3,n1/4,n1**0.5]}
    for n2 in cand:
        if n2<1 or n2>=n1: continue
        if B/n2<=1: continue
        v=n1*n1-n2*n2-maxsq(B/n2,n2,r-2)
        if v<w: w=v;arg=n2
    return w,arg
for n1 in [16,81,256,625,1296,4096,20736,65536,65537,10**5,10**6,10**7]:
    r=max(3,int(n1**0.25+1e-9)); w,a=worst(n1,r)
    print(n1,"r<=",r,"min D0/n1 =",round(w/n1,4),"at n2 =",a)
# exhaustive for small n1, r = 3,4,5
bad=0; mn=9
for n1 in range(16,61):
    B=n1**1.25
    for r in (3,4,5):
        def rec(pref,last,prod):
            global bad,mn
            if len(pref)==r-1:
                for eps in itertools.product((1,-1),repeat=r-1):
                    if any(p==n1 and s==-1 for p,s in zip(pref,eps)): continue
                    D=n1*n1+sum(s*p*p for p,s in zip(pref,eps))
                    mn=min(mn,abs(D)/n1)
                    if abs(D)<1.25*n1: bad+=1
                return
            for x in range(1,last+1):
                if prod*x>=B: break
                rec(pref+[x],x,prod*x)
        rec([],n1,1)
print("exhaustive n1=16..60, r=3,4,5: min |D0|/n1 =",round(mn,4)," violations of 5/4:",bad)
