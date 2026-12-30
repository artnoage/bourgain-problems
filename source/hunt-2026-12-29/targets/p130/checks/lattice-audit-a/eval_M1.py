import re,sys
f=sys.argv[1]
rng=[(0,3),(3,10),(10,30),(30,100)]; cnt=[0]*4; ns=0; zero=0
for l in open(f):
    ns+=1
    ps=re.findall(r'L (-?\d+)',l)
    if not ps: zero+=1
    for p in ps:
        j=max(abs(int(p)),abs(int(p)+1))
        for i,(a,b) in enumerate(rng):
            if a<j<=b: cnt[i]+=1
print(f,'samples',ns,'without locked pair',zero,'total locked',sum(cnt))
for (a,b),c in zip(rng,cnt):
    pred=sum(2*(1e-3/j)**.5 for j in range(a+1,b+1))
    print(a,b,'count',c,'mean %.3f'%(c/ns),'pred %.3f'%pred,'ratio %.2f'%(c/ns/pred))
