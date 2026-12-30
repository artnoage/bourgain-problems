"""Direct solution of -Lap W + W = |W|^{p-1}W, W=e^{im th} f(rho,|z|), d=3,4,5 (own code, independent of num/ring_d.py).
s=log rho; f_ss - m^2 f + rho^2 (Lap_z f - f + f^p)=0; y=m(s-s0), s0=log(sqrt2 m).  sinc collocation in y and in z (even in z)."""
import numpy as np, sys, time
from numpy.polynomial.legendre import leggauss
from sec4_check import sinc_D2, sinc_D1
from cd_const import ground
from math import pi,gamma
def solve(d,m,hy=0.20,hz=0.26,L1=18,Lr=13,Lz=11.0,verbose=False):
    p=1+4/d; k=d-2
    s0=np.log(np.sqrt(2)*m); y2=m*np.log(1+Lr/(np.sqrt(2)*m))
    ny=int((L1+y2)/hy)+1; y=-L1+hy*np.arange(ny); h=hy
    rho=np.exp(s0+y/m); D2y=sinc_D2(ny,h)*m*m
    n2=int(Lz/hz); zf=(np.arange(-n2,n2)+0.5)*hz; pos=np.arange(n2,2*n2); neg=2*n2-1-pos; z=zf[pos]
    D1=sinc_D1(2*n2,hz); D2=sinc_D2(2*n2,hz)
    Lap=D2+np.diag((k-1)/zf)@D1
    Lz_e=Lap[np.ix_(pos,pos)]+Lap[np.ix_(pos,neg)]
    N=ny*n2
    xx,ww=leggauss(120); rr=(xx+1)/2*Lz; wr=ww/2*Lz*rr**(k-1)*(2*pi**(k/2)/gamma(k/2))
    IM=np.sinc((rr[:,None]-zf[None,:])/hz); IMe=IM[:,pos]+IM[:,neg]
    lo,hi,sol=ground(d-1,p)
    def U(r):
        r=np.asarray(r); rc=9.0; sh=r.shape; r=r.ravel()
        u=sol.sol(np.minimum(np.maximum(r,1e-6),rc))[0]
        uc=sol.sol(rc)[0]; return np.where(r<rc,u,uc*np.exp(-np.sqrt(1.5)*(r-rc))*(rc/np.maximum(r,rc))**((d-2)/2)).reshape(sh)
    RHO,ZZ=np.meshgrid(rho,z,indexing='ij')
    f=U(np.sqrt((RHO-np.sqrt(2)*m)**2+ZZ**2)).ravel()
    A=np.kron(D2y-m*m*np.eye(ny),np.eye(n2))+np.kron(np.diag(rho**2),Lz_e-np.eye(n2))
    r2=np.repeat(rho**2,n2); sc=1/(m*m+r2)
    for it in range(25):
        G=A@f+r2*np.sign(f)*np.abs(f)**p
        J=A+np.diag(r2*p*np.abs(f)**(p-1))
        df=np.linalg.solve(J*sc[:,None],-G*sc); nr=np.max(np.abs(df))
        f=f+df*min(1,0.5*np.max(np.abs(f))/max(nr,1e-300))
        if verbose: print('   ',it,nr,flush=True)
        if nr<1e-9*np.max(np.abs(f)): break
    F=f.reshape(ny,n2); ds=h/m
    E=IMe@F.T; full=np.zeros((2*n2,ny)); full[pos]=F.T; full[neg]=F.T; Ez=IM@(D1@full)
    Es=IMe@(m*(sinc_D1(ny,h)@F)).T
    I=lambda g:np.sum(wr@g)*ds
    r2v=(rho**2)[None,:]
    NN=I(E**2*r2v); D_=I(Es**2)+I(Ez**2*r2v); H=I(E**2); FF=I(np.abs(E)**(p+1)*r2v)
    return dict(M=2*pi*NN,it=it,res=nr,minf=F.min(),maxf=F.max(),neh=(D_+m*m*H+NN)/FF-1,poh=(D_+m*m*H)/(2/(p+1)*FF)-1,N=N)
if __name__=="__main__":
    const={3:(228.120988,28.907190),4:(1425.436373,180.137227),5:(10147.712542,1279.858611)}
    d=int(sys.argv[1]); c,c1=const[d]; hy=float(sys.argv[2]); hz=float(sys.argv[3])
    for m in map(int,sys.argv[4:]):
        t=time.time(); r=solve(d,m,hy=hy,hz=hz)
        print(f"d={d} m={m}: M={r['M']:.6f}  M-c_d m={r['M']-c*m:+.6f}  m(M-c_d m)={m*(r['M']-c*m):.4f} (c'_d={c1:.3f})  it={r['it']} res={r['res']:.1e} min f={r['minf']:.1e} max f={r['maxf']:.4f} Nehari {r['neh']:.1e} Pohozaev {r['poh']:.1e}  N={r['N']} t={time.time()-t:.1f}s",flush=True)
