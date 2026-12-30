# (i) V1=V3=p, V2=V4=q with |p-q|<=3 : gradient O(1/W)?
# (ii) V1=V3=p, V2=V4=q with |p-q|>=W/5 : gradient O(1); after tuning of a=(V1-V3)/2, b=(V2-V4)/2 (2-dim. critical point) small again
import numpy as np
from sq_box import lap, four
rng=np.random.default_rng(777)
def grad2(v,T,sq):
    r=four(v,T,sq)
    if r is None: return None
    val,g,E,Q,sym,anti=r
    return val,g,np.array([g[sq[0]]-g[sq[2]],g[sq[1]]-g[sq[3]]])
def crit(v0,T,sq):
    # Newton for (a,b) -> (d_a f, d_b f)=0, with numerical Hessian, damped, analytic gradient
    a=np.zeros(2)
    def F(a):
        v=v0.copy(); v[sq[0]]+=a[0]; v[sq[2]]-=a[0]; v[sq[1]]+=a[1]; v[sq[3]]-=a[1]
        r=grad2(v,T,sq)
        return r
    r=F(a)
    if r is None: return None
    for it in range(60):
        h=1e-6
        rp=[F(a+h*np.eye(2)[k]) for k in range(2)]; rm=[F(a-h*np.eye(2)[k]) for k in range(2)]
        if any(x is None for x in rp+rm): return None
        J=np.array([(rp[k][2]-rm[k][2])/(2*h) for k in range(2)]).T
        try: st=np.linalg.solve(J,-r[2])
        except np.linalg.LinAlgError: return None
        lam=1.0; n0=np.abs(r[2]).sum()
        ok=False
        for _ in range(30):
            r2=F(a+lam*st)
            if r2 is not None and np.abs(r2[2]).sum()<n0: ok=True;break
            lam/=2
        if not ok: break
        a=a+lam*st; r=r2
        if np.abs(r[2]).sum()<1e-12: break
    return a,r,J
for n in (5,7):
    T=lap(n); c=(n-1)//2
    sq=[c*n+c,c*n+c+1,(c+1)*n+c+1,(c+1)*n+c]
    for W in (20,40,80,150,300,600,1200):
        A=[];
        while len(A)<150:
            v=rng.uniform(0,W,n*n); p=rng.uniform(5,W-5) if W>12 else W/2; q=np.clip(p+rng.uniform(-3,3),0,W)
            v[sq[0]]=v[sq[2]]=p; v[sq[1]]=v[sq[3]]=q
            r=grad2(v,T,sq)
            if r is None: continue
            A.append((abs(r[0]),np.abs(r[1]).max()))
        A=np.array(A)
        B=[];tries=0
        while len(B)<150 and tries<3000:
            tries+=1
            v=rng.uniform(0,W,n*n)
            p,q=v[sq[0]],v[sq[1]]
            if abs(p-q)<W/5: continue
            v[sq[2]]=p; v[sq[3]]=q
            r0=grad2(v,T,sq)
            if r0 is None: continue
            z=crit(v,T,sq)
            if z is None: continue
            a,r,J=z
            if np.abs(r[2]).sum()>1e-9: continue
            ev=np.linalg.eigvals(J).real
            B.append((np.abs(r0[1]).max(),np.abs(a).max(),abs(r[0]),np.abs(r[1]).max(),abs(ev[0]*W/(p-q)) if True else 0,ev[0]*ev[1]<0))
        B=np.array(B,dtype=float)
        print("n=%d W=%4d | |p-q|<=3: med|f|*W=%.3f med max|grad|*W=%.3f || |p-q|>=W/5 (%d of %d): max|grad| at a=b=0: med %.3f ; critical point: med |(a,b)|*W=%.2f, med|f|=%.2e (xW^3 %.1f), med max|grad|=%.2e (xW^3 %.2f, xW^4 %.1f), saddle in %d%%"%(
            n,W,np.median(A[:,0])*W,np.median(A[:,1])*W,len(B),tries,np.median(B[:,0]),np.median(B[:,1])*W,np.median(B[:,2]),np.median(B[:,2])*W**3,np.median(B[:,3]),np.median(B[:,3])*W**3,np.median(B[:,3])*W**4,100*B[:,5].mean()))
