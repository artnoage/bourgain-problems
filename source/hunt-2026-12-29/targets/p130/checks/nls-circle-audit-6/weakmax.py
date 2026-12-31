# Independent check of Lemma 5.5(b) and Lemma 8.1: maximise the size of a weak term (relative to the unit of its smallest mode)
# over configurations of six k-letters, by a search over logarithmic sizes.  Everything in units of x=m_n (log2).
# mode j: t_j = log2<j>/x in [0,3/q];  a_j = 2^{-(xA + M t_j) x},  xA = 0.99 m0/x
import random, itertools
q=1e8; M=1e15; g=1e-4; mu=1e-3
def unit(t,y,close):            # -log2(unit)/x at a generation with m = y*x
    if close: return (1.2+2*g)*y+q*t
    return min(1.2*y+q*t, 2.4*y)
def isclose(xi,t,y): return xi<=(1.2+g)*y+q*t
random.seed(7)
def run(direct,trials=400000):
    best=(1e9,None)
    xm=1/(1+mu)                 # x^- = m_{n-1}
    for _ in range(trials):
        xA=random.choice([0.99*xm*random.random(), 0.99*xm, 1e-6])
        xp=xm if direct else random.choice([random.uniform(xA/0.99,xm) , 0.825*xm, xm])   # x' = m_{n'} >= m_0
        if xp<xA/0.99: xp=xA/0.99
        # choose six letters; sizes xi_j>=0.99 x^-  (not active at n-1)
        L=[]
        for _j in range(6):
            c=random.random()
            if c<0.5: xi=0.99*xm*(1+abs(random.gauss(0,1e-3)))
            elif c<0.8: xi=random.uniform(0.99*xm,1.3)
            else: xi=xA+M*random.uniform(0,3/q*xp)
            xi=max(xi,0.99*xm); t=(xi-xA)/M
            if t>3/q*xp: t=3/q*xp; xi=xA+M*t
            L.append((xi,t))
        L.sort(key=lambda z:-z[1])
        # momentum: the largest mode has a partner of comparable size (or |k_h|>=2)
        L[1]=L[0]
        if direct:              # term of P_0 written directly in the units of generation n
            amp=0
            for xi,t in L: amp+=0.5*(xi if isclose(xi,t,1) else unit(t,1,False))
            for xi,t in L:
                e=amp-unit(t,1,isclose(xi,t,1))
                if e<best[0]: best=(e,(xA,L))
        else:                   # old piece: coefficient 2^{-2.385 x'} * min unit', letters rescaled
            mn=max(unit(t,xp,isclose(xi,t,xp)) for xi,t in L)     # min of units' -> max of exponents
            gain=0
            for xi,t in L:
                if isclose(xi,t,xp): b=0
                elif isclose(xi,t,1): b=0.5*(xi-unit(t,xp,False))
                else: b=0.5*(unit(t,1,False)-unit(t,xp,False))
                gain+=b
            for xi,t in L:
                e=2.385*xp+mn+gain-unit(t,1,isclose(xi,t,1))
                if e<best[0]: best=(e,(xA,xp,L))
    return best
b=run(True);  print('terms of P_0 (Lemma 5.5(b)): smallest exponent found %.5f  (claimed >= 1.765)'%b[0]); print('   at',b[1])
b=run(False); print('old pieces   (Lemma 8.1)  : smallest exponent found %.5f  (claimed >= 1.753)'%b[0]); print('   at',b[1])
