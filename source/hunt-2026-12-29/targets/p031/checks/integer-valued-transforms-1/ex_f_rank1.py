# examples in Section 4 of the report, rank-one cosets (r = 1), also along edges and through corners: (3.4), Lemma 4(a), chain of Lemma 5(c), exact arithmetic with w=[n!]
from omega import *
rng=random.Random(77)
def add(x,p,t=1): return [a+O.of(t)*b for a,b in zip(x,p)]
half=Fr(1,2)
cases=[
 ("N^2: *Z(1,0) through the corner (0,0)","quadrant",[O(0),O(0)],[O(1),O(0)]),
 ("N^2: *Z(0,1) through (0,0)","quadrant",[O(0),O(0)],[O(0),O(1)]),
 ("N^2: *Z(1,1) through the corner","quadrant",[O(0),O(0)],[O(1),O(1)]),
 ("N^2: *Z(3,w) through the corner","quadrant",[O(0),O(0)],[O(3),w]),
 ("N^2: (w^2,0)+*Z(1,-1)","quadrant",[w*w,O(0)],[O(1),O(-1)]),
 ("N^2: (0,w^3)+*Z(1,-w)","quadrant",[O(0),w*w*w],[O(1),-1*w]),
 ("triangle: lower edge *Z(1,0)","triangle",[O(0),O(0)],[O(1),O(0)]),
 ("triangle: left edge *Z(0,w)","triangle",[O(0),O(0)],[O(0),w]),
 ("triangle: long edge (0,w^3)+*Z(1,-w)","triangle",[O(0),w*w*w],[O(1),-1*w]),
 ("triangle: (0,0)+*Z(1,1) through the corner","triangle",[O(0),O(0)],[O(1),O(1)]),
 ("thin angle: edge *Z(1,0)","thin_angle",[O(0),O(0)],[O(1),O(0)]),
 ("thin angle: edge *Z(2w+1,2)","thin_angle",[O(0),O(0)],[2*w+1,O(2)]),
 ("thin angle: *Z(2w+2,1) through the corner","thin_angle",[O(0),O(0)],[2*w+2,O(1)]),
 ("open thin angle: (1,0)+*Z(2w+2,1)","thin_angle_open",[O(1),O(0)],[2*w+2,O(1)]),
]
for name,key,x,k in cases:
    D=E[key]; st=dict(points=0,full=0,pairs=0,chain=0)
    P=[]
    for _ in range(3000):
        m=O({e:Fr(rng.randint(-5,5),rng.choice([1,2,3])) for e in range(1,4) if rng.random()<.5})+rng.randint(-9,9)
        if rng.random()<.3: m=O(rng.randint(-4,4))
        y=add(x,k,m)
        if D.inP(y): P.append((m,y))
        if len(P)>=60: break
    st["points"]=len(P)
    for (m,y) in P:
        # v = c w^e * k in Gamma_y with e as large as possible and also e = 0
        vs=[]
        for e in (0,1,2,3):
            c=O({e:1}); v=[c*a for a in k]
            if D.inGamma(y,v): vs.append((c,v))
        if not vs:
            # not full: then y must have a finite distance (in multiples of k) from the boundary on this line, in at least one direction
            assert not D.inGamma(y,k)
            continue
        st["full"]+=1
        for (m1,y1) in rng.sample(P,min(8,len(P))):
            for c,v in vs:
                t=(m1-m).divmono(c)
                T=(t*half).floor(); y2=add(y,v,T)
                assert D.inP(y2) and D.leq(y,y2) and D.leq(y1,y2),(name,y,y1,y2)
                assert D.inGamma(y2,v); st["pairs"]+=1
                h=rnd(3,rng); th=h.divmono(c); p=[(h-c*th.floor())*a for a in k]
                assert D.inGamma(y,p)
                R=O({8:1}); assert R>T and R>-1*T
                for _ in range(4):
                    tau=R*Fr(rng.randint(0,12),12) if rng.random()<.5 else O({e:Fr(rng.randint(0,5)) for e in range(0,8)})
                    if tau>R: continue
                    a=(tau*T).divmono(R).floor(); b=((tau+1)*T).divmono(R).floor()
                    assert (b-a) in (O(-1),O(0),O(1))
                    z=add(y,v,a); assert D.inP(z) and D.leq(y,z) and D.inGamma(z,v); st["chain"]+=1
    print(f"{name:48s}",st)
