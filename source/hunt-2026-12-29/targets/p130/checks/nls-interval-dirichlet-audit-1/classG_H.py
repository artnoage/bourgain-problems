# Exact test of Lemmas 3.6 and 3.7 on randomly built functions of the class G (rational arithmetic).
# A function F is given by a deterministic pseudo-random rule: if the two largest letters of lambda dominate (both >= q(lambda')^2),
# F~(lambda) = sum_{k>=mu(lambda')} c_k(lambda') h^{-k} + rho (q^2/|h|)^6 with |c_k| <= q^{2k}, |rho| <= 1, and a random number in [-1,1] otherwise.
# For pairs of equal charge, where h and p'-h describe the same pair, the powers of 1/(h(p'-h)) are used.
import sys, random, hashlib, itertools
from fractions import Fraction as Fr
from functools import lru_cache
def br(n): return max(1,abs(n))
def ks(L): return (-sum(s for n,s in L),-sum(s*n for n,s in L),-sum(s*n*n for n,s in L))
def rnd(tag,*key):                            # rational number in [-1,1], depends only on tag and key
    h=hashlib.blake2b(repr((tag,)+key).encode(),digest_size=6).digest(); return Fr(int.from_bytes(h[:4],'big')%2001-1000,1000)
def split(L):
    M=sorted(L,key=lambda x:(-br(x[0]),x[0],x[1])); return M[:2],tuple(sorted(M[2:]))
def Dv(L): return ks(L)[2]
GAMMA=2**10
def inP(L):
    a,lp=split(L); q=len(L)*max(br(n) for n,_ in lp); c,p,_=ks(lp)
    if min(abs(a[0][0]),abs(a[1][0]))<GAMMA*q*q or (c==0 and p==0): return 0
    return q
class Fun:
    def __init__(s,name,mu,degs): s.name=name; s.mu=mu; s.degs=degs
    def __call__(s,L):
        L=tuple(sorted(L)); r=len(L)
        if r not in s.degs: return Fr(0)
        return s.val(L)
    @lru_cache(maxsize=None)
    def val(s,L):
        r=len(L); (a,b),lp=split(L); q=r*max(br(n) for n,_ in lp); c,p,_=ks(lp)
        if min(abs(a[0]),abs(b[0]))<q*q: return rnd(s.name,'low',L)
        rho=rnd(s.name,'rho',L)
        if c==0:
            h=a[0] if a[1]==1 else b[0]; mu=0 if p==0 else s.mu; z=Fr(1,h)
            return sum(rnd(s.name,'c',k,lp)*q**(2*k)*z**k for k in range(mu,6))+rho*Fr(q*q,abs(h))**6
        w=Fr(q**4,a[0]*b[0]); mu=(s.mu+1)//2
        return sum(rnd(s.name,'d',k,lp)*w**k for k in range(mu,4))/8+rho*Fr(q*q,max(abs(a[0]),abs(b[0])))**6
class Div:                                    # F' = sum over S of F/D (the factor -i is omitted)
    def __init__(s,F,qset,div=True): s.F=F; s.degs=F.degs; s.qset=qset; s.div=div; s.name=F.name+"'"
    def __call__(s,L):
        L=tuple(sorted(L)); q=inP(L)
        if not q or not s.qset(q): return Fr(0)
        v=s.F(L); return v/Dv(L) if s.div else v
def bracket(A,B,L):                          # the bracket (3.1) without the factor -i, at the ordered letters L
    r=len(L); tot=Fr(0)
    for r1 in range(4,r-1,2):
        r2=r+2-r1
        if r2<4 or r2 not in B.degs: continue
        if hasattr(A,'degs') and r1 not in A.degs: continue
        s=Fr(0); cnt=0
        for J in itertools.combinations(range(r),r1-1):
            X=[L[i] for i in J]; c=sum(t for n,t in X); cnt+=1
            if abs(c)!=1: continue
            m=sum(t*n for n,t in X); n0=-c*m*1            # letter c=(n0,-c): charge -c, momentum -c*n0 = -m
            n0=c*m; x=(n0,-c); xb=(n0,c); Y=[L[i] for i in range(r) if i not in J]
            s+=x[1]*A(X+[x])*B([xb]+Y)
        tot+=r1*r2*s/cnt
    return tot
class Br:
    def __init__(s,A,B,degs): s.A=A; s.B=B; s.degs=degs; s.c={}
    def __call__(s,L):
        L=tuple(sorted(L))
        if len(L) not in s.degs: return Fr(0)
        if L not in s.c: s.c[L]=bracket(s.A,s.B,list(L))
        return s.c[L]
def pair(lp,h):
    c,p,_=ks(lp)
    return {0:[(h,1),(h-p,-1)],2:[(h,1),(p-h,1)],-2:[(h,-1),(-p-h,-1)]}[c]
def solve(A,b):
    n=len(b); M=[A[i][:]+[b[i]] for i in range(n)]
    for i in range(n):
        p=next(j for j in range(i,n) if M[j][i]!=0); M[i],M[p]=M[p],M[i]
        M[i]=[x/M[i][i] for x in M[i]]
        for j in range(n):
            if j!=i and M[j][i]!=0: f=M[j][i]; M[j]=[x-f*y for x,y in zip(M[j],M[i])]
    return [M[i][n] for i in range(n)]
def expansion(F,lp,H,sg):                     # c_0..c_5 from the values at h = sg*H*(1..6)
    hs=[sg*H*(j+1) for j in range(6)]
    return solve([[Fr(1,h)**k for k in range(6)] for h in hs],[F(list(lp)+pair(lp,h)) for h in hs])
def randlp(rng,r,v):
    while True:
        lp=tuple(sorted((rng.randint(-v,v),rng.choice((1,-1))) for _ in range(r-2)))
        if ks(lp)[0] in (0,2,-2): return lp
def check(F,lp,H,label,B,orders,out,muexp=None):
    r=len(lp)+2; q=r*max(br(n) for n,_ in lp); c,p,_=ks(lp); dg=(c==0 and p==0)
    cp=expansion(F,lp,H,1); cm=expansion(F,lp,H,-1)
    # the two expansions agree up to the error of the fit: |c_k^+ - c_k^-| <= K q^12 H^{k-6}
    d=max(abs(x-y)*Fr(H)**(6-k)/Fr(q)**12 for k,(x,y) in enumerate(zip(cp,cm)))
    size=max(abs(x)/Fr(q)**(2*k) for k,x in enumerate(cp))
    rem=max(abs(F(list(lp)+pair(lp,h))-sum(x*Fr(1,h)**k for k,x in enumerate(cp)))*Fr(abs(h))**6/Fr(q)**12 for h in (7*H,-3*H-5,-H*11,H*19))
    first=next((k for k in range(6) if abs(cp[k])*Fr(H)**(6-k)>Fr(10)**7*Fr(q)**12*B),6)
    out.append((label,dg,float(d/B),float(size/B),float(rem/B),first))
    return first
if __name__=='__main__':
    rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1); H=10**int(sys.argv[3])
    stats={}
    def rec(label,dg,d,size,rem,first,need):
        s=stats.setdefault((label,dg),[0,0,0,0,9,9]); s[0]+=1; s[1]=max(s[1],d); s[2]=max(s[2],size); s[3]=max(s[3],rem); s[4]=min(s[4],first); s[5]=need
    for t in range(int(sys.argv[2]) if len(sys.argv)>2 else 40):
        mu=rng.choice((0,0,1,2,3,5,6)); F=Fun('F%d'%t,mu,(4,6)); Gf=Fun('G%d'%t,mu,(4,6))
        for n,r,v in ((1,6,3),(1,8,2),(2,8,1)):
            lp=randlp(rng,r,v); 
            if t%3==0:                                 # diagonal lambda' in one third of the cases
                while True:
                    lp=randlp(rng,r,v)
                    if ks(lp)[:2]==(0,0): break
            A=Br(Gf,F,(6,8,10)); 
            if n==2: A=Br(A,F,(8,10))
            out=[]; f=check(A,lp,H,'ad^%d'%n,Fr(1),None,out); dg=out[0][1]
            if not dg: assert f>=mu,(mu,f,lp)
            rec('mu=%d ad_F^%d G'%(mu,n),*out[0][1:],mu if not dg else 0)
        # Lemma 3.7 (a),(b)
        r=rng.choice((4,6)); lp=randlp(rng,r,rng.choice((1,2,5,20))); q=r*max(br(n) for n,_ in lp)
        for qs,lab in ((lambda x,q=q:x>=q,'q in Q'),(lambda x,q=q:x>q,'q not in Q')):
            T=Div(F,qs,False); P=Div(F,qs,True)
            out=[]; f=check(T,lp,H,'F_S',Fr(1),None,out); rec('mu=%d F_S %s'%(mu,lab),*out[0][1:],mu)
            out=[]; f2=check(P,lp,H,"F'",Fr(1,q*q),None,out); dg=out[0][1]
            rec("mu=%d F' %s"%(mu,lab),*out[0][1:],min(mu+1,6))
            if lab=='q not in Q' or dg: assert f==6 and f2==6
            else: assert f>=mu and f2>=min(mu+1,6)
            # equality of the coefficients: c_k(F_S)=c_k(F)
            if lab=='q in Q' and not dg: assert expansion(T,lp,H,1)==expansion(F,lp,H,1)
    print('columns: function; diagonal lambda\'; cases; max |c_k(+)-c_k(-)| h^(6-k)/q^12; max |c_k|/q^(2k); max remainder; smallest order found; order claimed')
    for k in sorted(stats): print('%-28s %-5s %4d  %10.3g %10.3g %10.3g   %d   %d'%(k[0],k[1],*stats[k]))
