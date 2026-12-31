import os,sys
os.environ['OMP_NUM_THREADS']='1'
import bo,numpy as np
def setres(N,KM):
    bo.N=N; bo.x=2*np.pi*np.arange(N)/N; bo.k=np.arange(N//2+1); bo.KM=KM; bo.mask=(bo.k<=KM)&(bo.k>0)
def data(m,seed,target,dec=1.1):
    rng=np.random.default_rng(seed); out=[]
    for _ in range(m):
        c=np.zeros(bo.N//2+1,complex); n=np.arange(1,9)
        c[1:9]=(rng.normal(size=8)+1j*rng.normal(size=8))*np.exp(-dec*n)*n**0.5
        lo,hi=0.,40.
        for _ in range(60):
            mid=(lo+hi)/2
            if bo.actions(mid*c)[0,0]>target: lo=mid
            else: hi=mid
        out.append(lo*c)
    return np.array(out)
def run(uh0,eps,T,dt,nout):
    k=bo.k; lin=1j*k*np.abs(k); E=np.exp(lin*dt/2); E2=E*E; uh=uh0.copy(); steps=int(round(T/dt)); every=max(1,steps//nout)
    H=[]; A=[bo.actions(uh)]; e0=bo.energy(uh,eps); de=0; hi=[]
    for s in range(1,steps+1):
        a=dt*bo.rhs(uh,eps); b=dt*bo.rhs(E*(uh+a/2),eps); c=dt*bo.rhs(E*uh+b/2,eps); d=dt*bo.rhs(E2*uh+E*c,eps)
        uh=E2*uh+(E2*a+2*E*(b+c)+d)/6
        if s%every==0:
            H.append(np.sqrt(np.sum(k**6*np.abs(uh)**2,axis=-1)*2)); A.append(bo.actions(uh)); de=max(de,np.max(np.abs(bo.energy(uh,eps)-e0)))
            hi.append(np.abs(uh[:,bo.KM-1]))
    return np.array(H),np.array(A),de,np.array(hi)
eps=float(sys.argv[1]); T=float(sys.argv[2])
res={}
for N,KM,dt in [(96,31,1e-3),(192,63,2.5e-4)]:
    setres(N,KM); uh=data(48,11,-0.5)
    H,A,de,hi=run(uh,eps,T,dt,100)
    n=np.arange(1,13); w=np.sum(n*np.abs(A[:,:,1:13]-A[0][None,:,1:13]),axis=-1).max(axis=0)
    H0=np.sqrt(np.sum(bo.k**6*np.abs(uh)**2,axis=-1)*2)
    print('N=%d KM=%d dt=%g eps=%g T=%g: max H3 %.1f, median over data of max H3 %.1f, initial max %.1f median %.1f; energy err %.1e; last mode max %.1e; change of actions: max %.4f median %.4f'%(N,KM,dt,eps,T,H.max(),np.median(H.max(axis=0)),H0.max(),np.median(H0),de,hi.max(),w.max(),np.median(w)),flush=True)
    res[KM]=(H.max(axis=0),w)
i=np.argsort(-res[31][0])[:6]
print('worst data',i,'H3 KM31',np.round(res[31][0][i],1),'KM63',np.round(res[63][0][i],1)); print('changes KM31',np.round(res[31][1][i],4),'KM63',np.round(res[63][1][i],4)); print('largest difference of the changes over data: %.4f'%np.abs(res[31][1]-res[63][1]).max())
