from findfold import *
mp.mp.dps=50
S=[]
def f(seed):
    p=par(seed); c=2*p['tau']*p['v1']*p['v2']*(p['v1']*p['y'][1]-p['v2']*p['y'][0]); return seed,float(c),p
small=sorted((abs(f(s)[1]),s) for s in range(3000))[:25]
print("smallest |cubic coefficient (3.3)| among the 3000:",[("%.2e"%a,s) for a,s in small[:14]])
def g(seed):
    p=par(seed); C=cf(p); w,lo,hi=alllevels(C); d=sorted(w,key=lambda x:abs(x-1))[:4]; return seed,f(seed)[1],[mp.nstr(abs(x-1),4) for x in d]
if __name__=="__main__":
    # all seeds with order 3: recompute only the candidates with small cubic coefficient, and list the nearest levels
    with Pool(7) as P:
        for r in P.map(g,[s for a,s in small]): print("seed",r[0]," cubic coefficient %.3e"%r[1]," distances of the nearest levels from w = 1:",r[2])
