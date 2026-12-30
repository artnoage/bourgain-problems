# T6: exact finite model of steps B and C (5.6 (3),(4),(6), 5.7 (1)-(4)) over ONE cell.
# Not used as proof. Purpose: look for a hidden failure in the algebra on which 5.8/5.9 rest:
#   (5.7) avg_b(xhat yhat)=q0 h0, frequency bands S_new and S_gad, flux avg_n(x^{C*} y^{C*})=0, frozen product 0.
# rho(b^nu) are treated as formal symbols with mean 0, mean square 1, independent (Lemma 3.1).
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def run(m2,sig,R,trial):
    K=list(itertools.product((0,1),repeat=m2)); Ks=list(itertools.product((0,1),repeat=sig))
    nK,nS=len(K),len(Ks); al=1.0
    # dyadic references with sum x0 y0 = 0; some orbit points outside U (x=y=0)
    while True:
        x0=rng.integers(-2**sig,2**sig+1,nK)/2**sig; y0=rng.integers(-2**sig,2**sig+1,nK)/2**sig
        U=rng.random(nK)<0.8; x0=x0*U; y0=y0*U
        x0[rng.random(nK)<0.15]=0
        if abs((x0*y0).sum())<1e-12 and np.abs(x0*y0).sum()>0 and U.sum()>=2: break
    d1=1e-3
    while True:
        ex=d1*rng.uniform(-1,1,nK)*U; ey=d1*rng.uniform(-1,1,nK)*U
        x=x0+ex; y=y0+ey
        # repair the flux: sum x y = 0 by a change of one ey
        j=int(np.argmax(np.abs(x0))); s=(x*y).sum(); y[j]-=s/x[j]; ey=y-y0
        if np.abs(ey).max()<=5*d1 : break
    idx={k:i for i,k in enumerate(K)}
    add=lambda a,b: tuple((p+q)%2 for p,q in zip(a,b))
    # q0(kappa,kQ), h0(kappa,kH)
    def spread(mean):
        n=int(round(abs(mean)*nS)); v=np.zeros(nS); v[rng.permutation(nS)[:n]]=np.sign(mean); return v
    q0=np.stack([spread(v) for v in x0]); h0=np.stack([spread(v) for v in y0])
    sh=(nK,nS,nS)
    Q0=np.broadcast_to(q0[:,:,None],sh).copy(); H0=np.broadcast_to(h0[:,None,:],sh).copy()
    ext=lambda v: np.broadcast_to(np.asarray(v,float)[:,None,None],sh).copy()
    qs=Q0-ext(x0); hs=H0-ext(y0); lam=np.sqrt(d1)
    r=x*y-x0*y0; nU=U.sum()
    A=[-lam*qs, ext(ex)/lam]; B=[ext(ey)/lam, -lam*hs]; taus=[k for k in K if any(k)]
    for t in taus:
        one=np.array([U[idx[k]] and U[idx[add(k,t)]] for k in K],float)
        rt=np.array([r[idx[add(k,t)]] for k in K])
        A.append(ext(lam*al*one)); B.append(ext(-one*(r-rt)/(lam*al*nU)))
    X=np.stack([ext(x)+qs]+A); Y=np.stack([ext(y)+hs]+B)       # coefficients of 1, rho_1, rho_2, rho_tau
    e57=np.abs((X*Y).sum(0)-Q0*H0).max()
    # ---- frequency bands: characters of Khat
    def walsh(F):   # F on K x Ks x Ks
        G=F.reshape((2,)*(m2+2*sig))
        for ax in range(G.ndim): G=np.stack([G.take(0,ax)+G.take(1,ax),G.take(0,ax)-G.take(1,ax)],ax)
        return (G/G.size).reshape(sh)
    def Snew(nu,i,a,b):   # characters: K[i], Ks[a], Ks[b]
        kQ=any(Ks[a]); kH=any(Ks[b])
        if nu==0: return 1 if (kQ and not kH) else (-1 if (kH and not kQ) else None)
        if nu==1: return 1 if kQ else -1
        if nu==2: return -1 if kH else 1
        t=taus[nu-3]; return (-1)**sum(p*q for p,q in zip(K[i],t))
    bad=0
    for nu in range(X.shape[0]):
        FX=walsh(X[nu]-(ext(x) if nu==0 else 0)); FY=walsh(Y[nu]-(ext(y) if nu==0 else 0))
        for i in range(nK):
            for a in range(nS):
                for b in range(nS):
                    s=Snew(nu,i,a,b)
                    if abs(FX[i,a,b])>1e-12 and s!=1: bad+=1
                    if abs(FY[i,a,b])>1e-12 and s!=-1: bad+=1
    # ---- gadget functions of Lemma 4.4
    l=R+2; W=np.array(list(itertools.product((1,-1),repeat=l+1)),float); w0=W[:,l]
    ph=R*W[:,0]+W[:,1:l].sum(1); Z=np.abs(ph-1)<1e-9; inA=Z&(w0==1); inB=Z&(w0==-1)
    mw=np.where(np.abs(W[:,0]-1)<.5,1/(2*R),(R-1)/(2*R)); oc=(~Z).astype(float); N=len(W)
    M1=np.hstack([np.ones((N,1)),W[:,:l]]); Gm=(M1*oc[:,None]).T@M1/N
    lamf=M1@np.linalg.solve(Gm,np.r_[0,-1/R,np.zeros(l-1)]); lam0=M1@np.linalg.solve(Gm,np.r_[1,np.zeros(l)])
    mu=np.sqrt((oc*lamf**2).mean()/oc.mean())
    ch=2**(l+1)*mw*inB+oc*(lamf+mu*w0*W[:,0]); chp=2**(l+1)*mw*inA+oc*(lamf-mu*w0*W[:,0]); ch0=oc*lam0
    g1=max(abs(ch.mean()-1),abs(chp.mean()-1),abs(ch0.mean()-1),np.abs(ch@W[:,:l]/N).max(),np.abs(chp@W[:,:l]/N).max(),np.abs(ch0@W[:,:l]/N).max(),abs((ch*chp).mean()))
    g2=(np.abs(ch[~inB]).max()*R,np.abs(chp[~inA]).max()*R,np.abs(ch).max()/2**l,np.abs(ch0).max(),int(inA.sum())==l and int(inB.sum())==l)
    # ---- pairs / singles
    P=(Q0*H0); plus=[tuple(z) for z in np.argwhere(P>.5)]; minus=[tuple(z) for z in np.argwhere(P<-.5)]
    assert len(plus)==len(minus)
    perm=rng.permutation(len(minus)); pairs=[(plus[i],minus[perm[i]]) for i in range(len(plus))]
    fl=0.; fz=0.; bandbad=0; typ=[0,0]; sing=[0,0]; Gsize=0.
    c,cp=rng.uniform(.2,1.5,2); eps2=1e-2; lamp=np.sqrt(eps2)*al
    cases=[(0.,0.,1.3,1.),(0.6,0.,1.3,1.),(1.,0.,.7,1.),(1.,.4,1.9,1.),(1.,1.,1.1,1.),(1.,1.,0.,.5),(1.,.3,0.,0.)]
    for th1,th2,h1,h2 in cases:
        Cx=ch*h1; Cp=chp*h1; C0=ch0*h1; Ph=ph*h2; f=1-(inA|inB)*h2
        XX=1+th1*((1-th2)*(C0-1)+th2*(Cx-1)); XP=1+th1*((1-th2)*(C0-1)+th2*(Cp-1)); PS=1-th1*Ph
        W1=(XX*XP).mean(); W2=(PS**2).mean(); af=(f**2).mean()
        xB=c*X; yB=cp*Y
        for z,zp in pairs[:40]:
            i0=(slice(None),)+z; i1=(slice(None),)+zp
            ev=lambda F:(F[i0]+F[i1])/2; od=lambda F:(F[i0]-F[i1])/2
            t1=abs(Q0[z]-Q0[zp])<.5; typ[0 if t1 else 1]+=1
            if t1: G=W1*(ev(X)*od(Y)).sum()+W2*(od(X)*ev(Y)).sum()
            else:  G=W1*(od(X)*ev(Y)).sum()+W2*(ev(X)*od(Y)).sum()
            for s in (1,-1):                       # the two sheets z (s=1), z' (s=-1)
                xe,xo,ye,yo=ev(xB),s*od(xB),ev(yB),s*od(yB); Gs=s*G
                AG=c*lamp*f; BG=-cp*Gs*f/(lamp*af)
                if t1: xs=np.outer(XX,xe)+np.outer(PS,xo); ys=np.outer(XP,yo)+np.outer(PS,ye)
                else:  xs=np.outer(XX,xo)+np.outer(PS,xe); ys=np.outer(XP,ye)+np.outer(PS,yo)
                tot=((xs*ys).sum(1)+AG*BG).mean(); fl=max(fl,abs(tot))
                if th1==1. and h2==1.:             # points of W_G: v in (A u B)+{eta_1=1}
                    m=inA|inB; pr=np.abs(xs[m]).max(1)*np.abs(ys[m]).max(1); fz=max(fz,pr.max(),np.abs(AG[m]).max(),np.abs(BG[m]).max())
        for z in map(tuple,np.argwhere((np.abs(Q0)>.5)&(np.abs(H0)<.5))[:20]):
            i0=(slice(None),)+z; sing[0]+=1
            xs=np.outer(XX,xB[i0]); ys=np.outer(PS,yB[i0]); fl=max(fl,abs((xs*ys).sum(1).mean()))
        for z in map(tuple,np.argwhere((np.abs(Q0)<.5)&(np.abs(H0)>.5))[:20]):
            i0=(slice(None),)+z; sing[1]+=1
            xs=np.outer(PS,xB[i0]); ys=np.outer(XP,yB[i0]); fl=max(fl,abs((xs*ys).sum(1).mean()))
        # bands in v: X-1, X'-1 orthogonal to 1 and to C_0 whenever the eta factor has mean 1 (class-wise statement)
    # class-wise band statement: chi - 1 has no component at w_1..w_l and mean 0; phi only at w_1..w_l
    pw=[abs((ph*np.prod(W[:,list(s)],axis=1)).mean()) for s in itertools.combinations(range(l+1),2)]
    bandbad=max(np.abs((ch-1).mean()),np.abs(ph.mean()),max(pw),abs((ph*w0).mean()))
    print(f"trial {trial} m''={m2} sigma={sig} R={R}: |U|={nU}/{nK}, pairs type1/2={typ}, singles Q/H={sing}; (5.7) err {e57:.1e}; band violations {bad}; "
          f"Lemma 4.4 err {g1:.1e}, R*sup|chi|_offB={g2[0]:.2f},{g2[1]:.2f} (claim<=4), sup|chi|/2^l={g2[2]:.2f} (<=1), sup|chi_0|={g2[3]:.2f} (<=2), |A|=|B|=l {g2[4]}; "
          f"phi classes {bandbad:.1e}; max flux {fl:.1e}; frozen product {fz:.1e}")
    return e57,bad,fl,fz
out=[run(m2,sig,R,t) for t,(m2,sig,R) in enumerate([(1,1,8),(2,1,8),(2,2,8),(3,1,8),(3,2,8),(2,2,9),(2,3,8),(4,1,8)])]
print('worst: (5.7) %.1e, band violations %d, flux %.1e, frozen %.1e'%(max(o[0] for o in out),sum(o[1] for o in out),max(o[2] for o in out),max(o[3] for o in out)))
