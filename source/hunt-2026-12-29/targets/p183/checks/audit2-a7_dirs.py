"""Audit of Prop. 7.1 (cosets of amenable subgroups) and Theorem 5 at the worst parameters found by a6_atoms.py.
(i) E=lambda=1/2 (letters generate SL_2(Z) mod sign: Z/2*Z/3): largest atom of W_m and of W_m x for m<=44, exact integers, x in P^1(Q);
(ii) fixed points of hyperbolic elements; (iii) other special parameters; everything modulo two 31-bit primes for non-rational data."""
import numpy as np, random
def step(M,w,letters,p,cols):
    N=[];W=[]
    for (a11,a12,a21,a22) in letters:
        if cols==1:   # column vectors x -> A x, projectively normalised later; here product order A_{v_m}...A_{v_1}x (same law)
            N.append(np.stack([(a11*M[:,0]+a12*M[:,1])%p,(a21*M[:,0]+a22*M[:,1])%p],1)); W.append(w)
        else:
            N.append(np.stack([(M[:,0]*a11+M[:,1]*a21)%p,(M[:,0]*a12+M[:,1]*a22)%p,(M[:,2]*a11+M[:,3]*a21)%p,(M[:,2]*a12+M[:,3]*a22)%p],1)); W.append(w)
    return np.concatenate(N),np.concatenate(W)
def inv_mod(x,p):
    # vectorised Fermat inverse
    r=np.ones_like(x); e=p-2; b=x.copy()
    while e:
        if e&1: r=r*b%p
        b=b*b%p; e>>=1
    return r
def merge(M,w):
    key=M[:,0].astype(np.uint64)
    for c in range(1,M.shape[1]): key=key*np.uint64(6364136223846793005)+M[:,c].astype(np.uint64)*np.uint64(1442695040888963407)+np.uint64(c)
    k,idx,inv=np.unique(key,return_index=True,return_inverse=True)
    return M[idx],np.bincount(inv,weights=w)
def projnorm(M,p):
    z=M[:,1]==0
    i=inv_mod(np.where(z,1,M[:,1]),p)
    return np.stack([np.where(z,1,M[:,0]*i%p),np.where(z,0,1)],1)
def matrices(a,b,p): return [(a%p,p-1,1,0),(b%p,p-1,1,0)]
def run_elem(a,b,p,mmax,cap=6_000_000):
    M=np.array([[1,0,0,1]],dtype=np.int64); w=np.array([1.0]); out=[]
    for m in range(1,mmax+1):
        M,w=step(M,w/2,matrices(a,b,p),p,2); M,w=merge(M,w); out.append(w.max())
        if len(w)>cap: break
    return out
def run_dir(a,b,p,x,mmax,cap=6_000_000):
    M=np.array([x],dtype=np.int64)%p; w=np.array([1.0]); out=[]
    for m in range(1,mmax+1):
        M,w=step(M,w/2,matrices(a,b,p),p,1); M=projnorm(M,p); M,w=merge(M,w); out.append(w.max())
        if len(w)>cap: break
    return out
def isprime(n):
    if n<2 or n%2==0: return n==2
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17):
        if a%n==0: continue
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
rng=random.Random(5)
def prime_with_sqrt(ds):
    while True:
        p=rng.randrange(2**30,2**31)|3
        if p%4==3 and isprime(p) and all(pow(d%p,(p-1)//2,p) in (0,1) for d in ds): return p
sq=lambda d,p: pow(d%p,(p+1)//4,p)
fmt=lambda o: "  ".join(f"m={m}:{o[m-1]:.3g}(rate {-np.log(o[m-1]/o[m-5])/4:.4f})" for m in range(8,len(o)+1,6))
p=prime_with_sqrt([5,2,3])
print("E=lambda=1/2, a=0,b=1. atoms of W_m:"); print("  ",fmt(run_elem(0,1,p,44)),flush=True)
for nm,x in (("infinity",(1,0)),("0",(0,1)),("1",(1,1)),("2",(2,1)),("1/2",(1,2)),("golden",((1+sq(5,p))*pow(2,-1,p)%p,1)),("sqrt2",(sq(2,p),1)),("1+sqrt2",(1+sq(2,p),1)),("random",(rng.randrange(p),1))):
    print(f"  directions, x={nm}:",fmt(run_dir(0,1,p,x,44)),flush=True)
print("other parameters")
for nm,(a,b,ds) in {"a=0,b=sqrt2":(0,'2',[2]),"a=1,b=2":(1,2,[]),"a=0,b=2 (E=lambda=1)":(0,2,[]),"a=-1,b=1 (E=0,lambda=1)":(-1,1,[]),"a=0,b=i":(0,'-1',[-1]),"a=0,b generic":(0,'r',[])}.items():
    while True:
        q=prime_with_sqrt([d for d in ds if d>0])
        if ds==[-1]:
            while True:
                q=rng.randrange(2**30,2**31)|1
                if q%4==1 and isprime(q): break
            g=next(t for t in range(2,50) if pow(t,(q-1)//2,q)==q-1); bb=pow(g,(q-1)//4,q)
        elif b=='2': bb=sq(2,q)
        elif b=='r': bb=rng.randrange(q)
        else: bb=b
        break
    print(nm,"\n   atoms W_m:",fmt(run_elem(a,bb,q,30)))
    for xn,x in (("infinity",(1,0)),("0",(0,1)),("1",(1,1))): print(f"   directions x={xn}:",fmt(run_dir(a,bb,q,x,30)),flush=True)
