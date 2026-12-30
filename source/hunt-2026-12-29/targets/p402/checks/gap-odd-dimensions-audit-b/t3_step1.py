from mob import *
from scipy.linalg import expm
def ball(d,r=1.0):
    v=rng.normal(size=d); return r*rng.uniform()**(1/d)*v/np.linalg.norm(v)
def proj(A): return A@A.T
def lines4(N,N2):
    d=N.shape[0]; Np=np.eye(d)-proj(N); N2p=np.eye(d)-proj(N2)
    U,s,Vt=np.linalg.svd(Np@proj(N2)); g=s[0]; v2=Vt[0]; u2=U[:,0]
    U,s,Vt=np.linalg.svd(N2p@proj(N)); v1=Vt[0]; u1=U[:,0]
    return g,[v1+v2,v1-v2,u1+u2,u1-u2]
stat={}
def up(k,v): stat[k]=max(stat.get(k,0.0),float(v))
cnt={}
for d in (5,7):
  p=(d-1)//2; c1=0.3
  for it in range(60000):
    y=ball(d); 
    dy=10**rng.uniform(-3,0); yp=y+dy*(lambda v:v/np.linalg.norm(v))(rng.normal(size=d))
    N=randO(d)[:,:p]
    # choose e-hat: generic / nearly in N / nearly in N^perp
    typ=it%3; Q=N; Np=perp(N)
    a=rng.normal(size=p); a/=np.linalg.norm(a); b=rng.normal(size=d-p); b/=np.linalg.norm(b)
    th={0:rng.uniform(0,np.pi/2),1:10**rng.uniform(-7,-0.5),2:np.pi/2-10**rng.uniform(-7,-0.5)}[typ]
    e=np.cos(th)*(N@a)+np.sin(th)*(Np@b)
    z2=J(yp-y)
    # z = z2 + s e with |z| in [1/2,1/c1]: need |z2+s e| moderate
    # solve for s with |z2+s e| = R if possible
    R=rng.uniform(0.5,1/c1)
    beta=np.dot(z2,e); disc=beta**2-(np.dot(z2,z2)-R*R)
    if disc<0:
        # choose y' differently: z2 := z - s e
        z=(lambda v:v/np.linalg.norm(v))(rng.normal(size=d))*R
        s=rng.choice([-1,1])/dy; z2=z-s*e
        if np.linalg.norm(z2)<0.5: continue
        yp=y+J(z2)
    else:
        s=-beta+rng.choice([-1,1])*np.sqrt(disc); z=z2+s*e
    x=y+J(z); 
    if np.linalg.norm(x-yp)<c1 or np.linalg.norm(x-y)<c1: continue
    eps=10**rng.uniform(-9,-3)
    X=rng.normal(size=(d,d)); S=(X-X.T); S*=eps/np.linalg.norm(S,2)
    N2=expm(S)@Rv(e)@N; N2p=Rv(yp-y)@N2           # N' of the text
    e47=dist_sub(orth(Rv(x-y)@N),orth(Rv(x-yp)@N2p))    # left side of (4.7)
    g,G=lines4(N,N2); Y=np.linalg.norm(yp-y)
    up('(4.7) realised / eps',e47/eps)
    vx=vv(x)
    if g>3*e47:
        m=1e9
        for v in G:
            LG=orth(np.array([vv(y),D(y,v/np.linalg.norm(v)),vv(yp)]).T); m=min(m,distv(vx,LG))
        up(f'd={d} (a): dist(v(x),L_G)*g*|y-y1|/eps',m*g*Y/e47)
        cnt['a']=cnt.get('a',0)+1
    Ls=orth(np.column_stack([F(y,N),vv(yp)])); Ss=orth(np.column_stack([F(y,Np),vv(yp)]))
    assert Ls.shape[1]==p+2 and Ss.shape[1]==p+3
    m=min(distv(vx,Ls),distv(vx,Ss)); up(f'd={d} (b): min dist(v(x),L_* or Sigma_*)*|y-y1|/(g+eps)',m*Y/(g+e47))
    cnt['b']=cnt.get('b',0)+1
for k in stat: print(f"{k:75s} max {stat[k]:.3f}")
print(cnt)
