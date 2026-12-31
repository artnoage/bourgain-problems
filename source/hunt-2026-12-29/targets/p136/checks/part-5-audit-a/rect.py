# On rectangular irrational tori G=diag(1,th): sextic resonances satisfy sum n = sum m, S_11=S_22=0, S_12 free. Is sum 1/D still 0?  (exact in Q(th), th transcendental -> rational functions evaluated at two rational values)
from fractions import Fraction as F
import itertools
from collections import defaultdict
B=[(a,b) for a in range(-2,3) for b in range(-2,3)]
D=defaultdict(list)
for t in itertools.combinations_with_replacement(B,3):
    D[(sum(x[0] for x in t),sum(x[1] for x in t),sum(x[0]**2 for x in t),sum(x[1]**2 for x in t))].append(t)
def S12(a,b): return sum(x[0]*x[1] for x in a)-sum(x[0]*x[1] for x in b)
def tot(a,b,th):
    s=F(0)
    for k in range(3):
        for c in range(3):
            i,j=[r for r in range(3) if r!=c]
            d=(a[i][0]-b[k][0])*(a[j][0]-b[k][0])+th*(a[i][1]-b[k][1])*(a[j][1]-b[k][1])
            if d==0: return None
            s+=1/F(d)
    return s
n0=n1=n2=0; ex=None
for v in D.values():
    for a,b in itertools.combinations(v,2):
        if set(a)&set(b): continue
        # generic th: use two values and also exclude rectangles (coefficients both zero)
        r=[tot(a,b,F(p,q)) for p,q in ((1009,997),(5003,2999))]
        if None in r: n2+=1; continue
        if S12(a,b)==0: n0+=1; assert r==[0,0]
        else:
            if r==[0,0]: n1+=1
            else:
                n1+=1
                if ex is None: ex=(a,b,S12(a,b),[float(z) for z in r])
                nz=globals().get('nz',0)+1; globals()['nz']=nz
print('S=0:',n0,'(sum 0 for all)','; S_12 != 0:',n1,'of these with sum != 0:',globals().get('nz',0),'; with a vanishing divisor (rectangles):',n2); print('example',ex)
