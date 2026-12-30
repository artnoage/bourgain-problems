# FUP norms for the carpet limit set, all of X=Lambda(h), smooth cut-off chi(|x-y|)=0 for |x-y|<0.35.
import sys, time
src=open('carpet_fup.py').read().split("Q1 = ")[0]
exec(src)
def bump(t): 
    s=np.clip((t-.35)/.3,0,1); return s*s*(3-2*s)
def norm_full(z,h,step,it=60):
    n=len(z); T=2/h; K=np.empty((n,n),np.complex64)
    for i in range(0,n,512):
        D=np.abs(z[i:i+512,None]-z[None,:]); np.maximum(D,1e-9,out=D)
        K[i:i+512]=(np.exp(1j*T*np.log(D))*bump(D)).astype(np.complex64)
    K*=step*step/(2*np.pi*h)
    v=(rng.normal(size=n)+1j*rng.normal(size=n)).astype(np.complex64); v/=np.linalg.norm(v); s=0
    for _ in range(it):
        u=K@v; v=np.conj(np.conj(u)@K); s=np.linalg.norm(v); v/=s
    return math.sqrt(s)
prev=None
for h in [1/50,1/100,1/200,1/400,1/800,1/1200]:
    t0=time.time(); orb=orbit(h*.8); cen=(orb[:,1]+1j*orb[:,2])/orb[:,0]; rad=1/orb[:,0]; step=h
    n=int(2.2/step); g=(np.arange(n)-n/2+.5)*step; keep=np.ones((n,n),bool); X,Y=np.meshgrid(g,g); Z=X+1j*Y
    keep&=np.abs(Z)<=1+h
    for ce,ra in zip(cen,rad):
        if abs(ce)<1e-9 and abs(ra-1)<1e-9: continue
        if ra<=h: continue
        i0=max(0,int((ce.real-ra)/step+n/2)-1); i1=min(n,int((ce.real+ra)/step+n/2)+2); j0=max(0,int((ce.imag-ra)/step+n/2)-1); j1=min(n,int((ce.imag+ra)/step+n/2)+2)
        keep[j0:j1,i0:i1]&=~(np.abs(Z[j0:j1,i0:i1]-ce)<ra-h)
    z=Z[keep]; s=norm_full(z,h,step)
    line='h=1/%d N=%d area*h^-2 -> N*h^2=%.4f norm=%.4f'%(round(1/h),len(z),len(z)*h*h,s)
    if prev: line+='  exponent %.3f  (local box dim %.3f)'%(math.log(prev[1]/s)/math.log(prev[0]/h), math.log(len(z)/prev[2])/math.log(prev[0]/h))
    prev=(h,s,len(z)); print(line,' %.0fs'%(time.time()-t0)); sys.stdout.flush()
