# Test C: case (II), D=1, two-valued potentials, 120 digits. Checks (2.4), (2.5), the estimate for F^_{j+1}-X^_j, the
# denominators, and the size of X^_j relative to max|beta^|. Explicit constants: c0 = lower bound of the spectrum.
import mpmath as mp, random, numpy as np, time
mp.mp.dps=420
print("backend",mp.libmp.BACKEND)
random.seed(11)
def rec(V,e):
    # P_k(e)=det(e-H_[first k]) with derivatives; returns (P_{n-1},P'_{n-1},P''_{n-1}),(P_n,P_n',P_n'')
    p0,d0,s0=mp.mpf(1),mp.mpf(0),mp.mpf(0); p1,d1,s1=e-V[0],mp.mpf(1),mp.mpf(0)
    for v in V[1:]:
        p2=(e-v)*p1-p0; d2=p1+(e-v)*d1-d0; s2=2*d1+(e-v)*s1-s0
        p0,d0,s0,p1,d1,s1=p1,d1,s1,p2,d2,s2
    return (p0,d0,s0),(p1,d1,s1)
def eigs(V):
    n=len(V); A=np.diag([float(v) for v in V])+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
    return np.linalg.eigvalsh(A)
def refine(V,e0):
    e=mp.mpf(e0)
    for _ in range(40):
        _,(p,d,s)=rec(V,e); st=p/d; e-=st
        if abs(st)<mp.mpf(10)**(-400): break
    return e
def test(R,GG,J,a,b,m,ell):
    # potential values a<b, a>=2+c0
    n=2*R+1; V=[mp.mpf(random.choice([a,b])) for _ in range(n)]
    c0=mp.mpf(a)-2; 
    full=eigs(V); A=np.diag([float(v) for v in V])+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
    w,U=np.linalg.eigh(A); cen=[int(np.argmax(np.abs(U[:,i])))-R for i in range(n)]
    # choose support: modes with centres in [-ell, 0]
    cand=[i for i in range(n) if -ell<=cen[i]<=0]
    if len(cand)<2: return None
    q=random.randint(1,min(m,len(cand),4)); S=random.sample(cand,q); left=m; k=[]
    for t in range(q):
        kk=random.randint(1,left-(q-t-1)); left-=kk; k.append(kk*random.choice([1,-1]))
    y0=max(cen[i] for i in S)
    z=[y0+j*GG for j in range(1,J+2)]
    if z[-1]>R-1: return None
    subs=[V[:zz+R+1] for zz in z]
    gam=min(1.0,min(np.min(np.diff(full)),*(np.min(np.diff(eigs(s))) for s in subs)))
    gam=mp.mpf(gam)*(1-mp.mpf(10)**-9)
    if gam<1e-11: return 'nottypical'
    Einf=[refine(V,w[i]) for i in S]
    lamj=[]; wj=[]; fail=False
    for s in subs:
        ev=eigs(s); lams=[]
        for E in Einf:
            i=int(np.argmin(np.abs(ev-float(E)))); lams.append(refine(s,ev[i]))
        lamj.append(lams)
        psi2=[]
        for l in lams:
            (N,Nd,Ns),(P,Pd,Ps)=rec(s,l); psi2.append(N/Pd)
        wj.append(psi2)
    if any(mp.sqrt(max(p))>gam/8 for p in wj): return 'nottypical'
    Finf=mp.fsum(kk*mp.sqrt(E) for kk,E in zip(k,Einf)); F=[mp.fsum(kk*mp.sqrt(l) for kk,l in zip(k,ls)) for ls in lamj]
    r={'E':0,'step':0,'m':0,'F':0,'FX':0}; relX=[]; 
    for j in range(J+1):
        W=max(wj[j])
        for E,l in zip(Einf,lamj[j]): r['E']=max(r['E'],abs(l-E)/(2/gam*W))
        r['F']=max(r['F'],abs(F[j]-Finf)/(m/(gam*mp.sqrt(c0))*W))
        if j<J:
            blk=V[z[j]+R+1:z[j+1]+R+1]; X=mp.mpf(0); bh=[]
            for t,l in enumerate(lamj[j]):
                (N,Nd,Ns),(P,Pd,Ps)=rec(subs[j],l); g=-Nd/Pd+N*Ps/(2*Pd**2)
                up,uz=mp.mpf(0),mp.mpf(1)      # phi(beta+1)=0, phi(beta)=1 ; go left
                for v in reversed(blk): up,uz=uz,(l-v)*uz-up
                # now up=phi(z+1), uz=phi(z)
                den=uz+g*up; mfr=up/den
                l2=lamj[j+1][t]
                r['step']=max(r['step'],abs(l2-l)/(2/gam*W))
                r['m']=max(r['m'],abs(l2-l-wj[j][t]*mfr)/(8/gam**3*W**2))
                beta=k[t]*wj[j][t]/(2*mp.sqrt(l)); bh.append(abs(beta)); X+=k[t]*mp.sqrt(l)+beta*mfr
            r['FX']=max(r['FX'],abs(F[j+1]-X)/(m*(4/(gam**3*mp.sqrt(c0))+2/(gam**2*c0**mp.mpf(1.5)))*W**2))
            relX.append(abs(X)/max(bh))
    return r,k,gam,wj,relX,Finf
tot=0; bad=0; nt=0; mx={'E':0,'step':0,'m':0,'F':0,'FX':0}
t0=time.time()
for (a,b) in ((3,8),(2.5,5.5),(mp.mpf('2.1'),mp.mpf('6.6')),(4,20)):
    for rep in range(60):
        o=test(150,34,3,a,b,random.choice([2,3,5,8]),60)
        if o is None: continue
        if o=='nottypical': nt+=1; continue
        r,k,gam,wj,relX,Finf=o; tot+=1
        for kk in r: mx[kk]=max(mx[kk],r[kk])
        if max(r.values())>1: bad+=1; print("BAD",a,b,k,{x:mp.nstr(y,4) for x,y in r.items()})
        if tot%12==1: print("V in {%s,%s} k=%s gamma=%s w_j=%s |F_inf|=%s min |X_j|/max beta=%s"%(mp.nstr(a,3),mp.nstr(b,3),k,mp.nstr(gam,3),[mp.nstr(max(p),2) for p in wj],mp.nstr(abs(Finf),4),mp.nstr(min(relX),4)))
print("cases",tot,"not typical (|psi(z_j)|>gamma/8)",nt,"violations",bad,"max ratios",{x:mp.nstr(y,4) for x,y in mx.items()},"time %.1f"%(time.time()-t0))
