"""M1 in the regime where the splitting phi + phi^perp fails: lambda |sigma|^(-1/6) > 1.  eps = 1e-5 (critical values +-6.1e-9), circles down to |sigma| = 1e-7.  Also prints the size of the last block of M (phi^perp x phi^perp) in the
splitting phi + phi^perp and in the splitting along Phi_lambda = Phi(lambda), to show the difference."""
from shrink import *
def blocks(m,lam,eps,R,vals,ang):
    a,Ph,k0=m; PL=Ph[0]+lam*Ph[1]+lam**2*Ph[2]; out=[]
    # basis: PL and phi^perp-directions made orthogonal to PL
    def comp(v):
        Q=[v/mp.norm(v)]
        for i in range(4):
            e=mp.zeros(4,1); e[i]=1
            for q in Q: e-=q*(q.H*e)[0]
            if mp.norm(e)>mp.mpf('0.3') and len(Q)<4: Q.append(e/mp.norm(e))
        U=mp.zeros(4,4)
        for j,q in enumerate(Q):
            for i in range(4): U[i,j]=q[i]
        return U
    U0,U1=comp(Ph[0]),comp(PL); s=[mp.mpf(0)]*4
    for k in range(0,len(vals),8):
        M=Mat(m,lam,eps,R*mp.expj(ang[k]),vals[k])
        for t,U in ((0,U0),(1,U1)):
            X=U.H*M*U; s[2*t]=max(s[2*t],nrm(X[1:4,1:4])); s[2*t+1]=max(s[2*t+1],nrm(X[1:4,0]))
    return s
if __name__=="__main__":
    E=[("1e-5",("0.5","1e-3","1e-5","1e-7"))]
    with Pool(4) as P: D={r[0]:r for r in P.map(job,[(e,R) for e,Rs in E for R in Rs],chunksize=1)}
    for seed in (1,2,3):
        m=model(seed); print("model",seed," |delta_0^-1| = %.3f  |delta_0| = %.3f"%(float(nrm(m[0][1:4,1:4]**-1)),float(nrm(m[0][1:4,1:4]))),flush=True)
        for lam in ("0.2","0.1","0.05"):
            for e,Rs in E:
                y0=None
                for R in Rs:
                    _,vals,ang,close=D[(e,R)]; vals=[mp.matrix(v) for v in vals]; y,s=Y(m,mp.mpf(lam),mp.mpf(e),mp.mpf(R),vals,ang); y0=y if y0 is None else y0; b=blocks(m,mp.mpf(lam),mp.mpf(e),mp.mpf(R),vals,ang)
                    print("  lam %s |sigma| %s lam|sigma|^(-1/6) = %.2f: sup|N| %.3f  |Y(R)-Y(rho)|/|Y| %s ; phi-splitting: last block %.3g off-diagonal %.3g ; Phi_lam-splitting: last block %.3g off-diagonal %.3g"%(lam,R,float(mp.mpf(lam)*mp.mpf(R)**(-mp.mpf(1)/6)),float(s),mp.nstr(nrm(y-y0)/nrm(y0),2),*[float(x) for x in b]),flush=True)
