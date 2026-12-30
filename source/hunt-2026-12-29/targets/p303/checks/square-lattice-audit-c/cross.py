"""find events: a non-real pair of critical levels crosses |w|=1 inside an N-phase while the real critical levels keep number, order, types (stay in U)."""
import numpy as np, sys, time
from collections import Counter
from lib import *
def state(C):
    A=coeffs(C); re,no=crit(C,A); n=len(re)
    if (n%2) or n<8: return None
    th=np.array([x[0] for x in re]); s=[];N=[]
    for i in range(n):
        nx=th[(i+1)%n]+(2*np.pi if i==n-1 else 0); m=(th[i]+nx)/2
        if isN(A,m): N.append((th[i],nx))
    return dict(C=C,A=A,re=re,no=no,n=n,th=th,N=N)
def match(a,b,tol=0.15):
    """same real critical points (moved continuously, same cyclic order)?"""
    if a['n']!=b['n']: return False
    n=a['n']
    for s in range(n):
        ok=True
        for i in range(n):
            x=a['re'][i]; y=b['re'][(i+s)%n]
            if x[1]!=y[1] or abs(np.exp(1j*x[0])-np.exp(1j*y[0]))>tol: ok=False;break
            d=min(np.abs(np.exp(1j*(x[2]))-np.exp(1j*(y[2]+t))).max() for t in (0,np.pi))
            if d>0.3: ok=False;break
        if ok: return True
    return False
def outer(st):
    """for each N phase: list of non-real levels with argument in it (inner ones)"""
    out=[]
    for a,b in st['N']:
        L=[]
        for w in st['no']:
            t=np.angle(w)%(2*np.pi)
            for tt in (t,t+2*np.pi):
                if a<tt<b: L.append((np.log(abs(w)),tt))
        out.append(sorted(L))
    return out
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); ev=[]; nc=0
    while time.time()-t0<float(sys.argv[2]):
        C=haar(rng); st=state(C)
        if st is None or st['n']==16 or len(st['N'])!=2: continue
        nc+=1
        for d in range(6):
            H=randherm(rng); cur=st; h=0.01; prevmin=None
            for step in range(150):
                nxt=state(cur['C']@expi(H,h))
                if nxt is None or not match(cur,nxt): break
                # minimal |log|w|| of nonreal levels, with argument in an N phase
                def key(s):
                    m=[(abs(np.log(abs(w))),np.angle(w)) for w in s['no']]; return min(m)
                a=key(nxt)
                inN=any(x<(a[1]%(2*np.pi))+t<y for x,y in nxt['N'] for t in (0,2*np.pi))
                if prevmin is not None and prevmin[0]<0.03 and a[0]>prevmin[0] and pm2[0]>prevmin[0] and prevmin[2]:
                    ev.append((prevmin,cur['n'],prev['C'],nxt['C'])); print("event",nc,d,step,"r=",cur['n'],"min |log|w||=%.5f"%prevmin[0],"arg %.4f"%prevmin[1],"N:",[(round(x,3),round(y,3)) for x,y in cur['N']],flush=True)
                pm2=prevmin if prevmin is not None else (9,); prevmin=(a[0],a[1],inN); prev=cur; cur=nxt
    print(nc,len(ev)); np.save("ev_%s.npy"%sys.argv[1],np.array([[e[2],e[3]] for e in ev]))
