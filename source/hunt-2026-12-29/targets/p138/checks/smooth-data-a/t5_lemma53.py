# (4.9) for the polar units with the constants of the new Lemma 5.3, and (13.7): random s with (13.4), random L. log2-arithmetic.
import mpmath as mp, random, bisect
mp.mp.dps=50
q=mp.mpf(10)**8; M0=mp.mpf(10)**15; g=mp.mpf(10)**-4; eps=mp.mpf(10)**-5; ln2=mp.log(2)
random.seed(11)
class PW:
    def __init__(s,T,S):
        s.T=T;s.S=S;s.V=[mp.mpf(0)]
        for i in range(1,len(T)): s.V.append(s.V[-1]+S[i-1]*(T[i]-T[i-1]))
    def val(s,t):
        i=bisect.bisect_right(s.T,t)-1
        return s.V[i]+s.S[i]*(t-s.T[i])
def randL(Cs,al,tmax):
    kind=random.choice(['max','min','rand','rand','rand','jump'])
    T=[mp.mpf(0)]
    while T[-1]<tmax: T.append(T[-1]+tmax*mp.mpf(random.choice([1e-6,1e-3,0.01,0.05,0.2]))*mp.mpf(random.random()+0.01))
    S=[]
    for i,t in enumerate(T):
        top=Cs*(1+t)**al; lo=S[-1] if S else M0
        if kind=='max': v=top
        elif kind=='min': v=M0
        elif kind=='jump': v=M0 if t<tmax*0.7 else top
        else: v=random.choice([lo,lo,lo,top,lo+(top-lo)*mp.mpf(random.random())**3])
        S.append(min(max(v,lo),top))
    return PW(T,S)
nv=0; cnt=0; slack=mp.inf; slack7=mp.inf; pairs=dict(ff=0,fc=0,cf=0,cc=0)
for trial in range(400):
    al=mp.mpf(random.choice([0,0.3,0.5,0.8,0.9])); Cs=M0*mp.mpf(random.choice([1,1,10,1000]))
    m0=mp.floor(mp.mpf(10)**random.uniform(18,30))         # A tiny; Y_n huge
    mn=mp.floor(m0*mp.mpf(1.001)**random.choice([0,1,5,50,500]))
    lA=-(mp.mpf('0.99')*m0+random.choice([2,2.5,3]))
    lY=3*mn/q; L=randL(Cs,al,2*lY*ln2)
    MM=Cs*(1+lY*ln2)**al
    lCL=-2*eps*lA+2*lY+2*g*mn
    def u(lw): return max(-mp.mpf('1.2')*mn-q*lw,-mp.mpf('2.4')*mn)
    # modes: log2<j> ; s_j within (13.4): eps lA -1.1 lw <= log2 s <= -eps lA +0.1 lw
    def mode(hi):
        # concentrate on the region where close modes live as well as on all of Lambda_n
        lw=mp.mpf(random.choice([0,random.random()*float(hi),float(hi)*10**(-random.uniform(0,9)),float(hi)*10**(-random.uniform(5,8)),float(hi)]))
        x=random.choice([0,1,random.random()]); ls=(eps*lA-mp.mpf('1.1')*lw)*(1-x)+(-eps*lA+mp.mpf('0.1')*lw)*x
        la=lA-L.val(lw*ln2)/ln2+ls
        return lw,la
    M=[mode(lY) for _ in range(40)]
    # modes close to the border of 'close'
    lo=mp.mpf(0);hi=lY
    for _ in range(100):
        mid=(lo+hi)/2
        if lA-L.val(mid*ln2)/ln2>=-(mp.mpf('1.2')+g)*mn-q*mid: lo=mid
        else: hi=mid
    for f in (0.5,0.9,0.99,0.9999,1,1.0001,1.01,1.1,2,3):
        for x in (0,0.3,0.5,0.7,1):
            lw=min(lY,lo*mp.mpf(f)); ls=(eps*lA-mp.mpf('1.1')*lw)*(1-x)+(-eps*lA+mp.mpf('0.1')*lw)*x
            M.append((lw,lA-L.val(lw*ln2)/ln2+ls))
    def cl(lw,la): return la>=-(mp.mpf('1.2')+g)*mn-q*lw
    R=[]
    for (lw,la) in M:
        c=cl(lw,la); R.append((lw,la,c,mp.mpf(0) if c else la-mp.log(50,2)-u(lw)))
    for (lw,la,c,lr) in R:
        assert lr<=0
        for (lw1,la1,c1,lr1) in R:
            rr=max(mp.mpf(1),lw-lw1)          # smallest log2 r >=1 with <j'> >= <j>/r
            cnt+=1; pairs[('c' if c else 'f')+('c' if c1 else 'f')]+=1
            sl=lCL+MM*rr+lr-lr1
            slack=min(slack,sl/mn)
            if sl<0: nv+=1
    # (13.7): h in S_n, l in Lambda_n
    for _ in range(40):
        lh=lY*(1+mp.mpf(random.choice([1e-12,1e-6,0.001,0.1,0.9]))*mp.mpf(random.random())); x=random.choice([0,1,random.random()])
        lah=lA-L.val(lh*ln2)/ln2+(eps*lA-mp.mpf('1.1')*lh)*(1-x)+(-eps*lA+mp.mpf('0.1')*lh)*x-mp.log(50,2)
        for (lw,la,c,lr) in R:
            ul=(-(mp.mpf('1.2')+2*g)*mn-q*lw) if c else la-mp.log(50,2)
            for target in (ul,-mp.mpf('2.4')*mn):
                sl=-2*eps*lA+4*lY+target-lah-2*lh
                slack7=min(slack7,sl/mn)
                if sl<0: nv+=1
print("pairs (j,j') tested:",cnt,pairs," violations of (4.9) or (13.7):",nv)
print("smallest slack of (4.9)/m_n:",mp.nstr(slack,6)," of (13.7)/m_n:",mp.nstr(slack7,6))
