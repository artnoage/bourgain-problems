# Independent test of Theorem 1 and Addendum: build f,g from (q,h) satisfying (2)-(4) (spectra NOT disjoint), check
#  * |f|=|g|=1, continuity, winding numbers difference 1
#  * f^(n)-g^(n) = 2 q^(k) [K|n], f^(n)+g^(n) = (8i/K) h^(k), and f^(n)=g^(n) if K does not divide n
import numpy as np
rng=np.random.default_rng(1)
def smooth_bump(y,a,b):
    z=(y-a)/(b-a); out=np.zeros_like(y); m=(z>0)&(z<1); out[m]=np.exp(4-1/(z[m]*(1-z[m]))); return out
def make_qh(Ny, wild):
    y=np.arange(Ny)/Ny
    # I=(u,v) around 0: u=-0.05, v=0.05 ; C=[0.30,0.62]
    c0,c1,c2,c3=0.30,0.40,0.52,0.62
    q=np.zeros(Ny); h=np.zeros(Ny); b=np.zeros(Ny)
    # b with overshoot up to 0.95*pi and dips
    m=(y>=c0)&(y<=c1); t=(y[m]-c0)/(c1-c0); b[m]=-np.pi/2*(1-t)*(0.5+0.5*np.cos(6*np.pi*t*wild)**2) if wild else -np.pi/2*(1-t)
    b[m]=np.where(t==0,-np.pi/2,b[m])
    m2=(y>=c1)&(y<=c2); t=(y[m2]-c1)/(c2-c1); b[m2]=np.pi/2*t+0.45*np.pi*np.sin(np.pi*t)**2*(np.sin(3*np.pi*t)**2 if wild else 1)
    b=np.clip(b,-np.pi/2,np.pi)
    mm=(y>=c0)&(y<=c2); q[mm]=np.cos(b[mm]); m3=(y>=c1)&(y<=c2); h[m3]=0.5*np.sin(b[m3]); m4=(y>c2)&(y<=c3); h[m4]=0.5; q[m4]=0
    # after c3: h goes 1/2 -> 0 , then alternate bumps of q and h on (c3,.95) and (.05,c0)
    m5=(y>c3)&(y<0.66); h[m5]=0.5*np.cos(np.pi/2*(y[m5]-c3)/(0.66-c3))**2
    edges=np.sort(rng.uniform(0.66,0.95,9)); 
    for i in range(8):
        a=rng.uniform(-0.98,0.98)
        if i%2: q+=a*smooth_bump(y,edges[i],edges[i+1])
        else: h+=a*smooth_bump(y,edges[i],edges[i+1])
    edges=np.sort(rng.uniform(0.05,0.30,9))
    for i in range(8):
        a=rng.uniform(-0.98,0.98)
        if i%2: q+=a*smooth_bump(y,edges[i],edges[i+1])
        else: h+=a*smooth_bump(y,edges[i],edges[i+1])
    return y,q,h,b,(c0,c1,c2,c3)
def P(a,h):
    hp=np.maximum(h,0); hm=np.maximum(-h,0); fp=np.arccos(1-2*hp); fm=np.arccos(1-2*hm); r=np.sqrt(np.maximum(1-a*a,0))
    return np.array([1j*r*np.exp(1j*fm),1j*r*np.exp(-1j*fm),-1j*r*np.exp(1j*fp),-1j*r*np.exp(-1j*fp)])
def build(K,Ny,wild):
    y,q,h,b,(c0,c1,c2,c3)=make_qh(Ny,wild)
    p=np.zeros((K,Ny),complex); eps=[(1 if l%2 else -1) for l in range(5,K+1)]
    p[:4]=P(q,h)
    s=np.abs(np.sin(b)); m=(y>=c0)&(y<=c2)
    p[0][m]=1j*s[m]; p[1][m]=1j*s[m]; p[2][m]=1j*np.sin(b[m]); p[3][m]=-1j*s[m]
    m=(y>c2)&(y<=c3); psi=np.pi/2*(1-(y[m]-c2)/(c3-c2)); p[0][m]=1j; p[1][m]=1j; p[2][m]=np.exp(1j*psi); p[3][m]=-np.exp(1j*psi)
    for l in range(5,K+1): p[l-1]=eps[l-5]*1j*np.sqrt(np.maximum(1-q*q,0))
    # on I: permute values so that p_l(1)=p_{l+1}(0): do it on (0.95,1)
    vals=[1j,1j,-1j,-1j]+[e*1j for e in eps]; target=[vals[(l+1)%K] for l in range(K)]
    cur=vals[:]; swaps=[]
    for l in range(K):
        if abs(cur[l]-target[l])>1e-9:
            for l2 in range(l+1,K):
                if abs(cur[l2]-target[l])<1e-9 and abs(cur[l2]-target[l2])>1e-9:
                    swaps.append((l,l2)); cur[l],cur[l2]=cur[l2],cur[l]; break
    assert all(abs(cur[l]-target[l])<1e-9 for l in range(K))
    m=y>=0.95; cur=np.array(vals); tt=(y[m]-0.95)/0.05*max(1,len(swaps)); 
    pp=np.tile(cur[:,None],(1,m.sum()))
    for i,(l,l2) in enumerate(swaps):
        ps=np.pi*np.clip(tt-i,0,1); base=pp[l].copy(),pp[l2].copy()
        pp[l]=base[0]*np.exp(1j*ps); pp[l2]=base[1]*np.exp(1j*ps)
    p[:,m]=pp
    f=(p+q).reshape(-1); g=(p-q).reshape(-1)
    return y,q,h,p,f,g
def wind(f):
    d=np.angle(np.roll(f,-1)/f); return d.sum()/(2*np.pi), np.abs(d).max()
for K in (4,6,8,12):
  for wild in (0,1):
    Ny=60000
    y,q,h,p,f,g=build(K,Ny,wild)
    F=np.fft.fft(f)/f.size; G=np.fft.fft(g)/g.size; qh=np.fft.fft(q)/Ny; hh=np.fft.fft(h)/Ny
    n=np.arange(f.size); e1=np.abs((F-G)[n%K!=0]).max(); e2=np.abs((F-G)[::K]-2*qh).max(); e3=np.abs((F+G)[::K]-8j/K*hh).max()
    print(K,wild,"max||f|-1|,||g|-1|:",np.abs(np.abs(f)-1).max(),np.abs(np.abs(g)-1).max(),"wind f,g:",wind(f),wind(g),"coef errs",e1,e2,e3)
