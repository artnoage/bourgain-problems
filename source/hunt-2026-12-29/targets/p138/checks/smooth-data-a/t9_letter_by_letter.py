# Second derivation of Lemma S.3: letters added one at a time.
# One-letter inequality: for a>=m>=1:  L(log(a+m))-L(log a) <= max(1.72 C_*, B) + (M0/4) log m,
#   B = 1.7*M0/8 + C_*(1-b)(8 b C_*/M0)^{b/(1-b)}    (b = alpha_*; for b=0: B = 1.7*M0/8 + C_*)
# checked for the extremal slope L' = C_*(1+t)^b and for random piecewise constant slopes; then the full Lemma S.3 with C^{r-2}.
import mpmath as mp, random
mp.mp.dps=60
M0=mp.mpf(10)**15
def Bc(Cs,b):
    return mp.mpf('1.7')*M0/8 + (Cs if b==0 else Cs*(1-b)*(8*b*Cs/M0)**(b/(1-b)))
def Lext(Cs,b): return lambda t: Cs*((1+t)**(b+1)-1)/(b+1)
def Lrand(Cs,b,T,k=40):
    # nondecreasing piecewise constant slope between M0 and the largest admissible value at the LEFT end of each interval
    ts=sorted([mp.mpf(0)]+[mp.mpf(T)*mp.mpf(random.random())**3 for _ in range(k)]); sl=[];cur=M0
    for t in ts:
        top=Cs*(1+t)**b
        if random.random()<0.5: cur=max(cur,min(top,cur+(top-cur)*mp.mpf(random.random())))
        if random.random()<0.15: cur=max(cur,top)
        sl.append(cur)
    acc=[mp.mpf(0)]
    for i in range(1,len(ts)): acc.append(acc[-1]+sl[i-1]*(ts[i]-ts[i-1]))
    import bisect
    def L(t):
        i=bisect.bisect_right(ts,t)-1
        return acc[i]+sl[i]*(t-ts[i])
    return L
random.seed(7)
bad=0;cnt=0;mn=mp.inf;bad2=0;cnt2=0;mn2=mp.inf
for trial in range(400):
    b=mp.mpf(random.choice(['0','0.25','0.5','0.75','0.9','0.97'])); Cs=M0*mp.mpf(random.choice([1,2,10,1000]))
    T=mp.mpf(10)**random.uniform(0,12)
    L=Lext(Cs,b) if trial%3==0 else Lrand(Cs,b,T)
    per=max(mp.mpf('1.72')*Cs,Bc(Cs,b))
    for _ in range(120):
        la=T*mp.mpf(random.random())**3
        lm=la*mp.mpf(random.choice([0,0.1,0.4,0.49,0.5,0.51,0.6,0.9,1,random.random()]))
        # a=e^{la}, m=e^{lm}<=a
        inc=L(la+mp.log1p(mp.e**(lm-la)))-L(la)
        rhs=per+M0/4*lm
        cnt+=1; mn=min(mn,(rhs-inc)/rhs)
        if inc>rhs: bad+=1
    for _ in range(40):
        r=random.choice([4,5,6,10,50,300])
        lc=T*mp.mpf(random.random())**3
        lo=[lc*mp.mpf(random.choice([0,0.3,0.5,0.8,1,random.random()])) for _ in range(r-2)]
        zero=[random.random()<0.2 for _ in lo]
        s=mp.mpf(0)
        for x,z in zip(lo,zero):
            if not z: s+=mp.e**(x-lc)
        E=L(lc+mp.log1p(s))-L(lc)
        rhs=(r-2)*per+M0/4*sum(x for x,z in zip(lo,zero) if not z)
        cnt2+=1; mn2=min(mn2,(rhs-E)/rhs)
        if E>rhs: bad2+=1
print("one-letter inequality: samples",cnt,"violations",bad,"min rel slack",mp.nstr(mn,4))
print("Lemma S.3 with C^{r-2}: samples",cnt2,"violations",bad2,"min rel slack",mp.nstr(mn2,4))
