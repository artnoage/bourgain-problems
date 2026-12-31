"""Test 4. The intermediate inequalities of the second (own) proof of Lemma A.1.
 (I)  phi(a)+phi(b)-phi(c)-phi(d) = sum_{i<h, j<g} delta(b+1+i+j)  (h=a-c, g=a-d >= 1), delta(p)>=2 on Z
 (R1) case (+,-,-): D4 >= [phi(s+h+1)-phi(s+h)]-[phi(s+1)-phi(s)] >= e*62/63*y^{e-1},  y=0.494 w;  |D0| >= 1.9 y^{e-1} >= 0.93 w
 (R2) case (+,-,+): D4 >= [phi(w)-phi(w-1)]-[phi(s)-phi(s+1)] >= 63/64 w^{e-1};       |D0| >= 61/64 w^{e-1}
mpmath, 60 digits."""
import mpmath as mp, random, time
mp.mp.dps=60; random.seed(11); t0=time.time()
def phi(n,e): return mp.power(abs(n),e) if n else mp.mpf(0)
# (I)
for _ in range(3000):
    e=mp.mpf(random.choice(['2','2.1','2.5','3','3.7','5','8.3']))
    b=random.randint(-30,30); h=random.randint(1,12); g=random.randint(1,12)
    a=b+h+g; c=a-h; d=a-g
    dl=lambda p: phi(p+1,e)+phi(p-1,e)-2*phi(p,e)
    S=mp.fsum(dl(b+1+i+j) for i in range(h) for j in range(g))
    D=phi(a,e)+phi(b,e)-phi(c,e)-phi(d,e)
    assert abs(S-D)<mp.mpf(10)**-40*(1+abs(D)) and D>=2*h*g-mp.mpf(10)**-40
for e in ['2','2.0001','2.3','3','4.4','9']:
    e=mp.mpf(e); assert all(phi(p+1,e)+phi(p-1,e)-2*phi(p,e)>=2-mp.mpf(10)**-45 for p in range(-500,501))
m1=m2=m3=m4=mp.inf; n1=n2=0
for _ in range(120000):
    e=mp.mpf(random.choice(['2','2.0','2.01','2.2','2.5','3','4','6.5','11']))
    r=random.choice([4,4,6,8,10,16,30]); w4=random.choice([1,1,2,3,10])
    w=(8*r*w4)**2+random.choice([0,1,2,random.randrange(10**4),random.randrange(10**7)])
    smax=int((r-3)*w4); s=random.randint(-smax,smax)
    # small letters: r-3 letters of absolute value <= w4 with signed sum s; bound for their contribution
    T=r*mp.power(mp.sqrt(w)/(8*r),e)
    y=mp.mpf('0.494')*w
    # (+,-,-)
    n_2=random.choice([w-1,w-2,(w+s)//2,(w+s)//2+1,random.randint((w+s)//2,w-1)]); n_3=w+s-n_2
    if 1<=w-n_3 and abs(n_3)<=w and n_3!=w:
        h=max(w-n_2,w-n_3)
        D4=phi(w,e)+phi(s,e)-phi(n_2,e)-phi(n_3,e)
        row=(phi(s+h+1,e)-phi(s+h,e))-(phi(s+1,e)-phi(s,e))
        assert D4>=row*(1-mp.mpf(10)**-40) and row>=e*62/63*mp.power(y,e-1)
        low=D4-phi(s,e)-T; assert low>=mp.mpf('1.9')*mp.power(y,e-1) and low>=mp.mpf('0.93')*w
        m1=min(m1,row/(e*mp.power(y,e-1)*62/63)); m2=min(m2,low/w); n1+=1
    # (+,-,+)
    n_2=random.choice([w-1,w-2,-w,-w+1,0,1,random.randint(-w,w-1)]); n_3=n_2-s-w
    if abs(n_3)<=w:
        D4=phi(w,e)+phi(n_3,e)-phi(n_2,e)-phi(s,e)
        row=(phi(w,e)-phi(w-1,e))-(phi(s,e)-phi(s+1,e))
        assert D4>=row*(1-mp.mpf(10)**-40) and row>=mp.mpf(63)/64*mp.power(w,e-1)
        low=D4-phi(s,e)-T; assert low>=mp.mpf(61)/64*mp.power(w,e-1)
        m3=min(m3,row/mp.power(w,e-1)); m4=min(m4,low/w); n2+=1
print("case (+,-,-):",n1,"ok; min row/(bound)=",mp.nstr(m1,8)," min lower bound of |D0|/w =",mp.nstr(m2,8))
print("case (+,-,+):",n2,"ok; min row/w^(e-1)=",mp.nstr(m3,8)," min lower bound of |D0|/w =",mp.nstr(m4,8))
print("time",round(time.time()-t0,1))
