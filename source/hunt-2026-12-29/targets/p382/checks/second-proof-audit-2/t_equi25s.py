# distribution of w (in F) over G_q for |c_w|<=T, q=25 (not square-free) and q=5: relative rms deviation, split into even and odd part
import numpy as np
Gi=np.array([[[2,3],[1,2]],[[6,35],[1,6]],[[2,-3],[-1,2]],[[6,-35],[-1,6]]],dtype=np.int64)
bar=lambda i:(i+2)%4
def run(q,Ts):
    M=Gi.copy(); L=np.arange(4); Tm=max(Ts); cs=[];ks=[];ss=[]
    pw=np.array([q**3,q**2,q,1])
    while len(M):
        m=np.abs(M[:,1,0])<=Tm; M=M[m]; L=L[m]
        if not len(M): break
        c=M[:,1,0]; cs.append(np.abs(c)); sg=np.sign(c)[:,None]; r=np.mod(sg*M.reshape(-1,4),q); ks.append(r@pw); rn=np.mod(-sg*M.reshape(-1,4),q); ss.append(rn@pw)
        MM=[];LL=[]
        for i in range(4):
            k=L!=bar(i); MM.append(M[k]@Gi[i]); LL.append(np.full(k.sum(),i))
        M=np.concatenate(MM); L=np.concatenate(LL)
    c=np.concatenate(cs); k=np.concatenate(ks); kn=np.concatenate(ss)
    n=q**3; p=[r for r in range(2,q+1) if q%r==0 and all(r%s for s in range(2,r))]
    for r in p: n=n*(r*r-1)//(r*r)
    for T in Ts:
        s=c<=T; N=s.sum(); a=np.bincount(k[s],minlength=q**4).astype(float); b=np.bincount(kn[s],minlength=q**4).astype(float)
        e=(a+b)/2; o=(a-b)/2; mean=N/n
        ev=np.sqrt(((e**2).sum()-n*mean**2)/n)/mean; od=np.sqrt((o**2).sum()/n)/mean
        print("q",q,"T %.0e"%T,"words",N,"rel. rms even part %.4f odd part %.4f"%(ev,od)," random sampling each: %.4f"%(np.sqrt(0.5/mean)),flush=True)
run(5,[1e4,1e5,1e6,1e7,1e8,1e9])
run(25,[1e5,1e6,1e7,1e8,1e9,3e9])
