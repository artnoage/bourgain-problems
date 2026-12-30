"""like r6.py, for gramwall3.py (quotas 2/4): prints the critical points in double precision and the 60-digit result for every coin with r = want, and for the coins numbered in the list"""
from gramwall2 import *
import badcheck2 as bc, mpmath as mp, sys
def show(n,fam,C,pt,a):
    print('coin',n,'family',fam,'types',a[1],'r (double)',a[2],'dist %.3e'%a[3],'mp fallback',a[4].mp)
    for X,Y,w,e in sorted(a[4].cp,key=lambda t:np.angle(t[2])): print('   |w|-1 %.2e arg %.6f |X|-1 %.2e |Y|-1 %.2e err %.1e'%(abs(w)-1,np.angle(w),abs(X)-1,abs(Y)-1,e))
    N_,nr,types,both,dist,non=bc.full(C,pt)
    print('60 digits: critical points',N_,'real',nr,'both sides',both,'word types',' '.join(t for t,_ in types),'shortest phase',mp.nstr(min(l for _,l in types),5),'dist',mp.nstr(dist,5),non,flush=True)
if __name__=='__main__':
    seed,N,q8,q=map(int,sys.argv[1:5]); nums=set(map(int,sys.argv[5:])); rng=np.random.default_rng(seed); seen={}; n=0
    while n<N:
        fam=1+int(rng.random()<0.5); C,pt=wallcoin(rng,fam)
        if not balanced(C,0.2): continue
        a=analyse3(C,pt)
        if a is None or a[3]<0.02 or a[0]!=2: continue
        ty=a[1][0]; r=a[2]
        if seen.get((ty,r),0)>=(q8 if r==8 else q): continue
        H=sum(rng.normal()*h for h in BASIS); n+=1; seen[(ty,r)]=seen.get((ty,r),0)+1
        if r<8 or n in nums: show(n,fam,C,pt,a)
    print(seen)
