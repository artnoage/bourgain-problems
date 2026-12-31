"""
Test 2.  Lemma A.1(b) for WORST-CASE bounded V, and for concrete random / adversarial V.

Worst case: for a given quadruple and a given bound v >= sup|V_n| the divisor can be as small as
max(delta, |D0| - 4 v), where delta <= d is the lower bound of (A.1).  We check with
    c1 = min(1/8, c2/32, delta*c2/(128 v)),   c2 = e 2^{-e-(e-2)/2}
that  max(delta,|D0|-4v) >= c1*w1   or   all four letters have <n> >= w1/2.
Exact scaled integers for |n|^e as in test 1 (error < 4*2^-S).
Also: every inequality used in the proof:
   (p1) |D0| >= c2 |a-c||a-d| w1^{e-2};
   (p2) if |a-c||a-d| < w1/16 then all distances are < w1/8 and all |n| >= w1/2.
"""
import mpmath as mp, random, time
mp.mp.dps = 80
S = 200; one = 1<<S
N = 70
t0=time.time()
es = ['2','2.01','2.3','2.5','3','3.7','4','5.5','8']
vs = [0,0.1,0.49,0.5,1,3,10,100,1000]
deltas=[2,1,0.1,1e-3,1e-6]
tot=0
for es_ in es:
    e=mp.mpf(es_)
    pw=[int(mp.floor(mp.power(n,e)*one)) if n>0 else 0 for n in range(N+1)]
    c2=float(e*mp.power(2,-e-(e-2)/2))
    worst={}
    for b in range(-N,N+1):
        for g in range(1,N-b+1):
            for h in range(g,N-b-g+1):
                a=b+g+h; c=b+g; d=b+h
                D0=(pw[abs(a)]+pw[abs(b)]-pw[abs(c)]-pw[abs(d)])/one
                w1=max(1,abs(a),abs(b))
                assert D0 >= c2*g*h*w1**float(e-2)*(1-1e-12)
                m4=min(max(1,abs(x)) for x in (a,b,c,d))
                if g*h < w1/16:
                    assert max(a,b,c,d)-min(a,b,c,d) < w1/8 and m4 >= w1/2
                allbig = m4 >= w1/2
                if allbig: continue
                for v in vs:
                    for dl in deltas:
                        c1=min(1/8,c2/32, dl*c2/(128*v) if v>0 else 1)
                        low=max(dl,D0-4*v)
                        tot+=1
                        q=low/(c1*w1)
                        assert q>=1-1e-12, (es_,a,b,c,d,v,dl,low,c1,w1)
                        if (v,dl) not in worst or q<worst[(v,dl)][0]: worst[(v,dl)]=(q,(a,b,c,d))
    mm=min(worst.items(), key=lambda t:t[1][0])
    print(f"e={es_}: ok; smallest ratio max(delta,|D0|-4v)/(c1 w1) = {mm[1][0]:.3f} at v,delta={mm[0]}, modes={mm[1][1]}", flush=True)
print("checks:",tot,"time",time.time()-t0)

# concrete V: random and adversarial, d computed by brute force on Z_N
print("--- concrete sequences V on |n|<=40")
N=40
random.seed(12345)
def brute(e,V):
    pw=[float(n)**e for n in range(N+1)]
    L=lambda n: pw[abs(n)]+V[n]
    dmin=1e99; data=[]
    for b in range(-N,N+1):
        for g in range(1,N-b+1):
            for h in range(g,N-b-g+1):
                a=b+g+h;c=b+g;d=b+h
                D=abs(L(a)+L(b)-L(c)-L(d))
                data.append((D,a,b,c,d))
                if D<dmin: dmin=D
    return dmin,data
for e in (2.0,2.5,3.0):
    c2=e*2**(-e-(e-2)/2)
    for kind in ('unif0.49','unif3','unif50','signs0.49','adversarial'):
        worst=1e99; ds=[]
        for rep in range(4):
            if kind=='unif0.49': V={n:random.uniform(-.49,.49) for n in range(-N,N+1)}
            elif kind=='unif3': V={n:random.uniform(-3,3) for n in range(-N,N+1)}
            elif kind=='unif50': V={n:random.uniform(-50,50) for n in range(-N,N+1)}
            elif kind=='signs0.49': V={n:random.choice((-.49,.49)) for n in range(-N,N+1)}
            else:
                # V_n = +-v with alternating pattern making 2L_n - L_{n-1} - L_{n+1} smallest
                V={n:(0.499 if n%2==0 else -0.499) for n in range(-N,N+1)}
            v=max(abs(x) for x in V.values())
            dmin,data=brute(e,V)
            c1=min(1/8,c2/32,dmin*c2/(128*v))
            for D,a,b,c,d in data:
                w1=max(1,abs(a),abs(b)); m4=min(max(1,abs(x)) for x in (a,b,c,d))
                if m4<w1/2:
                    q=D/(c1*w1); worst=min(worst,q); assert q>=1
            ds.append(dmin)
        print(f"e={e} {kind}: d in {[f'{x:.3g}' for x in ds]}, smallest |D|/(c1 w1) over non-bad quadruples = {worst:.2f}", flush=True)
print("total time",time.time()-t0)
