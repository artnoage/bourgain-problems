"""gramwall.py with a better choice of the point w1 of the N-/G-phase (ray far from the non-real levels); errors of I are printed"""
from wall3 import *
from i4 import BASIS
from scipy.linalg import expm
from gramcheck import *
import robustW
def bestpoint(K,a,b,P=None):
    lev=[w for *_,w in [(0,0,c[2]) for c in K.cp]]
    best=None
    for t in np.linspace(0.08,0.92,43):
        w1=np.exp(1j*(a+(b-a)*t)); d=min(min(abs(s*w1-w) for s in np.linspace(0.3,1,71)) for w in lev)
        if best is None or d>best[0]: best=(d,w1)
    return best[1]
def per2(K,letter,which,part):
    P=Per(K); L=K.word(); n=len(L); idx=[i for i in range(n) if L[i][1]==letter]; out={}; err=0; IN=[]
    for j,i in enumerate(idx,1):
        a,b=L[i][2]; I,e=Iacc(P,bestpoint(K,a,b)); err=max(err,e); IN.append(I)
        out['h%d'%j]=4*np.pi*abs(part(I)); out['b%d'%j]=adint(P,a,b,which)
        im=(i-1)%n; ip=(i+1)%n; ch='s' if letter=='N' else 'e'
        if L[im][0]==ch: out['a%d'%j]=adint(P,*L[im][2],which)
        if L[(i+2)%n][0]==ch: out['c%d'%j]=adint(P,*L[ip][2],which)
    ps=[w for X,Y,w in K.complex_crit() if abs(w)<1]
    for k,w in enumerate(ps,1):
        I,e=Iacc(P,w); err=max(err,e)
        for j in (1,2): out['R%d_%d'%(k,j)]=4*np.pi*abs(part(IN[j-1]-I))
    return out,err,len(ps)
def test(K):
    om,e1,Pn=per2(K,'N','v',lambda t:t.imag); op,e2,_=per2(K,'G','r',lambda t:t.real)
    nm,pm_,sm,bm=norm2(om,Pn); np_,pp,sp,bp=norm2(op,Pn)
    if nm is None or np_ is None: return None
    d=max([abs(x-y)/(1+abs(y)) for x,y in list(pm_.values())+list(pp.values())])
    return abs(nm-np_)/nm,d,max(e1,e2),(int(sm[0]),int(sm[1])),om,op,Pn
if __name__=='__main__':
    import sys
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); eps=float(sys.argv[3]); seen={}; n=0
    while n<N:
        fam=1+int(rng.random()<0.5); C,pt=wallcoin(rng,fam)
        if not balanced(C,0.2): continue
        a=analyse3(C,pt)
        if a is None or a[3]<0.02 or a[0]!=2: continue
        ty=a[1][0]; r=a[2]
        if seen.get((ty,r),0)>=(4 if r==8 else 8): continue
        H=sum(rng.normal()*h for h in BASIS); H/=np.linalg.norm(H); w1=a[5]; line=[]
        for t in (-eps,eps):
            K=Coin2(a[4].C@expm(1j*t*H))
            if K.dup: line.append('dup'); continue
            near=sorted([(abs(w-w1),abs(w)-1) for X,Y,w in K.complex_crit()])[:2]
            try:
                x=test(K)
                line.append('dim' if x is None else '|w_p|-1 %.1e: d(omega^2) %.1e pred %.1e err(I) %.1e'%(near[0][1],x[0],x[1],x[2]))
            except Exception as ex: line.append(repr(ex)[:60])
        n+=1; seen[(ty,r)]=seen.get((ty,r),0)+1; print('type',ty,'r',r,'fam',fam,' || '.join(line),flush=True)
    print(seen)
