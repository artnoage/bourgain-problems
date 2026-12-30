# Independent check of Lemma 4.1 (C1)-(C6); data typed in from the .tex (not from configB.py); exact arithmetic over Q.
# Run enum_sextics first, with its output in the file sextics88.txt. This program writes K0.pkl for the other programs.
from fractions import Fraction as Fr
from math import gcd
D=44; N=2*D
# --- data from (4.1) and Table 2 of the paper
al={24:-1,25:2,27:-2,28:1}; be={4:-1,5:2,7:-2,8:1}; ga={37:-1,38:2,40:-2,41:1}; ze={14:1,15:-2,17:2,18:-1}
weak=[9,11,19,21,23]; switch=[33,39]; reg=[n for n in range(D) if n not in weak+switch]
assert len(reg)==37
V={
'L1':{2:-1,8:1,14:1,24:-1,38:-1,42:1},
'L2':{35:1,37:-1,68:-1,76:1,81:1,87:-1},
'L3':{0:1,14:-1,15:-1,36:1,59:1,66:-1},
'S0':{0:1,3:-1,20:-1,29:1,33:1,39:-1},
'S1':{24:1,27:-1,28:-1,33:1,37:1,39:-1},
'kA':{20:1,21:-2,23:2,24:-1},
'kB':{8:1,9:-2,11:2,12:-1},
'kP':{4:-1,9:1,11:1,21:-1,23:-1,28:1},
'kM':{4:1,9:-2,19:2,24:-1}}
T={'L1':(1,1,-2,1,0,0,0,0),'L2':(0,0,1,0,1,0,-1,0),'L3':(0,0,0,1,0,0,0,-2),'S0':(0,)*8,'S1':(0,0,-1,0,0,0,0,0),
'kA':(1,0,0,0,0,0,0,0),'kB':(0,1,0,0,0,0,0,0),'kP':(1,1,0,0,0,0,0,0),'kM':(1,-1,0,0,0,0,0,0)}
def tr(d,s): return {n+s:x for n,x in d.items()}
def dot(d,f): return sum(x*f(n) for n,x in d.items())
def ip(d,e): return sum(x*e.get(n,0) for n,x in d.items())
pats=[al,be,ga,ze]+[tr(p,44) for p in (al,be,ga,ze)]
moments=[lambda n:1,lambda n:n,lambda n:n*n,lambda n:n%2]
# C1
for p in pats[:4]:
    assert set(p)<=set(reg) and sum(x*x for x in p.values())==10
    assert all(dot(p,f)==0 for f in moments)
S=[set(p) for p in pats[:4]]
assert all(not(S[i]&S[j]) for i in range(4) for j in range(i))
for p in pats[4:]: assert all(dot(p,f)==0 for f in moments)
print("C1 ok")
def cls(n):
    c,r=divmod(n,44); return (c,'w' if r in weak else 's' if r in switch else 'r')
def neutral(d):
    s={}
    for n,x in d.items(): s[cls(n)]=s.get(cls(n),0)+x
    return all(v==0 for v in s.values())
def rank_Q(rows):
    """exact rank over Q; fraction-free with gcd normalisation, integers only"""
    rows=[list(r) for r in rows if any(r)]; rk=0; n=len(rows[0])
    for c in range(n):
        piv=None
        for i in range(rk,len(rows)):
            if rows[i][c] and (piv is None or abs(rows[i][c])<abs(rows[piv][c])): piv=i
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]; R=rows[rk]; a=R[c]
        for i in range(rk+1,len(rows)):
            b=rows[i][c]
            if b:
                new=[a*x-b*y for x,y in zip(rows[i],R)]; g=0
                for x in new: g=gcd(g,x)
                rows[i]=[x//g for x in new] if g>1 else new
        rk+=1
        if rk==len(rows): break
    return rk
def rank_Fr(rows):
    rows=[[Fr(x) for x in r] for r in rows]; rk=0
    for c in range(len(rows[0])):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]!=0),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]; R=[x/rows[rk][c] for x in rows[rk]]; rows[rk]=R
        for i in range(len(rows)):
            if i!=rk and rows[i][c]!=0:
                f=rows[i][c]; rows[i]=[x-f*y for x,y in zip(rows[i],R)]
        rk+=1
        if rk==len(rows): break
    return rk,rows[:rk]
rw=[n for n in range(44) if n not in switch]; assert len(rw)==42
nine=[[1 if n in reg else 0 for n in rw],[1 if n in weak else 0 for n in rw],[n%2 for n in rw],[n for n in rw],[n*n for n in rw]]+[[p.get(n,0) for n in rw] for p in pats[:4]]
assert rank_Q(nine)==9; print("C2 ok")
# the argument by hand for C2: modes 0,1,2,6,10 regular and in no pattern
assert all(n in reg and all(n not in p for p in pats[:4]) for n in (0,1,2,6,10)); print("C2 hand argument: modes ok")
# sextics
sext=[]
for line in open('sextics88.txt'):
    q=list(map(int,line.split())); d={}
    for n in q[:3]: d[n]=d.get(n,0)+1
    for n in q[3:]: d[n]=d.get(n,0)-1
    assert sum(abs(x) for x in d.values())==6 and all(dot(d,f)==0 for f in moments[:3])
    assert dot(d,moments[3])==0 and sum(x*x for x in d.values())<=10 and max(abs(x) for x in d.values())<=2
    sext.append(d)
print("C6 ok on [0,87], number",len(sext))
K0=[d for d in sext if neutral(d) and all(cls(n)[1]!='s' for n in d) and sum(abs(x) for n,x in d.items() if cls(n)[1]=='w')<=2 and all(ip(d,p)==0 for p in pats)]
print("K0 up to sign:",len(K0))
cols=[n for n in range(88) if cls(n)[1]!='s']; assert len(cols)==84
M=[[d.get(n,0) for n in cols] for d in K0]
r1=rank_Q(M); r2,red=rank_Fr(M); print("rank over Q:",r1,r2)
fifteen=[[1 if cls(n)==(j,t) else 0 for n in cols] for j in (0,1) for t in 'rw']+[[p.get(n,0) for n in cols] for p in pats]+[[n%2 for n in cols],[n for n in cols],[n*n for n in cols]]
assert len(fifteen)==15 and rank_Q(fifteen)==15
assert all(sum(a*b for a,b in zip(r,f))==0 for r in M for f in fifteen); print("C3 ok: null space = span of the 15 functions" if r1==69==84-15 else "C3 FAILS")
# weak pairs
for d in K0:
    w=[(n,x) for n,x in d.items() if cls(n)[1]=='w']
    assert len(w)==0 or (len(w)==2 and sorted(x for n,x in w)==[-1,1] and cls(w[0][0])==cls(w[1][0]))
print("weak pair statement ok; with weak pair:",sum(1 for d in K0 if any(cls(n)[1]=='w' for n in d)))
# C4, C5
for nm,d in V.items():
    assert sum(abs(x) for x in d.values())==6 and all(dot(d,f)==0 for f in moments) and neutral(d)
    assert tuple(ip(d,p) for p in pats)==T[nm],nm
for nm in ('L1','L2','L3'): assert all(cls(n)[1]=='r' for n in V[nm])
for nm in ('S0','S1'): assert {n:x for n,x in V[nm].items() if cls(n)[1]!='r'}=={33:1,39:-1}
print("C4 ok")
exp={'kA':{20,24},'kB':{8,12},'kP':{28,4},'kM':{4,24}}
for nm in exp:
    d=V[nm]; assert sum(abs(x) for n,x in d.items() if cls(n)[1]=='w')==4 and all(cls(n)[1]!='s' for n in d)
    rr={n:x for n,x in d.items() if cls(n)[1]=='r'}; assert set(rr)==exp[nm] and sorted(rr.values())==[-1,1]
assert all(n not in p for n in (20,12) for p in pats[:4]) and all(abs(al[n])==1 for n in (24,28)) and all(abs(be[n])==1 for n in (4,8))
print("C5 ok")
# tent harmonics belong to no +-tau_i K0 (4 weak): ok by C5. Regular modes of S0 in no pattern? (used in Lemma 5.1)
print("S0 regular modes in no pattern:",all(n not in p for n in (0,3,20,29) for p in pats[:4]))
# each of the patterns appears with which other modes; is any K0 element equal to one of L1..S1 ?  (would double count)
for nm in ('L1','L2','L3','S0','S1'):
    for s in (0,44):
        pass
print("max number of K0 elements (up to sign) containing a mode:",max(sum(1 for d in K0 if n in d) for n in range(88)))
import pickle; pickle.dump(K0,open('K0.pkl','wb'))
