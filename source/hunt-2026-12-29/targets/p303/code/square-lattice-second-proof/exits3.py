"""Stress test of the lifting statement, corrected version (replaces exits.py, exits2.py).
Changes: Per.W with double-checked rounding (robustW), only the 10 directions transversal to the T^6-orbit are used (no spurious singular value),
no time limit, one process per coin, strict classification of the end of the path.
A path ends as  'target'  (tau = 1),  'fold'  (an arc s-D-e / e-D-s shorter than 0.004 or a non-real level with | |p|-1 | < 0.004 in an O-phase),
otherwise 'OTHER' (to be examined by hand).
usage: exits3.py seed N rlist frac nproc [coin index list]"""
import os
os.environ['OMP_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
import robustW
from exits import *
import sys, time
V1=np.diag([1.,-1,0,0]); V2=np.diag([0,0,1.,-1])
def vec(H): return np.r_[np.diag(H).real,np.sqrt(2)*H[np.triu_indices(4,1)].real,np.sqrt(2)*H[np.triu_indices(4,1)].imag]
def unvec(v):
    H=np.zeros((4,4),complex); H[np.triu_indices(4,1)]=(v[4:10]+1j*v[10:16])/np.sqrt(2); H=H+H.conj().T; H[np.arange(4),np.arange(4)]=v[:4]; return H
def dirs(C):
    A=[np.eye(4)]+[C.conj().T@V@C for V in (V1,V2)]
    for d in ([1,-1,0,0],[0,1,-1,0],[0,0,1,-1]): L=np.diag(np.array(d,float)); A.append(C.conj().T@L@C-L)
    A=np.array([vec(a) for a in A]); u,s,vt=np.linalg.svd(A); return [unvec(v) for v in vt[6:]],s
def run(a):
    try: return run0(*a)
    except Exception as ex: return a[1],'coin %d EXC %r'%(a[1],ex),None
def run0(seed,no,C,frac,tseed,XY=None):
    rng=np.random.default_rng(tseed); t0=time.time(); e=ev((C,None))
    if e is None: return no,None,None
    r=e[2]['n']; dm,r1=delta(e[0]); dp,r2=delta(e[1])
    if abs(r1)>1e-3 or abs(r2)>1e-3 or abs(dm@GI@dm+2)>1e-9 or abs(dp@GI@dp+2)>1e-9: return no,None,None
    S,Sp=sig(e[2]['nm']['-']),sig(e[2]['nm']['+']); X0=e[0]/(e[0][0]+e[0][1]); Y0=e[1]/(e[1][0]+e[1][1])
    if XY is None: X1,hm=randtarget(X0,dm,S,rng,frac); Y1,hp=randtarget(Y0,dp,Sp,rng,frac)
    else: X1,hm,Y1,hp=XY
    tg=lambda t:np.r_[nrm((1-t)*X0+t*X1),nrm((1-t)*Y0+t*Y1)]; F=lambda e:np.r_[nrm(e[0]),nrm(e[1])]
    cur=e; tau=0; step=0.08; why=''; ns=0; smin=9; Vmax=0
    while tau<1 and step>1e-4 and ns<400:
        ns+=1; t=min(1,tau+step); goal=tg(t); X=C; ee=cur; ok=False; w=''
        for it in range(7):
            res=goal-F(ee)
            if np.linalg.norm(res)<1e-6: ok=True; break
            B,_=dirs(X); h=1e-4; J=[]
            for H in B:
                z=ev((X@expi(H,h),ee[2])); q=1
                if z is None: z=ev((X@expi(H,-h),ee[2])); q=-1
                if z is None: w='derivative'; break
                J.append(q*(F(z)-F(ee))/h)
            if len(J)<10: break
            J=np.array(J).T; u,s,vt=np.linalg.svd(J,full_matrices=False); smin=min(smin,s[-1]); dx=vt.T@((u.T@res)/s)
            if np.linalg.norm(dx)>0.4: w='dx %.2g'%np.linalg.norm(dx); break
            X2=X@expi(sum(x*H for x,H in zip(dx,B)),1.0); e2=ev((X2,ee[2]))
            if e2 is None: w='new point'; break
            X,ee=X2,e2
        if ok: C,cur,tau=X,ee,t; step=min(step*1.6,0.12); Vmax=max(Vmax,cur[0]@GI@cur[0])
        else: step/=2; why=w or 'no convergence |res|=%.1e'%np.linalg.norm(goal-F(ee))
    dg=diagnose(C,cur,cur[0],cur[1],S,Sp); L=cur[2]['L']; n=len(L); arcD=[b-a for i,(l,ty,a,b) in enumerate(L) if ty=='D']
    pO=[]
    for c in cur[2]['p']:
        th=np.angle(c[2])%(2*np.pi); ph=[z[1] for z in L if z[2]<th<z[3] or z[2]<th+2*np.pi<z[3]]
        if ph and ph[0]=='O': pO.append(1-abs(c[2]))
    m1=min(arcD+[9]); m2=min(pO+[9]); fold=m1<0.004 or m2<0.004
    res='target' if tau>=1 else ('fold' if fold else 'OTHER')
    txt='coin %d r=%d d- %s d+ %s target near %s %s | tau=%.4f step %.0e steps %d %s | shortest D arc %.2g, 1-|p| in O %.2g | %s | last failure: %s | smallest singular value %.2g, Vmax %.3g, gap %.3f, %.0f s'%(
        no,r,dm.astype(int).tolist(),dp.astype(int).tolist(),hm,hp,tau,step,ns,res,m1,m2,dg,why,smin,Vmax,gapmin(C),time.time()-t0)
    np.save('ex3_%d_%d.npy'%(seed,no),C)
    return no,txt,(r,res)
if __name__=='__main__':
    seed=int(sys.argv[1]); N=int(sys.argv[2]); want=[int(z) for z in sys.argv[3].split(',')]; frac=float(sys.argv[4]); nproc=int(sys.argv[5])
    rng=np.random.default_rng(seed); jobs=[]; pick=[int(z) for z in sys.argv[6].split(',')] if len(sys.argv)>6 else None; no=0
    while no<N:
        C=haar(rng); K=Coin2(C)
        if len(K.real_crit()) not in want: continue
        if pick is None: no+=1; jobs.append((seed,no,C,frac,seed*1000+no)); continue
        # compatible with the random sequence of exits.py: same coins and same targets
        e=ev((C,None))
        if e is None: continue
        dm,r1=delta(e[0]); dp,r2=delta(e[1])
        if abs(r1)>1e-3 or abs(r2)>1e-3 or abs(dm@GI@dm+2)>1e-9 or abs(dp@GI@dp+2)>1e-9: continue
        S,Sp=sig(e[2]['nm']['-']),sig(e[2]['nm']['+']); X0=e[0]/(e[0][0]+e[0][1]); Y0=e[1]/(e[1][0]+e[1][1])
        X1,hm=randtarget(X0,dm,S,rng,frac); Y1,hp=randtarget(Y0,dp,Sp,rng,frac); no+=1
        if no in pick: jobs.append((seed,no,C,frac,0,(X1,hm,Y1,hp)))
    stat={}
    with Pool(nproc,maxtasksperchild=1) as pool:
        for no,txt,k in pool.imap_unordered(run,jobs):
            print(txt if txt else 'coin %d skipped (relation not resolved)'%no,flush=True)
            if k: stat[k]=stat.get(k,0)+1
    print('SUMMARY',sorted(stat.items()))
