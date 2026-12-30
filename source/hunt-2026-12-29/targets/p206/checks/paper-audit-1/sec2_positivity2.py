"""Lemma 2.3 with frozen sets that meet every P-fibre; J(tau) varies with tau.  Also an adversarial variant with |R|<2 nu."""
import numpy as np
from sec2_positivity import mineig, dist
P=27; R=np.arange(11,17)
def nuP(F, n=5400):  # max number of zeros of theta on a P-fibre
    best=0
    for t in np.arange(n)/n/P: best=max(best,int(F((t+np.arange(P)/P)%1).sum()))
    return best
def make(arcs, w=0.15/27):
    def th(t):
        d=np.min([np.maximum(dist(t-(a+b)/2)-(b-a)/2,0) for a,b in arcs],axis=0); return np.clip(d/w,0,1)**2
    def F(t): return th(t)==0
    return th,F
def moving(js, frac=0.8, m=None):
    m=len(js); return [((j+(k+0.5-frac/2)/m)/P,(j+(k+0.5+frac/2)/m)/P) for k,j in enumerate(js)]
rng=np.random.default_rng(3)
tests={'2 arcs per fibre':[(0.05/P,.85/P),(5.05/P,5.85/P)], '3 arcs per fibre':[(0.05/P,.85/P),(5.05/P,5.85/P),(6.1/P,6.9/P)],
 'moving, 9 pieces':moving(rng.integers(0,27,9)), 'moving, 2x5 pieces':moving(rng.integers(0,27,5))+moving(rng.integers(0,27,5)),
 'moving, 3x4':moving(rng.integers(0,27,4))+moving(rng.integers(0,27,4))+moving(rng.integers(0,27,4)),
 '5 arcs adjacent (viol.)':[((j+.05)/P,(j+.85)/P) for j in range(5)], 'coset of 9: 3 arcs':[((j+.05)/P,(j+.85)/P) for j in (0,9,18)],
 '6 arcs (|R|=nu)':[((j+.05)/P,(j+.85)/P) for j in range(6)], '7 arcs (|R|<nu)':[((j+.05)/P,(j+.85)/P) for j in range(7)]}
for name,arcs in tests.items():
    th,F=make(arcs); nu=nuP(F)
    for L in (3,14,30):
        row=[]
        for N1 in (81,243,729,1458):
            best=9
            for t0 in np.linspace(0,1/N1,5)[:-1]:
                best=min(best,mineig(th(t0+np.arange(N1)/N1),P,R,L)[0])
            row.append(best)
        print(f'{name:26s} nu={nu} L={L:2d}',' '.join(f'{x:.3e}' for x in row))
