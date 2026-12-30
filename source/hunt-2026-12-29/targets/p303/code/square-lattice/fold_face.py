"""Test only: Theorem D of the note. For random coins C the straight paths C exp(isA) in random directions A are followed up to the first
wall; the program counts the directions until a wall is a fold (the number of levels on the circle changes).
usage: python3 fold_face.py number_of_coins max_directions"""
import numpy as np, sys
from collections import Counter
from scipy.optimize import linear_sum_assignment
from critlib import haar, disc4, direction
from foldsearch import walk
W=np.exp(2j*np.pi*np.arange(32)/32); Z=np.exp(1j*np.pi*np.arange(32)/32)
def polys(C):
    """C: (n,4,4) unitary; coefficients (n,17) of Disc(w)/w^4"""
    d=np.linalg.det(C); m1=np.einsum('nii->ni',C); m2=lambda i,j: m1[:,i]*m1[:,j]-C[:,i,j]*C[:,j,i]; m3=d[:,None]*m1.conj()
    z=Z[None]; f=lambda c,p: c[:,None]*(-z)**p
    al=[f(m2(1,2),2), f(m1[:,2],1)+f(m3[:,3],3), f(m2(0,2),2)]; ga=[f(m2(1,3),2), f(m1[:,3],1)+f(m3[:,2],3), f(m2(0,3),2)]
    be=[f(m1[:,1],1)+f(m3[:,0],3), 1+f(m2(0,1),2)+f(m2(2,3),2)+f(d,4), f(m1[:,0],1)+f(m3[:,1],3)]
    conv=lambda p,q:[sum(p[i]*q[k-i] for i in range(3) if 0<=k-i<3) for k in range(5)]
    return np.fft.fft(disc4([x-4*y for x,y in zip(conv(be,be),conv(al,ga))]),axis=1)[:,4:21]/32
def roots(C):
    c=polys(C); c=c/c[:,16:]; A=np.zeros((len(C),16,16),complex); A[:,np.arange(1,16),np.arange(15)]=1; A[:,:,15]=-c[:,:16]; return np.linalg.eigvals(A)
def oncircle(r,tol=1e-7): return abs(np.log(abs(r)))<tol
def first(C,A,ds=.004,smax=1.6):
    """'fold', 'levels' (two levels on the circle cross; this includes double eigenvalues) or '-' (no wall for s < smax)"""
    e,U=np.linalg.eigh(A); s=np.arange(0,smax,ds); r=roots(C@((U[None]*np.exp(1j*s[:,None]*e)[:,None,:])@U.conj().T))
    on=oncircle(r); n0=on[0].sum(); tr=np.sort(np.angle(r[0][on[0]])); vel=np.zeros(n0)
    for i in range(1,len(s)):
        cur=np.angle(r[i][on[i]])
        if len(cur)!=n0:                      # a fold, or two levels that are numerically off the circle just before they cross
            if on[min(i+2,len(s)-1)].sum()!=n0: return 'fold'
            tr=tr+vel; continue
        pred=tr+vel; d=np.angle(np.exp(1j*(pred[:,None]-cur[None]))); a,b=linear_sum_assignment(abs(d)); new=np.empty(n0); new[a]=pred[a]-d[a,b]
        g0=np.angle(np.exp(1j*(tr[:,None]-tr[None]))); g1=np.angle(np.exp(1j*(new[:,None]-new[None])))
        if ((g0*g1<0)&(abs(g0)<.5)&(abs(g1)<.5)).any(): return 'levels'
        vel=new-tr; tr=new
    return '-'
if __name__=="__main__":
    num,mx=int(sys.argv[1]),int(sys.argv[2]); need=[]; bad=[]
    for seed in range(num):
        rng=np.random.default_rng([23,seed]); C=haar(4,rng); ev=Counter()
        for j in range(mx):
            t=first(C,direction(rng)); ev[t]+=1
            if t=='fold': need.append(j+1); break
        else: bad.append((int(oncircle(roots(C[None]))[0].sum()),seed,dict(ev)))
    print('coins:',num,' a fold was the first wall in some direction:',len(need),' directions needed: median',int(np.median(need)),'maximum',max(need))
    print('no fold among the first walls in',mx,'directions (r, number of the coin, walls met):',bad)
    for r,seed,e in bad:
        print('coin',seed,': random walk inside the component (foldsearch.py):',walk(haar(4,np.random.default_rng([23,seed])),np.random.default_rng(1),600))
