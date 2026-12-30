"""period vector of a coin (values of omega_- and omega_+ on the geometric classes) and Newton inversion of the period map; own code."""
import numpy as np
from lib import *
GLx,GLw=np.polynomial.legendre.leggauss(60)
RLx,RLw=np.polynomial.legendre.leggauss(80)
def agm(a,b):
    for _ in range(40):
        a,b=(a+b)/2,np.sqrt(a*b); s=np.abs(a-b)>np.abs(a+b); b=np.where(s,-b,b)
        if np.all(np.abs(a-b)<=1e-15*np.abs(a)): break
    return a
def per_rv(A,d,th):
    """arrays (|per_v|,|per_r|) at w=exp(i th)"""
    w=np.exp(1j*th); z=np.exp(.5j*th); P=np.einsum('ijn,nm->ijm',A,np.array([w**0,w,w*w])); a,b,c=P[:,2],P[:,1],P[:,0]; Q=np.zeros((5,len(w)),complex)
    for i in range(3):
        for j in range(3): Q[i+j]+=b[i]*b[j]-4*a[i]*c[j]
    e,dd,c,b,a=[Q[j]*z**(j-2)/(w*w*d) for j in range(5)]
    I=12*a*e-3*b*dd+c*c; J=72*a*c*e+9*b*c*dd-27*a*dd*dd-27*e*b*b-2*c**3; g2=(I/12).real; g3=(-J/432).real; out=[]
    for sg in (1,-1):
        M=np.zeros((len(w),3,3)); M[:,1,0]=M[:,2,1]=1; M[:,0,2]=sg*g3/4; M[:,1,2]=g2/4; r=np.linalg.eigvals(M).astype(complex)
        im=np.abs(r.imag)<1e-9*np.abs(r).max(1)[:,None]; k=np.argmax(np.where(im,r.real,-np.inf),1); e1=r[np.arange(len(w)),k].real+0j
        o=np.array([[r[i,j] for j in range(3) if j!=k[i]] for i in range(len(w))]); out.append(np.pi/np.abs(agm(np.sqrt(e1-o[:,0]),np.sqrt(e1-o[:,1]))))
    return out
def arc(A,d,t0,t1,which,sing=()):
    if t1<t0: t1+=2*np.pi
    pts=[t0]+sorted(t for t in [((s-t0)%(2*np.pi))+t0 for s in sing] if t0+1e-6<t<t1-1e-6)+[t1]; tot=0
    u=(1+GLx)/2; su=u**3*(10-15*u+6*u*u); ds=30*u*u*(1-u)**2*GLw/2
    th=np.concatenate([a+(b-a)*su for a,b in zip(pts,pts[1:])]); wt=np.concatenate([(b-a)*ds for a,b in zip(pts,pts[1:])])
    return float(wt@per_rv(A,d,th)[which])
def _W(A,z,n):
    k=2*np.pi*(np.arange(n)+.5)/n; X=z[:,None]*np.exp(1j*k)[None]; P=np.einsum('ijn,nm->ijm',A,np.array([z**0,z**2,z**4]))
    pw=np.array([X**0,X,X*X]); al=np.einsum('im,imn->mn',P[:,2],pw); be=np.einsum('im,imn->mn',P[:,1],pw); ga=np.einsum('im,imn->mn',P[:,0],pw)
    D=np.sqrt(be*be-4*al*ga); y1=(-be+D)/(2*al); y2=(-be-D)/(2*al); az=np.abs(z)[:,None]; i1=np.abs(y1)<az; i2=np.abs(y2)<az
    v=(X*np.where(i1&~i2,1/D,np.where(i2&~i1,-1/D,0))); return v.mean(1),v[:,::2].mean(1)
def Ival(C,A,lw1,sq,n=128,far=18.0):
    u=(1+RLx)/2; t=far*u**3; wt=RLw/2*far*3*u**2; lw=lw1-t; z=np.exp(lw/2); B=A.transpose(1,0,2); todo=np.arange(len(z)); m=np.zeros(len(z),complex)
    while len(todo) and n<=16384:
        e=[]
        for M in (A,B):
            m1,m2=_W(M,z[todo],n); e.append((np.abs(wt[todo]*(m1-m2)*z[todo]**2),m1))
        better=e[0][0]<=e[1][0]; m[todo]=np.where(better,e[0][1],e[1][1]); err=np.minimum(e[0][0],e[1][0]); todo=todo[err>1e-10]; n*=2
    return complex(np.sum(wt*2j*np.pi*z*z*sq*m))
def cyc(a,b): return abs(np.angle(np.exp(1j*(a-b))))
def struct(C,prev=None):
    A=coeffs(C); d=np.linalg.det(C); re,no=crit(C,A); n=len(re)
    if n%2 or n<8: return None
    th=[x[0] for x in re]; ty=[x[1] for x in re]; N=[i for i in range(n) if ty[i]=='s' and ty[(i+1)%n]=='s' and isN(A,th[i]+((th[(i+1)%n]-th[i])%(2*np.pi))/2)]   # phase i = (i,i+1)
    if len(N)!=2: return None
    mid=lambda i:(th[i]+((th[(i+1)%n]-th[i])%(2*np.pi))/2)
    if prev is not None:
        if cyc(mid(N[1]),prev['mid'][0])<cyc(mid(N[0]),prev['mid'][0]): N=N[::-1]
    L=[]
    for j in (0,1):
        i=(N[j]+1)%n; l=[i]
        while i!=N[1-j]: i=(i+1)%n; l.append(i)
        L.append(l)
    cl={'b1':(N[0],(N[0]+1)%n),'b2':(N[1],(N[1]+1)%n)}; pl={}; G=[]; ij=[]
    for j in (0,1):
        l=L[j]; t=[ty[i] for i in l]; pos=1; i=0
        while t[pos:pos+2]==['s','e']: pos+=2; i+=1
        rest=t[pos:]
        jj=(len(rest)-3)//2
        if rest!=['e']+['e']+['e','s']*jj+['s']: return None
        ij+= [i,jj]; G.append((l[pos],l[pos+1])); pl['db%d'%(j+1)]=(l[pos],l[pos+1])
        if t[pos-1]=='e': pl['da%d'%(j+1)]=(l[pos-1],l[pos])
        if t[pos+2]=='e': pl['dc%d'%(j+1)]=(l[pos+1],l[pos+2])
        if t[1]=='s': cl['c%d'%(j+1)]=(l[0],l[1])
        if t[-2]=='s': cl['a%d'%(2-j)]=(l[-2],l[-1])
    inner=[w for w in no if abs(w)<1]
    if prev is not None and len(prev['inner'])==len(inner):
        rem=list(inner); out=[]
        for p in prev['inner']:
            k=int(np.argmin([abs(np.log(q/p)) for q in rem])); out.append(rem.pop(k))
        inner=out
    m2=lambda t:th[t[0]]+((th[t[1]]-th[t[0]])%(2*np.pi))/2
    return dict(C=C,A=A,d=d,re=re,no=no,n=n,th=th,ty=ty,cl=cl,pl=pl,mid=(m2(cl['b1']),m2(cl['b2'])),gmid=tuple(m2(g) for g in G),ij=tuple(ij),inner=inner,sq=None)
def periods(st,prev=None):
    C,A,d,th=st['C'],st['A'],st['d'],st['th']; sing=[np.angle(w) for w in st['no'] if abs(np.log(abs(w)))<.7]
    sq=np.sqrt(d+0j)
    if prev is not None and abs(sq-prev['sq'])>abs(sq+prev['sq']): sq=-sq
    st['sq']=sq; val={}
    for k,(i,j) in st['cl'].items(): val[k]=arc(A,d,th[i],th[j],0,sing)
    for k,(i,j) in st['pl'].items(): val[k]=arc(A,d,th[i],th[j],1,sing)
    IN=[Ival(C,A,1j*t-1e-7,sq).real for t in st['mid']]; IG=[Ival(C,A,1j*t-1e-7,sq).imag for t in st['gmid']]; Ip=[Ival(C,A,np.log(w),sq) for w in st['inner']]
    s=1 if IN[0]>0 else -1; g=1 if IG[0]>0 else -1
    val['z1']=2*s*IN[0]; val['z2']=-2*s*IN[1]; val['g1']=2*g*IG[0]; val['g2']=-2*g*IG[1]
    for k,p in enumerate(Ip):
        val['E%d1'%k]=2*s*(IN[0]-p.real); val['E%d2'%k]=2*s*(p.real-IN[1]); val['F%d1'%k]=2*g*(IG[0]-p.imag); val['F%d2'%k]=2*g*(p.imag-IG[1])
    return val
def slots(st):
    """distribution of the non-real pairs over the empty slots; returns list of 4 names (a1,c1,a2,c2)"""
    out=[]; k=0; 
    for s in ('a1','c1','a2','c2'):
        if s in st['cl']: out.append(s)
        else:
            if k>=len(st['inner']): return None
            out.append('E%d%s'%(k,s[1])); k+=1
    return out if k==len(st['inner']) else None
def xvec(val,sl):
    v=[val[s] for s in sl]+[val['b1'],val['b2'],val['z1'],val['z2']]; t=v[0]+v[1]+2*v[4]+2*v[6]; return np.array(v+[t])
def Qf(x,y=None):
    y=x if y is None else y
    return (x[8]*(y[6]+y[7])+y[8]*(x[6]+x[7]))/2-x[6]*y[6]-x[7]*y[7]-x[:4]@y[:4]/2
if __name__=="__main__":
    import sys,time
    rng=np.random.default_rng(int(sys.argv[1])); want=int(sys.argv[2]); k=0
    while k<3:
        C=haar(rng); st=struct(C)
        if st is None or st['n']!=want: continue
        k+=1; t=time.time(); val=periods(st); sl=slots(st); print(st['n'],st['ij'],{a:round(b,4) for a,b in val.items()},"%.3fs"%(time.time()-t))
        if sl: x=xvec(val,sl); print("  V=%.6f"%Qf(x),"t2-t1=%.2e"%(val[sl[2]]+val[sl[3]]+2*val['b2']+2*val['z2']-x[8]))
