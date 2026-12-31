# Lemma 28.2: extremal search. q_1 (+), q_2 (-), the other 2k-2 indices in a ball of radius b (k-1 signs each): all integer solutions of (28.6) with |q_1|>=|q_2|>b or =b.
# For given q_3..: alpha = q_1-q_2 = sum_- - sum_+ , T = sum_- qq - sum_+ qq, and q_1 a + a q_1 = T + a a.
import itertools, math, sys
from collections import defaultdict
def run(d,b2,k):
    r=int(math.isqrt(b2)); pts=[p for p in itertools.product(range(-r,r+1),repeat=d) if sum(x*x for x in p)<=b2]
    idx=[(i,j) for i in range(d) for j in range(i,d)]
    tr=defaultdict(list)
    for t in itertools.combinations_with_replacement(pts,k-1):
        key=(tuple(sum(q[i] for q in t) for i in range(d)),tuple(sum(q[i]*q[j] for q in t) for i,j in idx)); tr[key].append(t)
    keys=list(tr); best3=99; best2=99; cnt=0; ex=None; xmax=0
    for (sp,tp) in keys:
        for (sm,tm) in keys:
            a=tuple(x-y for x,y in zip(sm,sp))
            if not any(a): continue
            M=[tm[n]-tp[n]+a[i]*a[j] for n,(i,j) in enumerate(idx)]; D=dict(zip(idx,M))
            i0=next(i for i in range(d) if a[i])
            if D[(i0,i0)]%(2*a[i0]): continue
            q=[None]*d; q[i0]=D[(i0,i0)]//(2*a[i0]); ok=True
            for i in range(d):
                if i==i0: continue
                num=D[(min(i,i0),max(i,i0))]-q[i0]*a[i]
                if num%a[i0]: ok=False; break
                q[i]=num//a[i0]
            if not ok: continue
            if any(q[i]*a[j]+q[j]*a[i]!=D[(i,j)] for i,j in idx): continue
            q2=tuple(x-y for x,y in zip(q,a)); q=tuple(q)
            n1=sum(x*x for x in q); n2=sum(x*x for x in q2)
            if n2<b2 or n1<b2 : continue
            for P in tr[(sp,tp)]:
                for Q in tr[(sm,tm)]:
                    if set(P+(q,))&set(Q+(q2,)): continue
                    b=max(sum(x*x for x in u) for u in P+Q)
                    if min(n1,n2)<b: continue
                    cnt+=1; x=math.sqrt(max(n1,n2)); y=math.sqrt(min(n1,n2))
                    r3=math.sqrt(b)/math.sqrt(x)
                    if r3<best3: best3=r3; ex=((q,)+P,(q2,)+Q)
                    best2=min(best2,y/x); xmax=max(xmax,x)
                    assert y>=x/7 and math.sqrt(b)>=math.sqrt(x)/24
    print('d',d,'k',k,'b^2 <=',b2,'solutions',cnt,'max x',round(xmax,2),'min |q3|/sqrt(x) = %.4f'%best3,'(claim >= %.4f)'%(1/24),'min |q2|/x = %.4f'%best2,ex); sys.stdout.flush()
for a in ((1,100,3),(1,400,3),(2,5,3),(2,13,3),(3,2,3),(1,64,4),(1,144,4),(2,2,4),(2,5,4),(3,1,4),(3,2,4)): run(*a)
