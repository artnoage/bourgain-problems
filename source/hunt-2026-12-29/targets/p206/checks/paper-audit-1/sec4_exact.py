"""Section 4: exact rational check of the gadget (Lemma 4.4) for R=8,9,10,12; Lemma 4.3 exactly; Lemma 4.1 and 4.2 numerically."""
from fractions import Fraction as Q
import itertools, random, numpy as np
def solve(A,b):
    n=len(A); M=[A[i][:]+[b[i]] for i in range(n)]
    for c in range(n):
        p=next(i for i in range(c,n) if M[i][c]!=0); M[c],M[p]=M[p],M[c]; iv=1/M[c][c]; M[c]=[x*iv for x in M[c]]
        for i in range(n):
            if i!=c and M[i][c]!=0:
                f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[c])]
    return [M[i][n] for i in range(n)]
def gadget(R):
    l=R+2; pts=list(itertools.product((1,-1),repeat=l)); om=[R*w[0]+sum(w[1:]) for w in pts]
    Z=[i for i,o in enumerate(om) if o==1]; Zs=set(Z); assert len(Z)==l
    m={i:(Q(1,2*R) if pts[i][0]==1 else Q(R-1,2*R)) for i in Z}; assert sum(m.values())==1
    n=2**l
    # E over W of functions not depending on w0 = mean over {+-1}^l;  1^c
    psi=lambda j,w: 1 if j==0 else w[j-1]
    GM=[[Q(sum(psi(i,pts[z])*psi(j,pts[z]) for z in Z),n) for j in range(l+1)] for i in range(l+1)]
    A=[[Q(int(i==j))-GM[i][j] for j in range(l+1)] for i in range(l+1)]
    a=solve(A,[Q(0),Q(-1,R)]+[Q(0)]*(l-1)); a0=solve(A,[Q(1)]+[Q(0)]*l)
    lam=[Q(0) if i in Zs else a[0]+sum(x*y for x,y in zip(a[1:],w)) for i,w in enumerate(pts)]
    lam0=[Q(0) if i in Zs else a0[0]+sum(x*y for x,y in zip(a0[1:],w)) for i,w in enumerate(pts)]
    E=lambda f: sum(f)/n
    # chi = chi_even(w1..wl) + w0*chi_odd ; delta part: 2^{l+1} m 1_{w0=-1} = 2^l m (1-w0)
    ev=[lam[i]+(n*m[i] if i in Zs else 0) for i in range(n)]
    # odd part = -n*m on Z,  +mu*w1 off Z ; for chi' the odd part is minus this
    assert E(ev)==1 and all(E([ev[i]*pts[i][j] for i in range(n)])==0 for j in range(l))
    assert E(lam0)==1 and all(E([lam0[i]*pts[i][j] for i in range(n)])==0 for j in range(l))
    mu2=E([x*x for x in lam])/(1-Q(l,n))
    # E(chi chi') = E(ev^2) - E(odd^2)
    odd2=[(n*m[i])**2 if i in Zs else mu2 for i in range(n)]
    assert E([x*x for x in ev])-E(odd2)==0
    # characters w0*anything are not in C_0, so nothing to check for the odd part. bounds:
    mx=max(abs(x) for x in lam); mu=float(mu2)**.5
    assert mx<=Q(3,2*R) and mu<=1.5/R and max(abs(x) for x in lam0)<=Q(3,2) and n*max(m.values())*2<=n
    omc=[E([om[i]*pts[i][j] for i in range(n)]) for j in range(l)]; assert omc==[R]+[1]*(l-1)
    assert E([ev[i]*om[i] for i in range(n)])==0 and E([lam0[i]*om[i] for i in range(n)])==0
    tr=Q(l*(l+1),n)
    print('R',R,'l',l,'|Z+|',len(Z),'all identities exact; sup|lambda|*R =',float(mx*R),' mu*R =',mu*R,' sup|lambda0| =',float(max(abs(x) for x in lam0)),' trace G =',float(tr),' factor',float((l+1)**.5*float(tr)/(1-float(tr))))
if __name__=="__main__":
  for R in (8,9,10,12): gadget(R)
def rest():
    # --- Lemma 4.3, exactly, with the recipe of the proof
    rng=random.Random(1)
    def lem43(x,y,delta):
        x=[(1-delta/2)*v for v in x]; y=[(1-delta/2)*v for v in y]
        ks=[k for k in range(len(x)) if x[k]*y[k]!=0]
        for sig in range(3,60):
            D=2**sig; app=lambda v: Q(round(v*D),D)
            if not ks: xo=[app(v) for v in x]; yo=[app(v) for v in y]
            else:
                k1=ks[0]; m1=round(x[k1]*D)
                if m1%2==0: m1+=1
                xo=[Q(0)]*len(x); yo=[Q(0)]*len(x); xo[k1]=Q(m1,D)
                for k in range(len(x)):
                    if k==k1: continue
                    E2=2**(2*sig)
                    xo[k]=m1*Q(round(x[k]/m1*E2),E2) if x[k]!=0 else Q(0); yo[k]=app(y[k]) if y[k]!=0 else Q(0)
                yo[k1]=-sum(xo[k]*yo[k] for k in range(len(x)) if k!=k1)/xo[k1]
            den=max(v.denominator for v in xo+yo); assert den&(den-1)==0
            if all(abs(a-b)<=delta/2 for a,b in zip(xo+yo,x+y)): 
                assert sum(a*b for a,b in zip(xo,yo))==0 and all(abs(v)<=1 for v in xo+yo)
                return sig
    bad=0
    for _ in range(300):
        n=rng.randint(2,12); x=[Q(rng.randint(-1000,1000),1000) if rng.random()<.8 else Q(0) for _ in range(n)]; y=[Q(rng.randint(-1000,1000),1000) if rng.random()<.8 else Q(0) for _ in range(n)]
        c=sum(a*b for a,b in zip(x,y)); k=next((i for i in range(n) if x[i]!=0),None)
        if k is None: continue
        y[k]-=c/x[k]; mm=max(1,max(abs(v) for v in y)); y=[v/mm for v in y]; assert sum(a*b for a,b in zip(x,y))==0
        zero=[i for i in range(n) if x[i]==0 and y[i]==0]; bad+=lem43(x,y,Q(1,rng.randint(1,50))) is None
    print('Lemma 4.3: failures',bad)
    # --- Lemma 4.1 on fibres: q x q systems, random supports of the maximal size
    def leg(q): 
        s=-np.ones(q); s[[k*k%q for k in range(q)]]=1; s[0]=1; return s
    g=np.random.default_rng(0)
    for q in (257,1009,4177):
        S=leg(q); kap=np.fft.fft(S).real/q; j=np.arange(q); assert np.allclose(kap,np.where(j==0,1/q,(1+S*np.sqrt(q))/q)); assert np.abs(kap[1:]).max()<=2/np.sqrt(q)
        Sm=lambda f: np.fft.ifft(np.fft.fft(f)*S).real
        m=int(np.sqrt(q)/16); lo=9;hi=0;err=0;spec=0
        for tr in range(60):
            z=np.zeros(q); sup=g.choice(q,m,replace=False) if tr%2 else (np.arange(m)*g.integers(1,q)+g.integers(q))%q; z[sup]=g.random(m) if tr%3 else 1.0
            T=lambda f: Sm(f)-f/q
            A=np.stack([T(e) for e in np.eye(q)[sup]],1)[sup]      # T restricted to the support
            b=np.zeros(q); b[sup]=np.linalg.solve(np.eye(m)*(1+1/q)+z[sup][:,None]*A,z[sup]); bp=np.zeros(q); bp[sup]=np.linalg.solve(np.eye(m)*(1-1/q)-z[sup][:,None]*A,z[sup])
            c=1-(b+Sm(b)); cp=1-(bp-Sm(bp)); err=max(err,np.abs(c-(1-z)*(1-T(b))).max(),np.abs(cp-(1-z)*(1+T(bp))).max())
            on=z<1; lo=min(lo,(c[on]/(1-z[on])).min(),(cp[on]/(1-z[on])).min()); hi=max(hi,(c[on]/(1-z[on])).max(),(cp[on]/(1-z[on])).max())
            C=np.fft.fft(c)/q; Cp=np.fft.fft(cp)/q; n=np.arange(q); spec=max(spec,np.abs(C[(S==-1)]).max(),np.abs(Cp[(S==1)&(n>0)]).max())
        print('Lemma 4.1: q',q,'support size',m,'identity error %.1e'%err,'c/(1-zeta) in [%.3f, %.3f]'%(lo,hi),'forbidden coeff %.1e'%spec)
if __name__=="__main__": rest()
