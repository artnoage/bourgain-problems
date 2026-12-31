# Lemma 4.1: numerical stress test (evidence only).  Contact elements (p_i,g_i), (z_l,h_l).
import numpy as np, math
rng=np.random.default_rng(3)
ang=lambda w: np.mod(np.angle(w),math.pi)
def nrm(a):
    a=np.mod(a,math.pi); return np.minimum(a,math.pi-a)
def build(e,nI=400,nL=400,out=0.5):
    # circle Q centre c0 radius R ; tangent direction at w: i(w-c0)
    c0=complex(*rng.uniform(-.3,.3,2)); R=rng.uniform(.4,.9); beta=rng.uniform(0,math.pi)
    def circ(n): return c0+R*np.exp(1j*rng.uniform(0,2*math.pi,n))
    p=circ(nI); z=circ(nL)
    g=ang(1j*(p-c0))+beta+rng.uniform(-e,e,nI)/4
    h=ang(1j*(z-c0))-beta+rng.uniform(-e,e,nL)/4
    # outliers: arbitrary contact elements
    k=int(out*nI); p[:k]=rng.uniform(-1,1,k)+1j*rng.uniform(-1,1,k); g[:k]=rng.uniform(0,math.pi,k)
    k=int(out*nL); z[:k]=rng.uniform(-1,1,k)+1j*rng.uniform(-1,1,k); h[:k]=rng.uniform(0,math.pi,k)
    return p,g,z,h,beta
for e in [1e-3,1e-5,1e-7,1e-9]:
    W=[];
    for t in range(30):
        p,g,z,h,beta=build(e)
        D=z[None,:]-p[:,None]
        G=(np.abs(D)>=.2)&(nrm(g[:,None]+h[None,:]-2*np.angle(D))<=e)
        rho=G.mean()
        # the proof: choose i1,i2 maximising int_{L(i1,i2)} P(G_l), with |p1-p2|>=r1
        PG=G.mean(0)
        A=(G*PG[None,:])@G.T
        far=np.abs(p[:,None]-p[None,:])>=.2
        i1,i2=np.unravel_index(np.argmax(A*far),A.shape)
        L=G[i1]&G[i2]
        q=ang((z-p[i1])/(z-p[i2])); th0=(g[i1]-g[i2])/2
        cand=[th0,th0+math.pi/2]; sel=[L&(nrm(q-th)<=e) for th in cand]
        k=int(np.argmax([(PG*s).sum() for s in sel])); th=cand[k]; Lp=sel[k]
        B=np.exp(-1j*th)*(p[i1]-p[i2]); P=p[i2]; M=lambda w: np.exp(-1j*th)*(w-p[i1])/(w-p[i2])
        dM=lambda w: B/(w-P)**2
        be=g[i2]+th-ang(p[i1]-p[i2])
        r2=.05
        with np.errstate(all='ignore'):
            Ip=(np.abs(p-P)>=r2)&(((G&Lp[None,:]).mean(1))>=PG[Lp].sum()/len(z)/4)
        e1=np.abs(np.imag(M(z[Lp]))).max()/e; e2=nrm(h[Lp]+np.angle(dM(z[Lp]))+be).max()/e
        e3=np.abs(np.imag(M(p[Ip]))).max()/e; e4=nrm(g[Ip]+np.angle(dM(p[Ip]))-be).max()/e
        W.append([rho,Lp.mean(),Ip.mean(),e1,e2,e3,e4])
    W=np.array(W); print('e=%g  rho>=%.3f  |L\'|>=%.3f |I\'|>=%.3f ; max errors/e: ImM(z) %.1f, h+M\'+beta %.1f, ImM(p) %.1f, g+M\'-beta %.1f'%(e,W[:,0].min(),W[:,1].min(),W[:,2].min(),*W[:,3:].max(0)))
# why three points are needed in (ii): p off the circle, right angle at p over x1,x2 (Thales)
s,t=0.3,0.7; x1=s-0.5; x2=s+t*t/0.5   # (x1-s)(x2-s)=-t^2 : right angle at p=s+it
p=complex(s,t); h1=0.;h2=0.   # tangent to the real line at x1, x2 (beta=0)
print('two circles through p, tangent to R at x1 and x2: directions at p mod pi:', float(ang((x1-p)**2)), float(ang((x2-p)**2)))
