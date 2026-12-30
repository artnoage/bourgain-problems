#!/usr/bin/env python3
"""Exact verification of the finite facts (C1)-(C6) of Part 3, Section 15.2.
   Only integer arithmetic and the standard library.  An optional last part (skipped with the argument "fast")
   uses numpy: a floating point illustration of Lemma 15.1 and of (15.24) for small m; it is not used in the proof."""
from itertools import combinations_with_replacement as cwr
import sys

# ------------------------------------------------------------------ configuration (one cell, d0 even)
D0    = 44
ALPHA = {24:-1,25:2,27:-2,28:1}
BETA  = {4:-1,5:2,7:-2,8:1}
GAMMA = {37:-1,38:2,40:-2,41:1}
ZETA  = {14:1,15:-2,17:2,18:-1}
WEAK   = (9,11,19,21,23)
SWITCH = (33,39)
REG    = tuple(n for n in range(D0) if n not in WEAK and n not in SWITCH)
# special harmonics; supported in C_0 (or in C_0 u C_1 for L2, L3)
L1 = {2:-1,8:1,14:1,24:-1,38:-1,42:1}
L2 = {35:1,37:-1,68:-1,76:1,81:1,87:-1}
L3 = {0:1,14:-1,15:-1,36:1,59:1,66:-1}
S0 = {0:1,3:-1,20:-1,29:1,33:1,39:-1}
S1 = {24:1,27:-1,28:-1,33:1,37:1,39:-1}
KA = {20:1,21:-2,23:2,24:-1}
KB = {8:1,9:-2,11:2,12:-1}
KP = {4:-1,9:1,11:1,21:-1,23:-1,28:1}
KM = {4:1,9:-2,19:2,24:-1}
# ------------------------------------------------------------------
N = 2*D0
def vec(d,shift=0,n=N):
    v=[0]*n
    for i,x in d.items(): v[i+shift]+=x
    return v
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def rank_mod(rows,p=2147483629):
    """rank of an integer matrix modulo the prime p (a lower bound for the rank over Q)"""
    rows=[[x%p for x in r] for r in rows]; rk=0; n=len(rows[0])
    for c in range(n):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]
        inv=pow(rows[rk][c],p-2,p); R=rows[rk]=[x*inv%p for x in rows[rk]]
        for i in range(rk+1,len(rows)):
            f=rows[i][c]
            if f: rows[i]=[(x-f*y)%p for x,y in zip(rows[i],R)]
        rk+=1
        if rk==len(rows): break
    return rk
def check(name,cond):
    print(("ok    " if cond else "FAILED"),name)
    if not cond: sys.exit(1)

PATS={'alpha':ALPHA,'beta':BETA,'gamma':GAMMA,'zeta':ZETA}
P8=[vec(PATS[q],c*D0) for c in (0,1) for q in ('alpha','beta','gamma','zeta')]
one=[1]*N; lin=list(range(N)); sq=[n*n for n in range(N)]; odd=[n%2 for n in range(N)]
wk=lambda c:[c*D0+n for n in WEAK]; sw=lambda c:[c*D0+n for n in SWITCH]; rg=lambda c:[c*D0+n for n in REG]
def resonant(k): return dot(k,one)==dot(k,lin)==dot(k,sq)==0
def neutral(k):  return all(sum(k[n] for n in f(c))==0 for f in (wk,sw,rg) for c in (0,1))
def l1(k,modes=range(N)): return sum(abs(k[n]) for n in modes)
def prods(k): return tuple(dot(k,p) for p in P8)

# (C1) patterns
check("D0 is even",D0%2==0)
sup=[set(p) for p in PATS.values()]
check("(C1) the four patterns have disjoint supports in REG",all(s<=set(REG) for s in sup) and len(set().union(*sup))==16)
check("(C1) patterns: values {1,2,-2,-1}, norm^2 = 10",all(sorted(p.values())==[-2,-1,1,2] for p in PATS.values()))
check("(C1) patterns are orthogonal to 1, n, n^2, 1_odd",all(resonant(p) and dot(p,odd)==0 for p in P8))
# (C2) one cell: nine independent functions on REG u WEAK
idx=list(REG)+list(WEAK)
nine=[[1 if n in REG else 0 for n in idx],[1 if n in WEAK else 0 for n in idx],[n%2 for n in idx],[n for n in idx],[n*n for n in idx]]+[[p.get(n,0) for n in idx] for p in PATS.values()]
check("(C2) 1_reg,1_weak,1_odd,n,n^2,alpha,beta,gamma,zeta independent on REG u WEAK",rank_mod(nine)==9)
# (C3) background harmonics: all sextics on two cells
trip={}
for a in cwr(range(N),3): trip.setdefault((sum(a),sum(x*x for x in a)),[]).append(a)
allsext=[]
for L in trip.values():
    for i in range(len(L)):
        for j in range(i+1,len(L)):
            if set(L[i])&set(L[j]): continue
            k=[0]*N
            for x in L[i]: k[x]+=1
            for x in L[j]: k[x]-=1
            allsext.append(k)
check("(C6) sextics on [0,%d): %d up to sign; all have |k|_1=6 and are orthogonal to 1_odd"%(N,len(allsext)),all(l1(k)==6 and dot(k,odd)==0 for k in allsext))
check("(C6) |k|^2 <= 10 for all of them (max = %d)"%max(dot(k,k) for k in allsext),max(dot(k,k) for k in allsext)<=10)
swall=sw(0)+sw(1); wkall=wk(0)+wk(1)
K0=[k for k in allsext if l1(k,swall)==0 and l1(k,wkall)<=2 and neutral(k) and prods(k)==(0,)*8]
cols=rg(0)+wk(0)+rg(1)+wk(1)
null=P8+[[1 if n in f(c) else 0 for n in range(N)] for f in (rg,wk) for c in (0,1)]+[odd,lin,sq]
check("(C3) the 15 functions are independent on the two cells and orthogonal to K0",rank_mod([[v[n] for n in cols] for v in null])==15 and all(dot(k,v)==0 for k in K0 for v in null))
r=rank_mod([[k[n] for n in cols] for k in K0])
check("(C3) |K0| = %d, rank K0 = %d = %d - 15"%(len(K0),r,len(cols)),r==len(cols)-15)
mult=[sum(1 for k in K0 if k[n]) for n in range(N)]
print("      largest number of elements of K0 containing one mode:",max(mult))
# (C4) locks and switch harmonics, (C4),(C5) tents
def special(name,d,pr,cells,nweak,nsw):
    k=vec(d); ok=resonant(k) and l1(k)==6 and neutral(k) and prods(k)==pr and l1(k,wkall)==nweak and l1(k,swall)==nsw
    if cells==1: ok=ok and all(n<D0 for n in d)
    check(name+"  products with (alpha,beta,gamma,zeta) in C_0, C_1: "+str(pr[:4])+str(pr[4:]),ok)
special("(C4) L1",L1,(1,1,-2,1,0,0,0,0),1,0,0)
special("(C4) L2",L2,(0,0,1,0,1,0,-1,0),2,0,0)
special("(C4) L3",L3,(0,0,0,1,0,0,0,-2),2,0,0)
special("(C4) S0",S0,(0,0,0,0,0,0,0,0),1,0,2)
special("(C4) S1",S1,(0,0,-1,0,0,0,0,0),1,0,2)
check("(C4) S1 has product +1 or -1 with gamma; S0 and S1 have the same values at the switch modes",abs(prods(vec(S1))[2])==1 and all(S0[n]==S1[n] for n in SWITCH))
special("(C4) k^A",KA,(1,0,0,0,0,0,0,0),1,4,0)
special("(C4) k^B",KB,(0,1,0,0,0,0,0,0),1,4,0)
special("(C4) k^P",KP,(1,1,0,0,0,0,0,0),1,4,0)
special("(C4) k^M",KM,(1,-1,0,0,0,0,0,0),1,4,0)
for nm,k in (('A',KA),('B',KB),('P',KP),('M',KM)):
    rr=[(n,x) for n,x in k.items() if n in REG]
    check("(C5) k^%s: weak modes with sum|k_n|=4 and exactly two regular modes, with coefficients +1,-1: %s"%(nm,rr),sorted(x for n,x in rr)==[-1,1])
check("(C5) these regular modes are 20,24; 8,12; 28,4; 4,24",[{n for n in k if n in REG} for k in (KA,KB,KP,KM)]==[{20,24},{8,12},{28,4},{4,24}])
check("(C5) the modes 20, 12 are in no pattern; alpha has the values -1,1 at 24,28 and beta has the values 1,-1 at 8,4",all(n not in p for n in (20,12) for p in PATS.values()) and (ALPHA[24],ALPHA[28],BETA[8],BETA[4])==(-1,1,1,-1))
print("ALL CHECKS PASSED (C1)-(C6)")

# ------------------------------------------------------------------ optional floating point illustration
try:
    import numpy as np
except ImportError:
    sys.exit(0)
if len(sys.argv)>1 and sys.argv[1]=="fast": sys.exit(0)
print("\nIllustration (floating point): null space of all permanent harmonics and the smallest eigenvalue on V_2")
from fractions import Fraction
def build(m):
    nn=(m+1)*D0; E=[c*D0+n for c in range(m+1) for n in range(D0) if n not in SWITCH]+[m*D0+n for n in SWITCH]
    pos={n:i for i,n in enumerate(E)}
    rows=set()
    def add(d,sh):
        r=[0]*len(E)
        for n,x in d.items():
            r[pos[n+sh]]+=x
        rows.add(tuple(r))
    K0d=[{n:x for n,x in enumerate(k) if x} for k in K0]
    for j in range(m):
        for d in K0d: add(d,j*D0)
        add(L2,j*D0); add(L3,j*D0)
    for j in range(m+1): add(L1,j*D0)
    add(S0,m*D0); add(S1,m*D0)
    return E,pos,np.array(sorted(rows),dtype=float)
def v_of(m,pos,z,y):       # y has length m+2, y[m+1]=0
    v=np.zeros(len(pos))
    for j in range(m+1):
        co=(y[j+1]-y[j],y[j+1]+y[j]-z*2.0**-j,y[j+1],z*2.0**-j)
        for c,p in zip(co,(ALPHA,BETA,GAMMA,ZETA)):
            for n,x in p.items(): v[pos[n+j*D0]]+=c*x
    return v
for m in (1,2,3,4,6,8,12):
    E,pos,K=build(m); G=K.T@K; w=np.linalg.eigvalsh(G); nul=int((w<1e-8).sum())
    B=np.array([v_of(m,pos,1,[0]*(m+2))]+[v_of(m,pos,0,[1 if i==j else 0 for i in range(m+2)]) for j in range(m+1)])
    ok=np.abs(K@B.T).max()<1e-9
    print(" m=%2d  |E|=%4d  harmonics %5d  dim null space %3d (expected %3d)  V_1 in null space: %s  smallest eigenvalue on V_2 %.3e  times (m+1)^4: %.2e"%(m,len(E),len(K),nul,(2*m+6)+(m+2),ok,w[nul],w[nul]*(m+1)**4))
m=6; E,pos,K=build(m); bad=0
for i in range(2**(m-1)+1):
    th=[Fraction(i,2**m)]
    for j in range(m+1): th.append(min(th[j],Fraction(1,2**j)-th[j]))
    v=v_of(m,pos,1.0,[float(t) for t in th]); bad+=(th[m+1]!=0)+(np.abs(K@v).max()>1e-12)+(np.abs(2**m*v-np.round(2**m*v)).max()>1e-9)+(not 10<=v@v<=30)
    for j in range(m+1):
        ph=[sum(x*v[pos[n+j*D0]] for n,x in k.items()) for k in (KA,KB,KP,KM)]; be=2.0**-j-2*float(th[j])
        bad+=not (min(abs(ph[0]),abs(ph[1]))<1e-12 and sorted(abs(abs(q)-abs(be))<1e-12 for q in ph).count(True)>=3)
print(" m=6: directions v_i, i=0..32: all properties of (15.24) and (D1):",("ok" if bad==0 else "FAILED"))
