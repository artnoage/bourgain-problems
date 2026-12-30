"""All conditions 'm_0 large' in Section 2 of NOTE-GIVEN-DATUM.md, with the explicit absolute constants which come out of the
proofs in [B] (Lemmas 4.1-4.4).  Everything in log2.  For every condition: the smallest m_0 such that it holds for all n
and for this and all larger m_0 (searched on a range)."""
from mpmath import mp, mpf, log, fac, e, exp
mp.dps = 40
s = mpf(1)/10
L2 = lambda x: log(x, 2)

c_s = mpf(0)
for q in range(1, 400):
    c_s += fac(q)**(-s)
c1 = s/(4*c_s); c2 = c1/8
C41 = 2*c_s/s                     # Lemma 4.1:  |w o T - w| <= C41 u/delta |w|
C43 = 3*(32*c_s/s + 512)          # Lemma 4.3:  second estimate
print("c_s =", mp.nstr(c_s, 10), " c_2 =", mp.nstr(c2, 6), " C(4.1) =", mp.nstr(C41, 8), " C(4.3) =", mp.nstr(C43, 8))

def seq(m0, n_max):
    m = [m0]
    for _ in range(n_max+2):
        a = m[-1]
        m.append(-((-5*a)//4))     # ceil(5a/4), exact
    return m

def logadd(xs):                    # log2 of a sum of 2^x
    M = max(xs)
    return M + L2(sum(mpf(2)**(x-M) for x in xs))

NM = 30
def conds(m0):
    m = seq(m0, NM+3)
    r = {}
    def put(name, val):            # val >= 0 means satisfied;  keep the worst margin over n
        r[name] = min(r.get(name, mpf('inf')), val)
    for n in range(NM):
        mn, m1 = mpf(m[n]), mpf(m[n+1])
        ld = -(n+5)                # log2 delta_n
        lchi1 = -mpf('0.99')*m1
        lrho = -5*(m1-mn)
        lf = -mpf('0.265')*mn
        lk = -mpf('2.65')*mn
        r4 = -mpf('0.4')*mn
        put('C1  [[F]]<=2^-.27m', -mpf('0.27')*mn - (s*L2(3) - s*lchi1 + r4))
        put('C2  <=c2 delta^2', L2(c2)+2*ld + mpf('0.27')*mn)
        put('C3  8/delta 2^-.27m<=f_n', lf - (3-ld-mpf('0.27')*mn))
        put('C4  E', -mpf('0.27')*mn - (L2(C43)-3*ld+s*L2(3)-s*lchi1+L2(3)+r4))
        put('C6  kappa<=rho', lrho-lk)
        put('C7  rho^s<=1/4', -2 - s*lrho)
        put('C8  rho^-s kappa^2s', -mpf('0.25')*mn - (-s*lrho+2*s*lk))
        put('C9  q_{n+1}', -(3+4*0) + mpf('0.1')*(m1-mn))
        # X_2 as in the text: exp(-s delta_n K_{n+1}) <= 2^{-0.27 m_n}
        put('C10 X_2 (text: delta_n)', s*mpf(2)**(ld+m1/2000)/log(2) - mpf('0.27')*mn)
        put('C10b X_2 (true gain 8 delta_n)', s*8*mpf(2)**(ld+m1/2000)/log(2) - mpf('0.27')*mn)
        a = 1 - s*lrho + logadd([3+mn+lchi1, 1-mpf('0.27')*mn])
        put('C11a cond. expectation, factor of r_n', -mpf('0.11')*mn - a)
        b = L2(3)-mpf('0.25')*mn + logadd([r4, -mpf('0.27')*mn+r4])
        put('C11b inhomogeneous term', -mpf('0.64')*mn - b)
        eps = -mpf('0.43')*mn-mpf('0.07')*m[0]
        put('C12 eps_{n+1}', (-mpf('0.43')*m1-mpf('0.07')*m[0]) - logadd([-mpf('0.11')*mn+eps, -mpf('0.64')*mn]))
        put('C14 Lemma 4.4(a)', lchi1-L2(12) - (L2(mpf(3)/2)+m1/2000-m1))
        put('C16 C41*2f_n<=delta_n', ld-(L2(C41)+1+lf))
    put('C5  sum kappa<=1/16', -4-logadd([-mpf('2.65')*k for k in m]))
    put('C13 sum 2^-.03m_n<=1 (n>=1)', -logadd([-mpf('0.03')*k for k in m[1:]]))
    put('C15 sum 2^-3m_k<=1/4', -2-logadd([-3*mpf(k) for k in m]))
    put('C17 prod(1+C f/delta)<=2 (sum<=ln 2)', L2(log(2)) - logadd([L2(C41)+(n+5)-mpf('0.265')*m[n] for n in range(NM)]))
    put('C18 2 sum f<=2^-.2m0', -mpf('0.2')*m[0]-1-logadd([-mpf('0.265')*k for k in m]))
    put('C19 sum kappa<=2^-2.6m0', -mpf('2.6')*m[0]-logadd([-mpf('2.65')*k for k in m]))
    put('C21 freq', L2(3)-5*m[0]-logadd([-5*mpf(m[0])]+[-4*mpf(k) for k in m[1:]]))
    return r

def ok(m0, name=None):
    r = conds(m0)
    return r

names = list(conds(40000).keys())
print("\nmargins (log2, >=0 is satisfied) at m_0 = 40000")
r = conds(40000)
for k in names:
    print(f"  {k:45s} {mp.nstr(r[k],8)}")

def threshold(name):
    lo, hi = 1, 60000
    # margins are monotone for large m_0; the ceil makes them slightly irregular: bisect, then scan a window
    while hi-lo > 1:
        mid = (lo+hi)//2
        if conds(mid)[name] >= 0: hi = mid
        else: lo = mid
    # scan a window above for later failures
    last_bad = lo
    for m0 in range(max(1, hi-60), hi+400):
        if conds(m0)[name] < 0: last_bad = max(last_bad, m0)
    return last_bad+1

print("\nthresholds for m_0")
for k in names:
    print(f"  {k:45s} {threshold(k)}")
