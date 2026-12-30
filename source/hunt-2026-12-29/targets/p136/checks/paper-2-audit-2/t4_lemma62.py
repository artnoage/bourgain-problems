# High precision test of Section 6.2: p_i, corrector, (6.11), expansion (6.15), (6.16), (6.18), Lemma 6.2(b), and the excess integrand
import mpmath as mp, random, sys
mp.mp.dps=80
exec(open('t1_finite.py').read().split('# (C2)')[0].replace('print(','(lambda *a,**k:None)('))
D=44
def setup(m,eps,vs,kap):
    E=[c*D+n for c in range(m+1) for n in range(D) if n not in sw]+[m*D+n for n in sorted(sw)]
    pos={n:i for i,n in enumerate(E)}
    kj=[max(mp.mpf(2)**(-j),kap) for j in range(m+1)]
    J0=[]
    for n in E:
        j=n//D; r=n%D
        J0.append(vs*kj[j] if r in weak else kj[j])
    per={}
    def add(d,s):
        t=tuple(sorted((pos[n+s],x) for n,x in d.items())); u=tuple((a,-x) for a,x in t)
        if u not in per: per[t]=1
    for j in range(m):
        for d in K0: add(d,j*D)
        add(L2,j*D); add(L3,j*D)
    for j in range(m+1): add(L1,j*D)
    add(S0,m*D); add(S1,m*D)
    perl=[(t,mp.mpf(-1)) for t in per]      # s_k=-1
    ten=[]
    for j in range(m+1):
        ten.append({nm:(tuple(sorted((pos[n+j*D],x) for n,x in k.items())),s) for nm,k,s in (('A',KA,mp.mpf(-1)),('B',KB,mp.mpf(-1)),('P',KP,mp.mpf(1)/2),('M',KM,mp.mpf(1)/2))})
    # orthonormal basis of N
    fn=[]
    for j in range(m+1):
        fn.append([mp.mpf(1) if (n//D==j and n%D not in weak and n%D not in sw) else mp.mpf(0) for n in E])
        fn.append([mp.mpf(1) if (n//D==j and n%D in weak) else mp.mpf(0) for n in E])
    fn.append([mp.mpf(1) if n%D in sw else mp.mpf(0) for n in E])
    fn.append([mp.mpf(n%2) for n in E]); fn.append([mp.mpf(n) for n in E]); fn.append([mp.mpf(n*n) for n in E])
    B=[]
    for f in fn:
        g=f[:]
        for _ in range(2):
            for b in B:
                c=mp.fdot(g,b); g=[x-c*y for x,y in zip(g,b)]
        nr=mp.sqrt(mp.fdot(g,g)); assert nr>mp.mpf(10)**(-30); B.append([x/nr for x in g])
    def proj(v):
        v=v[:]
        for b in B:
            c=mp.fdot(v,b); v=[x-c*y for x,y in zip(v,b)]
        return v
    return E,pos,J0,kj,perl,ten,proj
def W(t,s,p,J0,eps):
    r=-s*eps**2
    for a,x in t:
        z=1+p[a]/J0[a]; assert mp.mpf(1)/2<=z<=2
        r*=(J0[a]*z)**(mp.mpf(abs(x))/2)
    return r
def dW(t,s,p,J0,eps):   # unprojected gradient as dict
    w=W(t,s,p,J0,eps)
    return w,{a:w*mp.mpf(abs(x))/2/(J0[a]+p[a]) for a,x in t}
def kd(t,x): return mp.fsum(c*x[a] for a,c in t)
def vfull(m,z,y,pos,n):
    v=[mp.mpf(0)]*n
    for j in range(m+1):
        a=y[j+1]-y[j]; b=y[j+1]+y[j]-z*mp.mpf(2)**(-j)
        for co,q in ((a,'a'),(b,'b'),(y[j+1],'g'),(z*mp.mpf(2)**(-j),'z')):
            for r,x in pat[q].items(): v[pos[r+D*j]]+=co*x
    return v
def test(m,i,eps,vs,kap,fstar,seed=1,npts=4,ysize=0.05,Qsize=1e-3):
    rnd=random.Random(seed)
    E,pos,J0,kj,perl,ten,proj=setup(m,eps,vs,kap); n=len(E)
    t=[mp.mpf(i)/2**m]
    for j in range(m+1): t.append(min(t[j],mp.mpf(2)**(-j)-t[j]))
    v=vfull(m,mp.mpf(1),t[:m+1]+[mp.mpf(0)],pos,n); nv=mp.sqrt(mp.fdot(v,v))
    f=[abs(mp.mpf(2)**(-j)-2*t[j]) for j in range(m+1)]
    slow=[j for j in range(m+1) if f[j]<fstar]; fast=[j for j in range(m+1) if f[j]>=fstar]
    circ=['A' if t[j]<=mp.mpf(2)**(-j-1) else 'B' for j in range(m+1)]
    Hb=list(perl)+[ten[j][circ[j]] for j in range(m+1)]; osc=[]
    for j in range(m+1):
        rest=[ten[j][q] for q in 'ABPM' if q!=circ[j]]
        if j in slow: Hb+=rest
        else: osc+=rest
    allk=Hb+osc
    # p_i by fixed point iteration
    p=[x/(2*nv) for x in v]
    for it in range(60):
        g=[mp.mpf(0)]*n; pot=mp.mpf(0)
        for (tt,s) in Hb:
            w,d=dW(tt,s,p,J0,eps); pot+=w
            for a,x in d.items(): g[a]+=x
        g=proj(g)
        # p=rho v-g, 1/2|p|^2+pot=1/8
        a_=mp.fdot(v,v); b_=-2*mp.fdot(v,g); c_=mp.fdot(g,g)+2*pot-mp.mpf(1)/4
        rho=(-b_+mp.sqrt(b_*b_-4*a_*c_))/(2*a_)
        pn=[rho*x-y for x,y in zip(v,g)]
        er=max(abs(x-y) for x,y in zip(p,pn)); p=pn
        if er<mp.mpf(10)**(-70): break
    print("m=%d i=%d slow levels %s fast %s rho=%s |rho|v|-1/2|=%s max|p_i-rho v|=%s"%(m,i,slow,fast,mp.nstr(rho,8),mp.nstr(abs(rho*nv-0.5),3),mp.nstr(max(abs(a-rho*b) for a,b in zip(p,v)),3)))
    Wi={id(k):W(k[0],k[1],p,J0,eps) for k in allk}
    muj=[eps**2*vs**2*kj[j]**3 for j in range(m+1)]
    # (6.16)
    for j in slow:
        rr=[Wi[id(ten[j][q])]/muj[j] for q in 'ABPM']
        print("   slow level %d: f=%s f/kappa_j=%s  W_k(p_i)/mu_j = %s"%(j,mp.nstr(f[j],4),mp.nstr(f[j]/kj[j],3),[mp.nstr(z,8) for z in rr]))
    # (4.20) for the tents and permanent: positivity
    assert all(Wi[id(k)]>0 for k in perl) and all(Wi[id(ten[j][q])]>0 for j in range(m+1) for q in 'AB') and all(Wi[id(ten[j][q])]<0 for j in range(m+1) for q in 'PM')
    def gradpsi(x):
        g=[mp.mpf(0)]*n
        for k in osc:
            c=-Wi[id(k)]/(rho*kd(k[0],v))*mp.cos(kd(k[0],x))
            for a,q in k[0]: g[a]+=c*q
        return g
    def H(pp,x): return mp.fdot(pp,pp)/2+mp.fsum(W(k[0],k[1],pp,J0,eps)*mp.cos(kd(k[0],x)) for k in allk)
    worst=0
    for tr in range(npts):
        z=mp.mpf(rnd.uniform(-1,1))*2**m*3; y=[mp.mpf(rnd.uniform(-ysize,ysize)) for _ in range(m+1)]+[mp.mpf(0)]
        if tr==0: y=[mp.mpf(rnd.uniform(-3,3)) for _ in range(m+1)]+[mp.mpf(0)]
        s=mp.mpf(rnd.uniform(0,1))*2**m*2*mp.pi
        x=[s*a for a in v]; dv=vfull(m,mp.mpf(0),y,pos,n)
        # Q: random vector of H minus V_1 part
        q=proj([mp.mpf(rnd.gauss(0,1)) for _ in range(n)])
        # orthogonal projection off V_1 (basis v(1,0), v(0,e_j)): Gram-Schmidt
        basis=[vfull(m,mp.mpf(1),[mp.mpf(0)]*(m+2),pos,n)]+[vfull(m,mp.mpf(0),[mp.mpf(1) if l==j else mp.mpf(0) for l in range(m+2)],pos,n) for j in range(m+1)]
        BB=[]
        for b in basis:
            for _ in range(2):
                for c in BB:
                    e=mp.fdot(b,c); b=[r-e*o for r,o in zip(b,c)]
            nr=mp.sqrt(mp.fdot(b,b)); BB.append([r/nr for r in b])
        for c in BB:
            e=mp.fdot(q,c); q=[r-e*o for r,o in zip(q,c)]
        nq=mp.sqrt(mp.fdot(q,q)); q=[r*mp.mpf(Qsize)/nq for r in q]
        assert max(abs(sum(cc*v[a] for a,cc in k[0])) for k in perl)<mp.mpf(10)**(-60)
        x=[a+b+c for a,b,c in zip(x,dv,q)]
        gp=gradpsi(x); ph=[a+b for a,b in zip(p,gp)]
        # homological equation
        lhs=rho*mp.fdot(v,gp); rhs=-mp.fsum(Wi[id(k)]*mp.cos(kd(k[0],x)) for k in osc)
        assert abs(lhs-rhs)<mp.mpf(10)**(-60)
        Dl=mp.mpf(1)/8-H(ph,x)
        per=mp.fsum(Wi[id(k)]*(1-mp.cos(kd(k[0],x))) for k in perl)
        Y=mp.mpf(0); Yid=mp.mpf(0); U=[]
        for j in range(m+1):
            if j in fast:
                k=ten[j][circ[j]]; u=1-mp.cos(kd(k[0],x)); Y+=Wi[id(k)]*u; Yid+=Wi[id(k)]*u; U.append(u)
            else:
                Y+=mp.fsum(Wi[id(ten[j][qq])]*(1-mp.cos(kd(ten[j][qq][0],x))) for qq in 'ABPM')
                u=(1-mp.cos(kd(ten[j]['A'][0],x)))*(1-mp.cos(kd(ten[j]['B'][0],x))); U.append(u); Yid+=muj[j]*u
        g2=mp.fdot(gp,gp)
        oscs=mp.fsum(Wi[id(k)]*mp.cos(kd(k[0],x)) for k in osc)
        print("   Delta=%s  per=%s  tents(6.15)=%s  tents by (6.17)=%s | Delta-per-tents=%s vs |grad psi|^2=%s; without corrector the error would be %s"%tuple(mp.nstr(a,6) for a in (Dl,per,Y,Yid,Dl-per-Y,g2,oscs)))
test(4,3,mp.mpf('1e-10'),mp.mpf('1e-2'),mp.mpf(1)/8,mp.mpf('0.1'))
test(4,5,mp.mpf('1e-10'),mp.mpf('1e-2'),mp.mpf(1)/8,mp.mpf('0.1'))
test(5,16,mp.mpf('1e-10'),mp.mpf('1e-2'),mp.mpf(1)/8,mp.mpf('0.05'))
