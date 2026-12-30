# literal implementation of Section 12: spectra, S_A,S_B, discs r(e)=min(3r0,dist/2), contour, cut-offs, g=Re g0; test ||(H0-E)g-delta0||, ||g||
import numpy as np, math, sys
w1=math.sqrt(2)-1; w2=math.sqrt(3)-1; lam1,lam2=3.0,2.5; r0=0.1
def bands(lam,p,q):
    # spectrum of h for the approximant p/q as union of bands (Chambers): edges at x=0,k=0 and x=1/(2q),k=pi (both corners)
    ed=[]
    for x,k in ((0,0),(0.5/q,math.pi),(0,math.pi),(0.5/q,0)):
        n=np.arange(q); H=np.diag(2*lam*np.cos(2*np.pi*(x+n*p/q))).astype(complex)+np.diag(np.ones(q-1),1)+np.diag(np.ones(q-1),-1)
        H[0,q-1]+=np.exp(-1j*k); H[q-1,0]+=np.exp(1j*k); ed.append(np.linalg.eigvalsh(H))
    ed=np.array(ed); return ed.min(0),ed.max(0)
S1=bands(lam1,169,408); S2=bands(lam2,265,362)      # 169/408 ~ sqrt2-1, 265/362 ~ sqrt3-1
def dist(e,S): return np.maximum(np.maximum(S[0]-e,e-S[1]),0).min()
def box(lam,w,th,M):
    n=np.arange(-M,M+1); return np.diag(2*lam*np.cos(2*np.pi*(th+n*w)))+np.diag(np.ones(2*M),1)+np.diag(np.ones(2*M),-1)
def run(M,th,E,verbose=False,nodes=80):
    A=box(lam1,w1,th[0],M); B=box(lam2,w2,th[1],M); ea,Va=np.linalg.eigh(A); eb,Vb=np.linalg.eigh(B)
    ia=[i for i in range(2*M+1) if dist(ea[i],S1)<=r0]; ib=[i for i in range(2*M+1) if dist(eb[i],S2)<=r0]
    SA=ea[ia]; SB=eb[ib]; PA=Va[:,ia]; PB=Vb[:,ib]
    d=np.abs(SA[:,None]-(E-SB)[None,:]).min(1); r=np.minimum(3*r0,0.5*d)
    # arcs: disc i contributes the x-interval where r_i^2-(x-e_i)^2 is maximal and positive
    x,wt=np.polynomial.legendre.leggauss(nodes); g0=np.zeros((2*M+1,2*M+1),complex); Iu=np.zeros(2*M+1,complex); Iw=np.zeros(2*M+1,complex)
    nc=[0,0]; mind=[9e9,9e9]; length=0
    q=M//4; Q=3*M//4
    for i,e in enumerate(SA):
        lo,hi=e-r[i],e+r[i]
        for j,e2 in enumerate(SA):
            if j==i: continue
            # r_i^2-(x-e)^2 >= r_j^2-(x-e2)^2  <=>  2x(e-e2) >= r_j^2-r_i^2+e^2-e2^2
            c=(r[j]**2-r[i]**2+e**2-e2**2)/2
            if e>e2: lo=max(lo,c/(e-e2))
            else: hi=min(hi,c/(e-e2))
        if hi<=lo: continue
        a0=0.0 if hi==e+r[i] else math.acos(min(1,max(-1,(hi-e)/r[i]))); a1=math.pi if lo==e-r[i] else math.acos(min(1,max(-1,(lo-e)/r[i])))
        for sgn in (1,-1):       # upper arc from a0 to a1 (positive orientation: right to left), lower arc from -a1 to -a0
            p0,p1=(a0,a1) if sgn==1 else (-a1,-a0)
            ph=0.5*(p1-p0)*x+0.5*(p1+p0); w=0.5*(p1-p0)*wt; length+=r[i]*(p1-p0)
            for f,ww in zip(ph,w):
                z=e+r[i]*np.exp(1j*f); dz=1j*r[i]*np.exp(1j*f)*ww
                u=PA@(PA[M]/(SA-z)); W=PB@(PB[M]/(SB-(E-z)))
                nc[0 if r[i]>=3*r0-1e-12 else 1]+=1
                mind[0]=min(mind[0],np.abs(z-SA).min()/r[i]); mind[1]=min(mind[1],np.abs(E-z-SB).min()/r[i])
                def cut(phi):
                    k=np.arange(q,Q); np_=k[np.argmin(np.maximum(np.abs(phi[M+k]),np.abs(phi[M+k+1])))]; nm=k[np.argmin(np.maximum(np.abs(phi[M-k]),np.abs(phi[M-k-1])))]
                    c=np.zeros(2*M+1); c[M-nm:M+np_+1]=1; return c*phi
                g0+=np.outer(cut(u),cut(W))*dz; Iu+=u*dz; Iw+=W*dz
    g0*=-1/(2j*math.pi); g=g0.real
    # apply H0-E on Z^2 (g is supported in the interior)
    R=A@g+g@B-E*g; R[M,M]-=1
    dd=np.zeros(2*M+1); dd[M]=1
    return dict(err=np.linalg.norm(R),norm=np.linalg.norm(g),case=nc,ratioA=mind[0],ratioB=mind[1],length=length,resu=np.linalg.norm(Iu+2j*math.pi*(PA@PA[M])),resw=np.linalg.norm(Iw),PAd=np.linalg.norm(PA@PA[M]-dd),sep=d.min(),nA=len(SA),nB=len(SB),edgeA=2*M+1-len(SA),edgeB=2*M+1-len(SB))
if __name__=="__main__":
    rng=np.random.default_rng(11)
    print("spectra: Sigma1 in [%.3f,%.3f], Sigma2 in [%.3f,%.3f]"%(S1[0].min(),S1[1].max(),S2[0].min(),S2[1].max()))
    # an energy in Sigma1+Sigma2 (sum of band centres), one in a gap of the sum if there is one, one near the top
    c1=0.5*(S1[0]+S1[1]); c2=0.5*(S2[0]+S2[1]); E1=float(c1[200]+c2[170]); Etop=float(S1[1].max()+S2[1].max())
    for E in (E1,0.0,Etop-0.05,Etop+0.2):
        for M in (16,24,32,48,64):
            out=[]
            for _ in range(4):
                th=(0.1234,rng.random()); o=run(M,th,E); out.append(o)
            print("E=%.4f M=%d"%(E,M)," err:"," ".join("%.1e"%o['err'] for o in out)," |g|:"," ".join("%.2f"%o['norm'] for o in out)," sep:"," ".join("%.1e"%o['sep'] for o in out)," nodes case1/2:",[o['case'] for o in out][0]," min dist ratios (>=1/3, >=1): %.3f %.3f"%(min(o['ratioA'] for o in out),min(o['ratioB'] for o in out))," residues: %.0e %.0e"%(max(o['resu'] for o in out),max(o['resw'] for o in out))," edge states removed:",[(o['edgeA'],o['edgeB']) for o in out]); sys.stdout.flush()
