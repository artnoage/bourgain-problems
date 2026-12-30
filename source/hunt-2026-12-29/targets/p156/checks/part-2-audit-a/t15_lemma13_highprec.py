# Lemma 13, high precision: v=cos 2pi x + a cos 2pi y.  For a base point z0 (real) and a branch x=zeta(y) of v=e near z0 we compute
# the smallest singular value of the matrix (Y_i^j X_i^k)_{i; j+k<=d}, X_i=zeta(y0+Y_i)-x0, Y_i Chebyshev nodes of [-l,l],
# i.e. min over ||Q||_2=1 (coefficients at z0) of the l^2 mean of Q on the branch.  Lemma 13 says: >= c l^{r_1} with one r_1 for all z0,e, branches.
import random, sys
from mpmath import mp, mpf, mpc, acos, cos, pi, matrix, svd_c, log, nstr, mp as MP
mp.dps=70
random.seed(7)
def branch(a,e,y,sgn,shift,x0):
    w=acos(mpc(e-a*cos(2*pi*y)))/(2*pi)
    # choose the representative +-w+n next to x0
    best=None
    for s in (1,-1):
        for n in (-1,0,1):
            t=s*w+n
            if best is None or abs(t-x0)<abs(best-x0): best=t
    return best
def follow(a,e,y0,x_start,Ys):
    # analytic continuation of the root along real y by Newton from the previous node (Ys sorted)
    out=[];
    return out
def roots_near(a,e,y):
    w=acos(mpc(e-a*cos(2*pi*y)))/(2*pi)
    return [s*w+n for s in (1,-1) for n in (-1,0,1,2)]
def smin(a,e,x0,y0,z,d,l,m=26):
    # z: starting root at y0; continue analytically to the nodes by small steps in y (complex detour not needed for generic points)
    nodes=sorted([l*cos(pi*(2*i+1)/(2*m)) for i in range(m)])
    neg=[t for t in nodes if t<0][::-1]; pos=[t for t in nodes if t>=0]
    vals={}
    for part in (neg,pos):
        cur=z; prev=mpf(0); slope=None
        for t in part:
            pred=cur if slope is None else cur+slope*(t-prev)
            c=min(roots_near(a,e,y0+t),key=lambda r:abs(r-pred))
            if t!=prev: slope=(c-cur)/(t-prev)
            vals[t]=c; prev=t; cur=c
    mons=[(j,k) for j in range(d+1) for k in range(d+1-j)]
    A=matrix(m,len(mons))
    for i,t in enumerate(nodes):
        X=vals[t]-x0
        for q,(j,k) in enumerate(mons): A[i,q]=(t**j)*(X**k)/mp.sqrt(m)
    S=svd_c(A,compute_uv=False)
    return min(S)
def sample(a,kind):
    y0=mpf(random.random()); x0=mpf(random.random())
    if kind=='regular': e=cos(2*pi*x0)+a*cos(2*pi*y0)
    elif kind=='nearcrit':
        x0=mpf(random.choice([0,0.5]))+mpf(random.uniform(-1,1))*mpf(10)**(-random.randint(2,6)); y0=mpf(random.choice([0,0.5]))+mpf(random.uniform(-1,1))*mpf(10)**(-random.randint(2,6)); e=cos(2*pi*x0)+a*cos(2*pi*y0)
    elif kind=='crit':
        x0=mpf(random.choice([0,0.5])); y0=mpf(random.choice([0,0.5])); e=cos(2*pi*x0)+a*cos(2*pi*y0)
    elif kind=='complex':   # level a little outside: complex branch near a real point
        x0=mpf(random.choice([0,0.5])); y0=mpf(random.random()); s=1 if x0==0 else -1
        e=cos(2*pi*x0)+a*cos(2*pi*y0)+s*mpf(10)**(-random.randint(1,8))
    r=min(roots_near(a,e,y0),key=lambda t:abs(t-x0))
    return x0,y0,e,r
L=[mpf('0.02'),mpf('0.005'),mpf('0.00125')]
n=int(sys.argv[1]) if len(sys.argv)>1 else 40
for a in (mpf(1)/2,mpf(9)/10):
    for d in (1,2,3):
        worst=[None]*3; wexp=None
        for kind in ('regular','nearcrit','crit','complex'):
            for _ in range(n if kind!='crit' else 6):
                x0,y0,e,r=sample(a,kind)
                s=[smin(a,e,x0,y0,r,d,l) for l in L]
                for i in range(3):
                    if worst[i] is None or s[i]<worst[i]: worst[i]=s[i]
                ex=log(s[1]/s[2])/log(4)
                if wexp is None or ex>wexp[0]: wexp=(ex,kind,nstr(x0,5),nstr(y0,5),nstr(e,6))
        print("a=",nstr(a,3),"d=",d,"generic order",d*(d+3)//2,"inf for l=0.02,0.005,0.00125:",[nstr(w,3) for w in worst],
              "exponents of the inf",[nstr(log(worst[i]/worst[i+1])/log(4),4) for i in range(2)],"largest local exponent",nstr(wexp[0],4),wexp[1:],flush=True)
print("done")
