# Brute-force check of 5.2 in exact integer arithmetic: for all D=2,3,4, several m, ell, and random/extremal centres with |x_i|<=R/2, R=ceil(50 ell m^{1/D})
import itertools, random, math
def ceil_root(m,D):
    r=1
    while r**D<m: r+=1
    return r
bad=0; cnt=0; worst_center=0; worst_box=0
for D in (2,3,4):
    for m in list(range(2,30))+[50,81,100,250]:
        if D==4 and m>60: continue
        mm=ceil_root(m,D)
        for ell in (1,2,7):
            # smallest integer R with R^D >= (50 ell)^D m   <=> R>=50 ell m^{1/D}
            R=int(50*ell*m**(1/D))-2
            while R**D<(50*ell)**D*m: R+=1
            for trial in range(12):
                q=random.randint(1,min(m,6)); h=R//2
                if trial==0: xs=[tuple([h]*D)]                       # corner of the half box
                elif trial==1: xs=[tuple([h]*D),tuple([-h]*D)]       # spread over opposite corners
                elif trial==2: xs=[tuple([h]+[-h]*(D-1)),tuple([h]+[h]*(D-1)),tuple([-h]*D)]
                elif trial==3: xs=[tuple([0]*D)]*q                   # all centres equal
                else: xs=[tuple(random.randint(-h,h) for _ in range(D)) for _ in range(q)]
                xst=max(xs,key=lambda x:x[0])
                grid=[tuple([xst[0]+6*ell+12*ell*j[0]]+[xst[a]+12*ell*j[a] for a in range(1,D)]) for j in itertools.product(range(mm),repeat=D)]
                Z=grid[:m] if trial%2 else random.sample(grid,m)
                assert len(set(Z))==m
                dist=lambda a,b:max(abs(s-t) for s,t in zip(a,b))
                ok=all(dist(z,(0,)*D)+3*ell+1<=R for z in Z)                                   # Z in Lambda^0
                ok&=all(dist(z,x)>=6*ell for z in Z for x in xs)                               # S in I_Z
                dm=max(dist(z,xst) for z in Z); ok&=dm**D<=(18*ell)**D*m                       # |z-x_*|<=18 l m^{1/D}
                if m<=60: ok&=all(dist(a,b)>=12*ell for a,b in itertools.combinations(Z,2))
                worst_center=max(worst_center,dm/(ell*m**(1/D))); worst_box=max(worst_box,(max(dist(z,(0,)*D) for z in Z)+3*ell+1)/R)
                cnt+=1; bad+=not ok
print('configurations',cnt,'violations',bad,' max |z-x_*|/(l m^{1/D}) = %.3f (<=18), max (|z|+3l+1)/R = %.3f (<=1)'%(worst_center,worst_box))
