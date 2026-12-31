# Lemma 14.3: worst case of L(log n)-L(log c) - (M0/4) sum log<o_i>  for r-2 letters o_i, |o_i|<=|c|, |n|<=|c|+sum|o_i|
import math
def check(M0,C,al,rmax=8):
    L=lambda t: C*((1+t)**(1+al)-1)/(1+al)
    worst=-1e99
    for lc in [x*0.25 for x in range(0,400)]:
        c=math.exp(lc)
        for m in range(1,rmax-1):
            for frac in [x/20 for x in range(0,21)]:
                o=c**frac
                n=c+m*o
                val=0.5*(L(math.log(n))-L(math.log(c))) - (M0/8)*m*math.log(o)
                val/= (m+2)
                if val>worst: worst=val; arg=(lc,m,frac)
    return worst,arg
for al in [0.0,0.5,0.9,1.0]:
    for M0,C in [(10,10),(10,40)]:
        print(al,M0,C,check(M0,C,al))
