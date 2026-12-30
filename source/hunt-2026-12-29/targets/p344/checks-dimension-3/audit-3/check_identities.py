# exact (rational / symbolic) checks of the identities used in Sections 2.2, 2.3 and Appendix B
import random
from fractions import Fraction as Fr
import sympy as sp

random.seed(1)
def rr(a=-3,b=3,d=7): return sp.Rational(random.randint(a*d,b*d), d)

# ---------- (2.2) ----------
z=sp.Matrix(sp.symbols('z1:4')); zp=sp.Matrix(sp.symbols('y1:4'))
b=sp.symbols('b11 b12 b13 b22 b23 b33')
B=sp.Matrix([[b[0],b[1],b[2]],[b[1],b[3],b[4]],[b[2],b[4],b[5]]])
gam=sp.Matrix(sp.symbols('g1:4')); c,Ci=sp.symbols('c C')
def g(z): return B*z+gam
def w(z,i,Ci=Ci): return z[i]/Ci+2*(gam.T*z)[0]+(z.T*B*z)[0]+c
for i in range(3):
    e=sp.zeros(3,1); e[i]=1
    lhs=((e+Ci*(g(z)+g(zp))).T*(z-zp))[0]-Ci*(w(z,i)-w(zp,i))
    assert sp.expand(lhs)==0
    grad=sp.Matrix([sp.diff(w(z,i),z[k]) for k in range(3)])-(e/Ci+2*g(z))
    assert sp.simplify(grad)==sp.zeros(3,1)
print("(2.2) and grad w = e_i/C_i + 2g : ok")

# ---------- (B.14),(B.15) ----------
R=sp.symbols('R',positive=True); gi=sp.Matrix(sp.symbols('h1:4')); a=sp.Matrix(sp.symbols('a1:4'))
for i in range(3):
    e=sp.zeros(3,1); e[i]=1
    n=(e+2*gi)/R**2
    W=lambda z: w(z,i,1)
    lhs=(n.T*(z-a))[0]
    rhs=(W(z)-W(a))/R**2-(((g(z)-gi)+(g(a)-gi)).T*(z-a))[0]/R**2
    assert sp.simplify(sp.expand(lhs-rhs))==0
print("(B.14) : ok")

# ---------- Lemma 4.3 identity ----------
gA=sp.Matrix(sp.symbols('k1:4')); z0=a
for i in range(3):
    e=sp.zeros(3,1); e[i]=1
    nA=e+2*Ci*gA; zeta=(z-z0)/R; g0=g(z0)
    lhs=(nA.T*(z-z0))[0]/(Ci*R**2)
    rhs=(2*((gA-g0)/R).T*zeta)[0]-(zeta.T*B*zeta)[0]+(w(z,i)-w(z0,i))/R**2
    assert sp.simplify(sp.expand(lhs-rhs))==0
print("identity in Lemma 4.3 : ok")

# ---------- rank r -> r+1 : exact random rational test of (B.17)-(B.19), wave form, C_new ----------
def unit_rational():
    # rational point on the circle
    t=rr(-3,3,5); return sp.Matrix([(1-t**2)/(1+t**2), 2*t/(1+t**2)])

def test_rank(r, trials=12):
    for _ in range(trials):
        if r==1:
            Lc=sp.Matrix([[0,0],[1,0],[0,1]]); i=0; ks=[]
            gst={0:sp.Matrix([0,rr(-1,1,40),rr(-1,1,40)])}
        else:
            eh=unit_rational(); ep=sp.Matrix([-eh[1],eh[0]])
            sb=sp.Rational(random.randint(1,9),20)   # b^{1/2}
            Lc=sp.Matrix([list(-sb*eh),list(sb*eh),list(ep)]); i=random.choice([0,1]); ks=[1-i]
            gst={0:sp.Matrix([rr(-1,1,60) for _ in range(3)]),1:sp.Matrix([rr(-1,1,60) for _ in range(3)])}
        Bm=Lc*Lc.T
        if r==2: assert Bm==sp.Matrix([[sb**2,-sb**2,0],[-sb**2,sb**2,0],[0,0,1]])
        # Build an (S2) realisation: choose T, D0, zeta for each family so that g=g*+L xi/D0, w=(|xi|^2-eta)/D0^2 has wave form.
        # T: z -> (xi,eta): xi = D0*(L^T z) , eta = -D0^2 * (l_iota . z) is NOT common to the families in general; take zeta to absorb.
        D0=sp.Rational(random.randint(2,9),3)
        # w_iota(z) = z_iota + 2 gamma.z + z^T B z + c with gamma = gst + L*zeta_xi/D0; T row for eta must be common:
        # (|xi|^2-eta)/D0^2 with xi=D0 L^T z + zx  -> z^T B z + 2 (L zx).z/D0 + |zx|^2/D0^2 - eta/D0^2 ; g = gst + B z + L zx/D0
        # need  -eta_lin/D0^2 = z_iota + 2 gst.z  -> common T requires  e_iota + 2 gst_iota independent of iota
        if r==2:
            # e_1+2g*_1 = e_2+2g*_2 : choose g*_2 = g*_1 + (e_1-e_2)/2
            gst[1]=gst[0]+sp.Matrix([sp.Rational(1,2),-sp.Rational(1,2),0])
        T=(D0*Lc.T).col_join(-D0**2*((sp.eye(3)[:,0]+2*gst[0]).T))
        # invertibility
        assert T.det()!=0
        fam=range(r)
        # frequencies of a component
        def mk(iota):
            zx=sp.Matrix([rr(-1,1,30),rr(-1,1,30)]); ze=rr(-1,1,30)
            def xi_eta(z): 
                v=T*z; return sp.Matrix([v[0]+zx[0],v[1]+zx[1]]), v[2]+ze
            gg=lambda z: gst[iota]+Lc*xi_eta(z)[0]/D0
            ww=lambda z: ((xi_eta(z)[0].T*xi_eta(z)[0])[0]-xi_eta(z)[1])/D0**2
            return xi_eta,gg,ww,zx,ze
        # check that this is of wave form with C=1
        for iota in fam:
            xe,gg,ww,zx,ze=mk(iota)
            e=sp.zeros(3,1); e[iota]=1
            gmm=gg(sp.zeros(3,1))
            assert sp.simplify(gg(z)-(Bm*z+gmm))==sp.zeros(3,1)
            assert sp.simplify(sp.expand(ww(z)-(z[iota]+2*(gmm.T*z)[0]+(z.T*Bm*z)[0]+ww(sp.zeros(3,1)))))==0
        # windows
        Rr=sp.Rational(1,random.randint(20,90))
        d0=sp.Matrix([rr(-1,1,9),rr(-1,1,9),rr(1,2,9)])
        if r==1 and (d0[1]**2+d0[2]**2)==0: continue
        g_i=sp.Matrix([0,rr(-1,1,50),rr(-1,1,50)]) if r==1 else sp.Matrix([rr(-1,1,50) for _ in range(3)])
        g_new_index=g_i+Rr*Bm*d0
        gl={i:g_i, 'n':g_new_index}
        for k in ks: gl[k]=sp.Matrix([rr(-1,1,50) for _ in range(3)])
        I=sp.eye(3)
        rows=[]
        for iota in range(3):
            rows.append(list((I[:,iota]+2*gl[iota]) if iota<r else I[:,iota]))
        N0=sp.Matrix(rows); dg=sp.eye(3); dg[i,i]=Rr
        Uc=N0.inv()*dg
        H=[]
        for iota in range(r): H.append(list(I[:,iota]))
        H.append(list(I[:,i]+2*Uc.T*Bm*d0)); H=sp.Matrix(H)
        sig=sp.Rational(1,random.randint(3,12))
        if r==1:
            dp=sp.Matrix([d0[1],d0[2]]); n2=(dp.T*dp)[0]
            # columns; avoid square roots: ehat/(2|d'|) = d'/(2|d'|^2); ehat^perp -> use d'^perp (length |d'|) scaled : check rows up to that scale
            G=sp.zeros(3,3)
            G[0,0]=sig; G[1,0]=-sig*dp[0]/(2*n2); G[2,0]=-sig*dp[1]/(2*n2)
            G[1,1]=sig*dp[0]/(2*n2); G[2,1]=sig*dp[1]/(2*n2)
            nrm=sp.sqrt(n2)
            G[1,2]=-dp[1]/nrm; G[2,2]=dp[0]/nrm
        else:
            G=sig*H.inv()
        # (B.17)
        tgt=sp.zeros(r+1,3)
        for q in range(r+1): tgt[q,q]=sig
        assert sp.simplify(H*G-tgt)==sp.zeros(r+1,3)
        P=Rr*sig*Uc*G
        Z=sp.Matrix(sp.symbols('Z1:4'))
        Lnew=G.T*Uc.T*Lc; Dn=D0*Rr*sig; Bnew=(G.T*Uc.T*Bm*Uc*G)
        assert sp.simplify(Bnew-Lnew*Lnew.T)==sp.zeros(3,3)
        for tag in list(range(r))+['n']:
            iota0 = i if tag=='n' else tag
            newidx = r if tag=='n' else tag
            xe,gg,ww,zx,ze=mk(iota0)
            gnew=lambda Z: P.T*(gg(P*Z)-gl[tag])/(Rr**2*sig**2)
            wnew=lambda Z: ww(P*Z)/(Rr**2*sig**2)
            Cn = Rr if (tag!='n' and tag!=i) else 1
            e=sp.zeros(3,1); e[newidx]=1
            gm=gnew(sp.zeros(3,1))
            assert sp.simplify(gnew(Z)-(Bnew*Z+gm))==sp.zeros(3,1)
            diff=sp.expand(wnew(Z)-(Z[newidx]/Cn+2*(gm.T*Z)[0]+(Z.T*Bnew*Z)[0]+wnew(sp.zeros(3,1))))
            assert sp.simplify(diff)==0, (r,tag,sp.simplify(diff))
            # (B.19)
            xi=xe(P*Z)[0]; eta=xe(P*Z)[1]
            gs=G.T*Uc.T*(gst[iota0]-gl[tag])/(Rr*sig)
            assert sp.simplify(gnew(Z)-(gs+Lnew*xi/Dn))==sp.zeros(3,1)
            assert sp.simplify(sp.expand(wnew(Z)-((xi.T*xi)[0]-eta)/Dn**2))==0
        if r==1:
            bb=sig**2/(4*n2); 
            eh=dp/nrm; ep=sp.Matrix([-eh[1],eh[0]])
            want=sp.Matrix([list(-sp.sqrt(bb)*eh),list(sp.sqrt(bb)*eh),list(ep)])
            assert sp.simplify(Lnew-want)==sp.zeros(3,2)
            assert sp.simplify(Bnew-sp.Matrix([[bb,-bb,0],[-bb,bb,0],[0,0,1]]))==sp.zeros(3,3)
        else:
            L1=(Lnew/sig)
            hvec=H[2,:]
            # leading order of the minors
            k=ks[0]
            m1=L1[[i,k],:].det(); m2=L1[[k,2],:].det()
            print("   rank2->3: |minor(i,k)|=%.4f |minor(k,3)|=%.4f  b^.5/|h3|=%.4f"%(abs(float(m1)),abs(float(m2)),float(sb/abs(hvec[2]))))
    print("rank",r,"->",r+1,": (B.17),(B.18),(B.19), wave form, constants C_new : ok")
test_rank(1); test_rank(2)

# ---------- power count in B.6 ----------
p,r=sp.symbols('p r'); q=p/2; pp=p/(r+1)
assert sp.simplify(q-2+2-pp-(r-1)*pp/2)==0
print("power of S in B.6 : 0 ok")
