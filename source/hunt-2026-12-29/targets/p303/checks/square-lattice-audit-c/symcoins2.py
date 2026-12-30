"""Coins with a symmetry (classes as in symcoins.py): Lemma 7.2 with mu_j, m_E determined independently from the geometry (as in r2final2.py of my first audit); coins which fail in double precision
are recomputed with 50-digit critical levels.  Coins with two equal real critical levels (difference < 1e-5) are not in G and are skipped.  usage: symcoins2.py seed num classes"""
import sys,os
OLD=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,OLD); os.chdir(OLD)
import numpy as np, collections, warnings; warnings.filterwarnings('ignore')
src=open(os.path.dirname(os.path.abspath(__file__))+'/symcoins.py').read().split("rng=np.random.default_rng")[0]; exec(src)
from r2final2 import *
import flowlib
def _W(A,z,n):
    """as flowlib._W, with the nodes shifted by 0.137 instead of 1/2: for coins with the symmetry k -> -k the integrand is even, and with the shift 1/2 the rules with n and n/2 nodes have the same leading error, so that the error estimate fails"""
    k=2*np.pi*(np.arange(n)+.137)/n; X=z[:,None]*np.exp(1j*k)[None]; P=np.einsum('ijn,nm->ijm',A,np.array([z**0,z**2,z**4]))
    pw=np.array([X**0,X,X*X]); al=np.einsum('im,imn->mn',P[:,2],pw); be=np.einsum('im,imn->mn',P[:,1],pw); ga=np.einsum('im,imn->mn',P[:,0],pw)
    D=np.sqrt(be*be-4*al*ga); y1=(-be+D)/(2*al); y2=(-be-D)/(2*al); az=np.abs(z)[:,None]; i1=np.abs(y1)<az; i2=np.abs(y2)<az
    v=(X*np.where(i1&~i2,1/D,np.where(i2&~i1,-1/D,0))); return v.mean(1),v[:,::2].mean(1)
flowlib._W=_W
def Icomp(A,sq,lw1,pts=(),nseg=20):
    """as in r2final2.py, with refinement at the points t = pts of the ray (levels of non-real critical points close to the ray)"""
    e=set(np.r_[0,18*2.0**(-np.arange(nseg)[::-1])])
    for t0 in pts:
        for q in 2.0**(-np.arange(16.)): e|={t0+q,t0-q}
    e=np.array(sorted(a for a in e if 0<=a<=18)); tot=0; B=A.transpose(1,0,2)
    for a,b in zip(e,e[1:]):
        if b-a<1e-13: continue
        t=a+(b-a)*(1+G)/2; wt=W*(b-a)/2; lw=lw1-t; z=np.exp(lw/2); n=256; todo=np.arange(len(z)); m=np.zeros(len(z),complex)
        while len(todo) and n<=2**17:
            r=[_W(M,z[todo],n) for M in (A,B)]; er=[abs(x[0]-x[1]) for x in r]; k=er[0]<=er[1]; m[todo]=np.where(k,r[0][0],r[1][0]); todo=todo[np.minimum(*er)>1e-11]; n*=2
        tot+=np.sum(wt*2j*np.pi*z*z*sq*m)
    return tot
def check(C):
    st=struct(C)
    if st is None: return ('skip',None,None,None)
    th0=np.sort(np.array(st['th'])%(2*np.pi)); gap=np.min(np.diff(np.concatenate([th0,[th0[0]+2*np.pi]])))
    if gap<1e-5: return ('skip',None,None,None)
    A=st['A']; cl=[hclass(A,m) for m in st['mid']]; sl=slots(st); om=[0 if 0 in c else c[0]*c[1] for c in cl]; mu=[om[0],-om[1]]
    def ms(ic):
        m=[None]*4
        for i,s in enumerate(sl):
            if s[0]=='E': c=ic[int(s[1:-1])]; m[i]=mu[i//2]-(1 if c in('SW','NE') else -1)*(1 if i<2 else -1)
        return m
    if sl is not None:
        x=xvec(periods(st),sl); R=solve(x,mu,ms([corner(A,p) for p in st['inner']]))
        if R and R[0][0]<1e-6: return ('double',R[0][0],st['n'],min(x[6],x[7])/np.sqrt(Qf(x)))
    L=levels_mp(C); real=[l for l in L if abs(l[3])<1e-25]; inner=[l for l in L if l[3]<-1e-25]
    if len(real)!=st['n'] or sl is None: return ('wrong r',None,len(real),None)
    th=[float(np.angle(complex(l[0]))%(2*np.pi)) for l in real]; d=st['d']; sq=np.sqrt(d+0j); sing=[float(np.angle(complex(l[0]))) for l in inner if l[3]>-.7]; val={}
    for key,(i,j) in st['cl'].items(): val[key]=arcq(A,d,th[i],th[j],0,sing)
    rad=[-l[3] for l in inner]; IN=[Icomp(A,sq,1j*t-1e-10,rad).real for t in st['mid']]; s=1 if IN[0]>0 else -1; val['z1']=2*s*IN[0]; val['z2']=-2*s*IN[1]
    for i,l in enumerate(inner): I=Icomp(A,sq,complex(np.log(complex(l[0]))),[a+l[3] for a in rad]).real; val['E%d1'%i]=2*s*(IN[0]-I); val['E%d2'%i]=2*s*(I-IN[1])
    x=xvec(val,sl); R=solve(x,mu,ms([('S' if l[2]<1 else 'N')+('W' if l[1]<1 else 'E') for l in inner]))
    return ('50 digits' if R and R[0][0]<1e-5 else 'BAD',R[0][0] if R else 9.,st['n'],min(x[6],x[7])/np.sqrt(Qf(x)))
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); num=int(sys.argv[2])
    for name in sys.argv[3].split(','):
        c=collections.Counter(); rr=collections.Counter(); w=collections.defaultdict(float); hid=9.
        for i in range(num):
            C=gen[name](rng)
            try: t,res,n,h=check(C)
            except Exception as e: t,res,n,h='exception '+str(e)[:40],None,None,None
            c[t]+=1
            if h is not None: rr[n]+=1; w[t]=max(w[t],res); hid=min(hid,h)
            if t=='BAD': np.save(OLD+'/runs/symbad_%s_%d.npy'%(name,i),C)
        print(name,"coins",num,dict(c),"r:",dict(sorted(rr.items())),"max residual",{k:'%.1e'%v for k,v in w.items()},"min (x_-,h_j) %.4f"%hid,flush=True)
