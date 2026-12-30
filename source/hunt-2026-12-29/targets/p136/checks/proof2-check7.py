# sup norm of the symmetrised array of {P,chi}, P = Q_r and Q_nr, on a small window of modes; bound in (2.3): 4 j |chi| |P|, j=2
import itertools, collections, math
lam=1.0
R=range(-3,5)
W=range(-12,15)
def Om(a,b,c,d): return a*a+b*b-c*c-d*d
def chi(a,b,c,d):
    if a+b!=c+d or Om(a,b,c,d)==0: return 0
    return lam/(2j*Om(a,b,c,d))
def Qr(a,b,c,d): return lam/2 if a+b==c+d and Om(a,b,c,d)==0 else 0
def Qn(a,b,c,d): return lam/2 if a+b==c+d and Om(a,b,c,d)!=0 else 0
def bracket(P):
    arr=collections.defaultdict(complex)
    # -i sum_n ( dP/dv_n dchi/dvbar_n - dP/dvbar_n dchi/dv_n )
    for np_,al,be in itertools.product(R,repeat=3):
        for m1,m2 in itertools.product(R,repeat=2):
            g=np_+al+be-m1-m2
            if g not in R: continue
            n=al+be-g
            c=2*2*P(n,np_,m1,m2)*chi(al,be,n,g)
            # second product: dP/dvbar_n (2 P(.,.;n,m)) * dchi/dv_n (2 chi(n,.;.,.)) : monomial v_{a}v_{b} vbar_m * v_c vbar_{d}vbar_{e}
            arr[(np_,al,be),(m1,m2,g)]+= -1j*c
            # rename: v_a v_b from P = (np_,al), vbar_m from P = m1 ; v_c from chi = be, vbar from chi=(m2,g)
            n2=m2+g-be
            c2=2*2*P(np_,al,n2,m1)*chi(n2,be,m2,g)
            arr[(np_,al,be),(m1,m2,g)]-= -1j*c2
    # symmetrise
    sym=collections.defaultdict(complex); cnt=collections.Counter()
    for (a,b),v in arr.items():
        key=(tuple(sorted(a)),tuple(sorted(b))); sym[key]+=v; cnt[key]+=1
    best=0
    for key in sym:
        # number of distinct orderings
        def nord(t): 
            r=math.factorial(3)
            for x in collections.Counter(t).values(): r//=math.factorial(x)
            return r
        best=max(best,abs(sym[key]/(nord(key[0])*nord(key[1]))))
    return best
print("sup |{Q_r,chi}|_sym =",bracket(Qr)," bound",4*2*(lam/4)*(lam/2))
print("sup |{Q_nr,chi}|_sym =",bracket(Qn)," bound",4*2*(lam/4)*(lam/2))
