"""My own list of the inequalities between parameters used in the proof, with pessimistic constants C, c. All in logarithms (mpmath, huge exponents)."""
from mpmath import mp, mpf, log, floor, exp, e
mp.dps = 60
def run(logLa10, C=mpf(10)**6, C0=mpf(100), C3=2000, Nfun=None, verbose=True):
    c = 1/C; La = mpf(10)**logLa10; la = 1/La; L = log(La); lC = log(C); c0 = mpf(1)/194400; c1 = mpf(1)/41500
    lM = (C3+400)*L; lM0 = (C3+275)*L; fails = []; cnt = 0
    def ck(name, ok):
        nonlocal cnt; cnt += 1
        if not ok: fails.append(name)
    La100 = La**(mpf(1)/100)
    # Section 5
    ck("window nonempty", 130*L <= La100)
    ck("R1>=s^-32", 130*L/4 >= 32*(L-log(2)))
    ck("k^4<=exp(s^-1/32)/70", 4*La100+log(70) <= (La/2)**(mpf(1)/32))
    ck("h'' negligible", lC-390*L <= -lC-(mpf(1)/8+mpf(1)/40)*L-log(8))
    ck("(6.C0 la^1/3 <= gamma/2)", log(12*C0)-L/3 <= -lC-mpf(3)/10*L)
    ck("iteration gain", c*La**(mpf(1)/30)/8 >= 6*La100+lC)
    ck("K=20 exponent", 20*(mpf(1)/4-mpf(1)/195)-mpf(1)/390 >= 3)
    ck("Fpp", lC+mpf(3)/10*L-10*130*L <= -6*130*L)
    ck("131", lC+(130+mpf(2)/3)*L <= 131*L)
    ck("C0 la^1/3<=1", C0*la**(mpf(1)/3) <= 1)
    # Section 7
    n0 = La**3+1
    ck("p0", log(27*2)+max(log(16)+131*L-La100, -c1*La) <= log(c1/4)-2*L)
    ck("rate la^6", c1/4*la**2/n0 >= la**6)
    ck("r0 e^{c1 La}", c1*La/2 >= La100)
    ck("g^{4 alpha}", 4*la**3*log(2*La**(mpf(1)/3)) <= log(2))
    ck("azuma", la <= 1/(16*C**2))
    ck("eps2/delta^2", lC+195*L-La100/4+2*(C3+7)*L <= log(mpf(1)/4))
    ck("contraction K0", la**6*La**(mpf(1)/3)*La**(C3+7) >= La**(C3+1))
    ck("C|I|^-2", lC+2*La**C3 <= La**(C3+1))
    ck("275", lC+(C3+269+mpf(2)/3)*L <= (C3+275)*L)
    # Section 8
    N1 = La**C3-1; c5 = mpf(1)/33
    ck("nu(2I)<1/4", log(20)+lM0-N1 < log(mpf(1)/4))
    dl = -N1**c5/2; e3 = log(2)+lM-N1/2
    for q in (2, 4): ck(f"revholder q={q}", q*(lC+133*L+lC+lM0)+log(2)+max(dl, e3) <= 0)
    ck("L2 closes", lC+(2*C3+683)*L+log(4) <= 2*lM)
    ck("L4 closes", mpf(3)/4*(lC+(2*C3+683)*L) <= 2*lM)
    ck("band sum", lC+(1-c5)*log(N1)-N1**c5 <= dl)
    # Section 9, 10 for D = La^26 and much larger
    for lD in (26, 40, 2000):
        D = La**lD
        ck("M^100", 100*lM <= D/100)
        ck("s>=La^7", D/100 >= La**7)
        ck("dev", la**13*(D/20)**2/(2*La**10*D) >= la**24*D and la**13*(D/100)**2/(2*La**10*D) >= la**24*D)
        ck("cut-off", lC+lM-D/32+log(2) <= -D/40 and lC+D/8-La**4*D+log(2) <= -D/40)
        ck("range1", lC+log(D)+20*lM-D/2 <= -D/4)
        ck("range2", lC+log(D)+60*D-La**2*D <= -D)
        ck("range3", lC+log(D)+39*D-80*D <= -D)
        ck("osc sum", log(6)-la**24*D <= -la**25*D and log(6)-D/40 <= -la**25*D)
        ck("a>=10D", 2*La**10*D*la**2/20736 >= 10*D)
        ck("a<=La^10 D", 2*(La**10*D+1)*C0*la**(mpf(1)/3) <= La**10*D)
        ck("G_q", log(3)+max(log(6)-la**24*D, lC+lM-D/200, lC+D/100-La**4*D) <= -la**25*D)
        ck("smoothing total", lC-la**25*D/2 <= -la**26*D and lC-mpf(9)/10*D <= -la**26*D)
        ck("U r1", La**10*D/2+mpf('0.48')*D-log(2) >= D)
        ck("twist m1", (La-20)*20*lM >= 20*lM+lC)
        ck("twist it", lC+lM-5*lM <= -mpf(20)/8*lM)
    # Section 11
    for N in (N1, N1**2, N1**7, mpf(10)**(mpf(10)**7)*N1):
        l0 = floor(N**(mpf(1)/16)); b = l0**mpf('0.5'); t0 = 2*l0**6; lN = log(N)
        ck("b>=La^61", b >= La**61)
        ck("e^{b/1000}", b/1000 >= 10*lM+10*lN)
        istar = 1+4*La**11*log(200*l0**5/c0)
        ck("i*", istar <= La**12*lN and La**12*lN <= la*b)
        ck("t0", t0 <= N**mpf('0.5'))
        tmin = c0*l0/200; D0 = la**11*t0
        ck("D_i", la**11*tmin >= la**12*l0 and la**12*l0 >= La**49*b)
        ck("u(W_l0)", 2*log(4*La**(mpf(2)/3))+2*C0*la**(mpf(1)/3)*l0 <= c0*l0/100)
        ck("tau0<tau1", D0/4 > 3+c0*l0/100 and D0/100 >= 3+c0*l0/100)
        ck("lmax", la**3*N+lC-la**6*N**2 <= -N)
        ck("start", l0*log(3)-t0*(1-5*la**11) <= -l0**mpf('5.5'))
        ck("m0", l0 >= L)
        ck("loss", 3*b*istar <= mpf('0.29')*c0*l0)
        ck("end", lC+log(2*N+1)-mpf('0.6')*c0*l0 <= -b and 3*c0*l0/100+lC <= mpf('0.1')*c0*l0)
        for D in (la**11*tmin, D0):
            ck("(a)", log(4*C*La**2*D)+log(2)-c*la**15*D <= -b)
            ck("(f1)", lC+log(D+1)+2*lM <= b/2)
            ck("(f2)", log(N**2+1)+log(2*(D+1))+2*lM-b/4 <= -b/5)
            ck("D>=La^26", D >= La**26); ck("D/2<=N^1/2", D/2 <= N**mpf('0.5'))
            ck("la^26 D", la**26*D >= b/4+lM)
        ck("prop", log(4)+max(lC+2*lN-b, log(3)+lM-b/16, -b/5) <= -b/20)
        ck("success", log(3)+max(-N, log(istar)-b/20, -b) <= -b/22)
        ck("final", log(3)+max(lC-b/22, lC+log(istar+1)-b/2, lC+lM-b/4) <= -b/23)
        ck("c5", b/23 >= N**c5)
        ck("ping 27 rho", mpf('0.7')*exp(min(b/8, mpf(1000))) >= 27)
    if verbose: print(f"Lambda=10^{logLa10}: {cnt} inequalities, failures:", sorted(set(fails)))
for x in (200, 400, 519, 520, 600, 1000, 3000, 10000): run(x)
print("with C3 = 1900 instead of 2000:"); run(3000, C3=1900)
