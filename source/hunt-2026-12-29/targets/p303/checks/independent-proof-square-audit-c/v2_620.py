# Version 2: tests of the new estimates in 6.4 (c), (d), of (6.20), and of the change of frame in 8.4, on exact 4x4 models (evidence, not proof)
from prop63 import *
import cmath
def Mmat(m,s,t,l1,l2):
    M=0
    for (i,j),A in m.Mreg.items(): M=M+(s**i*t**j)*A
    for (i,j),A in m.a[0].items(): M=M+l1*(s**i*t**j)*A
    for (i,j),A in m.a[1].items(): M=M+l2*(s**i*t**j)*A
    return M
def aj(m,j,s,t): return sum((s**p*t**q)*A for (p,q),A in m.a[j].items())
def basics(m):
    F=m.F0; V=m.V0; D0=H(F)@m.M0@F; Vd=V@inv(H(V)@V)
    c=[H(Vd)@m.X[0][(0,0)]@F,H(Vd)@m.X[1][(0,0)]@F]           # rows c_j^(i)
    al=[H(F)@m.X[0][(0,0)]@F,H(F)@m.X[1][(0,0)]@F]
    FF=lambda A:H(F)@A@F
    al2=lambda j,s,t: (s-(t if j else 0))*(s*FF(m.X[j][(1,0)])+t*FF(m.X[j][(0,1)]))
    ct=[H(F)@m.X[0][(0,0)]@Vd,H(F)@m.X[1][(0,0)]@Vd]          # columns c~_j^(i)
    return F,V,D0,Vd,c,al,al2,ct
def Gam(m,B,s,t,l):
    F,V,D0,Vd,c,al,al2,ct=B; S=l[0]*al2(0,s,t)+l[1]*al2(1,s,t)
    for i in range(2):
        col=l[0]*s*ct[0][:,i]+l[1]*(s-t)*ct[1][:,i]; row=l[0]*s*c[0][i]+l[1]*(s-t)*c[1][i]
        S=S-np.outer(col,row)/(m.d[i]*l[i])
    return S
def dGam(m,B,s,t,l):
    F,V,D0,Vd,c,al,al2,ct=B; w=[s,s-t]; out=[]
    for j in range(2):
        S=al2(j,s,t).astype(complex)
        for i in range(2):
            col=l[0]*s*ct[0][:,i]+l[1]*(s-t)*ct[1][:,i]; row=l[0]*s*c[0][i]+l[1]*(s-t)*c[1][i]
            S=S-(np.outer(w[j]*ct[j][:,i],row)+np.outer(col,w[j]*c[j][i]))/(m.d[i]*l[i])
            if i==j: S=S+np.outer(col,row)/(m.d[i]*l[i]**2)
        out.append(S)
    return out
gx,gw=np.polynomial.legendre.leggauss(40); gx=(gx+1)/2; gw=gw/2
def Kprime(m,B,la):
    F,V,D0,Vd,c,al,al2,ct=B; S=np.zeros((2,2),complex)
    for xi,w in zip(gx,gw):
        if m.case==1: b=al; BB=lambda x: x*(xi*al[0]-(1-xi)*al[1]); f=xi*(1-xi)
        else: b=dGam(m,B,xi,1.0,(1.0,1.0)); BB=lambda x: x*(b[0]+b[1]); f=-1.0
        X=lambda x:[inv(D0+BB(x))@bb@inv(D0+BB(x))@D0 for bb in b]
        X1,X2=X(la); Y1,Y2=X(np.conj(la)); S+=w*f*(H(Y1)@X2-H(Y2)@X1)/1j
    return S
XIS=[1e-9,1e-3,0.1,0.35,0.5,0.8,0.99,1-1e-6]
def errs(m,B,t,L,c0=0.2,nth=6):
    F,V,D0,Vd,c,al,al2,ct=B; T=m.T(t); e1=e2=e3=0
    for xi in XIS:
        s=t*xi; l0=(L+np.log(xi),L+np.log1p(-xi))
        def model(l):
            if m.case==1:
                Dc=inv(D0+s*l[0]*al[0]+(s-t)*l[1]*al[1]); d=[-s*F@Dc@al[0]@Dc@D0,(t-s)*F@Dc@al[1]@Dc@D0]
            else:
                Dc=inv(D0+Gam(m,B,s,t,l)); d=[-F@Dc@g@Dc@D0 for g in dGam(m,B,s,t,l)]
            return F@Dc@D0,d
        for a in range(nth+1):
            for b in range(nth+1):
                r=[0 if k==nth else c0*abs(l0[i])*cmath.exp(2j*np.pi*(k+0.3*i)/nth) for i,k in enumerate((a,b))]
                l=(l0[0]+r[0],l0[1]+r[1]); N=inv(Mmat(m,s,t,*l)); g=N@T[:,2:]; g0,d=model(l)
                e1=max(e1,norm(g-g0)/abs(t))
                if a==nth and b==nth:
                    for j in range(2): e2=max(e2,norm(-N@aj(m,j,s,t)@g-d[j])*abs(L)/abs(t))
        # last step: replacing l by (L,L)
        if m.case==2:
            G0=Gam(m,B,s,t,(L,L)); e3=max(e3,norm(Gam(m,B,s,t,l0)-G0)/abs(t)**2/(1+abs(np.log(xi))+abs(np.log1p(-xi))))
    return e1,e2,e3
if __name__=="__main__":
    ph=cmath.exp(2.5j)
    for case,kind,seed in [(1,'saddle',21),(1,'ext',22),(2,'saddle',21),(2,'saddle',23)]:
        m=ExactModel(seed,case,kind); B=basics(m); p=1 if case==1 else 2
        print('--- Case','I'*case,kind,'seed',seed,'; e1=sup|g_f-main|/|t| on the polydiscs, e2=sup|d_l g_f-main||L|/|t|, last=|D_ff-%s2 pi i t^%d K\'|/(%s)'%('' if case==1 else 't^3 delta_3-',3 if case==1 else 5,'|t|^3/|L|+|t|^4' if case==1 else '|t|^4/|L|+|t|^6'))
        regs=[('|t^%dL|=0.1'%p,lambda t:0.1/t**p),('|L|=t^-%s'%('1/2' if case==1 else '3/2'),lambda t:t**(-0.5*(1 if case==1 else 3)))]
        if case==2: regs+=[('|tL|=2',lambda t:2/t),('|tL|=1/2',lambda t:0.5/t),('|L|=t^-1/2',lambda t:t**-0.5)]
        for nm,fun in regs:
            for t in ([1e-2,1e-3,1e-4,1e-5] if case==1 else [3e-2,1e-2,3e-3,1e-3]):
                L=fun(t)*ph; e1,e2,e3=errs(m,B,t,L); D=DeltaT(m,t,L)[2:,2:]
                Kp=Kprime(m,B,t**p*L); d3=0
                if case==2: d3=t**3*deltas(m,L,2)[2][2:,2:]
                main=2j*np.pi*t**(3 if case==1 else 5)*Kp
                sc=abs(t)**3/abs(L)+abs(t)**4 if case==1 else abs(t)**4/abs(L)+abs(t)**6
                print('   %-12s t=%.0e |L|=%.1e : e1=%.3g e2=%.3g %s  last=%.3g   (|D_ff|/scale %.3g)'%(nm,t,abs(L),e1,e2,'' if case==1 else 'e3=%.3g'%e3,norm(D-d3-main)/sc,norm(D)/sc)); sys.stdout.flush()
    # ---- change of frame (8.4): M' = Y(t) M Y(t)^-1, Y=exp(tK), K anti-Hermitian, K u_1=0;  F(t)=Y(t)F,  F*F'(0)=Y0 (=0 or not)
    print('--- change of frame, Case II: Gamma from the fixed frame F(0), full linear forms, against Gamma of (6.18); regime t^2 L = 0.1 e^{2.5 i}')
    from model4 import expm
    for seed in (21,23):
        m=ExactModel(seed,2,'saddle'); B=basics(m); F,V,D0,Vd,c,al,al2,ct=B; rng=np.random.default_rng(seed+100)
        for general in (False,True):
            u1=V[:,0]/norm(V[:,0]); X=rng.standard_normal((4,4))+1j*rng.standard_normal((4,4)); K=(X-H(X))/2; P=np.eye(4)-np.outer(u1,np.conj(u1)); K=P@K@P
            if not general: PF=F@H(F); K=K-PF@K@PF
            Y0=H(F)@K@F; Xm=H(Vd)@K@F
            # second order part of F* a_j'(s,t) F and first order part of F* a_j'(s,t), a_j'=Y a_j Y^-1, exact expansion
            a00=[m.a[j][(0,0)] for j in range(2)]
            def a1(j,s,t): return s*m.a[j].get((1,0),0)+t*m.a[j].get((0,1),0)
            def a2(j,s,t): return sum(s**p*t**q*A for (p,q),A in m.a[j].items() if p+q==2)
            L1=lambda j,s,t: H(F)@(a1(j,s,t)+t*(K@a00[j]-a00[j]@K))
            R1=lambda j,s,t: (a1(j,s,t)+t*(K@a00[j]-a00[j]@K))@F
            L2=lambda j,s,t: H(F)@(a2(j,s,t)+t*(K@a1(j,s,t)-a1(j,s,t)@K)+t*t*(K@K@a00[j]/2+a00[j]@K@K/2-K@a00[j]@K))@F
            def G0(s,t,l):
                C=(L1(0,s,t)*l[0]+L1(1,s,t)*l[1])@Vd; R=H(Vd)@(R1(0,s,t)*l[0]+R1(1,s,t)*l[1]); S=l[0]*L2(0,s,t)+l[1]*L2(1,s,t)
                for i in range(2): S=S-np.outer(C[:,i],R[i])/(m.d[i]*l[i])
                return S
            dG=max(norm(G0(x,1.0,l)-Gam(m,B,x,1.0,l))/norm(Gam(m,B,x,1.0,l)) for x in (0.2,0.5,0.9) for l in ((1,1),(1,1.7),(1+0.4j,0.6-0.3j)))
            r=(L1(1,1.0,1.0)@Vd)[:,1]                       # form for j=2,i=2 at s=t : must vanish if divisible by s-t
            b12=norm((R1(0,0.4,1.0)-0.4*m.X[0][(0,0)]@F).T@np.conj(Vd[:,1])); b21=norm((R1(1,0.4,1.0)+0.6*m.X[1][(0,0)]@F).T@np.conj(Vd[:,0]))
            out=[]
            for t in (1e-2,1e-3,1e-4):
                L=0.1*ph/t**2; xi=0.35; Yt=expm(t*K); N=inv(Mmat(m,t*xi,t,L+np.log(xi),L+np.log1p(-xi))); Np=Yt@N@inv(Yt); Ft=Yt@F
                out.append((norm(H(Ft)@Np@Ft-H(F)@Np@F)/t**2,norm(H(Ft)@Np@Ft-H(F)@Np@F)/t,norm(inv(H(F)@Np@F)-D0-G0(t*xi,t,(L+np.log(xi),L+np.log1p(-xi))))/t))
            print('   seed %d, |F*F\'(0)|=%.2g, |u_1* V X|=%.1e: Gamma fixed/moving rel.diff %.1e; |form(j=2,i=2) at s=t|=%.3g (not divisible by s-t); entries of frakB differ by %.1e %.1e'%(seed,norm(Y0),norm(np.conj(V[:,0])@V@Xm),dG,norm(r),b12,b21))
            for t,o in zip((1e-2,1e-3,1e-4),out): print('        t=%.0e: |F(t)#N F(t)-F#N F|/t^2=%.3g  (/t: %.3g)   |(F#N F)^-1-D_0-Gamma_fixed|/t=%.3g'%((t,)+o))
