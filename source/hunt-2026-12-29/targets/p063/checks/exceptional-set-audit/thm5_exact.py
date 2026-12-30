# Section 6.2 with exact rational arithmetic (integers over a common denominator). p_l=l+2, minimal growth in (6.1) without Psi and rho_l^{-l}.
import random, math, cmath, sys, time
random.seed(7)
def numbers(L):
    q=[None];Q=[1];n=[1]
    for l in range(1,L+1):
        p=l+2; ql=n[l-1]*Q[l-1]*4**l; nl=p*ql
        QQ=2*Q[l-1]*4**l; QQ*=-((-8**l*nl)//QQ)
        q.append(ql);n.append(nl);Q.append(QQ)
        assert QQ%(2*Q[l-1])==0 and ql%(n[l-1]*Q[l-1])==0 and QQ>=8**l*nl and QQ>=4**l*Q[l-1]
    return q,Q,n
def run(l1,N,Eset=lambda y:True,meas=1.0):
    s=0;l2=l1
    while s<1-1e-15: l2+=1; s+=1/(l2+2)
    L=l2+1; q,Q,n=numbers(L)
    p=lambda l:l+2
    # common denominator DEN for y,z,beta: 2^B * Q_L  (y random dyadic multiple of 1/DEN, t random)
    B=80; DEN=Q[L]*q[L]*2**B       # q_L | DEN , Q_l | DEN
    k2=sum(Q[l1+1:l2+1])           # 2k
    c=1.0
    for l in range(l1+1,l2+1): c*=1-2/p(l)
    def digit(yn,l):               # 1[{q_l y}<1/p_l], y=yn/DEN
        r=(q[l]*yn)%DEN; return 1 if r*p(l)<DEN else 0
    def rho(yn):
        v=1
        for l in range(l1+1,l2+1):
            if digit(yn,l): v=-v
        return v
    U=DEN//q[l1+1]; T0=DEN//(2*Q[l2])
    def inS(zn):
        i,r=divmod(zn,U)
        if not 0<=i<2*q[l1+1]: return False
        for l in range(l1+1,l2+1):
            x,r=divmod(r,DEN//Q[l])
            if x>=2**l: return False
        return r<T0
    m63=0;cnt65=0;cntO=0;lam=0;lam_abs=0;maxqz=0;cE=0;m2=0
    for _ in range(N):
        yn=random.randrange(DEN)
        zn=random.randrange(2*q[l1+1])*U+sum(random.randrange(2**l)*(DEN//Q[l]) for l in range(l1+1,l2+1))+random.randrange(T0)
        dg=[digit(yn,l) for l in range(1,L+1)]
        bn=sum(DEN//Q[l] for l in range(1,L+1) if dg[l-1])
        # e(k beta)=e(k2*bn/(2 DEN)) exactly reduced
        ph=(k2*bn)%(2*DEN); ek=cmath.exp(1j*math.pi*float((ph*2**60)//DEN)/2**60)
        ry=rho(yn); m63=max(m63,abs(ek-ry))
        rz=rho(yn-zn); cnt65+=(rz!=ry)
        for l in range(l1+1,l2+1):
            u=(q[l]*zn)%DEN; u=min(u,DEN-u); maxqz=max(maxqz,(u*4**l*2**40//DEN)/2**40)
        o=inS(zn+bn); assert inS(zn); cntO+=o
        val=ek*o*(rz-c)*Eset(yn/DEN); lam+=val; m2+=abs(val)**2
    lam/=N; se=math.sqrt(m2/N/N)
    print(f'l1={l1} l2={l2} c={c:.4f} (e^-2=0.1353) bits(Q_L)={Q[L].bit_length()} N={N}: max|e(k beta)-rho|*4^l1={m63*4**l1:.3f}; max_l,z 4^l|q_l z|={maxqz:.3f} (<=3); P(rho(y-z)!=rho(y))*4^l1={cnt65/N*4**l1:.3f}; mean O={cntO/N:.4f} (claimed >= {1-1/8:.3f}-C2^-l1); Lambda={lam.real:.4f}{lam.imag:+.4f}i +- {se:.4f}, |E|={meas}, needed >= {meas/2}',flush=True)
run(1,20000); run(2,10000); run(3,5000); run(4,2000)
run(3,6000,lambda y:(y*7)%1<0.5,0.5)     # E' = 7 intervals, |E'|=1/2
