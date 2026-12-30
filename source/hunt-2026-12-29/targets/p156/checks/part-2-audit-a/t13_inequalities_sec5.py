# The "b, N large" inequalities of Section 5 (Lemma 9 final step, Lemma 10, Prop. A) in logarithmic scale, given the count of Lemma 9.
from mpmath import mp, mpf, log, ceil, sqrt
mp.dps=300
def run(epsp,A,M,L,CR=mpf(50),Cv=mpf(100),r1=mpf(200),C3=mpf(1000),eta1=mpf('1e-3'),C4=mpf(10)**6,C1=mpf(10)**6,com=mpf('0.1'),extra=1):
    F=[]
    def chk(n,c):
        if not c: F.append(n)
    A2=r1*(A+1); Cs=M*(C3+A2+1); c0=mpf(1)/(16*M); a0=c0/Cs; ap=a0/2
    beta=1-4*epsp; sig=1-7*epsp; N=mp.e**L; A1=2*A+4
    # smallest admissible lambda: N<=lam^{a'}  (extra>1: larger lambda)
    ll=L/ap*extra; lg=lambda x: log(x)/ll      # log_lambda
    lamp=lambda s: mp.e**(ll*s)
    # Lemma 9
    chk("L9: delta<=N^-C3 delta1", log(3*M*(3*CR)**(mpf(1)/M))-Cs*L/M<=-C3*L-A2*L)
    chk("L9: 6 delta0 < osc v", log(6)-Cs*L<log(mpf('0.1')))
    chk("L9: K2 contradiction", log(eta1*com/(2*C4))-A*L > log(C1)+log(Cv)/r1-(A+1)*L)
    # Lemma 10 with b=N
    b=N; chk("L10a", log(2*Cv)<=c0*ll and log(mpf(8))<=(1-c0)*ll); chk("L10b", 16*lamp(-1+c0)<=1 and log(2*Cv+4)<=ll)
    ell=ceil(mp.e**((beta+epsp)*L)); p=mp.e**(epsp/2*L); h=mp.e**(beta*L)
    chk("L10c (i)", log(mpf(4))<=c0*ll)
    chk("L10c theta",(h+1)/(ell-1)<=4*mp.e**(-epsp*L))
    tot=2*p*(2*ell+1)+1+p+2*h+1; chk("L10c total<=10 b^{1-2eps'}", tot<=10*mp.e**((1-2*epsp)*L))
    gb=(1+b**mpf(-0.5))/4; rate=1-2*c0-4*mp.e**(-epsp*L)-100*mp.e**(-2*epsp*L)
    chk("L10c rate",(rate-gb)*b/10>lg(4))
    chk("L10c phi", lg(18*b)+2*p+lg(8*sqrt(b))-h<=-h/2)
    # Prop A
    D=ceil((2*A1*L)**6)
    chk("A: C(N)", log(D)+epsp/2*(L+log(2))<=epsp*L); chk("A: D<=N",D<=N)
    chk("A: 2N<=lam^a0", L+log(2)<=a0*ll)
    chk("A: discs", log(M*CR**(mpf(2)/M))+epsp/2*L<2*c0*ll)
    chk("A: K>=100", c0/2*ll>=log(mpf(100)))
    chk("A: t>2a", h/2>4*p and h/4>=4*p)
    chk("A: rho_N", lamp(-c0/2)+lamp(-5*D-2+mpf(5)/2*c0)<=mpf(1)/2)
    chk("A: sum radii", 2*lg(N)+lg(16/c0)+lg(p)-c0/64*mp.e**((beta-epsp/2)*L)<=-mp.e**(sig*L))
    chk("A: smallest singular value", lamp(mpf(3)/4)-3>=1)
    return F
for epsp in (mpf(1)/40,mpf(1)/400):
    for A in (1,10):
        for M in (2,8):
            for extra in (1,1000):
                first=None
                for e in range(20,180,2):
                    L=mpf(10)**(mpf(e)/20); f=run(epsp,A,M,L,extra=extra)
                    if not f and first is None: first=L
                    if f and first is not None: print("fails again",mp.nstr(L,5),f); first=None
                print("eps'=1/%d A=%d M=%d lambda=N^(%d/a'): all hold from log N ="%(int(1/epsp),A,M,extra),mp.nstr(first,5) if first else (None,f))
