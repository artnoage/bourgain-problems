"""Exact check of the exponent bookkeeping of Prop. 10, Section 6 and Prop. 11 (rational arithmetic).
A bound 2^{a*H + b*H0} (H = H_n >= H0 > 0) is stored as the pair (a,b).  x <= y for all large H0 (with room for
constants and polynomial factors) iff  a_x*H+b_x*H0 < a_y*H+b_y*H0 on the cone H>=H0>0, i.e.
(d_a <= 0 and d_a+d_b < 0) where d = x-y.   Delta-factors are 2^{H/1000} each.
"""
from fractions import Fraction as Fr
F = lambda s: Fr(s)
p, pp, beta, al = Fr(2,5), Fr(3,5), Fr(3,2), Fr(21,20)
D = Fr(1,1000)

ok = True
def le(name, x, y, strict=True):
    global ok
    da, db = x[0]-y[0], x[1]-y[1]
    good = (da <= 0 and (da+db < 0 if strict else da+db <= 0))
    if not good: ok = False
    print(("ok  " if good else "FAIL"), name, "lhs", tuple(map(float, x)), "rhs", tuple(map(float, y)), "margin at H=H0:", float(-(da+db)))
    return good
def mul(*xs): return (sum(x[0] for x in xs), sum(x[1] for x in xs))
def pw(x, t): return (x[0]*t, x[1]*t)
def c(a, b=0): return (Fr(a), Fr(b))

assert beta == pp/p
print("--- (5.2) as hypotheses; S-size: 0")
A  = c('-0.85'); Dd = c('-0.45'); AD = c('-0.45','-0.4')      # 2^{pH}(A+D) <= 2^{-.05H-.4H0} -> A+D <= 2^{-.45H-.4H0}
Al = c('-0.65'); Bl = c('-0.05'); Sl = c('0.56'); S0 = c(0)
Dl = c(D)
print("--- (5.8)")
a = mul(c(p), A); le("a <= 2^{-.45H}", a, c('-0.45'), strict=False)
le("|F0|' first", mul(c(pp), Al), c('-0.05'), strict=False)
le("|F0|' second", mul(c(2*pp), pw(A,beta)), c('-0.05'))
F0s = pw(a, beta); F0l = c('-0.05')
print("--- (5.9)")
le("Y' : s' a^beta", mul(Sl, F0s), c('-0.05'))
le("F1' first", mul(c(pp), c('-0.05')), c('0.55'), strict=False)
le("F1' second", mul(c(2*pp), pw(Dd,beta)), c('0.55'))
b = mul(c(p), AD);
le("b<=...", b, c('-0.05','-0.4'), strict=False)
F1s = pw(c('-0.05'), beta); F1l = c('0.55')
E0s, E0l, E1s, E1l = pw(A,beta), Al, pw(Dd,beta), Bl
print("table sizes E0,E1,F0,F1:", *[float(x[0]) for x in (E0s,E1s,F0s,F1s)])
ab = (max(F0s[0],F1s[0]), Fr(0))
def lip_terms(Us, Ul, k, lmin):
    """exponents of (1.4) for l = max(lmin,k), ..., lmin+3 (dominant l is the smallest one)"""
    out = []
    for l in range(max(lmin,k,1), max(lmin,k,1)+4):
        out.append(("root'", l, Ul[0] + k*F0s[0] + (l-k)*ab[0]))
        km = max(k-1,0)
        if l-1-km >= 0: out.append(("F0'", l, Us[0] + F0l[0] + km*F0s[0] + (l-1-km)*ab[0]))
        if l > k:       out.append(("F1'", l, Us[0] + F1l[0] + k*F0s[0] + (l-k-1)*ab[0]))
    return out
for nm, roots, bound in [("P0W", [("E0",E0s,E0l,0,1),("E1/Y",E1s,E1l,1,1),("S",S0,Sl,2,2)], Fr('-0.725')),
                         ("P1W", [("E0",E0s,E0l,0,1),("E1/Y",E1s,E1l,0,1),("S",S0,Sl,1,2)], Fr('-0.125')),
                         ("P2W+P2{S,F}", [("E0",E0s,E0l,0,1),("E1/Y",E1s,E1l,0,1),("S",S0,Sl,0,1)], Fr('0.55'))]:
    m = max((t for r in roots for t in [(x[2], r[0], x[0], x[1]) for x in lip_terms(r[1],r[2],r[3],r[4])]), key=lambda t: t[0])
    good = m[0] <= bound; ok &= good
    print("ok  " if good else "FAIL", nm, "largest exponent", float(m[0]), m[1:], "claimed", float(bound))
print("--- omega: ", )
le("s a", mul(c(p),A), c('-0.448')); le("2^{pH}(A+D)^2", mul(c(p),pw(Dd,2)), c('-0.448'))
assert Fr('0.448')/p == Fr('1.12'); assert Fr('0.048')/pp == Fr('0.08')
print("--- Section 6: |mu|^p = 2^{-.9H0}")
mup = c(0,'-0.9'); mupp = c(0,'-1.35'); assert Fr('0.9')*beta == Fr('1.35')
An = mul(mup, c('-0.85','0.85')); Bn = mul(mup, c('-0.45','0.45'))
Dn2 = mul(mup, c(p), An); le("s2^{pH}A_n vs B_n-threshold", Dn2, Bn)
le("A_n <= 2^{-.85H}", An, c('-0.85')); le("D_n <= 2^{-.45H}", Bn, c('-0.45'))
le("2^{pH}A_n", mul(c(p),An), c('-0.05','-0.4')); le("2^{pH}D_n", mul(c(p),Bn), c('-0.05','-0.4'))
le("A'_0", mupp, c(0,'-0.65')); le("B'_0", mupp, c(0,'-0.05'))
print("Lemma 9 factors, alpha=21/20: 1-1/alpha =", float(1-1/al), " h_{n-1}/H_n <=", float((1+Fr(1,10000))/al))
io = Fr(1,10000)
le("Class III: Lambda_n^{1}*2^{-H}*max(Lambda^K,2^{h_{n-1}})", c(io-1+max(io,(1+io)/al)), c('-0.047'))
le("Class II", c(-(1-1/al)), c('-0.046')); le("Class III", c('-0.047'), c('-0.046'))
print("--- expectations")
s = 1/(al-1); print("sum_{i<n}H_i = ", s, "(H_n-H_0)")
rateA = Fr('0.0455')*s; print("rate A:", float(rateA), " rate of 2^{pH}A:", float(rateA-p))
assert rateA == Fr('0.91') and rateA-p == Fr('0.51')
# induction B: 6*2^{-.045H_n} <= 2^{-.5*(alpha-1)H_n}
le("induction B", c('-0.045'), c(-Fr(1,2)*(al-1)))
print("Markov A,B:", float(rateA-Fr('0.85')), float(Fr('0.5')-Fr('0.45')))
le("A' : .046+.65 vs .65*alpha", c('-0.696'), c(-Fr('0.65')*al)); le("A' second", c('-0.72'), c(-Fr('0.65')*al))
le("B' : .095 vs .05*alpha", c('-0.095'), c(-Fr('0.05')*al)); le("B' second", c('-0.12'), c(-Fr('0.05')*al))
print("S' :", float(Fr('0.56')*al), ">=0.56, .555")
le("Lemma 12: -1.12H + h_{n-1}", c('-1.12') , c(-(1+io)/al))
print("total probability exponent in |mu|:", float(Fr('0.0025')*Fr(4,9)), ">= 0.001:", Fr('0.0025')*Fr(4,9) >= Fr(1,1000))
print("sum e_n exponent:", float((Fr('0.049')+Fr('0.4'))/p), ">= 1.12; |mu|^{2/5} = 2^{-.9H0}")
print("ALL OK" if ok else "SOMETHING FAILS")
