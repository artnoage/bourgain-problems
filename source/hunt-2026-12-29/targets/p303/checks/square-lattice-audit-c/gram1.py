"""own test of the EXTENDED Gram matrix (classes E_i^(j) of non-real pairs in the empty slots) for words with i,j,i',j' in {0,1}, any r = 8..16.
x^2 = tZ - z1^2 - z2^2 - (1/2) sum S^2 ; t = s_j + 2 z_j the same for j=1,2 ; V = const * x^2."""
import numpy as np, sys, itertools, time
from lib import *
from per import *
from cross import state
def runs(st):
    n=st['n']; ty=[x[1] for x in st['re']]; th=st['th']; out=[]
    for (a,b) in st['N']:
        i=int(np.argmin(abs(th-a))); j=(i+1)%n
        if not(ty[i]=='s' and ty[j]=='s'): return None
        out.append(dict(b=(i,j),a=((i-1)%n,i) if ty[(i-1)%n]=='s' else None,c=(j,(j+1)%n) if ty[(j+1)%n]=='s' else None))
    return out
def hclass(A,m):
    """class of the real ovals in the N phase at theta=m : winding numbers (|wx|,|wy|), by following a real oval"""
    w=np.exp(1j*m); z=np.exp(1j*m/2); out=None
    # real points: F(k1,k2)=0 ; use quartic for y at given x on the unit circle
    n=2000; k1=2*np.pi*np.arange(n)/n; X=z*np.exp(1j*k1); P=A@np.array([1,w,w*w])
    al=P[:,2]@np.array([X**0,X,X*X]); be=P[:,1]@np.array([X**0,X,X*X]); ga=P[:,0]@np.array([X**0,X,X*X])
    D=np.sqrt(be*be-4*al*ga+0j); y=np.array([(-be+D)/(2*al),(-be-D)/(2*al)])/z; real=np.abs(np.abs(y)-1)<1e-7
    if not real[0].all(): return (0,1)      # x does not wind
    # follow y
    cur=y[0,0]; tot=0; 
    for i in range(1,n+1):
        c=y[:,i%n]; nx=c[np.argmin(abs(c-cur))]; tot+=np.angle(nx/cur); cur=nx
    return (1,int(round(tot/(2*np.pi))))
def data(C,wantV=True):
    st=state(C); A=st['A']; d=np.linalg.det(C); th=st['th']; R=runs(st)
    if R is None or len(R)!=2: return None
    nr=st['no']; inner=[w for w in nr if abs(w)<1]; val={}; I=[]; cl=[]
    for j,r in enumerate(R):
        for k in 'abc':
            if r[k] is None: continue
            t0=th[r[k][0]]; t1=th[r[k][1]]
            if t1<t0: t1+=2*np.pi
            pts=[(np.angle(w)-t0)%(2*np.pi)+t0 for w in nr]; val[k,j]=arcint(A,d,t0,t1,0,pts)
        a,b=st['N'][j]; I.append(Iint(C,1j*(a+b)/2-1e-6,4096,100).real); cl.append(hclass(A,(a+b)/2))
    Ip=[Iint(C,np.log(w),2048,100).real for w in inner]
    if I[0]<0: I=[-x for x in I]; Ip=[-x for x in Ip]
    z=[2*I[0],-2*I[1]]; E=[[2*(I[0]-p),2*(p-I[1])] for p in Ip]
    return dict(st=st,val=val,z=z,E=E,cl=cl,V=V(C,A) if wantV else None,R=R,n=st['n'],inner=inner)
def test(D):
    val,z,E=D['val'],D['z'],D['E']; Z=z[0]+z[1]; res=[]
    free=[(k,j) for j in (0,1) for k in 'ac' if (k,j) not in val]
    if len(free)!=len(E): return None
    n1=sum(1 for f in free if f[1]==0)
    for sub in itertools.combinations(range(len(E)),n1):
        sl=[[val[k,j] for k in 'ac' if (k,j) in val] for j in (0,1)]
        for i in range(len(E)): sl[0 if i in sub else 1].append(E[i][0 if i in sub else 1])
        s=[sl[j][0]+2*val['b',j]+sl[j][1] for j in (0,1)]; t=[s[j]+2*z[j] for j in (0,1)]
        x2=t[0]*Z-z[0]**2-z[1]**2-.5*sum(x*x for y in sl for x in y); res.append((t[0]/t[1]-1,x2/D['V'] if D['V'] else x2))
    return res
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); rwant=int(sys.argv[2]); cnt=0; tot=0
    while cnt<int(sys.argv[3]):
        C=haar(rng); st=state(C)
        if st is None or st['n']!=rwant or len(st['N'])!=2: continue
        try: D=data(C)
        except Exception as e: print("err",e); continue
        if D is None: continue
        tot+=1; T=test(D)
        w=''.join(x[1] for x in st['re'])
        if T is None: print(rwant,w,"long word"); continue
        cnt+=1; print(rwant,w,D['cl'],"t1/t2-1, x2/V:",[(round(a,6),round(b,5)) for a,b in T],flush=True)
