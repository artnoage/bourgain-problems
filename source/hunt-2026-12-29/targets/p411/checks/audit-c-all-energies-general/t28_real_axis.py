# The candidate for the hidden case (irrational omega): on the real axis check slope 2 pi of L(E,.) on [y_a,y_b], ell(E)>0, and a(E) constant.
import numpy as np, sys
f=np.load('irr_0.032661_80.npz'); c=f['c'].copy(); b=f['b'].copy(); om=float(f['om'])
kk=np.arange(1,len(c)+1)
use=kk<=int(sys.argv[1]) if len(sys.argv)>1 else kk<=25
c=np.where(use,c,0); b=np.where(use,b,0)
def v(z,b=b):
    out=np.zeros(z.shape,complex)
    for k in kk[use]:
        if c[k-1]!=0 or b[k-1]!=0:
            out+=2*c[k-1]*np.cos(2*np.pi*k*z)+2*b[k-1]*np.sin(2*np.pi*k*z)
    return out
xx=np.linspace(0,1,4001); vr=v(xx+0j).real; lo,hi=vr.min()-2,vr.max()+2
print("omega",om,"range of v",vr.min(),vr.max()," c1,c3",c[0],c[2]," b1,b3,b5,b7",b[0],b[2],b[4],b[6])
E=np.linspace(lo,hi,601).astype(complex)
def run(y,b,M=512,it=400):
    x=np.arange(M)/M; k=np.fft.fftfreq(M,1/M)
    T=E[:,None]-v(x+1j*y,b)[None,:]; sh=np.exp(-2j*np.pi*k*om); tau=np.zeros_like(T)
    for i in range(it):
        new=np.fft.ifft(np.fft.fft(1/(T-tau),axis=1)*sh,axis=1)
        dl=np.abs(new-tau).max(); tau=new
        if dl<1e-14: break
    m=T-tau; g=-m*np.exp(2j*np.pi*x)[None,:]
    ph=np.unwrap(np.angle(g),axis=1); w=np.round((ph[:,-1]-ph[:,0]+np.angle(g[:,0]/g[:,-1]))/(2*np.pi))
    ell=np.log(np.abs(g)).mean(1)-2*np.pi*y; a=ph.mean(1)/(2*np.pi)
    return ell,a,w,dl,i,np.abs(m).min()
ref=None
for y in (0.18,0.20,0.24):
    ell,a,w,dl,i,mm=run(y,b)
    a=a-np.round(a)
    print(f"y={y}: iterations {i}, last change {dl:.1e}, min|m| {mm:.3f}, winding numbers {np.unique(w)}, ell-log2 in [{(ell-np.log(2)).min():+.5f},{(ell-np.log(2)).max():+.5f}], a range {np.ptp(a):.2e}"+("" if ref is None else f", |ell-ell(first y)| {np.abs(ell-ref).max():.1e}"))
    if ref is None: ref=ell
for nm,bb in (("b_5:=0",np.where(kk==5,0,b)),("only b_5",np.where(kk==5,b,0)),("2b",2*b)):
    ell,a,w,dl,i,mm=run(0.18,bb); a=a-np.round(a); print(nm,": a range on the real axis",np.ptp(a))
