# Lemma 9Z: for given z the maximum over ALL levels e of #{j in [0,N]^2 : |v(T^j z)-e|<=N^-C}, by sorting; structured z, omega, v.
import numpy as np, itertools, math
rng=np.random.default_rng(3)
g=(math.sqrt(5)-1)/2; s2=math.sqrt(2)-1; s3=math.sqrt(3)-1
oms={'golden,golden':(g,g),'golden,sqrt2':(g,s2),'sqrt2,2sqrt2':(s2,2*s2%1),'golden,1-golden':(g,1-g),'sqrt3,sqrt2':(s3,s2)}
c=lambda t:np.cos(2*np.pi*t); s=lambda t:np.sin(2*np.pi*t)
vs={'cx+2cy':lambda x,y:c(x)+2*c(y),
    'cx+1.3cy+.6c(x+y)':lambda x,y:c(x)+1.3*c(y)+.6*c(x+y),
    'sym: cx+cy+.5c(x+y)... not (H) in general':lambda x,y:c(x)+c(y)+.5*c(x+y),
    'cx+cy+.7cxcy':lambda x,y:c(x)+c(y)+.7*c(x)*c(y),
    'cx+.4c2x+1.7sy':lambda x,y:c(x)+.4*c(2*x)+1.7*s(y)}
def maxwin(vals,w):
    vals=np.sort(vals); k=np.searchsorted(vals,vals+w,side='right')-np.arange(len(vals)); i=int(np.argmax(k)); return int(k[i]),vals[i]
for N in (50,100,300,1000):
    j=np.arange(N+1)
    for vn,vf in vs.items():
        for on,(w1,w2) in oms.items():
            best={C:(0,None,None) for C in (2,3,4)}
            zs=[(0,0),(-(N//2)*w1,-(N//2)*w2),(0.5-(N//2)*w1,-(N//2)*w2),(-(N//2)*w1,0.3),(0.1,0.1),(0.25,0.25),(-(N//2)*w1+w1/2,-(N//2)*w2+w2/2)]
            ntr={50:60,100:40,300:12,1000:3}[N]
            zs+= [(t,t) for t in rng.random(ntr)]+[(-(N//2)*w1,t) for t in rng.random(ntr)]+[tuple(rng.random(2)) for _ in range(ntr)]
            for z in zs:
                X=(z[0]+j*w1)%1; Y=(z[1]+j*w2)%1
                V=vf(X[:,None],Y[None,:]).ravel()
                for C in best:
                    w=2*max(N**(-float(C)),2e-12)
                    k,e=maxwin(V,w)
                    if k>best[C][0]: best[C]=(k,z,e)
            print(N,vn[:22],'|',on,'|',{C:best[C][0] for C in best}, 'level at C=4: %.4f'%best[4][2])
