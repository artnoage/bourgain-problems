# Two-slope functions: L' = M0 on [0,tJ), L' = C_*(1+t)^al (the largest admissible value) on [tJ,oo), with the jump tJ at every scale
# inside the relevant interval (log-uniform, and exactly at / just below / just above the tested modes).
# Tested: Lemma S.1 (a)-(c); (13.6), (5.3), inclusions, (5.5); (4.9) with the constants of [S]; (13.7). log2 arithmetic, 50-60 digits.
import mpmath as mp, random
mp.mp.dps=60
q=mp.mpf(10)**8; M0=mp.mpf(10)**15; g=mp.mpf(10)**-4; eps=mp.mpf(10)**-5; ln2=mp.log(2); kap=mp.mpf(1)/25
random.seed(5)
class J:
    def __init__(s,Cs,al,tJ): s.Cs=Cs;s.al=al;s.tJ=tJ;s.VJ=M0*tJ
    def val(s,t):
        if t<=s.tJ: return M0*t
        return s.VJ+s.Cs*((1+t)**(1+s.al)-(1+s.tJ)**(1+s.al))/(1+s.al)
    def inv(s,y):
        if y<=s.VJ: return y/M0
        return ((y-s.VJ)*(1+s.al)/s.Cs+(1+s.tJ)**(1+s.al))**(1/(1+s.al))-1
# ---- Lemma S.1
bad=0;cnt=0
for (al,m0s) in ((0,(24,30)),(0.5,(40,60)),(0.75,(72,90)),(0.9,(170,200))):
    al=mp.mpf(str(al))
    for trial in range(120):
        Cs=M0; m0=mp.floor(mp.mpf(10)**random.uniform(*m0s)); n=random.choice([0,0,1,2,10,100,1000,5000])
        mn=m0
        if n<=100:
            for _ in range(n): mn=mp.ceil(mn*1001/1000)
        else: mn=mp.floor(m0*mp.mpf('1.001')**n)
        mn1=mp.ceil(mn*1001/1000)
        # the jump anywhere below the largest argument (which is at most m_{n+1} ln2/M0), log-uniform and linear
        top=mn1*ln2/M0
        tJ=top*(mp.mpf(10)**(-random.uniform(0,20)) if random.random()<.5 else mp.mpf(random.random()))
        L=J(Cs,al,tJ); G=lambda x:L.inv(x*ln2)/ln2
        lK=G(mn)/2; lK1=G(mn1)/2; Mn=Cs*(1+3*mn/q*ln2)**al
        T=[mn/(2*M0)*(1+mp.mpf(10)**-45)-lK, lK1-(n+7+mp.log(mn1,2)), mp.mpf(10)**-5*mn-Mn*(mp.log(Mn,2)+n+7)]
        for lA in (-(mp.mpf('0.99')*m0+3),-(mp.mpf('0.99')*m0+2)):
            z=(mp.mpf('0.99')*mn+lA)*ln2
            lw=mp.mpf(0) if z<0 else L.inv(z)/ln2        # lower bound of log2 w_n (true w_n is larger)
            T.append((m0+4)/M0-(lK1-lw)); T.append(-kap/2*lA-(m0+4)/M0)
            if lw<5+lK1: T.append(-kap/2*lA-lK1)
        cnt+=len(T); bad+=sum(1 for v in T if v<0)
print("Lemma S.1: checks",cnt,"violations",bad)
# ---- Sections 5, 6.5
bad=dict();cnt=0
def chk(name,v):
    global cnt
    cnt+=1
    if v<0: bad[name]=bad.get(name,0)+1
def u(m,x): return max(-mp.mpf('1.2')*m-q*x,-mp.mpf('2.4')*m)
for trial in range(1200):
    al=mp.mpf(random.choice(['0','0.3','0.5','0.8','0.9'])); Cs=M0*mp.mpf(random.choice([1,1,10,1000]))
    m0=mp.floor(mp.mpf(10)**random.uniform(9.5,30)); mn=m0
    for _ in range(random.choice([0,1,5,50,500])): mn=mp.ceil(mn*1001/1000)
    mn1=mp.ceil(mn*1001/1000); lA=-(mp.mpf('0.99')*m0+random.choice([2,2.5,3])); lY=3*mn/q; lY1=3*mn1/q
    tJ=lY1*ln2*mp.mpf(10)**(-random.uniform(0,10)); L=J(Cs,al,tJ); lJ=tJ/ln2; Mn=Cs*(1+lY*ln2)**al
    lab=lambda lw: lA-L.val(lw*ln2)/ln2
    # borders of the active and of the close modes (for s=1)
    def border(f):
        a=mp.mpf(0);b=lY1
        if not f(a): return a
        for _ in range(110):
            c=(a+b)/2
            if f(c): a=c
            else: b=c
        return a
    bA=border(lambda x: lab(x)>=-mp.mpf('0.99')*mn); bC=border(lambda x: lab(x)>=-(mp.mpf('1.2')+g)*mn-q*x)
    pts=[mp.mpf(0),lY,lY1]+[b*mp.mpf(f) for b in (bA,bC,lJ) for f in (0.5,0.999999,1,1.000001,1.5)]+[lY*mp.mpf(random.random()) for _ in range(3)]
    D=[]
    for lw in pts:
        for x in (0,1):
            ls=(eps*lA-mp.mpf('1.1')*lw)*(1-x)+(-eps*lA+mp.mpf('0.1')*lw)*x
            la=lab(lw)+ls; act=lab(lw)>=-mp.mpf('0.99')*mn; close=la>=-(mp.mpf('1.2')+g)*mn-q*lw
            if act: chk('13.6a',la+mp.mpf('0.99002')*mn); chk('incl',la+(mp.mpf('1.2')+g)*mn+q*lw)
            elif lw<=lY1: chk('13.6b',-mp.mpf('0.98999')*mn-la)
            if close: chk('5.3',min(mp.mpf('1.3')*mn/M0,lY/8)-lw)
            if lw>lY: chk('5.5',-M0/2*lw-(la+mp.mpf('0.9')*mn+q/2*lw))
            if lw<=lY: D.append((lw,la,close, mp.mpf(0) if close else la-mp.log(50,2)-u(mn,lw)))
            D7=(lw,la)
    lCL=-2*eps*lA+2*lY+2*g*mn; chk('C_L',(2*g+3*eps)*mn-lCL)
    for (w,la,c,R) in D:
        for (w1,la1,c1,R1) in D:
            lr=max(mp.mpf(1),w-w1); chk('4.9',lCL+Mn*lr+R-R1)
        # (13.7): spectators h just above Y_n and at twice, ten times that height
        for fh in (1+mp.mpf(10)**-12,1.5,3):
            for xh in (0,1):
                lh=lY*mp.mpf(fh); lah=lab(lh)+(eps*lA-mp.mpf('1.1')*lh)*(1-xh)+(-eps*lA+mp.mpf('0.1')*lh)*xh
                lul= (-(mp.mpf('1.2')+2*g)*mn-q*w) if c else la-mp.log(50,2)
                rhs=-2*eps*lA+4*lY
                chk('13.7',rhs+lul-(lah-mp.log(50,2)+2*lh)); chk('13.7-',rhs-mp.mpf('2.4')*mn-(lah-mp.log(50,2)+2*lh))
print("Sections 5, 6.5: checks",cnt,"violations",bad if bad else 0)
