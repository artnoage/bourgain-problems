from mob import *
import sys
def ball(d,r=1.0):
    v=rng.normal(size=d); return r*rng.uniform()**(1/d)*v/np.linalg.norm(v)
err={}
def rec(k,e): err[k]=max(err.get(k,0),float(e))
for d in (5,7,9):
  p=(d-1)//2
  for it in range(400):
    det1,det2=rng.choice([-1,1]),rng.choice([-1,1])
    g1=Mob(ball(d),ball(d),10**rng.uniform(-2,0),randO(d,det1)); g2=Mob(ball(d),ball(d),10**rng.uniform(-2,0),randO(d,det2))
    x,y,w=ball(d),ball(d),ball(d)
    g=mul(g1,g2)
    rec('(1.5) product',np.linalg.norm(g(x)-g1(g2(x)))/(1+np.linalg.norm(g(x))))
    e=g2.p-g1.q
    rec('(1.5) |p12-p1|',abs(np.linalg.norm(g.p-g1.p)-g1.lam/np.linalg.norm(e))/(1+g1.lam/np.linalg.norm(e)))
    h=1e-6*rng.normal(size=d)
    G=g1.lift(); 
    gx=g1(x); lam=np.linalg.norm(g1.der(x),2)
    rec('(1.6) lift',np.linalg.norm(G@vv(x)*lam-vv(gx))/np.linalg.norm(vv(gx)))
    a,b=rng.normal(size=d+2),rng.normal(size=d+2)
    rec('(1.6) preserves B',abs(Bform(G@a,G@b)-Bform(a,b))/(np.linalg.norm(G@a)*np.linalg.norm(G@b)+1))
    for k in (p,p+1,d-1):
        U=randO(d)[:,:k]
        A=orth(G@F(x,U)); B=F(gx,orth(g1.O@Rv(x-g1.q)@U)); rec('(1.6)(i)',dist_sub(A,B))
        A=F(y,Rv(y-x)@U); B=Fplus(x,U,y); rec('(1.6)(ii)',max(distv(A[:,j],B) for j in range(A.shape[1])))
        # Lemma 3(a)
        L=Fplus(y,U,x); dd,_=dirL(L,x); rec('Lemma3(a) dir(L,x)=R_{x-y}U',dist_sub(dd,orth(Rv(x-y)@U)))
        dd,_=dirL(L,y); rec('Lemma3(a) dir(L,y)=U',dist_sub(dd,U))
    z=rng.normal(size=d); o=np.zeros(d+2); o[d]=1
    rec('(1.6)(iii)',np.linalg.norm(np.dot(z,z)*vv(x+J(z))-np.dot(z,z)*vv(x)-D(x,z)-o))
    rec('(1.6)(iv)',np.linalg.norm(Rv(w-y)@Rv(w-x)-Rv(y-x)@Rv(J(w-x)-J(y-x))))
for k in err: print(f"{k:35s} max error {err[k]:.2e}")
# --- weak words: (4.4), (4.7)-(4.9)
def weakword(m,r,d,c2=0.5):
    while True:
        W=[]
        for i in range(m):
            for _ in range(200):
                g=Mob(ball(d),ball(d),r*rng.uniform(0.5,2),randO(d,rng.choice([-1,1])))
                if i==0 or np.linalg.norm(g.p-W[-1].q)>=c2: break
            W.append(g)
        return W
def prod(W):
    g=W[0]
    for h in W[1:]: g=mul(g,h)
    return g
err={}
for d in (5,7):
  p=(d-1)//2
  for it in range(150):
    r=10**rng.uniform(-2.5,-1.2); m=6
    W=weakword(m,r,d); mm=prod(W)
    Nh=randO(d)[:,:p]
    while True:
        x=ball(d)
        if np.linalg.norm(x-mm.q)>0.3: break
    ys=[];xs=[];Ns=[];Ls=[]
    for i in range(1,m+1):
        l=prod(W[:i]); y=l.q
        xi=x
        for h in reversed(W[i:]): xi=h(xi)
        N=l.O.T@Nh; ys.append(y);xs.append(xi);Ns.append(N);Ls.append(Fplus(y,N,xi))
    for i in range(0,m-1):
        e=W[i+1]
        E=e.lift()
        rec('(4.4) y_i=e(y_{i+1})',np.linalg.norm(e(ys[i+1])-ys[i])/(r*1.0))
        rec('(4.4) ~e L_{i+1}=L_i',dist_sub(orth(E@Ls[i+1]),Ls[i])*r*r)  # conditioning ~ r^-2 *eps
        rec('(4.4) O_e R N_{i+1}=N_i',np.linalg.norm(e.O@Rv(ys[i+1]-e.q)@Ns[i+1]@(e.O@Rv(ys[i+1]-e.q)@Ns[i+1]).T-Ns[i]@Ns[i].T))
        # general L through v(y_{i+1})
        U=randO(d)[:,:p]; Lg=Fplus(ys[i+1],U,ball(d)); dd,_=dirL(Lg,ys[i+1])
        eL=orth(E@Lg); d2,_=dirL(eL,ys[i])
        rec('(4.4) d(dir,N) preserved',abs(dist_sub(d2,Ns[i])-dist_sub(dd,Ns[i+1])))
    # second word with the same R
    i=2; W2=weakword(i+1,r,d); l2=prod(W2); 
    if np.linalg.norm(W[i+1].p-l2.q)<0.1: continue
    y,N,xi=ys[i],Ns[i],xs[i]; y2=l2.q; Nh2=randO(d)[:,:p]; N2p=l2.O.T@Nh2
    z=J(xi-y); z2=J(y2-y); eh=(z-z2)/np.linalg.norm(z-z2); N2=Rv(y2-y)@N2p
    a=dist_sub(Rv(xi-y)@N,Rv(xi-y2)@N2p); b=dist_sub(Rv(eh)@N,N2)
    rec('(4.8) equals (4.7)',abs(a-b))
    lhs=np.dot(z,z)*vv(xi)-np.dot(z2,z2)*vv(y2)-(np.dot(z,z)-np.dot(z2,z2))*vv(y)-D(y,z-z2)
    rec('(4.9)',np.linalg.norm(lhs))
    # orthogonal matrix O_R R_{x-q_R} transports the direction at x to the direction at x_i, for both words
    Rm=prod(W[i+1:]); Q=Rm.O@Rv(x-Rm.q)
    big=mul(l2,Rm); Lm2=Fplus(big.q,big.O.T@Nh2,x); Li2=Fplus(y2,N2p,xi)
    rec('dir at x_i = O_R R dir at x (word 2)',dist_sub(orth(Q@dirL(Lm2,x)[0]),dirL(Li2,xi)[0]))
    big1=mm; Lm1=Ls[-1]
    rec('dir at x_i = O_R R dir at x (word 1)',dist_sub(orth(Q@dirL(Lm1,x)[0]),dirL(Ls[i],xi)[0]))
print()
for k in err: print(f"{k:45s} max error {err[k]:.2e}")
