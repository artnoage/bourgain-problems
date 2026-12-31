# Lemma S.1 (a),(b),(c) for many functions L with the real parameters q=1e8, M0=1e15 (high precision floats; not a proof)
import mpmath as mp, random
mp.mp.dps=60
q=mp.mpf(10)**8; M0=mp.mpf(10)**15; kap=mp.mpf(1)/25; ln2=mp.log(2)
random.seed(1)
class PW:
    """convex piecewise linear L; breakpoints T[0]=0<T[1]<..., slopes S[0]<=S[1]<=..."""
    def __init__(s,T,S,Cs,al):
        s.T=T;s.S=S;s.Cs=Cs;s.al=al
        s.V=[mp.mpf(0)]
        for i in range(1,len(T)): s.V.append(s.V[-1]+S[i-1]*(T[i]-T[i-1]))
        for i in range(len(T)):   # check (S.1) at left end of each piece (slope constant, bound increasing)
            assert M0<=S[i]<=Cs*(1+T[i])**al*(1+mp.mpf(10)**-40), (i,)
            if i: assert S[i]>=S[i-1]
    def inv(s,y):
        import bisect
        i=bisect.bisect_right(s.V,y)-1
        return s.T[i]+(y-s.V[i])/s.S[i]
    def val(s,t):
        import bisect
        i=bisect.bisect_right(s.T,t)-1
        return s.V[i]+s.S[i]*(t-s.T[i])
def randL(Cs,al,kind):
    T=[mp.mpf(0)]; 
    e=mp.mpf(random.uniform(-3,2))
    while T[-1]<mp.mpf(10)**400:
        T.append(T[-1]*(1+mp.mpf(random.choice([0.01,0.1,1,10,1000,10**6])))+mp.mpf(10)**e)
    S=[]
    for i,t in enumerate(T):
        top=Cs*(1+t)**al
        if kind=='max': v=top
        elif kind=='min': v=M0
        else:
            lo=S[-1] if S else M0
            v=random.choice([lo,lo,top,lo+(top-lo)*mp.mpf(random.random())])
        if S: v=max(v,S[-1])
        S.append(min(v,top))
    return PW(T,S,Cs,al)
def run(L,m0,steps):
    A_lo=-(mp.mpf('0.99')*m0+3)   # log2 A lower end; use worst cases of (5.1)
    res=dict(a1=mp.inf,a2=mp.inf,a3=mp.inf,b1=mp.inf,b2=mp.inf,c=mp.inf); casec=0
    m=mp.mpf(m0)
    for n in range(steps):
        mn=m; mn1=mp.ceil(mp.mpf(1001)*mn/1000)
        G=lambda x:L.inv(x*ln2)/ln2
        lK=G(mn)/2; lK1=G(mn1)/2
        res['a1']=min(res['a1'],(mn/(2*M0)*(1+mp.mpf(10)**-50)-lK)/(mn/(2*M0)))
        res['a2']=min(res['a2'],lK1-(n+7+mp.log(mn1,2)))
        MM=L.Cs*(1+3*mn/q*ln2)**L.al
        res['a3']=min(res['a3'],mp.mpf(10)**-5*mn-MM*(mp.log(MM,2)+n+7))
        for lA in (-(mp.mpf('0.99')*m0+3),-(mp.mpf('0.99')*m0+2)):
            # w_n = min{<j>: abar_j<2^{-0.99 m_n}}: smallest integer w>=1 with L(log w) > (0.99 m_n + lA) ln2
            z=(mp.mpf('0.99')*mn+lA)*ln2
            if z<0: lw=mp.mpf(0)
            else:
                x=L.inv(z)/ln2       # w > 2^x
                if x<150:
                    w=mp.floor(mp.mpf(2)**x)+1; lw=mp.log(w,2)
                else: lw=x
            res['b1']=min(res['b1'],(m0+4)/M0-(lK1-lw))
            res['b2']=min(res['b2'],kap/2*lA-(kap*lA+lK1-lw))
            if lw<5+lK1:
                casec+=1
                res['c']=min(res['c'],kap/2*lA-(kap*lA+lK1))
        m=mn1
    return res,casec
ok=True
for (Cs,al,m0e) in [(M0,mp.mpf(0),24),(M0,mp.mpf('0.5'),50),(100*M0,mp.mpf('0.5'),54),(M0,mp.mpf('0.9'),170),(M0,mp.mpf('0.97'),560)]:
    for kind in ['min','max','rand','rand','rand','rand','rand','rand']:
        L=randL(Cs,al,kind)
        m0=mp.floor(mp.mpf(10)**(m0e+mp.mpf(random.random())))
        r,cc=run(L,m0,1500)
        good=all(v>=0 for v in r.values()); ok&=good
        print("C_*=%s al=%s m0~1e%d %-4s"%(mp.nstr(Cs,3),mp.nstr(al,3),m0e,kind),"OK " if good else "BAD",{k:mp.nstr(v,3) for k,v in r.items()},"case(c):",cc)
print("ALL OK" if ok else "FAIL")
