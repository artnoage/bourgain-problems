"""Audit of Prop. 7.1/Theorem 4, step 2: exact M(m) = max over ALL (E,lambda) in C^2, lambda != 0, of max_g #{w in {+,-}^m : W_w = g},
for m <= KMAX, from the exhaustive list of a5_coinc.py plus all pairwise intersections of coincidence curves; then the
largest atoms for longer m at the worst parameters.  Points are reduced modulo random 31-bit primes with a rational point
(two independent primes; an accidental coincidence mod p can only increase the count)."""
import json, subprocess, random, sys, re
import numpy as np
from flint import nmod_poly, fmpz
KMAX=int(sys.argv[1]); MBIG=int(sys.argv[2])
prs=json.load(open(f'a5_primes_{KMAX}.json'))
curves=sorted({x[1] for x in prs if x[0]==1},key=len); pts={x[1] for x in prs if x[0]==0}
swp=lambda s: s.replace('a','#').replace('b','a').replace('#','b')
print(len(curves),"curves,",len(pts),"isolated orbits")
code='LIB "primdec.lib"; LIB "elim.lib"; option(redSB); ring r=0,(a,b),lp; short=0; ideal J; list L; int i;\n'
cs=curves+[swp(c) for c in curves]; nI=0
for i,c in enumerate(curves):
    for j,d in enumerate(cs):
        if j<=i or d==c: continue
        nI+=1
        code+=f'J=sat_with_exp(ideal({c},{d}),ideal(a-b))[1]; if (dim(std(J))==0) {{ L=minAssGTZ(J); for(i=1;i<=size(L);i++){{ print("PRIME "+string(dim(std(L[i])))+" : "+string(std(L[i]))); }} }}\n'
code+='quit;\n'
out=subprocess.run(["Singular","-q","--no-warn"],input=code,capture_output=True,text=True).stdout
inter=set()
for line in out.splitlines():
    m=re.match(r"PRIME (\d) : (.*)",line)
    if m and m[1]=='0': inter.add(m[2].replace(' ',''))
print(nI,"intersections of curves,",len(inter),"point orbits on them;",len(inter-pts),"not among the isolated ones",flush=True)

def isprime(n):
    if n%2==0: return False
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
rng=random.Random(1)
def rprime():
    while True:
        p=rng.randrange(2**30,2**31)|1
        if isprime(p): return p
def roots(f,p):
    if f.degree()<=0: return []
    return [int(-g[0]) % p if int(g[1])==1 else int(-g[0]*g[1]**-1)%p for g,_ in f.factor()[1] if g.degree()==1]
def ev(s,a,b): return eval(s.replace('^','**'),{'a':a,'b':b})
def point(gens,curve=False,tries=400):
    """an F_p-point of the prime ideal; returns (p,a,b)"""
    gl=gens.split(',')
    for _ in range(tries):
        p=rprime(); X=nmod_poly([0,1],p); one=nmod_poly([1],p)
        if curve:
            if 'b' in gens:
                a0=rng.randrange(p); f=ev(gens,nmod_poly([a0],p),X)
                r=roots(f,p)
                if r: return p,a0,r[0]
            else:
                r=roots(ev(gens,X,one),p)
                if r: return p,r[0],rng.randrange(p)
            continue
        uni=[g for g in gl if 'a' not in g]; oth=[g for g in gl if 'a' in g]
        f=ev(uni[0],one,X); r=roots(f,p)
        for b0 in r:
            h=None
            for g in oth:
                q=ev(g,X,nmod_poly([b0],p)); q=q if isinstance(q,nmod_poly) else nmod_poly([int(q)],p)
                h=q if h is None else h.gcd(q)
            s=roots(h,p)
            if s: return p,s[0],b0
    raise RuntimeError("no point for "+gens)
def maxatoms(p,a,b,mmax,target=None):
    """max multiplicity of a value of W_m, m=1..mmax (all 2^m words)"""
    M=np.array([[1,0,0,1]],dtype=np.int64); res=[]
    for m in range(1,mmax+1):
        # right multiplication by A(x)=[[x,-1],[1,0]]: (p,q)->(p x+q, -p)
        N=[]
        for x in (a,b):
            N.append(np.stack([(M[:,0]*x+M[:,1])%p,(-M[:,0])%p,(M[:,2]*x+M[:,3])%p,(-M[:,2])%p],1))
        M=np.concatenate(N)
        key=M[:,0].astype(np.uint64)*np.uint64(0x9E3779B97F4A7C15)^(M[:,1].astype(np.uint64)*np.uint64(0xC2B2AE3D27D4EB4F))^(M[:,2].astype(np.uint64)*np.uint64(0x165667B19E3779F9))^(M[:,3].astype(np.uint64)*np.uint64(0x27D4EB2F165667C5))
        res.append(int(np.unique(key,return_counts=True)[1].max()))
    return res
best={m:(0,None) for m in range(1,KMAX+1)}; table=[]
items=[('curve',c) for c in curves]+[('point',g) for g in sorted(pts|inter,key=len)]
fails=0
for kind,g in items:
    try: p,a,b=point(g,kind=='curve')
    except RuntimeError: fails+=1; print("no point found:",g[:100]); continue
    if (a-b)%p==0: print("lambda=0?",g); continue
    r=maxatoms(p,a,b,KMAX); table.append((r,kind,g))
    for m in range(1,KMAX+1):
        if r[m-1]>best[m][0]: best[m]=(r[m-1],kind+' '+g)
print("no F_p point:",fails)
print("m, M(m), M(m)/2^m, -(1/m) log(M(m)/2^m), a parameter where it is attained")
for m in range(1,KMAX+1): print(m,best[m][0],best[m][0]/2**m,round(-np.log(best[m][0]/2**m)/m,4),best[m][1])
print("bound of Prop. 7.1: rate >= 2c_0 = 1/194400 =",1/194400)
table.sort(key=lambda t:-t[0][-1])
print("\nlargest atoms for m up to",MBIG,"at the 25 worst parameters (rate between m=MBIG-4 and MBIG):")
for r,kind,g in table[:25]:
    p,a,b=point(g,kind=='curve'); R=maxatoms(p,a,b,MBIG)
    print(f"{kind} {g[:70]:70} m={MBIG}: {R[-1]/2**MBIG:.5f}  rate {np.log(R[-5]/2**(MBIG-4)/(R[-1]/2**MBIG))/4:.4f}",flush=True)
