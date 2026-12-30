"""
Tests of Lemma 5.2 (tree lemma) on abstract trees and on real nested cubes.

(b)  sum_A Q_A^eta ( x_A n(A_+) + n(A_-) ) <= (2/eta) n(all)     0<eta<=1 (eta=1 included)
     n arbitrary measure (independent of m!), m decides x_A and A_+-.
(a)  sum over A at scale R that meet a slab of m(A)/Q_A <= C m(all).

For (b) we also compute the exact supremum over n and over the x's by dynamic programming:
  the best constant V* satisfies V = max over x in [0,1/2] of
      max( x + (1-x)^eta V , 1 + x^eta V , V ),
  so the lemma is equivalent to V=2/eta being a super-solution.
"""
import numpy as np, itertools, math
rng=np.random.default_rng(7)

def sup_constant(eta, depth):
    xs=np.linspace(0,0.5,20001)
    V=0.0
    for _ in range(depth):
        V=max(V,np.max(xs+(1-xs)**eta*V),np.max(1+xs**eta*V))
    return V
for eta in (1.0,0.9,0.5,0.25,0.1,0.02):
    print('eta=%.2f  sup over chains, depth 10:%.4f depth 100:%.4f depth 5000: %.4f   bound 2/eta=%.4f'%(eta,sup_constant(eta,10),sup_constant(eta,100),sup_constant(eta,5000),2/eta))

# random trees with real cubes in R^3: ratio of sides 2^-j, L0/L1=2^j ; children L1 R
def random_tree_test(npts, levels, ratio, eta, slab, heavy):
    """points = labels in [0,1)^3 with masses m (heavy-tailed) and energies e (independent)."""
    pts=rng.random((npts,3))
    if heavy=='cluster':
        pts=0.5+(pts-0.5)*np.exp(-rng.exponential(3.0,size=(npts,1)))
    m=np.exp(rng.normal(0,3,size=npts)); m/=m.sum()
    e=np.exp(rng.normal(0,3,size=npts)); e/=e.sum()
    # cubes at level k have side ratio^-k ; parents level k=0..levels-1
    def key(k): return [tuple(v) for v in np.floor(pts*ratio**k).astype(int)]
    keys=[key(k) for k in range(levels+1)]
    Q=np.ones(npts)               # Q along the path of each label
    tot={'m':0.0,'e':0.0}
    slabsums=[]
    zeta=np.array([1.0,0.3,-0.2]); 
    for k in range(levels):
        groups={}
        for idx,kk in enumerate(keys[k]): groups.setdefault(kk,[]).append(idx)
        # quantity in (a) at this scale for parents carrying a group: computed below
        newQ=Q.copy()
        SA=0.0
        y0=zeta@np.array([.5,.5,.5]) if slab else None
        for P,idx in groups.items():
            ch={}
            for t in idx: ch.setdefault(keys[k+1][t],[]).append(t)
            ks=list(ch)
            # choose A',A'' : pairs with zeta.(y-y')>=1/4 c R ; here: random admissible pair w.r.t. direction zeta
            best=None
            cand=[(a,b) for a in ks for b in ks if a!=b and zeta@(np.array(a)-np.array(b))>= 0.25*ratio]
            if cand:
                a,b=cand[rng.integers(len(cand))]
                ma=m[ch[a]].sum(); mb=m[ch[b]].sum()
                if ma<mb: a,b=b,a; ma,mb=mb,ma
                x=mb/(ma+mb); QA=Q[idx[0]]
                for name,mu in (('m',m),('e',e)):
                    tot[name]+=QA**eta*(x*mu[ch[a]].sum()+mu[ch[b]].sum())
                newQ[ch[a]]*=(1-x); newQ[ch[b]]*=x
                side=ratio**(-k)
                cen=(np.array(P)+0.5)*side
                if abs(zeta@cen-y0)<=np.abs(zeta).sum()*side/2+side: SA+=m[idx].sum()/QA
        slabsums.append(SA)
        Q=newQ
    return tot['m'],tot['e'],max(slabsums)
worst={}
for eta in (1.0,0.5,0.2):
    w=[0,0,0]
    for t in range(60):
        r=random_tree_test(2000,6,4,eta,True,'cluster' if t%2 else 'unif')
        w=[max(a,b) for a,b in zip(w,r)]
    print('random trees eta=%.1f: max sum(b) with n=m: %.3f, n=e: %.3f, bound %.1f ; max slab sum (a): %.3f'%(eta,w[0],w[1],2/eta,w[2]))
