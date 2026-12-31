# numerical test of Prop. 4.2 Step 1: I(z)=int dk/p_C(z,k) ~ gamma*Log(s)+..., gamma = beta/prod_{l}(1-z_j e^{i w_l}),
# beta = -i/(2 pi sqrt|detH|) (minimum of omega), +i/(...) (maximum), -1/(2 pi sqrt|detH|) (saddle)
import numpy as np, sys
from scipy.integrate import quad
from scipy.optimize import fsolve
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 5)
def haar(d):
    q,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))); return q*(np.diag(r)/abs(np.diag(r)))
V=np.array([[-1,-1],[1,0],[0,1]])
D=lambda k:np.diag(np.exp(-1j*(V@k)))
def phases(k,C):
    w,U=np.linalg.eig(D(k)@C); return w,U
def critical(C):
    pts=[]
    for a in np.linspace(0,2*np.pi,24,endpoint=False):
        for b in np.linspace(0,2*np.pi,24,endpoint=False):
            for b0 in range(3):
                w,U=phases(np.array([a,b]),C); ref=w[b0]
                def F(k,ret=False):
                    w,U=phases(k,C)
                    # branch by continuity from ref: nearest eigenvalue
                    i=np.argmin(abs(w-F.ref)); F.ref=w[i]; u=U[:,i]/np.linalg.norm(U[:,i])
                    g=-(abs(u)**2@V)
                    return (g,w[i]) if ret else g
                F.ref=ref
                try: k,info,ok,_=fsolve(F,[a,b],full_output=True,xtol=1e-13)
                except Exception: continue
                if ok!=1 or np.abs(F(k)).max()>1e-10: continue
                g,w0=F(k,True); k=k%(2*np.pi)
                if not any(abs(w0-q[0])<1e-7 and np.abs(np.exp(1j*k)-np.exp(1j*q[1])).max()<1e-6 for q in pts): pts.append((w0,k))
    return pts
def Hess(k,w0,C,h=1e-4):
    def om(k):
        w,_=phases(k,C); i=np.argmin(abs(w-w0)); return np.angle(w[i]/w0)
    H=np.zeros((2,2)); e=np.eye(2)*h
    for i in range(2):
        for j in range(2): H[i,j]=(om(k+e[i]+e[j])-om(k+e[i]-e[j])-om(k-e[i]+e[j])+om(k-e[i]-e[j]))/(4*h*h)
    return H
def I(z,C,brk):
    def f(k1,part):
        # p = A + B y + G/y with y=e^{-i k2}
        vals=[]; ys=np.exp(-2j*np.pi*np.arange(3)/3)
        for y in ys: vals.append(np.linalg.det(np.eye(3)-z*np.diag([np.exp(1j*k1)/y,np.exp(-1j*k1),y])@C))
        vals=np.array(vals); A=vals.mean(); B=(vals/ys).mean(); G=(vals*ys).mean()
        r=np.roots([B,A,G]); r=r[np.argsort(abs(r))]
        v=1/(B*(r[0]-r[1]))      # only r[0] is inside the unit circle
        return v.real if part==0 else v.imag
    pts=sorted(set(brk)); tot=0
    ed=[pts[0]]+pts[1:]+[pts[0]+2*np.pi]
    res=[0,0]
    for a,b in zip(ed[:-1],ed[1:]):
        m=(a+b)/2
        for lo,hi in ((a,m),(m,b)):
            # exponential substitution towards the endpoint which is a break point
            end,far=(lo,hi) if lo in ed else (hi,lo); L=far-end
            for part in (0,1): res[part]+=quad(lambda v:f(end+L*np.exp(-v),part)*abs(L)*np.exp(-v),0,40,limit=400,epsabs=1e-10,epsrel=1e-10,points=None)[0]
    return (res[0]+1j*res[1])/(2*np.pi)
C=haar(3); cr=critical(C); print('critical points:',len(cr))
seen=set()
for w0,k in cr:
    key=np.round(np.angle(w0**3)/1e-5)
    if key in seen: continue
    seen.add(key); H=Hess(k,w0,C); d=np.linalg.det(H); typ='saddle' if d<0 else ('min' if H[0,0]>0 else 'max')
    w,_=phases(k,C); i=np.argmin(abs(w-w0)); oth=np.prod([1-w[l]/w0 for l in range(3) if l!=i])
    beta={'min':-1j,'max':1j,'saddle':-1}[typ]/(2*np.pi*np.sqrt(abs(d))); pred=beta/oth
    zj=1/w0; brk=[float(k[0])]
    vals=[I(zj*np.exp(1j*s),C,brk) for s in (1e-3j,1e-4j,1e-5j)]
    num=[(vals[0]-vals[1])/np.log(10),(vals[1]-vals[2])/np.log(10)]
    print('%-7s level^3 phase %.4f  predicted %.6f%+.6fi   measured %.6f%+.6fi , %.6f%+.6fi'%(typ,np.angle(zj**3),pred.real,pred.imag,num[0].real,num[0].imag,num[1].real,num[1].imag))
