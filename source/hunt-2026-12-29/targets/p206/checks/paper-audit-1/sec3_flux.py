"""Lemma 3.4 (flux removal), carried out literally on a grid.  P=27, s=4 (6s+1=25<=P), Y=T, Y'=T^2,
Phi(t,y1,y2)=(t, y1 + c sin 2pi(P t + y2)).  F^(i) = three curved strips (t-a_l(y)) of half-width r_i."""
import numpy as np
rng=np.random.default_rng(3)
P,s=27,4; n0=24; N=P*n0; m=24
def nz(x): return np.abs(x-np.round(x))
a=[lambda y:0.13+0.030*np.sin(2*np.pi*y), lambda y:0.52+0.025*np.cos(2*np.pi*y), lambda y:0.80+0.012*np.sin(4*np.pi*y)]
r=[0.25/P,0.60/P,0.95/P]        # width < 2/P: at most 2 points per fibre and strip, nu_P(F^(3)) <= 6 <= 2s
def inF(i,t,y): return np.any([nz(t-f(y))<=r[i] for f in a],axis=0)
# ----- discrete lemmas 3.2, 3.3
W=np.exp(2j*np.pi*np.outer(np.arange(P),np.arange(P))/P)       # W[r,j]=e(rj/P)
absr=np.minimum(np.arange(P),P-np.arange(P)); low=absr<=s; dbl=np.zeros(P,bool); dbl[(2*np.arange(-s,s+1))%P]=True
cache={}
def transport(J):
    J=tuple(sorted(J))
    if J in cache: return cache[J]
    assert len(J)<=2*s
    free=[g for g in range(P)][:2*s-len(J)]; z=np.array([j/P for j in J]+[(g+1/3)/P for g in free]); x=np.arange(P)/P
    B0=np.prod(2*np.sin(np.pi*(x[:,None]-z)),axis=1); B1=np.prod(2*np.sin(2*np.pi*(x[:,None]-z)),axis=1)
    B0/=np.abs(B0).max(); B1/=np.abs(B1).max(); B0[list(J)]=0; B1[list(J)]=0
    Jc=[j for j in range(P) if j not in J]
    # unknown real A0,A1 on J^c with spectral conditions;   minimum-norm right inverse
    rows=[np.concatenate([np.diag(B0)[Jc][:,Jc],np.diag(B1)[Jc][:,Jc]],axis=1)]
    c0=np.conj(W[low][:,Jc]); c1=np.conj(W[dbl][:,Jc]); O0=np.zeros_like(c1); O1=np.zeros_like(c0)
    con=np.concatenate([np.concatenate([c0,O1],axis=1),np.concatenate([O0,c1],axis=1)]); con=np.concatenate([con.real,con.imag])
    M=np.concatenate(rows+[con]); pin=np.linalg.pinv(M,rcond=1e-11)[:,:len(Jc)]
    A=np.zeros((2,P,P)); 
    for k in (0,1): A[k][np.ix_(Jc,Jc)]=pin[k*len(Jc):(k+1)*len(Jc)]
    # Lemma 3.3
    a2=B0**2/np.mean(B0**2); lo2=absr<=2*s
    C=np.conj(W[lo2][:,Jc])/P; rhs=(np.arange(P)[lo2]==0).astype(float); al=np.zeros(P); al[Jc]=np.linalg.lstsq(np.concatenate([C.real,C.imag]),np.concatenate([rhs,0*rhs]),rcond=None)[0]
    cache[J]=(B0,B1,A,al,a2); return cache[J]
# ----- covers of the orbit space (tau=Pt, y)
def bump(x): x=np.clip(np.abs(x),0,1); return np.where(x<1,np.exp(1-1/np.maximum(1-x**2,1e-300)),0)
def cover(nt,ny,i):
    out=[]
    for A_ in range(nt):
        for B_ in range(ny):
            tt=np.linspace(-1,1,41)/nt+A_/nt; yy=np.linspace(-1,1,41)/ny+B_/ny
            T,Y=np.meshgrid(tt/P,yy,indexing='ij'); J=[]
            for j in range(P):
                if inF(i,T+j/P,Y).any():
                    assert inF(i+1,T+j/P,Y).all(),'cover not fine enough'; J.append(j)
            out.append((A_/nt,B_/ny,tuple(J)))
    return out
t=np.arange(N)/N; y1=np.arange(m)/m; y2=np.arange(m)/m
T,Y1,Y2=np.meshgrid(t,y1,y2,indexing='ij'); G=Y1+0.21*np.sin(2*np.pi*(P*T+Y2))
nt,ny=16,60
nu3=max(sum(inF(2,tt+j/P,yy) for j in range(P)).max() for tt,yy in [np.meshgrid(np.linspace(0,1/P,41),np.linspace(0,1,201),indexing='ij')])
print('nu_P(F3) =',nu3,' 2s =',2*s); assert nu3<=2*s
def pieces(nt,ny,i):
    """partition of unity + sheet number (functions of the point Phi(t,y'))"""
    cov=cover(nt,ny,i); w=[];num=[]
    tau=P*T
    tot=0
    for (c,d,J) in cov:
        dt=tau-c; dt_r=dt-np.round(dt); dy=nz(G-d); b=bump(dt_r*nt)*bump(dy*ny); w.append(b); tot=tot+b
        num.append(np.mod(np.round(T*P-c-dt_r).astype(int),P))      # t = (c+dt_r+j)/P
    return cov,[b/tot for b in w],num,w
cov2,mu2,num2,_=pieces(nt,ny,1); cov1,mu1,num1,raw1=pieces(nt,ny,0)
# phi: random smooth real function, vanishing on Phi^{-1}(F2), integral zero
dist=np.min([nz(T-f(G)) for f in a],axis=0); cut=np.where(dist>r[1],np.exp(-0.02/np.maximum((dist-r[1])*P,1e-12)),0)
def rnd():
    f=0
    for _ in range(6):
        k=rng.integers(-40,41); k1,k2=rng.integers(-3,4,2); f=f+rng.normal()*np.cos(2*np.pi*(k*T+k1*Y1+k2*Y2+rng.random()))
    return f
phi=cut*(rnd()+0.7); psi_=cut*(1+0.3*np.cos(2*np.pi*Y2)); phi=phi-psi_*phi.mean()/psi_.mean(); phi*=1e-3
print('int phi =',phi.mean(),' sup =',np.abs(phi).max(),' phi=0 on Phi^-1(F2):',np.abs(phi[inF(1,T,G)]).max())
lam=np.abs(phi).max()**.5
al1=0;al2=0
for (c,d,J),w,num in zip(cov2,mu2,num2):
    if not w.any(): continue
    _,_,_,x1,x2=transport(J); al1=al1+w*x1[num]; al2=al2+w*x2[num]
sh=lambda f,j: np.roll(f,-j*n0,axis=0)            # f(t+j/P,y')
bar=sum(sh(phi,j) for j in range(P))/P
pairs=[(bar*al1/lam,lam*al2,'g2')]
psi=phi-bar*al1*al2
PS=np.stack([sh(psi,j) for j in range(P)])        # PS[j]=psi(t+j/P)
for (c,d,J),w,num,raw in zip(cov1,mu1,num1,raw1):
    if not w.any(): continue
    B0,B1,A,_,_=transport(J)
    # psi on sheet i at the fibre through (t,y'): sheet i = point t+(i-num)/P
    idx=np.nonzero(w)
    vals=np.stack([PS[(i-num[idx])%P,idx[0],idx[1],idx[2]] for i in range(P)])       # [sheet, points]
    for k,Bk in ((0,B0),(1,B1)):
        AA=np.zeros_like(phi); AA[idx]=np.einsum('ij,ij->j',A[k][num[idx]].T,vals)*w[idx]
        # mu-tilde: use indicator-type plateau (1 where mu>0); smoothness is irrelevant for the fibrewise spectra
        BB=np.where(w>0,1.0,0)*Bk[num]
        pairs.append((AA/lam,lam*BB,'g%d'%k))
n=np.arange(N); an=np.minimum(n%P,P-n%P); neg={'g0':an<=s,'g1':dbl[n%P],'g2':(an>0)&(an<=2*s)}
S=sum(A*B for A,B,_ in pairs); print('n_c =',len(pairs),' |sum A B - phi| =',np.abs(S-phi).max(),' relative',np.abs(S-phi).max()/lam**2)
worst=0; bnd=0; van=0; F1=inF(0,T,G)
for A,B,g in pairs:
    a_=np.fft.fftn(A)/A.size; b_=np.fft.fftn(B)/B.size; nn=neg[g]
    if g=='g2':
        print('first pair: Ahat(0,0) =',abs(a_[0,0,0]),' Bhat(0,0)/lam =',b_[0,0,0].real/lam); b_=b_.copy(); b_[0,0,0]=0
    worst=max(worst,np.abs(a_[nn]).max()/lam,np.abs(b_[~nn]).max()/lam); bnd=max(bnd,np.abs(A).max()/lam,np.abs(B).max()/lam); van=max(van,np.abs(A[F1]).max(),np.abs(B[F1]).max())
print('largest forbidden coefficient / lam =',worst,'  sup bound C(P) seen =',bnd,'  on Phi^-1(F1):',van)
