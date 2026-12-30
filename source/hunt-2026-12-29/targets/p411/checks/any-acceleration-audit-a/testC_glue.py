import numpy as np
exec(open('testA_lemmas.py').read().split('print("Lemma 3.3')[0])
rng=np.random.default_rng(11)
worst=dict(i=-9,ii=-9,ii_sharp=-9,ivR=-9,ivL=-9,ivP=-9,e33=-9);cnt=dict(ii=0,iv=0)
m9=0;ok9=0
for name,v in (("AMO",lambda x:5*np.cos(2*np.pi*x)),("mix",lambda x:4*np.cos(2*np.pi*x)+5*np.cos(4*np.pi*x)),("amo3",lambda x:8*np.cos(2*np.pi*x))):
    for trial in range(5):
        M=45;n=2*M+1;x=rng.random()
        if trial%2: x=(-rng.integers(5,25)*om/2+1e-8)%1
        ev=np.linalg.eigvalsh(box(v,x,M));e=rng.choice(ev)+rng.choice([0,1e-6,1e-3])
        L=lyap(v,e,n=800,ph=16)
        LN,R,C,P=tables(v,x,e,M)
        lo,lr,lc,lp=(losses(T,L,n) for T in (LN,R,C,P))
        K=max(4,-np.nanmin(lo))
        # (3.3')
        for a in range(n):
            for b in range(a+1,n):
                s=lo[a,b]
                worst['e33']=max(worst['e33'],min(lr[a,b],lr[a,b-1])-s, min(lc[a,b],lc[a+1,b])-s)
        for _ in range(60000):
            a,a2,b2,b=np.sort(rng.integers(0,n,4))
            sX,sY=lo[a,b2],lo[a2,b]
            s=max(sX,sY,K);Z=b2-a2+1
            # (i)
            worst['i']=max(worst['i'],(lo[a2,b2]-lo[a,b])-2*K)
            if L*Z>=6*s+3 or (2*Z*L>=3*s+4*K+np.log(8)):
                cnt['ii']+=1
                worst['ii_sharp']=max(worst['ii_sharp'],lo[a,b]-(2*s+K+np.log(8)))
                worst['ii']=max(worst['ii'],lo[a,b]-7*s)
            s=max(sX,lr[a2,b],K)
            if 2*Z*L>=3*s+4*K+np.log(8):
                worst['ivR']=max(worst['ivR'],lr[a,b]-(2*s+K+np.log(8)))
            s=max(lc[a,b2],sY,K)
            if 2*Z*L>=3*s+4*K+np.log(8):
                worst['ivL']=max(worst['ivL'],lc[a,b]-(2*s+K+np.log(8)))
            s=max(lc[a,b2],lr[a2,b],K)
            if 2*Z*L>=3*s+4*K+np.log(8):
                cnt['iv']+=1;worst['ivP']=max(worst['ivP'],lp[a,b]-(2*s+K+np.log(8)))
        # Lemma 3.9
        for _ in range(3000):
            a=rng.integers(0,n-20);b=a+rng.integers(0,15);s=max(K,rng.uniform(4,12));m=int(np.ceil(4*s/L))+4
            if b+m>=n: continue
            if np.nanmax(lo[a,b:b+m+1])<=s:
                m9+=1
                if any(lr[a,bb]<=3*s and lr[a,bb+1]<=3*s for bb in range(b,b+m)): ok9+=1
print("max violation (negative = holds):",{k:round(float(w),3) for k,w in worst.items()},cnt,"Lemma 3.9 cases",m9,"ok",ok9)
