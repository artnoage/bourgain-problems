# Discrete model of Appendix A: g_i = trigonometric polynomials on T^3 with integer frequencies in C_A(b_i).
# Then u_ij = FT of g_i conj(g_j) is a finite measure on Z^3 and all identities of A.3 are exact.
# We check: (1) formula for D Phi (A.7/A.8) against direct second differences,
#           (2) (A.4): D Phi >= - sum_G w|T+T'| - 2A^2 sum_G w,   Phi <= sum_G w,
#           (3) Lemma A.2 with explicit constants, (4) counting (A.6).
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)

def make(points,A,nf):
    gs=[]
    for b in points:
        fr={}
        tries=0
        while len(fr)<nf and tries<200:
            tries+=1
            d=rng.integers(-int(A//2),int(A//2)+1,size=2)
            if d@d>(A/2)**2: continue
            xi=np.array(b)+d
            e=int(xi@xi)+rng.integers(-int(A//2),int(A//2)+1)
            key=(int(xi[0]),int(xi[1]),e)
            fr[key]=rng.normal()+1j*rng.normal()
        gs.append(fr)
    return gs
def l4(fr):
    # ||g||_4^4 = sum |(g*g)|^2 with g*g = conv
    conv={}
    for a,ca in fr.items():
        for b,cb in fr.items():
            k=(a[0]+b[0],a[1]+b[1],a[2]+b[2]); conv[k]=conv.get(k,0)+ca*cb
    return sum(abs(v)**2 for v in conv.values())
def normalize(gs):
    out=[]
    for fr in gs:
        n=l4(fr)**0.25
        out.append({k:v/n for k,v in fr.items()})
    return out
def refl(h):
    h=np.array(h,float)
    if h@h==0: n=np.array([0.,1.])
    else: n=np.array([-h[1],h[0]])/np.sqrt(h@h)
    return np.eye(2)-2*np.outer(n,n), n

def run(points,A,nf,pi=None):
    N=len(points); gs=normalize(make(points,A,nf))
    b=np.array(points,float)
    if pi is None:
        pi=rng.random(N)**3; 
    pi=pi/pi.sum()
    bar=pi@b; x=b-bar; V=float(pi@(x**2).sum(1))
    # u_ij
    u={}
    byz={}
    for i in range(N):
        for j in range(N):
            d={}
            for a,ca in gs[i].items():
                for c,cc in gs[j].items():
                    k=(a[0]-c[0],a[1]-c[1],a[2]-c[2]); d[k]=d.get(k,0)+ca*np.conj(cc)
            u[i,j]=d
            for k,v in d.items(): byz.setdefault(k,[]).append((i,j,v))
    # G_ijkl, T_ijkl sparse
    G={}; T={}
    for z,lst in byz.items():
        S,n=refl(z[:2])
        xS=x@S
        for (i,j,v) in lst:
            for (k,l,w_) in lst:
                val=(v*np.conj(w_)).real
                key=(i,j,k,l)
                G[key]=G.get(key,0)+val
                T[key]=T.get(key,0)+val*(xS[i]@x[l])
    def Phi(p):
        # || sum sqrt(p_i) g_i ||_4^4
        fr={}
        for i in range(N):
            for k,v in gs[i].items(): fr[k]=fr.get(k,0)+np.sqrt(p[i])*v
        return l4(fr)
    P0=Phi(pi)
    sq=np.sqrt(pi)
    P1=sum(sq[i]*sq[j]*sq[k]*sq[l]*g for (i,j,k,l),g in G.items())
    # second difference (4th order)
    h=1e-3/ (1+np.abs(x).max())
    D=0
    for nu in range(2):
        f=lambda s: Phi(pi*(1+s*x[:,nu]))
        D+=(-f(2*h)+16*f(h)-30*P0+16*f(-h)-f(-2*h))/(12*h*h)
    # formula (first line after (A.Pl))
    D1=0
    for (i,j,k,l),g in G.items():
        w=sq[i]*sq[j]*sq[k]*sq[l]
        e=b[i]-b[j]-b[k]+b[l]
        D1+=w*g*(2*(x[i]@x[l])-0.25*(e@e))
    # G set: exact definition through supports (subset of cG)
    keys=set(G.keys())|{(i,k,j,l) for (i,j,k,l) in G.keys()}
    sumw=0; sumT=0; worst=0; worstinfo=None
    viol=0
    for (i,j,k,l) in keys:
        w=sq[i]*sq[j]*sq[k]*sq[l]
        TT=T.get((i,j,k,l),0)+T.get((i,k,j,l),0)
        sumw+=w; sumT+=w*abs(TT)
        d=np.linalg.norm(b[i]-b[j]); dp=np.linalg.norm(b[k]-b[l]); e=np.linalg.norm(b[i]-b[k]); ep=np.linalg.norm(b[j]-b[l])
        r=max(e,ep)
        if max(d,dp)>=r:
            bound=A*((1.0 if r<=4*A else 0)+1/(1+d))*np.linalg.norm(x[i])*np.linalg.norm(x[l])
            if bound>0:
                q=abs(TT)/bound
                if q>worst: worst=q; worstinfo=(d,dp,e,ep)
            elif abs(TT)>1e-9: viol+=1
    low=-sumT-2*A*A*sumw
    print(f"N={N} A={A} nf={nf} V={V:.2f} Phi={P0:.4f} (sum wG={P1:.4f}, sum_G w={sumw:.3f})  DPhi: diff={D:.4f} formula={D1:.4f}  lower bound (A.4)={low:.2f}  max|T+T'|/(A(..)|x||x|)={worst:.3f} {worstinfo} viol={viol}")
    assert abs(P0-P1)<1e-6*(1+abs(P0)); assert abs(D-D1)<1e-3*(1+abs(D1)); assert D1>=low-1e-6; assert P0<=sumw+1e-9
# lattice, all caps in a square
run([(i,j) for i in range(5) for j in range(5)],2,1)
run([(i,j) for i in range(5) for j in range(5)],2,2,np.ones(25))
run([(3*i,3*j) for i in range(5) for j in range(5)],2,3,np.ones(25))
# lattice in a line (thin slab)
run([(i,0) for i in range(24)],2,2)
run([(2*i,i) for i in range(20)],2,2)
# random points with large distances
run([tuple(rng.integers(-40,41,size=2)) for _ in range(22)],4,4)
run([tuple(rng.integers(-15,16,size=2)) for _ in range(24)],4,3)
# rectangles: many quadruples with d perpendicular e
run([(12*i,7*j) for i in range(6) for j in range(4)],2,3,np.ones(24))
