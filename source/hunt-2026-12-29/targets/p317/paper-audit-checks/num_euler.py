# Numerical test (floating point, not a proof) of the identity used in the second derivation:
#   S = b/2 - N + h + N_max - N_sad
# for Dirichlet eigenfunctions u of the square (0,pi)^2, lambda = 1105, D = a disc, and random xi.
# S from extrema of log|u|-eta.x on dD;  N = number of pieces, h = sum of first Betti numbers of the pieces,
# N_max/N_sad = maxima/saddles of |u|exp(-eta.x) in the pieces, outside D.
import numpy as np, sys
from scipy import ndimage
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
LAM=1105; MU=LAM**0.5
modes=[(m,n) for m in range(1,34) for n in range(1,34) if m*m+n*n==LAM]
NG=int(sys.argv[3]) if len(sys.argv)>3 else 3000
QN=int(sys.argv[4]) if len(sys.argv)>4 else 1601
ONLY=int(sys.argv[5]) if len(sys.argv)>5 else -1
g=(np.arange(NG)+0.5)*np.pi/NG
def field(cf,x,y,der=0):
    u=0;ux=0;uy=0;uxx=0;uxy=0;uyy=0
    for c,(m,n) in zip(cf,modes):
        sx,cx,sy,cy=np.sin(m*x),np.cos(m*x),np.sin(n*y),np.cos(n*y)
        u=u+c*sx*sy;ux=ux+c*m*cx*sy;uy=uy+c*n*sx*cy
        if der: uxx=uxx-c*m*m*sx*sy;uxy=uxy+c*m*n*cx*cy;uyy=uyy-c*n*n*sx*sy
    return (u,ux,uy,uxx,uxy,uyy) if der else (u,ux,uy)
def grid(cf):
    u=np.zeros((NG,NG))
    for c,(m,n) in zip(cf,modes): u+=c*np.outer(np.sin(m*g),np.sin(n*g))
    return u
S4=ndimage.generate_binary_structure(2,1);S8=np.ones((3,3),int)
bad=0;tot=0;skipped=0
for it in range(int(sys.argv[2]) if len(sys.argv)>2 else 4):
    cf=rng.normal(size=len(modes)); cx,cy=rng.uniform(1.2,1.9,2); rad=rng.uniform(0.5,0.9)
    if ONLY>=0 and it!=ONLY:
        for rep in range(12): rng.uniform(); rng.uniform()
        continue
    U=grid(cf); X,Y=np.meshgrid(g,g,indexing='ij'); out=(X-cx)**2+(Y-cy)**2>rad**2
    near=(np.sqrt((X-cx)**2+(Y-cy)**2)-rad); ring=out&(near<2.5*np.pi/NG)
    # zeros on the circle
    K=400001; th=np.linspace(0,2*np.pi,K); xx=cx+rad*np.cos(th); yy=cy+rad*np.sin(th)
    u,ux,uy=field(cf,xx,yy); sg=np.sign(u); b=int(np.sum(sg[1:]!=sg[:-1]))
    N=0;h=0;piece=np.zeros((NG,NG),bool)
    # every piece contains an arc of dD between two zeros: find the pieces through the arc midpoints
    zc=np.where(sg[1:]!=sg[:-1])[0]
    mids=[(zc[i]+zc[i+1])//2 for i in range(len(zc)-1)]+[((zc[-1]+zc[0]+K-1)//2)%(K-1)] if len(zc) else [0]
    labs={}; small_arc=False
    for sgn in (1,-1):
        lab,n=ndimage.label((sgn*U>0)&out,structure=S4); objs=ndimage.find_objects(lab)
        ids=set()
        for k in mids:
            if sg[k]!=sgn: continue
            for step in range(1,12):
                rr=rad+step*0.5*np.pi/NG; i0=int((cx+rr*np.cos(th[k]))/np.pi*NG); j0=int((cy+rr*np.sin(th[k]))/np.pi*NG)
                if lab[i0,j0]>0: ids.add(int(lab[i0,j0])); break
            else: small_arc=True
        for i in ids:
            m=np.pad(lab[objs[i-1]]==i,1); _,nc=ndimage.label(~m,structure=S8)
            N+=1; h+=nc-1
        piece|=np.isin(lab,list(ids))
    small=0
    if small_arc:
        print("example skipped: an arc of dD is too short for the grid",flush=True)
        for rep in range(12): rng.uniform(); rng.uniform()
        continue
    for rep in range(12):
        r=rng.uniform(); s=0.5*(1/(1-r*0.97)-1); a=rng.uniform(0,2*np.pi); xi=np.sqrt(s)*np.array([np.cos(a),np.sin(a)]); eta=MU*xi
        # boundary extrema
        dt=(ux/u-eta[0])*(-np.sin(th))+(uy/u-eta[1])*np.cos(th); dn=(ux/u-eta[0])*np.cos(th)+(uy/u-eta[1])*np.sin(th)
        same=(sg[1:]==sg[:-1]); ch=same&(np.sign(dt[1:])!=np.sign(dt[:-1])); neg=dn[:-1]<0
        M=int(np.sum(ch&neg&(dt[:-1]>0))); mm=int(np.sum(ch&neg&(dt[:-1]<0))); S=b/2-(M-mm)
        # interior critical points: grad u - eta u = 0, coarse sign test + Newton
        q=np.linspace(0.0,np.pi,QN); qc=0.5*(q[1:]+q[:-1]); XX,YY=np.meshgrid(qc,qc,indexing='ij')
        px,py=XX.ravel().copy(),YY.ravel().copy()
        uu,ux1,uy1=0,0,0
        UU=np.zeros_like(XX);A=np.zeros_like(XX);B=np.zeros_like(XX)
        for c,(m,n) in zip(cf,modes):
            UU+=c*np.outer(np.sin(m*qc),np.sin(n*qc));A+=c*m*np.outer(np.cos(m*qc),np.sin(n*qc));B+=c*n*np.outer(np.sin(m*qc),np.cos(n*qc))
        f1=A-eta[0]*UU;f2=B-eta[1]*UU; hh=q[1]-q[0]; sc=MU*MU*hh*(1+np.hypot(*xi))**2*2.0*np.abs(cf).sum()
        cand=(np.abs(f1)<sc)&(np.abs(f2)<sc); px=XX[cand];py=YY[cand];x0=px.copy();y0=py.copy()
        for _ in range(12):
            w,wx,wy,wxx,wxy,wyy=field(cf,px,py,1)
            F1=wx-eta[0]*w;F2=wy-eta[1]*w;a11=wxx-eta[0]*wx;a12=wxy-eta[0]*wy;a21=wxy-eta[1]*wx;a22=wyy-eta[1]*wy
            D=a11*a22-a12*a21; dx=(F1*a22-F2*a12)/D; dy=(a11*F2-a21*F1)/D
            st=np.hypot(dx,dy); lim=np.minimum(1,2*hh/np.maximum(st,1e-300)); px=px-dx*lim;py=py-dy*lim
        w,wx,wy,wxx,wxy,wyy=field(cf,px,py,1); res=np.hypot(wx-eta[0]*w,wy-eta[1]*w)
        ok=(res<1e-8*MU*np.abs(cf).sum())&(px>1e-9)&(py>1e-9)&(px<np.pi-1e-9)&(py<np.pi-1e-9)&(np.abs(w)>1e-7)
        pts=np.unique(np.round(np.c_[px[ok],py[ok]],7),axis=0)
        # merge duplicates
        keep=[]
        for P in pts:
            if all(np.hypot(*(P-Q))>1e-5 for Q in keep[-6:]): keep.append(P)
        pts=np.array(keep) if keep else np.zeros((0,2))
        w,wx,wy,wxx,wxy,wyy=field(cf,pts[:,0],pts[:,1],1); p1=wx/w;p2=wy/w
        H11=wxx/w-p1*p1;H12=wxy/w-p1*p2;H22=wyy/w-p2*p2; det=H11*H22-H12**2
        outside=(pts[:,0]-cx)**2+(pts[:,1]-cy)**2>rad**2
        ii=np.clip((pts/np.pi*NG).astype(int),0,NG-1); inp=np.zeros(len(pts),bool)
        # membership: nearest grid point outside D at which u has the same sign (critical points may lie within one pixel of dD)
        for q0 in range(len(pts)):
            if not outside[q0]: continue
            i1,j1=ii[q0]; best=9e9
            for i2 in range(max(i1-2,0),min(i1+3,NG)):
                for j2 in range(max(j1-2,0),min(j1+3,NG)):
                    if out[i2,j2] and U[i2,j2]*w[q0]>0:
                        d2=(g[i2]-pts[q0,0])**2+(g[j2]-pts[q0,1])**2
                        if d2<best: best=d2; inp[q0]=piece[i2,j2]
        Nmax=int(np.sum(inp&(det>0)));Nsad=int(np.sum(inp&(det<0)));Nmin=int(np.sum(inp&(det>0)&(H11+H22>0)))
        rhs=b/2-N+h+Nmax-Nsad; tot+=1
        flag='' if rhs==S else '  <-- differs'
        if rhs!=S: bad+=1
        print(f"b={b:3d} N={N:3d} h={h:2d} small={small} |xi|={np.hypot(*xi):6.3f} M={M:3d} m={mm:3d} S={S:5.1f}  Nmax={Nmax:4d} Nsad={Nsad:4d} min={Nmin}  rhs={rhs:5.1f}{flag}",flush=True)
print("total",tot,"different",bad)
