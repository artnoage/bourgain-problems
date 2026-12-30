"""end-to-end test for q=4: follow the flow of 8.4/8.5 in U(4): x_+ fixed, x_- -> f_tau(x_-).  (auditor's code)"""
import numpy as np, pickle, sys, time
from fast import *
from t3 import expH
from lem82 import gram
from lem82b import recipe
from multiprocessing import Pool
sols=pickle.load(open('sols82.pkl','rb')); P=np.array([[*s[0],s[1],*s[2],s[3],float(s[4])] for s in sols],float)
B=[]
for i in range(4):
    for j in range(i+1,4):
        E=np.zeros((4,4),complex); E[i,j]=1; E[j,i]=1; B.append(E/2**.5); E=np.zeros((4,4),complex); E[i,j]=1j; E[j,i]=-1j; B.append(E/2**.5)
for v in ((1,-1,0,0),(0,0,1,-1),(1,1,-1,-1)): B.append(np.diag(np.array(v,complex))/np.linalg.norm(v))
B=np.array(B)
def vals(C,ph):
    d=data(C,ph)
    if d is None or d['L']!=ph_letters(ph): return None
    r=runs(d); Vm,_=Vq4(r['N'])
    if not Vm>0: return None
    m=[x for t in r['N'] for x in t[:4]]; p=[x for t in r['G'] for x in t[:4]]
    return np.array(m)/Vm**.5,np.array(p)/Vm**.5,Vm,d
LET={}
def ph_letters(ph):
    """letters from phase types: letter k separates phase k-1 and phase k"""
    key=tuple(ph)
    if key not in LET:
        n=len(ph); s=''
        for k in range(n):
            for l in 'se':
                if TR.get((ph[k-1],l))==ph[k]: s+=l
        LET[key]=s
    return LET[key]
IDX=[0,1,2,4,5,6]
def run(args):
    C,seed,taumax=args; t0=time.time()
    d=data(C); ph=d['ph']; r=vals(C,ph)
    if r is None: return None
    m,p,V0,d=r
    s1=m[0]+2*m[1]+m[2]; s2=m[4]+2*m[5]+m[6]; t=(2*m[3]+s1+2*m[7]+s2)/2; nu=P[:,8]
    rel=(nu-P[:,3])*s1+P[:,0]*m[0]+P[:,2]*m[2]+(nu-P[:,7])*s2+P[:,4]*m[4]+P[:,6]*m[6]-2*nu*t
    s=sols[int(np.argmin(abs(rel)))]
    kind,res,_=recipe(s)
    if res is None: return dict(seed=seed,kind=kind,end='no e')
    e2=float(res[0]); e=np.array(res[1],float)/(-e2)**.5
    G=np.array(gram(s[0],s[1],s[2],s[3]),float); Gi=np.linalg.pinv(G,rcond=1e-9)
    ip=lambda a,b: a@Gi@b
    xe=ip(m,e); y=m+xe*e; ny=ip(y,y)**.5; y/=ny; rho=np.arcsinh(-xe)          # x = cosh y + sinh e, (x,e) = -sinh
    tgt=lambda tau: np.cosh(rho+tau)*y+np.sinh(rho+tau)*e
    assert np.allclose(tgt(0),m,atol=1e-6),(tgt(0),m)
    log=[(0.,V0)]; tau=0.; dt=0.02; cur=(m,p,V0,d); end=None; steps=0; J=None; mingap=9
    def gaps(d):
        L=d['L']; n=len(L); g={}
        for k in range(n):
            pr=L[k]+L[(k+1)%n]; pr='se' if pr in('se','es') else pr; g[pr]=min(g.get(pr,9),d['len'][k])
        return g
    while tau<taumax and steps<250:
        steps+=1
        # Jacobian
        f0=np.concatenate([cur[0][IDX],cur[1][IDX]]); J=np.zeros((12,15)); h=1e-6; bad=False
        for i in range(15):
            a=vals(C@expH(B[i],h),ph); b=vals(C@expH(B[i],-h),ph)
            if a is None or b is None: bad=True; break
            J[:,i]=(np.concatenate([a[0][IDX],a[1][IDX]])-np.concatenate([b[0][IDX],b[1][IDX]]))/(2*h)
        if bad: end='jac'; break
        Ji=np.linalg.pinv(J,rcond=1e-5); ok=False
        while dt>1e-7:
            T=np.concatenate([tgt(tau+dt)[IDX],p[IDX]]); C1=C; good=True
            for it in range(8):
                v=vals(C1,ph)
                if v is None: good=False; break
                R=T-np.concatenate([v[0][IDX],v[1][IDX]])
                if abs(R).max()<1e-9: break
                dx=Ji@R
                if np.linalg.norm(dx)>0.3: good=False; break
                C1=C1@expH(np.tensordot(dx,B,1),1.0)
            else: good=False
            if good: ok=True; break
            dt/=3
        if not ok: end='stop'; break
        C=C1; tau+=dt; cur=v; log.append((tau,v[2])); dt=min(dt*1.6,0.15)
    g=gaps(cur[3]); minpos=min(cur[0]); 
    # degenerate point: smallest |det Hess| among the real critical points
    hs=sorted((abs(c[4]),np.sign(c[4].real)) for c in cur[3]['cr'] if c[3])[:2]
    return dict(seed=seed,kind=kind,tau=tau,V0=V0,V=cur[2],Vmax=max(x[1] for x in log),gaps={k:float('%.2e'%x) for k,x in g.items()},end=end,steps=steps,minpos=float(minpos),initmin=float(min(m)),hess=[float('%.1e'%h[0]) for h in hs],pat=s,time=time.time()-t0,C=C)
if __name__=='__main__':
    Q=pickle.load(open('q4ok.pkl','rb'))
    by={'HH':[],'D':[]}
    for i,r in enumerate(Q): by['HH' if r['pat'][0][1]==0 and r['pat'][0][3]==0 else 'D'].append((r['C'],i,12.))
    n=int(sys.argv[1]); jobs=by['HH'][:n]+by['D'][:n]
    with Pool(8) as p: 
        out=[]
        for r in p.imap_unordered(run,jobs):
            out.append(r)
            if r: print({k:(v if not isinstance(v,float) else float('%.4g'%v)) for k,v in r.items() if k not in('C','pat')},flush=True)
    pickle.dump(out,open('flow.pkl','wb'))
