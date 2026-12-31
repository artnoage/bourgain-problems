"""
Test 1.  Four waves, pure power |n|^e, e >= 2 real.
Parametrisation of all quadruples a+b=c+d, {a,b} != {c,d} (up to exchange of the pairs):
  b = min, a = max of the four modes, c = b+g, d = b+h, a = b+g+h, g,h >= 1.
All powers |n|^e are stored as integers floor(|n|^e * 2^S) (error < 1 unit), so every
D0 has a rigorous error of at most 4 units of 2^-S (mpmath with 120 digits for the table).

Checked statements
 (i)   (A.4)              D0 >= 2,  and D0 >= 2^e if a+b is odd
 (ii)  own inequality     D0 >= 2*h*g = 2|a-c||a-d|
 (iii) (A.5) with c_2 of the addendum: c2 = e 2^{-e-(e-2)/2}
 (iv)  (A.5) with own constant       : c2' = e(e-1) 2^{-e-2}
"""
import mpmath as mp, sys, time
mp.mp.dps = 120
S = 260
N = int(sys.argv[1]) if len(sys.argv) > 1 else 45
es = ['2','2.000001','2.001','2.01','2.1','2.25','2.5','2.71828182845904523536','3','3.14159265358979323846','3.5','4','4.7','5','6','7.3','8','10','13.37','20']
t0=time.time()
for es_ in es:
    e = mp.mpf(es_)
    pw = [int(mp.floor(mp.power(n, e)*mp.mpf(2)**S)) if n>0 else 0 for n in range(N+1)]
    one = 1 << S
    c2  = e*mp.power(2,-e-(e-2)/2)
    c2b = e*(e-1)*mp.power(2,-e-2)
    minD=None; minOdd=None; min2=None; minr=None; cnt=0
    wpow = [int(mp.floor(mp.power(n, e-2)*mp.mpf(2)**S)) if n>0 else 0 for n in range(N+1)]
    for b in range(-N, N+1):
        for g in range(1, N-b+1):
            for h in range(g, N-b-g+1):
                a=b+g+h; c=b+g; d=b+h
                D = pw[abs(a)]+pw[abs(b)]-pw[abs(c)]-pw[abs(d)]
                cnt+=1
                if minD is None or D<minD[0]: minD=(D,(a,b,c,d))
                if (a+b)&1 and (minOdd is None or D<minOdd[0]): minOdd=(D,(a,b,c,d))
                q = D/(h*g*one)          # python float division of big ints is correctly rounded
                if min2 is None or q<min2[0]: min2=(q,(a,b,c,d))
                w=max(abs(a),abs(b))
                q2 = D/(h*g*wpow[w])
                if minr is None or q2<minr[0]: minr=(q2,(a,b,c,d))
    print(f"e={es_:24s} quads={cnt} minD0={mp.nstr(mp.mpf(minD[0])/one,12)} at {minD[1]}; min odd={mp.nstr(mp.mpf(minOdd[0])/one,10)} (2^e={mp.nstr(mp.power(2,e),10)}) at {minOdd[1]}; min D0/(hg)={min2[0]:.12f} at {min2[1]}; min D0/(hg w^(e-2))={minr[0]:.6g} at {minr[1]} (c2 add.={mp.nstr(c2,6)}, own={mp.nstr(c2b,6)})", flush=True)
    assert minD[0] >= 2*one-4 and minOdd[0] >= int(mp.power(2,e)*one)-8
    assert min2[0] >= 2-1e-12 and minr[0] >= float(c2)-1e-12 and minr[0] >= float(c2b)-1e-12
print("all assertions passed", time.time()-t0,"s")
