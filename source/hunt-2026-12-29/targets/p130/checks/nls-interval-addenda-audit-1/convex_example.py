# D.1 example: L(t)=t(M0+logloglog(e^t+16)); convexity <=> (t g)''>=0, g=logloglog(e^t+16)
from mpmath import mp, mpf, log, exp, diff, linspace
mp.dps=40
def h(t):   # t*g(t), written with u=log(e^t+16)=t+log1p(16 e^-t)
    u=t+log(1+16*exp(-t)); return t*log(log(u))
def second(t):
    # analytic: g=log log u, u'=e^t/(e^t+16)=p, u''=p(1-p)
    p=1/(1+16*exp(-t)); u=t+log(1+16*exp(-t)); u1=p; u2=p*(1-p)
    Lu=log(u); g=log(Lu); g1=u1/(u*Lu)
    g2=u2/(u*Lu)-u1**2*(Lu+1)/(u*Lu)**2
    return 2*g1+t*g2, g, g+t*g1
mn=min((second(mpf(i)/1000)[0]*(1+mpf(i)/1000),i) for i in range(0,200001))
print('min over [0,200] of (1+t)(tg)'' :',mp.nstr(mn[0],8),'at t=',mn[1]/1000)
mn2=min((second(mpf(10)**(mpf(k)/100))[0]*mpf(10)**(mpf(k)/100)*log(10+mpf(10)**(mpf(k)/100)),k) for k in range(0,20000))
print('min over 1..1e200 of t log t (tg)'' :',mp.nstr(mn2[0],8),'at log10 t=',mn2[1]/100)
print("L'(t)-M0 at t=0,10,1e6,1e100:",[mp.nstr(second(mpf(x))[2],6) for x in (0,10,10**6,mpf(10)**100)])
