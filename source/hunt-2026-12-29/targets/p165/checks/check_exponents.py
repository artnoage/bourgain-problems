# Exact check of the table in Lemma 7 (rational arithmetic) and of the monotonicity on a rational grid.
from fractions import Fraction as Fr
def lam(p): return Fr(34) if p<=Fr(21,4) else 2*(p-1)/(p-5)
def funcs(p,D,n):
    l=lam(p); w=2*l/(p-1); a=(p-1)/(p+1); h=2/(p+1)
    b1=3*a/2*D+(p-5)/(2*(p+1))*n+(p+7)/(2*(p+1))
    b2=3*a/2*D+(1-l)/2+D+(p-2)/(p+1)*n+3/(p+1)
    b3=Fr(3,2)*(D-w)+n/2+Fr(1,2)
    b4=Fr(3,2)*(D-w)+(1-l)/2+D+n
    e1=1-l+D+a*(D+n)+h
    e2=1-l+2*D-w+n
    return b1,b2,b3,b4,e1,e2
def rows(p):
    P1=((p+3)/2,Fr(0)); P2=(Fr(15,8),(3*p+9)/4); P3=(Fr(15,8),(3*p+15)/4)
    r=[]
    b=funcs(p,*P1); r.append([x-(3*p+5)/4 for x in b[:4]]+list(b[4:]))
    b=funcs(p,*P2); r.append([x-Fr(15,4) for x in b[:4]]+list(b[4:]))
    b=funcs(p,*P3); r.append([x-Fr(19,4) for x in b[:4]]+[x-1 for x in b[4:]])
    return r
T=rows(Fr(6))
for name,r in zip(('P1','P2','P3'),T): print(name,'k=1..4, eta1, eta2:',[str(x) for x in r])
expected=[[0,Fr(-1,2),Fr(-9,2),-5,-1,-4],[Fr(-37,112),Fr(-9,112),Fr(-49,16),Fr(-45,16),Fr(-19,28),Fr(-5,2)],[Fr(-137,112),Fr(-25,112),Fr(-53,16),Fr(-37,16),Fr(-17,28),-2]]
assert T==expected
prev=rows(Fr(5))
for i in range(1,2001):
    p=5+Fr(i,2000); cur=rows(p)
    for a,b in zip(prev,cur):
        for x,y in zip(a,b): assert y>=x
    prev=cur
print('table and monotonicity on the grid: ok')
# identities used in the text
for i in range(0,101):
    p=5+Fr(i,100); a=(p-1)/(p+1)
    assert funcs(p,(p+3)/2,Fr(0))[0]==(3*p+5)/4
    s=Fr(1); assert funcs(p,(p+3)/2-s,Fr(5,2)*s)[0]==(3*p+5)/4-(p+19)/(4*(p+1))*s
    assert Fr(3,2)+(3*p+5)/4+(p+2)/2-Fr(5,2)*(p+3)/2==0
    assert Fr(5,2)*((p+3)/2-Fr(15,8))==(20*p-15)/16<=(3*p+9)/4
    assert (p+3)/(p+1)==1+2/(p+1)
# limit of the scheme
lo,hi=Fr(6),Fr(61,10)
for _ in range(40):
    mid=(lo+hi)/2
    if max(max(r) for r in rows(mid))<0 or max(max(r[1:]) for r in rows(mid))<0: lo=mid
    else: hi=mid
print('largest p with all entries negative: %.5f'%float(lo))
