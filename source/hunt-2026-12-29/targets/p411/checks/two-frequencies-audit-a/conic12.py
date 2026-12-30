# find the conics with the most points for L=4 among the conics symmetric about (1/2,1/2): A X^2 + C Y^2 + F = 0, X={k1 w1}-1/2, Y={k2 w2}-1/2
from mpmath import mp, mpf, sqrt, floor
import itertools
mp.dps=50
def run(L,w1,w2,show=False):
    X={}; Y={}
    for k in range(0,L+1):
        a=k*w1; a-=floor(a); X[k]=(a-mpf(1)/2)**2
        b=k*w2; b-=floor(b); Y[k]=(b-mpf(1)/2)**2
    orb=[(i,j) for i in range(L+1) for j in range(L+1)]
    best=(0,None)
    for p,q in itertools.combinations(orb,2):
        # line through (X_p,Y_p),(X_q,Y_q) in the (X^2,Y^2)-plane, not axis-parallel, F != 0
        dx=X[q[0]]-X[p[0]]; dy=Y[q[1]]-Y[p[1]]
        if abs(dx)<mpf(10)**-30 or abs(dy)<mpf(10)**-30: continue
        F=X[p[0]]*dy-Y[p[1]]*dx
        if abs(F)<mpf(10)**-30: continue
        pts=[o for o in orb if abs((X[o[0]]-X[p[0]])*dy-(Y[o[1]]-Y[p[1]])*dx)<mpf(10)**-35]
        cnt=sum((1 if o[0]==0 else 2)*(1 if o[1]==0 else 2) for o in pts)
        if cnt>best[0]: best=(cnt,pts)
    return best
w1=sqrt(mpf(2))-1; w2=sqrt(mpf(3))-1
for L in range(2,9):
    print(L,run(L,w1,w2))
