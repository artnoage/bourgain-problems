# Test of Section 6.1 (following circles) on a real limit set: the dodecahedral group of dodeca.py (circles cross at right angles).
import io,contextlib,sys
with contextlib.redirect_stdout(io.StringIO()):
    from dodeca import *
J1=int(sys.argv[1]) if len(sys.argv)>1 else 7; J0=2; rmin=2.**-(J1)
base=[U[0]]+[U[j] for j in far]; seen=set(); q=deque(); cen=[]; rad=[]
def key(u):
    c=u if (u[3]>1e-9 or (abs(u[3])<=1e-9 and tuple(np.round(u,6))>tuple(np.round(-u,6)))) else -u
    return tuple(np.round(c,3))
for u in base:
    k=key(u)
    if k not in seen: seen.add(k); q.append(u); ce,ra=circ(u); cen.append(ce); rad.append(ra)
while q:
    u=q.popleft()
    for S in gens:
        w=S@u; ce,ra=circ(w)
        if ra<rmin: continue
        k=key(w)
        if k in seen: continue
        seen.add(k); q.append(w); cen.append(ce); rad.append(ra)
cen=np.array(cen); rad=np.array(rad); print('circles in Lambda with radius >= 2^-%d: %d'%(J1,len(cen))); sys.stdout.flush()
rng=np.random.default_rng(5)
def run(k1,k2,npts):
    stat=dict(pts=0,K=[],viol62=0,cross=0,cross_fail=0,maxratio=0.,few=0,right=0,N=0,steps=0)
    for _ in range(npts):
        # start on a random circle (log-uniform radius), then a few times move to a circle that crosses it nearby
        i=rng.choice(np.where(np.abs(np.log2(rad)+rng.uniform(0,J1-3))<.7)[0]); x=cen[i]+rad[i]*np.exp(2j*np.pi*rng.random())
        for lev in sorted(rng.uniform(J0+1,J1,rng.integers(0,4))):
            dd=np.abs(np.abs(x-cen)-rad); cand=np.where((dd<2.**-lev)&(rad>=2.**-lev))[0]
            j=rng.choice(cand) if len(cand) else i; x=cen[j]+rad[j]*(x-cen[j])/abs(x-cen[j]); i=j
        dist=np.abs(np.abs(x-cen)-rad)
        circlev=[j for j in range(J0,J1+1) if np.any((rad>=2.**-j)&(dist<k2*2.**-j))]
        stat['pts']+=1
        if not circlev: continue
        e=np.where(dist<k1*2.**-J0,np.minimum(J1,np.floor(-np.log2(np.maximum(dist,1e-300)/k1)-1e-12)),-1)
        b=circlev[0]; seq=[]
        while True:
            adm=np.where((rad>=2.**-b)&(dist<k1*2.**-b))[0]; c=adm[np.argmax(e[adm])]; ek=int(e[c]); rk=0 if rad[c]>=1 else int(math.ceil(-math.log2(rad[c])-1e-12))
            seq.append((b,ek,rk,c)); nxt=[j for j in circlev if j>ek]
            if not nxt: break
            b=nxt[0]
        stat['K'].append(len(seq))
        for a,bb in zip(seq,seq[1:]):
            if not (a[0]<bb[2]<=bb[0]): stat['viol62']+=1
            if bb[2]<=a[1]:
                stat['cross']+=1
                c1,r1,c2,r2=cen[a[3]],rad[a[3]],cen[bb[3]],rad[bb[3]]; D0=abs(c1-c2)
                if D0==0 or D0>r1+r2 or D0<abs(r1-r2): stat['cross_fail']+=1; continue
                t=(D0*D0+r1*r1-r2*r2)/(2*D0); hh=math.sqrt(max(r1*r1-t*t,0)); ee=(c2-c1)/D0
                m=min(abs(x-(c1+t*ee+s*1j*hh*ee)) for s in(1,-1)); rat=m*2.**(a[1]+1); stat['maxratio']=max(stat['maxratio'],rat)
                if abs((D0*D0-r1*r1-r2*r2)/(2*r1*r2))<1e-6: stat['right']+=1
    K=np.array(stat['K']); print('kappa1=%.3g kappa2=%.3g points=%d  mean K=%.2f max K=%d | violations of (6.2): %d | old-circle switches: %d (right angle: %d), without a common point: %d, max |x-q|*2^(e+1) = %.3f'%(k1,k2,stat['pts'],K.mean(),K.max(),stat['viol62'],stat['cross'],stat['right'],stat['cross_fail'],stat['maxratio'])); sys.stdout.flush()
for k1,k2 in [(.4,.1),(.2,.05),(.1,.02),(.05,.01)]: run(k1,k2,3000)
