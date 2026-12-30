# All "N large / q large" inequalities of Sections 3, 5, 6, 7 evaluated in logarithmic scale.
# base lambda exponents; Lg = log_lambda; worst case lambda close to the smallest admissible value
from mpmath import mp, mpf, log, ceil, sqrt, floor
mp.dps=400
def run(epsp,A,lam,L,tau=1,verbose=False,Cgen=mpf(100)):
    # L = log N (natural). Returns list of failed inequalities
    F=[]
    def chk(name,cond):
        if not cond: F.append(name)
    lam=mpf(lam); ll=log(lam); lg=lambda x: log(x)/ll
    beta=1-4*epsp; sig=1-7*epsp; A1=2*A+4; taup=max(1,abs(tau))
    bq=lambda q: ceil(q**6)
    Dof=lambda logN: bq(2*A1*logN)
    D1of=lambda logN: ceil((10*Dof(logN))**(1/sig))
    N=mp.e**L; D=Dof(L); D1=D1of(L)
    chk("(3.1)a",D>=10**4); chk("(3.1)b",log(D1)<=epsp/8*L); chk("(3.1)c",lg(taup*N)<=D/20)
    # Lemma 11
    Ne=mp.e**(epsp*L); Nb=mp.e**(beta*L)
    chk("L11 a: 4N lam^{D^beta}<=lam^D", lg(4*N)+D**beta<=D)
    chk("L11 a: ||S||<=lam^{2D}", lg(lam*Cgen+2+4*lam**min(D,mpf(10)**6)) <= 2*min(D,mpf(10)**6))
    ell=ceil(mp.e**((beta+epsp)*L)); p=floor(3*Ne); V=3*Ne*D; h=Nb
    chk("L11 b: ell>D",ell>D)
    chk("L11 b: theta<=4N^-eps'", (h+1)/(ell-D)<=4/Ne)
    Vp=V+2*ell*p; chk("L11 b: |V+|<=20N^{1-2eps'}", Vp<=20*mp.e**((1-2*epsp)*L))
    chk("L11 b: total<=50N^{1-2eps'}", 2*Vp+D+p+2*h+1<=50*mp.e**((1-2*epsp)*L))
    gD=(1+D**mpf(-0.5))/4; gN=(1+N**mpf(-0.5))/4
    chk("L11 b: gamma margin", gD-gN-8/D-504/Ne>=D**mpf(-0.5)/4-10/D)
    chk("L11 b: gamma margin2", D**mpf(-0.5)/4-10/D>=D**mpf(-0.5)/8)
    chk("L11 b: log4", D**mpf(-0.5)/8*N/10>lg(4))
    chk("L11 b: (8/D)|m-q'|", 2>=gD+lg(4))
    chk("L11 b: norm>18lam^{2D}", Nb-lg(8*sqrt(N))>lg(18)+2*D)
    chk("L11 b: phi", lg(18)+2*D+lg(V)+2*D*V+lg(8*sqrt(N))-Nb<=-Nb/2)
    chk("L11 c", lg(4*N)+D1**beta<=D1)
    # Lemma 12
    DD1=Dof(log(D1)); chk("L12: D(D1)<=D-1",DD1<=D-1); chk("L12: sum",D1**sig>=10*D*(1-mpf(10)**-40)); chk("L12: N",lg(N)<=D)
    # Prop B
    H=6*Ne*D*D1; chk("B: H",H<=mp.e**(2*epsp*L)/40)
    ex=(Nb/2-2*H)/(4*H); chk("B: exponent",ex>=mp.e**((beta-2*epsp)*L)); chk("B: 2N^sigma",mp.e**((beta-2*epsp)*L)>=2*mp.e**(sig*L))
    chk("B: sum radii",2*L/ll+lg(4*H)-2*mp.e**(sig*L)<=-mp.e**(sig*L))
    chk("B: lam",1/lam+1/lam**2<=mpf(1)/2)
    return F
def runC(epsp,A,lam,lq,tau=1):
    F=[]
    def chk(name,cond):
        if not cond: F.append(name)
    lam=mpf(lam); ll=log(lam); lg=lambda x: log(x)/ll
    beta=1-4*epsp; sig=1-7*epsp; A1=2*A+4; taup=max(1,abs(tau)); d=mpf(10)**6
    bq=lambda q: ceil(q**6)
    q=mp.e**mpf(lq); b=bq(q)
    Dof=lambda logN: bq(2*A1*logN); D1of=lambda logN: ceil((10*Dof(logN))**(1/sig))
    D=Dof(log(b)); D1=D1of(log(b)); qp=6*D1; bp=bq(qp)
    chk("C: q'<q",qp<q); chk("C: b'<=sqrt b",bp<=sqrt(b)); chk("(7.1)a",5*D+3<=5*D1+2); chk("(7.1)b",5*D1+2<=q**(mpf(1)/3)); chk("(7.1)c",mpf(6*D1)**(mpf(1)/3)<=5*D)
    chk("C1",lg(2)-q**(mpf(1)/3)<=-5*D)
    chk("C2: radii",lg(2)-9*D<-lg(16)-5*D-1)
    chk("C2: rx+ry",(mpf(1)/8)*lam**-1+lam**(-5*D1+5*D)<=1)
    n=6*b**epsp*D*D1; chk("(7.3)",n<=q**(mpf(1)/4))
    n=q**(mpf(1)/4)
    chk("C3: x inside",-q**(mpf(1)/3)<-lg(16)-5*D-1); chk("C3: y inside",-q**(mpf(1)/3)<-5*D1)
    chk("C3: b^beta>=q^5.4",b**beta>=q**mpf('5.4')*(1-mpf(10)**-300)); chk("C3: D1|V|<=b^beta/4",n<=b**beta/4)
    chk("C3: q^4",b**beta/(4*n)>=q**4)
    cd=(d+1)**2; chk("C3: R",n*lg(cd)+lg(1+cd)-q**3<=-q**3/2)
    chk("C4: cd^n",n*lg(cd)<=q**2/20); chk("C4: lam>=4",lam>=4)
    chk("C4: measure",lg(2*q**2/5)-mpf(5)/2*q+mpf(1)/2 < -2*lg(b)-q)
    chk("C5",q**2/(20*n)>=q**mpf('1.5'))
    chk("C6: |E'|",-5*D1-1-lg(2*b)>=-qp); chk("C6: y",-5*D1<=-qp**(mpf(1)/3))
    chk("C6: x",(mpf(1)/8)*lam**-1+lam**(lg(taup*b)-5*D1+5*D)<=1); chk("C6: x2",5*D>=qp**(mpf(1)/3))
    chk("C6: Q'",lg(cd)+d*lg(1+taup*b)-q**mpf('1.5')<=-qp**3)
    return F
import sys
for epsp in (mpf(1)/40,mpf(1)/400):
    for A in (1,10):
        for lam in (100,10**6):
            first=None
            for e in range(20,200,2):
                L=mpf(10)**(mpf(e)/20)
                f=run(epsp,A,lam,L)
                if not f and first is None: first=L
                if f and first is not None: print("fails again at",mp.nstr(L,5),f); first=None
            fq=None
            for e in range(10,200,2):
                lq=mpf(10)**(mpf(e)/40)
                f=runC(epsp,A,lam,lq)
                if not f and fq is None: fq=lq
                if f and fq is not None: print("C fails again at lq=",mp.nstr(lq,5),f); fq=None
            print("eps'=1/%d A=%d lam=%g: Sections 3,6 all inequalities hold from log N ="%(int(1/epsp),A,lam),mp.nstr(first,5) if first else None,"; Section 7 from log q =",mp.nstr(fq,5) if fq else None)
