# sanity check of Lemma 6 (not part of the proof): coefficient of Log(-iw) at each critical value of a random coin
import numpy as np
rng=np.random.default_rng(11)
def haar():
    Z=(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))/np.sqrt(2)
    Q,T=np.linalg.qr(Z); d=np.diag(T); return Q*(d/abs(d))
def Dk(k): return np.diag([np.exp(-1j*(k[0]+k[1])),np.exp(1j*k[0]),np.exp(1j*k[1])])
def M(z,C,N):
    k=2*np.pi*np.arange(N)/N; e=np.exp(1j*k); d=[None]*3; de=np.linalg.det(C)
    d[1]=e[:,None]; d[2]=e[None,:]; d[0]=np.conj(d[1]*d[2])
    tr=sum(d[j]*C[j,j] for j in range(3)); Del=1-z*tr+z*z*de*np.conj(tr)-z**3*de; q=1/Del/N**2
    s=(q*(1-z*tr)).sum(); m=[(q*d[j]).sum() for j in range(3)]; mc=[(q*np.conj(d[j])).sum() for j in range(3)]
    return s*np.eye(3)+z*np.diag(m)@C+z*z*de*C.conj().T@np.diag(mc)
def phase(k,C,ref=None):
    ev=np.linalg.eigvals(Dk(k)@C); th=-np.angle(ev)
    if ref is None: return th
    dd=np.angle(np.exp(1j*(th-ref))); return ref+dd[np.argmin(abs(dd))]
def grad_hess(k,C,ref,h=1e-4):
    f=lambda a,b: phase((k[0]+a*h,k[1]+b*h),C,ref); f0=f(0,0)
    g=np.array([(f(1,0)-f(-1,0)),(f(0,1)-f(0,-1))])/(2*h)
    H=np.array([[f(1,0)-2*f0+f(-1,0),(f(1,1)-f(1,-1)-f(-1,1)+f(-1,-1))/4],[0,f(0,1)-2*f0+f(0,-1)]])/h**2; H[1,0]=H[0,1]
    return f0,g,H
for trial in range(3):
    C=haar(); crit=[]
    for _ in range(300):
        k=rng.uniform(0,2*np.pi,2); th=phase(k,C)[rng.integers(3)]
        ok=True
        for it in range(60):
            th,g,H=grad_hess(k,C,th)
            if abs(np.linalg.det(H))<1e-6: ok=False;break
            st=np.linalg.solve(H,g); st*=min(1,0.3/np.linalg.norm(st)) if np.linalg.norm(st)>0 else 1; k=k-st
            if np.linalg.norm(st)<1e-9: break
        else: ok=False
        if ok and np.linalg.norm(g)<1e-6:
            k=k%(2*np.pi)
            if not any(np.linalg.norm(np.angle(np.exp(1j*(k-c[0]))))<1e-4 and abs(np.exp(1j*th)-np.exp(1j*c[1]))<1e-5 for c in crit): crit.append((k,th,H))
    print('coin',trial,'number of critical zeros',len(crit),' (max/min:',sum(np.linalg.det(c[2])>0 for c in crit),' saddles:',sum(np.linalg.det(c[2])<0 for c in crit),')')
    ths=np.sort([c[1]%(2*np.pi) for c in crit]); print('   smallest distance of critical values: %.4f'%min(np.diff(np.append(ths,ths[0]+2*np.pi))))
    for k,th,H in crit[:4]:
        lam=np.linalg.eigvalsh(H); eps=np.sign(lam); iota=np.exp(-1j*np.pi*eps.sum()/4)
        ev,vec=np.linalg.eig(Dk(k)@C); j=np.argmin(abs(ev-np.exp(-1j*th))); v=vec[:,j]; Pr=np.outer(v,v.conj())/np.vdot(v,v)
        pred=-iota*Pr/(2*np.pi*np.sqrt(abs(np.linalg.det(H))))
        es=[0.016,0.008,0.004]; Ms=[M(np.exp(1j*(th+1j*e)),C,int(45/e)) for e in es]
        d1=(Ms[0]-Ms[1])/np.log(2); d2=(Ms[1]-Ms[2])/np.log(2); est=2*d2-d1
        print('   signs',eps,' |b_pred|=%.4f  relative error of numerical b: %.1e (plain), %.1e (extrapolated)'%(np.linalg.norm(pred),np.linalg.norm(d2-pred)/np.linalg.norm(pred),np.linalg.norm(est-pred)/np.linalg.norm(pred)))
