# Lemma 5.2: random trees with random measures m (mass) and n (arbitrary second measure), exact rationals for (a), floats for (b)
import random
from fractions import Fraction as F
random.seed(7)
class Node: pass
def build(depth,maxd,branch,skew):
    nd=Node(); nd.depth=depth; nd.ch=[]
    if depth==maxd:
        # smallest scale: parent whose children are leaves with random masses
        k=random.randint(2,branch)
        nd.leaves=[]
        for _ in range(k):
            m=F(random.choice([1,1,1,2,5,50,1000]) if skew else random.randint(1,20)); n=F(random.choice([0,1,3,1000]))
            l=Node(); l.m=m; l.n=n; l.ch=[]; l.depth=depth+1; nd.ch.append(l)
    else:
        for _ in range(random.randint(1,branch)):
            nd.ch.append(build(depth+1,maxd,branch,skew))
    nd.m=sum((c.m for c in nd.ch),F(0)); nd.n=sum((c.n for c in nd.ch),F(0))
    # group?
    nd.group=None
    if len(nd.ch)>=2 and random.random()<0.8:
        a,b=random.sample(range(len(nd.ch)),2)
        if nd.ch[a].m<nd.ch[b].m: a,b=b,a
        nd.group=(a,b); nd.x=nd.ch[b].m/(nd.ch[a].m+nd.ch[b].m)
    return nd
def parents(nd,Q,out,maxd):
    if nd.depth>maxd: return
    nd.Q=Q; out.append(nd)
    for idx,c in enumerate(nd.ch):
        q=Q
        if nd.group and idx==nd.group[0]: q=Q*(1-nd.x)
        elif nd.group and idx==nd.group[1]: q=Q*nd.x
        parents(c,q,out,maxd)
worst={}
for trial in range(4000):
    maxd=random.randint(0,7); T=build(0,maxd,4,trial%2==0)
    P=[]; parents(T,F(1),P,maxd)
    for eta in (0.05,0.25,0.5,1.0):
        for meas in ('m','n'):
            tot=float(getattr(T,meas))
            if tot==0: continue
            s=0.0
            for A in P:
                if A.group:
                    a,b=A.group
                    s+=float(A.Q)**eta*(float(A.x)*float(getattr(A.ch[a],meas))+float(getattr(A.ch[b],meas)))
            r=s/tot*eta/2
            worst[(eta,meas)]=max(worst.get((eta,meas),0),r)
print('Lemma 5.2(b): max of LHS/((2/eta) n(R^3)) over 4000 random trees (must be <=1):')
for k,v in sorted(worst.items()): print('  ',k,round(v,4))
# extremal chain: always go to P_-, x=1/2, mass doubles: n on the A_- path
for eta in (0.05,0.25,0.5,1.0):
    # n concentrated at one point; the point is always in A_- with x=1/2:   sum_k 2^{-k eta}
    s=sum(2**(-k*eta) for k in range(4000)); 
    s2=max(sum(x*(1-x)**(k*eta) for k in range(200000)) for x in (0.5,0.1,0.01,0.001))
    print('  chain in A_-: %.4f, chain in A_+: %.4f, bound 2/eta=%.4f'%(s,s2,2/eta))
# (a): sum over a level with the slab condition replaced by: at every level (but the last J) only one of P_+,P_- is kept
wa=0
for trial in range(4000):
    maxd=random.randint(1,7); T=build(0,maxd,4,trial%2==0); J=1
    def V(nd,Q):
        if nd.depth==maxd: return (nd.m/Q if nd.group else F(0))
        s=F(0)
        drop=None
        if nd.group and nd.depth<maxd-J: drop=random.choice(nd.group)
        for idx,c in enumerate(nd.ch):
            if idx==drop: continue
            q=Q
            if nd.group and idx==nd.group[0]: q=Q*(1-nd.x)
            elif nd.group and idx==nd.group[1]: q=Q*nd.x
            s+=V(c,q)
        return s
    wa=max(wa,V(T,F(1))/T.m)
print('Lemma 5.2(a): max of sum m(A)/Q_A / m(R^3) with J=1 level without the slab gain (must be <=2):',float(wa))
