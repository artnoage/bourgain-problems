# explicit chain caps -> rank 1 -> rank 2 -> special system in 260-digit arithmetic.
# checks: wave form with index and constants C, (W1) sizes, (W2) label errors, (W3) separation, (S1),(S2).
import mpmath as mp, random
mp.mp.dps=260
random.seed(5)
M=mp.matrix
def T(m): return m.T
def nrm(v): return mp.sqrt(sum(abs(x)**2 for x in v))
def opn(A): return mp.sqrt(max(mp.eigsy(A.T*A,eigvals_only=True)))
def uni(a,b): return mp.mpf(random.uniform(a,b))
e=[M([1,0,0]),M([0,1,0]),M([0,0,1])]
L=1; A0=1
def chain(rho,Lam,A,R1fac,R2fac,delta,sig1,sig2,beta0,i2):
    s=Lam*rho/(2*A)
    Ti=lambda xi,eta: M([-eta/A**2,xi[0]/A,xi[1]/A])
    # rank 1 data
    B1=mp.diag([0,1,1]); L1=M([[0,0],[1,0],[0,1]])
    R=s*R1fac
    ch=M([uni(.2,.8),uni(.2,.8)])
    ang=uni(0,6.28); ln=uni(.5,2); d0p=M([ln*mp.cos(ang),ln*mp.sin(ang)])
    cl=ch+A*R*d0p
    def pt(c):  # random point of the cap c
        x=M([c[0]+rho*uni(-.7,.7),c[1]+rho*uni(-.7,.7)]); return x,(x.T*x)[0]+A0*rho**2*uni(-1,1)
    zh=Ti(*pt(ch)); zl=Ti(*pt(cl)); 
    d0=(zl-zh)/R
    gi=B1*zh; gl=B1*zl
    N0=mp.eye(3); N0[0,1]=2*gi[1]; N0[0,2]=2*gi[2]
    U=mp.inverse(N0)*mp.diag([R,1,1])
    dd=M([d0[1],d0[2]]); n=nrm(dd); eh=dd/n; ep=M([-eh[1],eh[0]])
    G=M([[sig1,0,0],[-sig1*eh[0]/(2*n),sig1*eh[0]/(2*n),ep[0]],[-sig1*eh[1]/(2*n),sig1*eh[1]/(2*n),ep[1]]])
    H=M([list(e[0]),list(e[0]+2*U.T*B1*d0)])
    assert nrm(list(H*G-sig1*M([[1,0,0],[0,1,0]])))<mp.mpf(10)**-60
    P=R*sig1*U*G; Pi=mp.inverse(P)
    b=sig1**2/(4*n**2)
    L2=G.T*U.T*L1; B2=L2*L2.T
    assert nrm(list(B2-M([[b,-b,0],[-b,b,0],[0,0,1]])))<mp.mpf(10)**-50
    s2=beta0*s/R
    g2=lambda z,gx: P.T*(B1*z-gx)/(R*sig1)**2
    w1=lambda z: z[0]+z[1]**2+z[2]**2
    w2=lambda z: w1(z)/(R*sig1)**2
    lab1=lambda c: M([0,c[0]/A,c[1]/A])
    lab2=lambda c,gx: P.T*(lab1(c)-gx)/(R*sig1)**2
    # sample caps in the windows; statistics for rank 2
    st=dict(g=0,w=0,lab=0,sep=mp.inf,form=0)
    for base,gx,idx in ((ch,gi,0),(cl,gl,1)):
        zs=[]
        for _ in range(40):
            c=base+A*delta*R*M([uni(-1,1),uni(-1,1)]); x,et=pt(c); z=Ti(x,et); Z=Pi*z
            gg=g2(z,gx); st['g']=max(st['g'],nrm(gg)); st['w']=max(st['w'],abs(w2(z))/s2**2)
            st['lab']=max(st['lab'],nrm(gg-lab2(c,gx))/s2); zs.append((c,z,Z))
        # wave form: w2(Z)= Z_idx + 2 gam.Z + Z^T B2 Z + c, gam=g2 at Z=0
        gam=g2(M([0,0,0]),gx)
        for (c,z,Z) in zs[:5]:
            st['form']=max(st['form'],abs(w2(z)-(Z[idx]+2*(gam.T*Z)[0]+(Z.T*B2*Z)[0])),nrm(g2(z,gx)-(B2*Z+gam)))
        for a in range(0,40,2):
            c,z,Z=zs[a]; c1,z1,Z1=zs[a+1]; dist=nrm(c-c1)/(Lam*rho)
            if dist>1: st['sep']=min(st['sep'],nrm(Z-Z1)/(s2*dist))
    # ---------- rank 2 -> 3 : windows h', l' inside family i2 (0 or 1), window k in the other family, scale R2
    R2=s2*R2fac
    basei,gxi=((ch,gi),(cl,gl))[i2]; basek,gxk=((ch,gi),(cl,gl))[1-i2]
    ck=basek+A*delta*R*M([uni(-1,1),uni(-1,1)])
    chh=basei+A*delta*R*M([uni(-1,1),uni(-1,1)])/2
    # need Delta Z = R2*d with |d_3|>=c, |d|<=C : xi moves by Delta xi = D1 L2^T DeltaZ, D1=A R sig1
    D1=A*R*sig1
    d3=random.choice([-1,1])*uni(.5,2); dd12=M([uni(-1,1),uni(-1,1),0]); dd12[2]=d3
    dxi=D1*R2*(L2.T*dd12)
    cll=chh+dxi
    zhh=Ti(*pt(chh)); zll=Ti(*pt(cll)); Zh=Pi*zhh; Zl=Pi*zll
    # choose the eta coordinate so that Delta Z is really O(R2): both points satisfy |w2|<=eps s2^2, fine
    d0_2=(Zl-Zh)/R2
    ghh=g2(zhh,gxi); gll=g2(zll,gxi)
    zkk=Ti(*pt(ck)); gkk=g2(zkk,gxk)
    N0b=mp.eye(3)
    rows={i2:e[i2]+2*ghh, 1-i2:e[1-i2]+2*gkk}
    for q in (0,1):
        for t in range(3): N0b[q,t]=rows[q][t]
    D=mp.eye(3); D[i2,i2]=R2
    U2=mp.inverse(N0b)*D
    hv=e[i2]+2*U2.T*B2*d0_2
    HH=mp.eye(3); 
    for t in range(3): HH[2,t]=hv[t]
    G2=sig2*mp.inverse(HH); P2=R2*sig2*U2*G2; P2i=mp.inverse(P2)
    L3=G2.T*U2.T*L2; B3=L3*L3.T; L31=L3/sig2
    k2=1-i2
    mn=lambda a,bb: abs(L31[a,0]*L31[bb,1]-L31[a,1]*L31[bb,0])
    s3=beta0*s2/R2
    g3=lambda z,gx,gy: P2.T*(g2(z,gx)-gy)/(R2*sig2)**2
    w3=lambda z: w2(z)/(R2*sig2)**2
    st3=dict(g=0,w=0,lab=0,sep=mp.inf,form=0,diam=0)
    D2=D1*R2*sig2
    for base,gx,gy,idx,Cn in ((chh,gxi,ghh,i2,1),(cll,gxi,gll,2,1),(ck,gxk,gkk,k2,R2)):
        zs=[]
        for _ in range(40):
            # label window of size delta*R2 in the rank 2 labels: g2 = L2 xi/D1+..., so |xi-c| <= D1*delta*R2
            c=base+D1*delta*R2*M([uni(-1,1),uni(-1,1)]); x,et=pt(c); z=Ti(x,et); Z3=P2i*(Pi*z)
            gg=g3(z,gx,gy); st3['g']=max(st3['g'],nrm(gg)); st3['w']=max(st3['w'],abs(w3(z))/s3**2)
            st3['lab']=max(st3['lab'],nrm(gg-P2.T*(lab2(c,gx)-gy)/(R2*sig2)**2)/s3); zs.append((c,z,Z3,x,et))
        gam=g3(M([0,0,0]),gx,gy)
        for (c,z,Z,x,et) in zs[:5]:
            st3['form']=max(st3['form'],abs(w3(z)-(Z[idx]/Cn+2*(gam.T*Z)[0]+(Z.T*B3*Z)[0])),nrm(g3(z,gx,gy)-(B3*Z+gam)))
            # (S2)
            gstar=g3(z,gx,gy)-L3*x/D2
            st3['form']=max(st3['form'],abs(w3(z)-((x.T*x)[0]-et)/D2**2))
        for a in range(0,40,2):
            c,z,Z=zs[a][:3]; c1,z1,Z1=zs[a+1][:3]; dist=nrm(c-c1)/(Lam*rho)
            nn=(e[i2]+2*ghh)/R2**2; dz=Pi*(z-z1)
            if Cn==1 or abs((nn.T*dz)[0])<=2*delta: st3['diam']=max(st3['diam'],nrm(Z-Z1))
            if Cn!=1: st3['kdiam']=max(st3.get('kdiam',0),nrm(Z-Z1))
            if dist>1: st3['sep']=min(st3['sep'],nrm(Z-Z1)/(s3*dist))
    f=lambda d:' '.join('%s=%s'%(k,mp.nstr(v,3)) for k,v in d.items())
    print("i=%d s=%s R=%s s2=%s R2=%s s3=%s"%(i2+1,*[mp.nstr(v,3) for v in (s,R,s2,R2,s3)]))
    print("  rank2:",f(st)); print("  rank3:",f(st3),' minors(ik,k3,i3)=',mp.nstr(mn(i2,k2),4),mp.nstr(mn(k2,2),4),mp.nstr(mn(i2,2),4),' sqrt(b)/|h3|=',mp.nstr(mp.sqrt(b)/abs(hv[2]),4),' ||B3||=',mp.nstr(opn(B3),3),' |d0_2|=',mp.nstr(nrm(d0_2),3))
for i2 in (0,1):
    for (R1fac,R2fac) in ((mp.mpf(10)**12,mp.mpf(10)**8),(mp.mpf(10)**6,mp.mpf(10)**2),(mp.mpf(10)**17,mp.mpf(10)**11)):
        chain(rho=mp.mpf(10)**-30,Lam=mp.mpf(10)**9,A=mp.mpf(10)**3,R1fac=R1fac,R2fac=R2fac,delta=mp.mpf(10)**-6,sig1=mp.mpf(1)/4,sig2=mp.mpf(1)/50,beta0=mp.mpf(10)**-3,i2=i2)
