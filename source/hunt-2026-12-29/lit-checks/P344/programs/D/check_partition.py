"""Test of the logic behind the partition inequality (37) of Section 4, in d=2 (floating point; evidence only).
 Cells: vertical strips cut into rectangles (some unbounded).  This is NOT Matousek's partition; its crossing number can be
 larger than C sqrt R.  What is tested is the step that does not depend on the crossing number:
   if dist(v,Gamma) > ell + dist(v,H), then the open cell that contains the moved copy v' of v (|v-v'|<=ell/4) is crossed by H,
   so  mu{v : dist(v,Gamma) > ell + dist(v,H)} <= mass of the crossed cells.
 Gamma = lines that contain the sides of the cells.  Measures: uniform, a curve, a Cantor set, points near a line, atoms.
 H: random lines, lines through two points of the measure, lines almost parallel to the sides."""
import random, math
random.seed(7); INF=float('inf')
def measures(n):
    yield 'uniform',[(random.random(),random.random()) for _ in range(n)]
    yield 'parabola',[(t,t*t) for t in (random.random() for _ in range(n))]
    cantor=lambda: sum(random.choice((0,2))*3.0**-k for k in range(1,12))
    yield 'cantor',[(cantor(),cantor()) for _ in range(n)]
    yield 'near a line',[(t,0.3*t+1e-4*random.gauss(0,1)) for t in (random.random() for _ in range(n))]
    at=[(random.random(),random.random()) for _ in range(5)]
    yield 'atoms+cloud',[random.choice(at) if random.random()<.7 else (random.random(),random.random()) for _ in range(n)]
def partition(P,m,ell):
    Q=[(x+ell/4*(2*random.random()-1)*.7,y+ell/4*(2*random.random()-1)*.7) for x,y in P]
    idx=sorted(range(len(Q)),key=lambda i:Q[i]); n=len(Q); lines=[]; cells=[]; own=[0]*n
    xs=[-INF]+[(Q[idx[a*n//m-1]][0]+Q[idx[a*n//m]][0])/2 for a in range(1,m)]+[INF]
    for a in range(m):
        if a: lines.append((1.0,0.0,xs[a]))
        S=sorted(idx[a*n//m:(a+1)*n//m],key=lambda i:Q[i][1]); k=len(S)
        ys=[-INF]+[(Q[S[b*k//m-1]][1]+Q[S[b*k//m]][1])/2 for b in range(1,m)]+[INF]
        for b in range(m):
            if b: lines.append((0.0,1.0,ys[b]))
            for i in S[b*k//m:(b+1)*k//m]: own[i]=len(cells)
            cells.append((xs[a],xs[a+1],ys[b],ys[b+1]))
    return lines,cells,own
def crossed(c,nx,ny,t):
    x0,x1,y0,y1=c; M=1e9
    v=[nx*max(min(X,M),-M)+ny*max(min(Y,M),-M)-t for X in (x0,x1) for Y in (y0,y1)]
    return min(v)<0<max(v)
bad=0
for name,P in measures(3000):
    row=[]
    for m in (4,8,16):
        ell=1e-3; G,C,own=partition(P,m,ell)
        dG=[min(abs(a*x+b*y-c) for a,b,c in G) for x,y in P]; w=wc=0
        for t in range(300):
            if t%3==0: (x1,y1),(x2,y2)=random.sample(P,2); nx,ny=y1-y2,x2-x1
            elif t%3==1: x1,y1=random.random(),random.random(); th=random.random()*math.pi; nx,ny=math.cos(th),math.sin(th)
            else: x1,y1=random.choice(P); th=random.choice((0,math.pi/2))+random.gauss(0,1e-3); nx,ny=math.cos(th),math.sin(th)
            nn=math.hypot(nx,ny)
            if nn<1e-12: continue
            nx/=nn; ny/=nn; c=nx*x1+ny*y1; cr=[crossed(z,nx,ny,c) for z in C]
            s=[i for i,(x,y) in enumerate(P) if dG[i]>ell+abs(nx*x+ny*y-c)]
            bad+=sum(1 for i in s if not cr[own[i]])
            w=max(w,len(s)/len(P)); wc=max(wc,sum(cr[o] for o in own)/len(P))
        row.append('cells=%3d: set %.3f, crossed %.3f'%(m*m,w,wc))
    print('%-12s'%name,' | '.join(row))
print('points in the set whose cell is not crossed:',bad); assert bad==0
