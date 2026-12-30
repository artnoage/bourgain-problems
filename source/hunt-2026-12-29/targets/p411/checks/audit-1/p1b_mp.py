"""P1b: same test as P1 but the eigenvector is refined in 80-digit arithmetic (Rayleigh quotient
iteration on a Dirichlet box), so that the exponential tails are resolved.  Only the label (rank)
comes from double precision."""
import numpy as np, sys
from mpmath import mp, mpf, cos, pi, floor
mp.dps=80
tau=1.01
def convergents(a):
    pm1,pm=1,0; qm1,qm=0,1; out=[]
    for ak in a:
        pn=ak*pm+pm1; qn=ak*qm+qm1
        out.append((pn,qn)); pm1,pm=pm,pn; qm1,qm=qm,qn
    return out
def dist(x):
    x=np.asarray(x,dtype=float); return np.abs(x-np.round(x))
def trisolve(d,b):
    # (d on diagonal, 1 off diagonal) x = b, Gaussian elimination with partial pivoting
    n=len(d)
    a=[mpf(1)]*n; di=list(d); c=[mpf(1)]*n; c2=[mpf(0)]*n; b=list(b)
    for i in range(n-1):
        low=mpf(1)
        if abs(low)>abs(di[i]):
            # swap rows i,i+1 : row i+1 is (1, di[i+1], c[i+1])
            r_i=(di[i],c[i],c2[i]); r_n=(low,di[i+1],c[i+1] if i+1<n-1 else mpf(0))
            di[i],c[i],c2[i]=r_n
            f=r_i[0]/di[i]
            di[i+1]=r_i[1]-f*c[i]
            if i+1<n-1: c[i+1]=r_i[2]-f*c2[i]
            b[i],b[i+1]=b[i+1],b[i]-f*b[i+1]
        else:
            f=low/di[i]
            di[i+1]=di[i+1]-f*c[i]
            if i+1<n-1: c[i+1]=c[i+1]-f*c2[i]
            b[i+1]=b[i+1]-f*b[i]
    x=[mpf(0)]*n
    x[n-1]=b[n-1]/di[n-1]
    if n>1: x[n-2]=(b[n-2]-c[n-2]*x[n-1])/di[n-2]
    for i in range(n-3,-1,-1):
        x[i]=(b[i]-c[i]*x[i+1]-c2[i]*x[i+2])/di[i]
    return x
def refine(lam,om,x,start,N):
    pot=[2*mpf(lam)*cos(2*pi*(x+k*om)) for k in range(-N,N+1)]
    v=[mpf(float(s)) for s in start]
    nr=mp.sqrt(sum(t*t for t in v)); v=[t/nr for t in v]
    E=None
    for it in range(8):
        E=sum(pot[i]*v[i]**2 for i in range(2*N+1))+2*sum(v[i]*v[i+1] for i in range(2*N))
        r=[(pot[i]-E)*v[i]+(v[i-1] if i>0 else 0)+(v[i+1] if i<2*N else 0) for i in range(2*N+1)]
        rn=mp.sqrt(sum(t*t for t in r))
        if rn<mpf(10)**(-60): break
        try:
            vn=trisolve([t-E for t in pot],v)
        except ZeroDivisionError:
            vn=trisolve([t-E-mpf(10)**(-75) for t in pot],v)
        nr=mp.sqrt(sum(t*t for t in vn)); v=[t/nr for t in vn]
    return E,v,rn
def run(lam,cf,xs,tag,N,q_label_max=700):
    om=mpf(0)
    for ak in reversed(cf+[1]*150): om=1/(ak+om)
    c=[t for t in convergents(cf+[1]*20) if t[1]<=q_label_max]; p,q=c[-1]
    n=np.arange(-(q//2),q-q//2); ang=((n*p)%q)/q
    om=mpf(p)/q      # same frequency in the box as in the label computation (box is shorter than q)
    g2=0.5*np.log(lam)
    out=[]
    for x in xs:
        xf=float(x)
        H=np.diag(2*lam*np.cos(2*np.pi*(xf+ang)))
        i=np.arange(q-1); H[i,i+1]=1; H[i+1,i]=1; H[0,q-1]=1; H[q-1,0]=1
        w,v=np.linalg.eigh(H)
        lab=1-2*dist(xf+ang)
        rank=np.argsort(np.argsort(lab)); j=rank[q//2]
        psi=v[:,j].copy(); psi[np.abs(psi)<1e-5]=0
        if np.abs(n[np.argmax(np.abs(psi))])>N: print('CENTRE OUTSIDE BOX',xf,n[np.argmax(np.abs(psi))]); continue
        st=np.zeros(2*N+1)
        for k in range(-N,N+1):
            if n[0]<=k<=n[-1]: st[k+N]=psi[k-n[0]]
        E,u,rn=refine(lam,om,x,st,N)
        # kappa in high precision
        kap=None
        for m in range(-2*N,2*N+1):
            t=2*x-m*om; t=abs(t-mp.nint(t))*(1+abs(m))**tau
            if kap is None or t<kap: kap,mm=t,m
        au=[abs(t) for t in u]
        S1=max(au[k+N]*mp.e**(g2*abs(k)) for k in range(-N+5,N-4))
        cen=max(range(-N,N+1),key=lambda k: au[k+N])
        # observed decay rate to the right and left, away from the two centres
        out.append((xf,float(kap),mm,cen,float(S1),float(S1*kap**2),float(rn),abs(float(E)-w[j])))
    r=np.array(out)
    print("%-28s lam=%.1f #x=%3d  max S1*kappa^2=%.3g  max S1=%.3g  max S1*kappa=%.3g  max|centre|=%d  resid=%.1g  |E-E_q|<=%.1g"%(tag,lam,len(xs),r[:,5].max(),r[:,4].max(),(r[:,4]*r[:,1]).max(),np.abs(r[:,3]).max(),r[:,6].max(),r[:,7].max()),flush=True)
    return r
if __name__=="__main__":
    rng=np.random.default_rng(2)
    for cf,name in (([1]*15,"golden"),([1,1,8,1,1,1,12,1,1,2],"larger a_k")):
        for lam,N in ((1.5,150),(2.0,110),(4.0,70)):
            xs=[mpf(float(t)) for t in rng.random(25)]
            run(lam,cf,xs,name+" random",N)
            om=mpf(0)
            for ak in reversed(cf+[1]*150): om=1/(ak+om)
            c=[t for t in convergents(cf+[1]*20) if t[1]<=700]; om=mpf(c[-1][0])/c[-1][1]
            xs=[]
            for m in (0,1,-1,2,-3,4,5,-6,8,-10,12):
                for e in ("1e-1","1e-2","1e-3","1e-4","1e-6"):
                    xs.append((m*om+mpf(e))/2)
            run(lam,cf,xs,name+" near-resonant",N)
