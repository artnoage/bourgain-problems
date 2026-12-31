# Step 2 alone (no symbolic sweeps): weight W^{p'} after p'=0,1,2,3 sweeps in w_1; low letters fixed, pair (h,h') -> infinity
import sys
sys.argv=['x','0','3','6','1','1']
from full import *
from sweeps import lam
lows=[((1,1),(1,1),(1,-1),(2,1),(3,-1),(1,-1)),((1,1),(1,1),(3,1),(2,-1),(2,1),(2,-1)),((1,1),(1,1),(1,-1),(2,1),(3,-1),(2,-1),(2,1),(2,-1))]
for lp in lows:
    for s in range(0,4):
        row=[]
        for h in (10**4,10**6,10**8,10**10,10**12):
            l=lam(lp,h); k=Counter()
            for n,e in l: k[n]-=e
            w=max(abs(n) for n,v in k.items() if v); w4=sorted((max(1,abs(n)) for n,_ in l),reverse=True)[3]
            W=max(1.0,w**.5/(8*len(l)*w4)); row.append((float(abs(P(s,INF,l))),W**s*float(abs(P(s,INF,l)))))
        print("degree",len(lp)+2,"after",s,"sweeps: |P| =",["%.2e"%x for x,_ in row]," W^s|P| =",["%.2e"%y for _,y in row],flush=True)
