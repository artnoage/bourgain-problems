# End-to-end test of the geometry of the recursion (Sections 6.4, 6.5) with actual frequency points, 420 digits.
# Start: rank 1 system of the paraboloid.  Each step r -> r+1: choose i with C_i=1, two points z,z' of ONE component of the family i with
# z'-z = R d_0, |(d_0)_V|>=c ; windows h (around g(z)), l (around g(z')), h_k ; cells |z-a|<=delta R, and for the families k also |n.(z-a)|<=delta ;
# new coordinates (6.14).  Then (W1)-(W4), (S1)-(S3) are checked on sampled points.  Points lie on w = O(eps s^2).
import mpmath as mp, random, sys
mp.mp.dps=420
rnd=random.Random(11)
def U(a,b): return mp.mpf(rnd.uniform(a,b))
def norm(v): return mp.sqrt(sum(x*x for x in v))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def col(M,j,n): return [M[i,j] for i in range(n)]
def mv(M,v,n): return [sum(M[i,j]*v[j] for j in range(n)) for i in range(n)]
class Wave:            # one component omega of a wave: index i, C_i, gamma, const c, and points on w=O(eps s^2)
    def __init__(s,i,C,gam,c): s.i=i; s.C=C; s.gam=gam; s.c=c; s.pts=[]; s.lab=[]
def g(W,B,z,n): return [a+b for a,b in zip(mv(B,z,n),W.gam)]
def w(W,B,z,n): return z[W.i]/W.C+2*dot(W.gam,z)+dot(z,mv(B,z,n))+W.c
def perp_random(v,n,size):
    x=[mp.mpf(rnd.gauss(0,1)) for _ in range(n)]
    t=dot(x,v)/dot(v,v); x=[a-t*b for a,b in zip(x,v)]
    m=norm(x); return [a/m*size for a in x]
def onsurface(W,B,v,z0,u,n,epss2):   # z0+u+tau v with w = random O(eps s^2)
    z=[a+b for a,b in zip(z0,u)]
    tau=-w(W,B,z,n)/( (v[W.i]/W.C) )+epss2*U(-1,1)    # d/dtau w(z+tau v)=v_i/C_i + 2 g.v = 1
    return [a+tau*b for a,b in zip(z,v)]
stats={}
def rec(key,val,mode='max'):
    val=float(val)
    if key not in stats: stats[key]=val
    else: stats[key]=max(stats[key],val) if mode=='max' else min(stats[key],val)
def run(n):
    s=mp.mpf(10)**(-70); eps=mp.mpf('0.01'); lam=mp.mpf('0.01'); kap=mp.mpf('0.01')
    B=mp.eye(n); B[0,0]=0
    C=[mp.mpf(1)]; v=[mp.mpf(1)]+[mp.mpf(0)]*(n-1)
    W1=Wave(0,mp.mpf(1),[mp.mpf(0)]*n,mp.mpf(0))
    fam=[W1]; base=[[mp.mpf(0)]*n]; T=mp.eye(n)     # base point of each family
    size=[kap]                                      # admissible |z-z'| for each family (all tangential directions)
    for r in range(1,n):
        ones=[j for j in range(r) if C[j]==1]; i=rnd.choice(ones)
        R=kap*mp.mpf(10)**(-U(0.5,6 if r<3 else 3))
        delta=mp.mpf('0.002')
        # direction d0 tangential to the surface of family i with |(d0)_V|>=c
        W=fam[i]
        while True:
            u=perp_random(v,n,mp.mpf(1))
            if norm(u[r:])>0.3: break
        z=base[i]; zp=onsurface(W,B,v,z,[R*a for a in u],n,eps*s*s)
        d0=[(a-b)/R for a,b in zip(zp,z)]
        rec('|d0|',norm(d0)); rec('|d0_V| min',norm(d0[r:]),'min')
        gi=g(W,B,z,n); gr1=g(W,B,zp,n)
        # windows of the other families: a label near the base point
        gl=[None]*(r+1); gl[i]=gi; gl[r]=gr1
        for k in range(r):
            if k!=i: gl[k]=g(fam[k],B,base[k],n)
        N0=mp.eye(n)
        for k in range(r):
            for j in range(n): N0[k,j]=(1 if j==k else 0)+2*C[k]*gl[k][j]
        N0i=N0**-1; Dg=mp.eye(n); Dg[i,i]=R; Uc=N0i*Dg
        nvec=[(N0[i,j])/R**2 for j in range(n)]
        # Gamma
        Bp=Uc.T*B*Uc
        H=[[mp.mpf(1) if j==k else mp.mpf(0) for j in range(n)] for k in range(r)]
        t=mv(Uc.T,mv(B,d0,n),n); H.append([(1 if j==i else 0)+2*t[j] for j in range(n)])
        HV=[H[r][j] if j>=r else mp.mpf(0) for j in range(n)]
        rec('|H_V| min',norm(HV),'min')
        # basis of Z0 = {x in V: x.HV=0}
        Z0=[]
        cand=[[mp.mpf(1) if j==k else mp.mpf(0) for j in range(n)] for k in range(r,n)]
        nh=dot(HV,HV)
        def ip(a,b): return dot(a,mv(Bp,b,n))
        for x in sorted(cand,key=lambda x:abs(dot(x,HV))):
            y=[a-dot(x,HV)/nh*b for a,b in zip(x,HV)]
            for q in Z0: c_=ip(q,y); y=[a-c_*b for a,b in zip(y,q)]
            nn=ip(y,y)
            if nn>mp.mpf(10)**(-20) and len(Z0)<n-r-1:
                nn=mp.sqrt(nn); Z0.append([a/nn for a in y])
        assert len(Z0)==n-r-1
        cols=[]
        for io in range(r+1):
            if io<r:
                x=[mp.mpf(1) if j==io else mp.mpf(0) for j in range(n)]
                co=(0-dot(H[r],x))/nh
            else: x=[mp.mpf(0)]*n; co=1/nh
            x=[a+co*b for a,b in zip(x,HV)]
            for q in Z0: c_=ip(q,x); x=[a-c_*b for a,b in zip(x,q)]
            cols.append(x)
        cols+=Z0
        Gam=mp.matrix(n,n)
        for j in range(n):
            for a in range(n): Gam[a,j]=cols[j][a]
        P=R*Uc*Gam; Pi=P**-1
        Bn=Gam.T*Bp*Gam
        beta0=mp.mpf('0.01'); s2=beta0*s/R; epsn=eps/beta0**2
        Cn=[C[k]*R if k!=i else mp.mpf(1) for k in range(r)]+[mp.mpf(1)]
        vn=Cn+[mp.mpf(0)]*(n-r-1)
        # new families and their points
        newf=[]; newb=[]
        for io in range(r+1):
            old=fam[i] if io in (i,r) else fam[io]
            z0=z if io==i else (zp if io==r else base[io])
            # sample points of one component: |z-a|<=delta R , for k also |n.(z-a)|<=delta
            pts=[]
            while len(pts)<8:
                u=perp_random(v,n,delta*R*U(0,1))
                if io not in (i,r):
                    # make n.(z-a) small: remove the component along the gradient direction of n restricted to the surface
                    q=onsurface(old,B,v,z0,u,n,eps*s*s)
                    dz=[a-b for a,b in zip(q,z0)]
                    nd=dot(nvec,dz)
                    if abs(nd)>delta:
                        # correct u by Newton steps along the projection of nvec to v-perp (tangent effect: n.(u+tau v), tau=-(..)
                        for _ in range(6):
                            h_=mp.mpf(10)**(-60)
                            grad=[]
                            for a in range(n):
                                up=list(u); up[a]+=h_
                                qq=onsurface_exact(old,B,v,z0,up,n)
                                q0=onsurface_exact(old,B,v,z0,u,n)
                                grad.append((dot(nvec,qq)-dot(nvec,q0))/h_)
                            q0=onsurface_exact(old,B,v,z0,u,n); val=dot(nvec,[a-b for a,b in zip(q0,z0)])-delta*U(-.9,.9)
                            tproj=dot(grad,v)/dot(v,v); gr=[a-tproj*b for a,b in zip(grad,v)]
                            st=val/dot(gr,gr); u=[a-st*b for a,b in zip(u,gr)]
                        if norm(u)>delta*R*2: continue
                        q=onsurface(old,B,v,z0,u,n,eps*s*s)
                        nd=dot(nvec,[a-b for a,b in zip(q,z0)])
                        if abs(nd)>delta*1.01: continue
                    pts.append(q)
                else:
                    pts.append(onsurface(old,B,v,z0,u,n,eps*s*s))
            # new wave data
            Wn=Wave(io,Cn[io],None,None)
            gg=[a-b for a,b in zip(old.gam,gl[io])]
            Wn.gam=[x/R**2 for x in mv(P.T,gg,n)]
            Zs=[mv(Pi,q,n) for q in pts]; Z00=mv(Pi,z0,n)
            Wn.c=old.c/R**2
            newf.append(Wn); newb.append(Z00)
            for q,Z in zip(pts,Zs):
                gn=g(Wn,Bn,Z,n); gn2=[x/R**2 for x in mv(P.T,[a-b for a,b in zip(g(old,B,q,n),gl[io])],n)]
                rec('identity g_new',norm([a-b for a,b in zip(gn,gn2)])*mp.mpf(10)**40)
                wn=w(Wn,Bn,Z,n); rec('identity w_new',abs(wn-w(old,B,q,n)/R**2)/s2**2)
                rec('|w_new|/(eps s\'^2)',abs(wn)/(epsn*s2**2))
                rec('|g_new|/delta',norm(gn)/delta)
                rec('|Z-Z0|/(delta+eps)',norm([a-b for a,b in zip(Z,Z00)])/(delta+eps))
                rec('|n.dz|/(delta+eps)',abs(dot(nvec,[a-b for a,b in zip(q,z0)]))/(delta+eps))
                rec('|g_new.v_new|',abs(dot(gn,vn))*mp.mpf(10)**40)
            for a in range(len(pts)):
                for b in range(a):
                    dz=norm([x-y for x,y in zip(pts[a],pts[b])]); dZ=norm([x-y for x,y in zip(Zs[a],Zs[b])])
                    if dZ>0: rec('|dz|/(R|dZ|) (W3)',dz/(R*dZ))
        # S2
        rec('|B_new v_new|',norm(mv(Bn,vn,n))*mp.mpf(10)**40)
        ev=mp.eigsy(Bn,eigvals_only=True); ev=sorted([ev[j] for j in range(n)])
        rec('lowest non-zero eigenvalue n=%d'%n,ev[1],'min'); rec('largest eigenvalue n=%d'%n,ev[-1])
        for io in range(r+1,n):
            e=[mp.mpf(1) if j==io else mp.mpf(0) for j in range(n)]
            rec('B e=e',norm([a-b for a,b in zip(mv(Bn,e,n),e)])*mp.mpf(10)**40)
        fam=newf; base=newb; B=Bn; C=Cn; v=vn; s=s2; kap=delta*3; eps=mp.mpf('0.01'); T=T*P
    rec('final number of C=1',sum(1 for c in C if c==1),'min')
def onsurface_exact(W,B,v,z0,u,n):
    z=[a+b for a,b in zip(z0,u)]; tau=-w(W,B,z,n)
    return [a+tau*b for a,b in zip(z,v)]
for n in (3,4,5):
    for tr in range(40 if n==3 else (30 if n==4 else 20)): run(n)
for k in stats: print('%-40s %.4g'%(k,stats[k]))
