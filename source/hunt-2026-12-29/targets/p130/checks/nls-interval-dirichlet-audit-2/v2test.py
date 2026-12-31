# (3.10), weight V_2: monomials with two high simple pairs i,j and low rest; V_2(lambda)*|coefficient| must stay bounded
import sys
sys.argv=['x','2','1','6','1','1']
from full import *
fams=[((1,1),'deg 8'),((1,2),'deg 8'),((1,1,2),'deg 10'),((-1,2,2),'deg 10')]
for low,name in fams:
    for S,lab in ((0,'after Step 0'),(NS,'after 2 symbolic sweeps'),(NS+NW,'after 1 sweep in w_1')):
        if name=='deg 8' and S>0: continue
        row=[]
        for i in (10**3,10**5,10**7,10**9):
            best=0
            for j in (i+1,i-1,-i,-i+1,-i-2,i+3,i+17,2*i,i//2,-i//2,int(i**.5),-int(i**.5)+1,int(i**.5)*7):
                if name=='deg 10' and S>0 and j not in (i+1,-i,-i+1,i+17,2*i,int(i**.5)): continue
                l=diag(*low,i,j); V2=max(1,Fr(max(abs(i),abs(j)),max(abs(x) for x in low)))
                best=max(best,float(V2*abs(P(S,INF,l))))
            row.append(best)
        print(name,"low",low,lab,": max V_2*|P(lambda)| for i=1e3,1e5,1e7,1e9:",["%.4g"%x for x in row],flush=True)
