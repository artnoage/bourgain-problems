# Exact tests for Section 3.4, Lemma 3.5, the set P and (3.9), the membership statement in the proof of Lemma 3.7(a),(b).
import itertools, random, cmath, math
from collections import Counter
def br(n): return max(1,abs(n))
def ks(L):                                   # (sum k_n, sum n k_n, D); letters (n,s), k_n = #(n,-)-#(n,+)
    return (-sum(s for n,s in L),-sum(s*n for n,s in L),-sum(s*n*n for n,s in L))
def pair(lp,h):
    c,p,_=ks(lp)
    if c==0: return [(h,1),(h-p,-1)]
    if c==2: return [(h,1),(p-h,1)]
    if c==-2: return [(h,-1),(-p-h,-1)]
    return None
def D35(lp,h):
    c,p,D=ks(lp)
    return {0:-2*p*h+p*p+D, 2:-2*h*h+2*p*h-p*p+D, -2:2*h*h+2*p*h+p*p+D}[c]
def diag(lp):
    c,p,_=ks(lp); return c==0 and p==0
def q_of(lp): return (len(lp)+2)*max(br(n) for n,s in lp)
G=2**10
def inP_all(L):                              # all decompositions of L which satisfy the definition of the set P
    out=[]
    for a,b in itertools.combinations(range(len(L)),2):
        lp=[L[i] for i in range(len(L)) if i not in (a,b)]
        q=q_of(lp)
        if diag(lp): continue
        if min(abs(L[a][0]),abs(L[b][0]))>=G*q*q: out.append((tuple(sorted(lp)),tuple(sorted([L[a],L[b]]))))
    return set(out)
# 1. completeness of (3.4) and formula (3.5), all monomials of degree 4 and 6 with small modes
cnt=0
for r,N in ((4,6),(6,3)):
    for P in itertools.combinations_with_replacement(range(-N,N+1),r//2):
        for M in itertools.combinations_with_replacement(range(-N,N+1),r//2):
            if sum(P)!=sum(M): continue
            L=[(n,1) for n in P]+[(n,-1) for n in M]
            for a,b in itertools.permutations(range(r),2):
                h,s=L[a]
                if h==0: continue
                lp=[L[i] for i in range(r) if i not in (a,b)]; c,p,Dp=ks(lp)
                assert c in (0,2,-2)
                if c==0 and s==-1: h=h+p       # as said in the text after (3.4)
                if h==0: continue
                assert sorted(pair(lp,h))==sorted([L[a],L[b]]); assert ks(L)[2]==D35(lp,h); cnt+=1
                v=max(br(n) for n,_ in lp); assert abs(p)<=(r-2)*v and abs(Dp)<=(r-2)*v*v
                if L[a][1]==-L[b][1] and L[a][0]==-L[b][0]: assert 2*abs(L[a][0])<=(r-2)*v   # mirrored pair
print('pairs: ',cnt,'decompositions, (3.4), (3.5) and the momentum of mirrored pairs right')
# 2. Lemma 3.5
rng=random.Random(3); worst={0:0,2:0,-2:0}; n=0
def randlp(r,v):
    while True:
        lp=[(rng.randint(-v,v),rng.choice((1,-1))) for _ in range(r-2)]
        if ks(lp)[0] in (0,2,-2): return lp
cases=[]
for r,N in ((4,8),(6,2)):
    for L in itertools.combinations_with_replacement([(m,s) for m in range(-N,N+1) for s in (1,-1)],r-2):
        if ks(L)[0] in (0,2,-2): cases.append(list(L))
for _ in range(60000): cases.append(randlp(rng.choice((4,6,8,10,14,20)),rng.choice((1,2,3,5,10,40,1000))))
wc=0
for lp in cases:
    if diag(lp): continue
    q=q_of(lp); c=ks(lp)[0]
    for h in [2*q*q+i for i in range(4)]+[2*q*q*rng.randint(1,50)+rng.randint(0,q) for _ in range(3)]:
        for hh in (h,-h):
            D=D35(lp,hh); assert D!=0 and D==ks(lp+pair(lp,hh))[2]
            worst[c]=max(worst[c],abs(hh)/abs(D)); n+=1
    # complex disc: |e|<=1 on |zeta|=1/(2q^2), e = D^{-1}/zeta (maximum principle: enough on the circle)
    c,p,Dp=ks(lp)
    for t in range(24):
        z=cmath.exp(2j*math.pi*t/24)/(2*q*q)
        f=(-2*p/z+p*p+Dp) if c==0 else ((-2/z**2+2*p/z-p*p+Dp) if c==2 else (2/z**2+2*p/z+p*p+Dp))
        wc=max(wc,abs(1/(f*z)))
print('Lemma 3.5: ',n,'values of D; max |h/D| =',worst,' max |e| on the circle (24 points each) =',wc)
# 3. the set P: uniqueness of the decomposition, P subset R, (3.9)
np=0; mult=0; mr=9e9; mw=9e9
for _ in range(200000):
    r=rng.choice((4,6,8,10)); v=rng.choice((1,1,2,3,7,30)); lp=randlp(r,v); q=q_of(lp)
    h=int(G*q*q*(0.5+2.5*rng.random()))*rng.choice((1,-1)); L=lp+pair(lp,h)
    dec=inP_all(L)
    big=min(abs(x[0]) for x in pair(lp,h))
    if abs(h)>=4*G*q*q or big>=G*q*q:
        if not diag(lp): assert (tuple(sorted(lp)),tuple(sorted(pair(lp,h)))) in dec
        else: assert not dec
    if dec:
        assert len(dec)==1; np+=1
        k=Counter()
        for m,s in L: k[m]-=s
        w1=max(br(m) for m in k if k[m]); D=abs(ks(L)[2]); (l0,_),=dec; q0=q_of(l0)
        w4=sorted((br(m) for m,s in L),reverse=True)[3]
        assert (32*r*w4)**2<=w1 and w1>=G*q0*q0 and 2*D>=w1 and 2*D>=G*q0*q0
        mr=min(mr,D/w1)
print('set P: ',np,'elements, decomposition unique, P in R (with 32 in place of 8), (3.9) right; min |D|/w_1 =',mr)
