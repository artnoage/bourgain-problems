# Deduction of Lemma 3.3 from Prop. 3.4 (3.2.3) and choice of z,x,r in the gap case (3.2.2): test for many measures nu on [0,9/10], mass<=1/2.
# nu = atoms + density on random intervals + Cantor part.  Everything with exact rationals.
from fractions import Fraction as Fr
import random
random.seed(11)
def cdf_factory(kind):
    atoms=[];pieces=[]
    if kind in('atoms','mix','atoms0'):
        for _ in range(random.randint(1,6)): atoms.append((Fr(random.randint(0,900),1000),Fr(random.randint(1,50),1)))
    if kind=='atoms0': atoms.append((Fr(0),Fr(30)))
    if kind in('dens','mix'):
        for _ in range(random.randint(1,4)):
            l=Fr(random.randint(0,850),1000); r=l+Fr(random.randint(5,50),1000); pieces.append((l,min(r,Fr(9,10)),Fr(random.randint(1,50),1)))
    if kind=='cantor':
        l0=Fr(random.randint(0,300),1000); L=Fr(random.randint(100,500),1000)
        iv=[(l0,L)]
        for _ in range(6): iv=[x for (l,s) in iv for x in((l,s/3),(l+2*s/3,s/3))]
        for (l,s) in iv: atoms.append((l,Fr(1)))      # atoms at the left end points of the 6th generation (a finite model of the Cantor measure)
    tot=sum(m for _,m in atoms)+sum(m for *_,m in pieces)
    scale=Fr(random.randint(5,50),100)/tot
    atoms=[(p,m*scale) for p,m in atoms]; pieces=[(l,r,m*scale) for l,r,m in pieces]
    def F(x):   # nu([0,x])
        s=sum(m for p,m in atoms if p<=x)
        for l,r,m in pieces: s+=m*max(Fr(0),min(x,r)-l)/(r-l)
        return s
    supp=[(p,p) for p,_ in atoms]+[(l,r) for l,r,_ in pieces]
    return F,atoms,pieces,supp
stat={'gap':0,'interval':0,'skipped (nu([0,4/5])=0)':0}; bad=0
for trial in range(4000):
    kind=random.choice(['atoms','atoms0','dens','mix','cantor'])
    F,atoms,pieces,supp=cdf_factory(kind)
    if F(Fr(4,5))==0: stat['skipped (nu([0,4/5])=0)']+=1; continue
    if not pieces:                                  # gap case
        stat['gap']+=1
        pts=sorted({p for p,_ in atoms}); inner=[p for p in pts if Fr(4,5)<p<Fr(9,10)]
        g=[Fr(4,5)]+inner+[Fr(9,10)]; i=max(range(len(g)-1),key=lambda i:g[i+1]-g[i]); lo,hi=g[i],g[i+1]
        z=max(p for p in pts if p<=lo)
        if z>0:
            left=[p for p in pts if p<z]; dl=min([(hi-z)/2*Fr(9,10)]+[(z-p)/2 for p in left]+[z/2]); x=z-dl; r=3*(z-x)
            h=F(x+r/2)-F(x); vv=F(x)
        else: x=Fr(0); r=(hi-0)*Fr(9,10); h=F(r/2); vv=Fr(0)
        cond=[h>0, F(x+r)==F(x+r/2), x+r<hi<=Fr(9,10), all(p not in(x,x+r/2,x+r) for p in pts) or x==0, vv+h<=Fr(1,2)]
        if not all(cond): bad+=1; print('gap BAD',kind,z,x,r,h,cond)
    else:                                           # interval case
        stat['interval']+=1
        l,rr,_=max(pieces,key=lambda p:p[1]-p[0]); w=rr-l; xs=l+w/10; c=(w*Fr(8,10))/2     # [xs,xs+2c] in the interior
        d=random.randint(2,5); alpha=Fr(random.randint(1,150),100); Cp=Fr(random.randint(1,60)); bst=Fr(1,2)+Fr(random.randint(1,50),100)
        gain=F(xs+c-Fr(1,10**9))-F(xs+c/2)
        Jn=1
        while alpha*(2*bst)**Jn*gain<=6*Cp and Jn<4000: Jn+=1
        if Jn>=4000 or Jn>60: Jn=min(Jn,4000)
        r=c/((3*2**Jn+1)*d)
        # find x in [xs,xs+c/2] with nu_x(4dr)<=3*2^-J : test the average bound (Fubini) and existence on a fine grid of continuity points
        K=60; best=None; at={p for p,_ in atoms}
        for m in range(1,K):
            x=xs+(c/2)*Fr(m,K)+Fr(1,10**7+trial)
            if x>xs+c/2 or {x,x+r/2,x+4*d*r,x+c}&at: continue
            val=F(x+4*d*r)-F(x)
            if val<=3*Fr(1,2**Jn): best=x;break
        if best is None: bad+=1; print('interval BAD',kind,Jn); continue
        x=best; e2=3*Cp*Fr(1,2**Jn)-alpha*bst**Jn*(F(x+c)-F(x))
        cond=[F(x+r/2)-F(x)>0, e2<=-3*Cp*Fr(1,2**Jn), x+c<Fr(9,10), F(x+c)-F(x)>=gain]
        if not all(cond): bad+=1; print('interval BAD',kind,Jn,cond)
print(stat,'bad',bad)
