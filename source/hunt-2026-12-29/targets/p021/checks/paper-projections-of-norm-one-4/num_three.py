# Attempt to break Corollary 4.2 numerically (illustration only).
# D ~ strip S = {0 < Im w < pi}.  Subspace of H^oo(S): 2R-periodic functions, spanned by exp(i pi k w/R), |k| <= K.
# For disjoint E1,E2,E3 in the boundary:  V = min over probability densities w_i on E_i of |w1-w2| + |w2-w3|, norms as functionals on H^oo.
# Duality: V = max { inf_{E1} Re h1 + inf_{E2} Re(h2-h1) - sup_{E3} Re h2 : |h1|,|h2| <= 1 }.  A subspace of H^oo gives a LOWER bound of V.
# If Cor. 4.2 were false, V could be made arbitrarily small.  For two sets V2 = max{inf_{E1} Re h - sup_{E2} Re h} can be 0.
import sys,os
import numpy as np, cvxpy as cp, warnings; warnings.filterwarnings('ignore')
R=8.0; K=40; n=200
x=-R+2*R*(np.arange(n)+.5)/n; k=np.arange(-K,K+1)
E=np.exp(1j*np.pi*np.outer(x,k)/R); dec=np.exp(-np.pi**2*np.abs(k)/R)
low=E*np.where(k>=0,1,dec); up=E*np.where(k>=0,dec,1); F=np.vstack([low,up])   # 2n x (2K+1)
A,B=F.real,F.imag
def V3(lab):
    u1,v1,u2,v2=[cp.Variable(2*K+1) for _ in range(4)]; a=cp.Variable(3)
    re1=A@u1-B@v1; im1=A@v1+B@u1; re2=A@u2-B@v2; im2=A@v2+B@u2
    c=[cp.SOC(np.ones(2*n),cp.vstack([re1,im1])),cp.SOC(np.ones(2*n),cp.vstack([re2,im2]))]
    c+=[re1[lab==1]>=a[0],(re2-re1)[lab==2]>=a[1],-re2[lab==3]>=a[2]]
    p=cp.Problem(cp.Maximize(cp.sum(a)),c); p.solve(solver=cp.CLARABEL); return p.value
def V2(lab):
    u1,v1=[cp.Variable(2*K+1) for _ in range(2)]; a=cp.Variable(2)
    re1=A@u1-B@v1; im1=A@v1+B@u1
    c=[cp.SOC(np.ones(2*n),cp.vstack([re1,im1])),re1[lab==1]>=a[0],-re1[lab==2]>=a[1]]
    p=cp.Problem(cp.Maximize(cp.sum(a)),c); p.solve(solver=cp.CLARABEL); return p.value
two=np.r_[np.ones(n,int),2*np.ones(n,int)]; print('two sets: lower line / upper line  V2 =',round(V2(two),5),flush=True)
def alt(m,shift=0): return ((np.floor((x+R)/(2*R)*2*m+shift).astype(int))%2)
print('three sets: E1 = lower line; upper line = alternating intervals of length l of E2 and E3')
for m in (1,2,4,8,16):
    lab=np.r_[np.ones(n,int),2+alt(m)]; print('  l=%.3f  V3 >= %.4f'%(R/m,V3(lab)),flush=True)
print('three sets: pattern 1,2,3 of period l on both lines, upper line shifted')
for m in (1,2,4,8):
    for sh in (0,1,1.5):
        g=lambda s:1+(np.floor((x+R)/(2*R)*3*m+s).astype(int)%3)
        print('  l=%.3f shift %.1f V3 >= %.4f'%(2*R/m,sh,V3(np.r_[g(0),g(sh)])),flush=True)
rng=np.random.default_rng(0); best=9
for it in range(40):
    N=rng.integers(2,24); cuts=np.sort(rng.uniform(-R,R,size=(2,N)),axis=1); lab=[]
    for r in range(2):
        l=rng.integers(1,4,size=N+1); lab.append(l[np.searchsorted(cuts[r],x)])
    lab=np.concatenate(lab)
    if len(set(lab))<3: continue
    v=V3(lab); best=min(best,v)
print('40 random interval partitions: smallest V3 >= %.4f'%best)
