"""Lemma R2 for many coins; every coin which fails in double precision is recomputed with 50-digit critical levels and a composite quadrature.
usage: r2final2.py seed num"""
import sys, itertools
import numpy as np
from lib import *
from flowlib import struct, periods, slots, xvec, _W, per_rv
from gram1 import hclass
from gram2 import corner
from r2final_f import roots_y
from mplev import levels_mp
G,W=np.polynomial.legendre.leggauss(40)
def Icomp(A,sq,lw1,nseg=20):
    e=np.r_[0,18*2.0**(-np.arange(nseg)[::-1])]; tot=0; B=A.transpose(1,0,2)
    for a,b in zip(e,e[1:]):
        t=a+(b-a)*(1+G)/2; wt=W*(b-a)/2; lw=lw1-t; z=np.exp(lw/2); n=256; todo=np.arange(len(z)); m=np.zeros(len(z),complex)
        while len(todo) and n<=2**17:
            r=[_W(M,z[todo],n) for M in (A,B)]; er=[abs(x[0]-x[1]) for x in r]; k=er[0]<=er[1]; m[todo]=np.where(k,r[0][0],r[1][0]); todo=todo[np.minimum(*er)>1e-11]; n*=2
        tot+=np.sum(wt*2j*np.pi*z*z*sq*m)
    return tot
def arcq(A,d,t0,t1,which,sing):
    if t1<t0: t1+=2*np.pi
    pts=[t0]+sorted(t for t in [((s-t0)%(2*np.pi))+t0 for s in sing] if t0+1e-9<t<t1-1e-9)+[t1]; g,w=np.polynomial.legendre.leggauss(30); tot=0
    for a,b in zip(pts,pts[1:]):
        m=(a+b)/2; e=np.r_[0,2.0**(-np.arange(36)[::-1])]
        for s0,sg in ((a,1),(b,-1)):
            for u,v in zip(e,e[1:]): x=u+(v-u)*(1+g)/2; tot+=(w*(v-u)/2*(m-a))@per_rv(A,d,s0+sg*x*(m-a))[which]
    return tot
def solve(x,mu,m):
    un=[i for i in range(4) if m[i] is None]; res=[]
    for ms in itertools.product(range(-3,4),repeat=len(un)):
        mm=list(m)
        for i,v in zip(un,ms): mm[i]=v
        for n2 in range(-8,9):
            nu=n2/2
            if abs(.5*sum(v*v for v in mm)-(2+2*nu*sum(mu)-mu[0]**2-mu[1]**2))>1e-9 or any(abs((nu-mu[j]-(mm[2*j]+mm[2*j+1])/2)%1)>1e-9 for j in (0,1)): continue
            res.append((abs(sum(mm[i]*x[i] for i in range(4))-sum(mu)*x[8]-2*sum((nu-mu[j])*x[6+j] for j in (0,1)))/x[8],nu,tuple(mm)))
    return sorted(res)
def graph(A,th,c):
    sw=(c==(0,1))
    for n in (720,7200,72000,720000):
        x=np.exp(2j*np.pi*np.arange(n)/n); y0=roots_y(A,np.exp(1j*th),x,sw); y1=roots_y(A,np.exp(1j*th-1e-9),x,sw); mod=np.abs(np.abs(y0)-1).max(); inn=np.where(np.abs(y1[0])<np.abs(y1[1]),y1[0],y1[1])
        near=np.minimum(np.abs(inn-y0[0]),np.abs(inn-y0[1])).max(); gap=np.abs(y0[0]-y0[1]).min(); jump=np.abs(np.diff(np.r_[inn,inn[0]])).max()
        if mod<1e-5 and near<.1*gap and jump<.5*gap: return True      # inner root stays on one oval
    return False
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); num=int(sys.argv[2]); k=0; st1=st2=bad=skip=0; g_ok=0; w1=w2=0; sec=[]; rr={}
    while k<num:
        C=haar(rng); st=struct(C)
        if st is None: continue
        k+=1; A=st['A']; cl=[hclass(A,m) for m in st['mid']]; g=all(graph(A,st['mid'][j],cl[j]) for j in (0,1)); g_ok+=g
        if not g: print("graph test undecided",cl,flush=True); np.save('runs/graph_%s_%d.npy'%(sys.argv[1],k),C)
        sl=slots(st)
        om=[0 if 0 in c else c[0]*c[1] for c in cl]; mu=[om[0],-om[1]]
        def ms(inner_corner):
            m=[None]*4
            for i,s in enumerate(sl):
                if s[0]=='E': c=inner_corner[int(s[1:-1])]; m[i]=mu[i//2]-(1 if c in('SW','NE') else -1)*(1 if i<2 else -1)
            return m
        if sl is not None:
            x=xvec(periods(st),sl); R=solve(x,mu,ms([corner(A,p) for p in st['inner']]))
            if R and R[0][0]<1e-6: st1+=1; w1=max(w1,R[0][0]); sec.append(next((q[0] for q in R if q[0]>1e-5),9)); rr[st['n']]=rr.get(st['n'],0)+1; continue
        L=levels_mp(C); real=[l for l in L if abs(l[3])<1e-25]; inner=[l for l in L if l[3]<-1e-25]
        if len(real)!=st['n']: skip+=1; print("double precision gave wrong r:",st['n'],"->",len(real),flush=True); continue
        th=[float(np.angle(complex(l[0]))%(2*np.pi)) for l in real]; d=st['d']; sq=np.sqrt(d+0j); sing=[float(np.angle(complex(l[0]))) for l in inner if l[3]>-.7]
        val={}
        for key,(i,j) in st['cl'].items(): val[key]=arcq(A,d,th[i],th[j],0,sing)
        IN=[Icomp(A,sq,1j*t-1e-10).real for t in st['mid']]; s=1 if IN[0]>0 else -1; val['z1']=2*s*IN[0]; val['z2']=-2*s*IN[1]
        for i,l in enumerate(inner): I=Icomp(A,sq,complex(np.log(complex(l[0])))).real; val['E%d1'%i]=2*s*(IN[0]-I); val['E%d2'%i]=2*s*(I-IN[1])
        x=xvec(val,sl); R=solve(x,mu,ms([('S' if l[2]<1 else 'N')+('W' if l[1]<1 else 'E') for l in inner]))
        if R and R[0][0]<1e-5: st2+=1; w2=max(w2,R[0][0]); sec.append(next((q[0] for q in R if q[0]>1e-5),9)); rr[st['n']]=rr.get(st['n'],0)+1
        else: bad+=1; print("NO INTEGERS",st['n'],cl,mu,R[:2],flush=True); np.save('runs/bad_%s_%d.npy'%(sys.argv[1],k),C)
    print("coins",k,"by r",rr,"| graph test ok",g_ok,"| integers found: double precision",st1,"(max residual %.1e)"%w1,", 50 digits",st2,"(max residual %.1e)"%w2,"| wrong r in double precision",skip,"| failures",bad,"| next residual: min %.1e median %.1e"%(min(sec),np.median(sec)))
