"""The coin of gramwall2.py (seed 7) that was counted with r = 6 real critical points in double precision: 60-digit check."""
from gramwall2 import *
import badcheck2 as bc, mpmath as mp
def find(seed,N,want=6):
    rng=np.random.default_rng(seed); seen={}; n=0; out=[]
    while n<N:
        fam=1+int(rng.random()<0.5); C,pt=wallcoin(rng,fam)
        if not balanced(C,0.2): continue
        a=analyse3(C,pt)
        if a is None or a[3]<0.02 or a[0]!=2: continue
        ty=a[1][0]; r=a[2]
        if seen.get((ty,r),0)>=(4 if r==8 else 8): continue
        H=sum(rng.normal()*h for h in BASIS); n+=1; seen[(ty,r)]=seen.get((ty,r),0)+1
        if r==want: out.append((n,fam,C,pt,a,H/np.linalg.norm(H)))
    return out,seen
if __name__=='__main__':
    o,seen=find(7,40); print(seen)
    for n,fam,C,pt,a,H in o:
        print('coin',n,'family',fam,'types',a[1],'r (double)',a[2],'dist',a[3])
        K=a[4]
        for X,Y,w,e in sorted(K.cp,key=lambda t:np.angle(t[2])): print('   |w|-1 %.2e arg %.6f |X|-1 %.2e |Y|-1 %.2e err %.1e'%(abs(w)-1,np.angle(w),abs(X)-1,abs(Y)-1,e))
        N_,nr,types,both,dist,non=bc.full(C,pt)
        print('60 digits: critical points',N_,'real',nr,'both sides',both,'word types',' '.join(t for t,_ in types),'shortest phase',mp.nstr(min(l for _,l in types),5),non)
