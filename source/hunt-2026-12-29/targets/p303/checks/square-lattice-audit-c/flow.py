"""follow the flow of Section 8.2 in coin space: x_+ constant, x_- -> cosh(rho) y + sinh(rho) e, by Newton inversion of the period map. Reports the wall at which the coin leaves its component."""
import numpy as np, sys, time, itertools
from fractions import Fraction as Fr
from lib import *
from flowlib import *
from gram1 import hclass
import corner as cn
BAS=[]
for i in range(4):
    H=np.zeros((4,4),complex); H[i,i]=1; BAS.append(H)
    for j in range(i):
        H=np.zeros((4,4),complex); H[i,j]=H[j,i]=2**-.5; BAS.append(H); H=np.zeros((4,4),complex); H[i,j]=1j*2**-.5; H[j,i]=-1j*2**-.5; BAS.append(H)
def integers(st,val,sl):
    cl=[hclass(st['A'],m) for m in st['mid']]; md=[0 if 0 in c else (1 if c[0]*c[1]>0 else -1) for c in cl]; mu=[md[0],-md[1]]; x=xvec(val,sl); x=x/np.sqrt(Qf(x)); best=[]
    for m in itertools.product(range(-2,3),repeat=4):
        if any(sl[i][0]=='E' and abs(m[i]-mu[i//2])!=1 for i in range(4)): continue
        q=sum(a*a for a in m); s=sum(mu); rhs=2-mu[0]**2-mu[1]**2
        nus=[k/2 for k in range(-8,9)] if s==0 and q==2*rhs else ([] if s==0 else [(q/2-rhs)/(2*s)])
        for nu in nus:
            mb=[nu-mu[j]-(m[2*j]+m[2*j+1])/2 for j in (0,1)]
            if any(abs(b-round(b))>1e-9 for b in mb): continue
            sj=[x[2*j]+x[2*j+1]+2*x[4+j] for j in (0,1)]; r=sum((nu-mu[j])*sj[j] for j in (0,1))+sum(a*b for a,b in zip(m,x[:4]))-2*nu*x[8]; best.append((abs(r),tuple(mu),m,Fr(nu).limit_denominator(4)))
    best.sort(key=lambda t:t[0]); return cl,best[:3]
def fvec(C,prev,sl,mk,pk):
    st=struct(C,prev)
    if st is None or st['n']!=prev['n'] or st['ij']!=prev['ij']: return None,None
    v=periods(st,prev)
    try: x=xvec(v,sl); s=np.sqrt(Qf(x)); return st,np.array([v[k]/s for k in mk]+[v[k]/s for k in pk])
    except Exception: return None,None
def closest(st):
    n=st['n']; out=[]
    for i in range(n):
        j=(i+1)%n; g=(st['th'][j]-st['th'][i])%(2*np.pi); d=min(np.abs(np.exp(1j*st['re'][i][2])-np.exp(1j*(st['re'][j][2]+t))).max() for t in (0,np.pi)); out.append((g,st['ty'][i]+st['ty'][j],d))
    return sorted(out)[:2]
def flow(C,e,verbose=True,dr=0.05,rmax=6.0,xpath=None):
    st=struct(C); val=periods(st); sl=slots(st); mk=sl+['b1','b2','z1','z2']; pk=[k for k in st['pl']]+['g1','g2']+[k for k in val if k[0]=='F' and k[-1]=='1']
    x0=xvec(val,sl); x0=x0/np.sqrt(Qf(x0)); _,f0=fvec(C,st,sl,mk,pk); plus=f0[len(mk):]
    if xpath is None:
        sh=-Qf(x0,e); r0=np.arcsinh(sh); y=(x0-sh*e)/np.cosh(r0); xp=lambda r: np.cosh(r0+r)*y+np.sinh(r0+r)*e
    else: xp=xpath
    r=0.0; J=None; h=1e-5; cur=st; fc=f0; Cc=C; hist=[]; sv=None
    while r<rmax:
        J=np.zeros((len(f0),16)); ok=True
        for k,B in enumerate(BAS):
            s1,f1=fvec(Cc@expi(B,h),cur,sl,mk,pk)
            if f1 is None: s1,f1=fvec(Cc@expi(B,-h),cur,sl,mk,pk); f1=None if f1 is None else 2*fc-f1
            if f1 is None: ok=False;break
            J[:,k]=(f1-fc)/h
        if not ok: break
        sv=np.linalg.svd(J,compute_uv=False)
        Ji=np.linalg.pinv(J,rcond=sv[9]/sv[0]*.3 if sv[9]/sv[0]>1e-6 else 1e-6); done=False
        while dr>2e-5:
            tgt=np.concatenate([xp(r+dr)[:8],plus]); C1=Cc; f=fc; stt=cur; good=False
            for it in range(6):
                dH=Ji@(tgt-f)
                if np.linalg.norm(dH)>0.3: break
                C1=C1@expi(sum(a*b for a,b in zip(dH,BAS)),1.0); stt,f=fvec(C1,cur,sl,mk,pk)
                if f is None: break
                if np.abs(tgt-f).max()<1e-5: good=True;break
            if good: done=True;break
            dr/=2
        if not done: break
        u,_,v=np.linalg.svd(C1); C1=u@v; r+=dr; Cc=C1; cur=stt; fc=f; hist.append((r,cur['n'],closest(cur)))
        if verbose: print("  rho+%.4f"%r,"dr %.4f"%dr,"cond %.1e"%(sv[9]/sv[0]),"sv11 %.1e"%(sv[10]/sv[0]),"closest",[(round(a,5),b,round(c,4)) for a,b,c in closest(cur)],flush=True)
        dr=min(dr*1.6,0.1)
    return r,Cc,cur,hist
def flowrays(mu,m,nu,typ):
    B=cn.nullspace(cn.relations(mu,m,nu)); W=cn.walls(mu,typ); R=cn.rays(B,W); return [r for r in R if cn.Q(r)<0]
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); want=int(sys.argv[2]); num=int(sys.argv[3]); verb=len(sys.argv)>4; k=0
    while k<num:
        C=haar(rng); st=struct(C)
        if st is None or st['n']!=want: continue
        val=periods(st); sl=slots(st)
        if sl is None: continue
        k+=1; cl,b=integers(st,val,sl); 
        if b[0][0]>1e-4: print("integers failed",cl,b); continue
        _,mu,m,nu=b[0]; typ=''.join('R' if s[0]!='E' else 'E' for s in sl); R=flowrays(mu,m,nu,typ)
        if not R: print("no flow ray",mu,m,nu,typ); continue
        i=rng.integers(len(R)); e=np.array([float(a) for a in R[i]]); e=e/np.sqrt(-Qf(e)); t=time.time()
        print("coin",k,"r",st['n'],"word",st['ij'],"classes",cl,"mu",mu,"m",m,"nu",nu,typ,"res %.1e"%b[0][0],"#rays",len(R),"e:",[str(a) for a in R[i]],flush=True)
        r,Cc,cur,hist=flow(C,e,verb); L=closest(cur); print("   EXIT at rho+%.4f"%r,"closest levels:",[(round(a,6),b,round(c,4)) for a,b,c in L],"=> ","FOLD" if L[0][0]<2e-3 and L[0][1] in('se','es') and L[0][2]<0.5 else "OTHER","%.0fs"%(time.time()-t),flush=True)
