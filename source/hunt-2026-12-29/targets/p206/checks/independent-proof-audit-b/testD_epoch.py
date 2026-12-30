# Referee test D: bookkeeping of one epoch (Section 8) on the logarithmic scale, with deliberately large absolute constants.
# All quantities are logarithms (natural) or numbers, in mpmath. Worst case start data allowed by (E4): Lambda, m, log N = lambda_0^5, log L_0 = lambda_0^5.
import mpmath as mp, sys
mp.mp.dps = 60
C2, C6, Cst, C9 = mp.mpf(10)**3, mp.mpf(10)**3, mp.mpf(10)**3, mp.mpf(10)**3        # C_2, C_6, C_* (B_* = C_* Lambda^{C_*}), C_9
x0 = int(sys.argv[1]) if len(sys.argv) > 1 else 9                                   # lambda_0 = 10^x0
lam0 = mp.mpf(10)**x0
Lam = m = logN = L0 = lam0**5
logBst = lambda La: mp.log(Cst)+Cst*mp.log(La)
print('lambda_0 = 1e%d' % x0)
print('B_*(Lambda) <= delta_0^{-0.0001}:', logBst(Lam) <= lam0/10000, mp.nstr(logBst(Lam), 5), mp.nstr(lam0/10000, 5))
# A: largest and smallest allowed value; use the smallest one A = gamma^{1/50} and the largest min(2^-12, 1/(4 B_*))
logA_hi = -max(12*mp.log(2), mp.log(4)+logBst(Lam)); logA_lo = -lam0/50
print('gamma^{1/50} <= min(2^-12, 1/(4B_*)):', logA_lo <= logA_hi)
# (H3): sum of the strengths, (8.4)
def S(c): # sum_l delta_l^c, first 3000 terms on the log scale, crude: use exact sum of exps for the first terms
    return mp.nsum(lambda l: mp.exp(-c*lam0*mp.mpf('1.01')**int(l)), [0, 400])
print('log sum a_l =', mp.nstr(mp.log(S(mp.mpf(1)/20)), 8), ' <= -log B_* - log 4 :', mp.log(S(mp.mpf(1)/20)) <= -logBst(Lam)-mp.log(4))
print('log of the sum (8.4), exponents .25 and .2485:', mp.nstr(mp.log(2*mp.exp(-lam0/4)+4*mp.exp(-lam0*mp.mpf('0.2485'))), 8), '<= -0.2 lambda_0 =', mp.nstr(-lam0/5, 8))
for Dexp in (lam0**100,):
    target = max(lam0**100, C9*mp.exp(-logA_hi))
    b = int(mp.ceil(mp.log(target/lam0)/mp.log(mp.mpf('1.01'))))
    lam = lam0*mp.mpf('1.01')**b
    print('number of inner steps b =', b, ' lambda = 10^%s' % mp.nstr(mp.log10(lam), 8))
    # exact recursion for dims and logs of Lipschitz constants
    dim = 1+m; L = L0; ok = True; lp = lam0; worst_dim = 0; worst_rec = 0
    for l in range(1, b+1):
        ml = mp.ceil(C2*Lam*(mp.log(Lam)+4*lp))
        # (H6) for this step
        H6 = max(Lam, dim+ml, logN, lp+L) <= lp**100 and logBst(Lam) <= lp/10000
        ok = ok and H6
        dim = dim+ml+1; L = mp.log(2)+(C6+1)*lp+logN+ml*mp.log(4)+L
        worst_dim = max(worst_dim, (dim+L)/(lam0**5*lp))
        lp = lp*mp.mpf('1.01')
    print('(H6) in all inner steps:', ok, '  sup (dim+log L)/(lambda_0^5 lambda_{l-1}) =', mp.nstr(worst_dim, 6), '(an absolute constant, depends on C_2, C_6)')
    d = dim
    print('d <= lambda^1.1:', d <= lam**mp.mpf('1.1'), ' exponent', mp.nstr(mp.log(d)/mp.log(lam), 8))
    Lpr = (C6+1)*lam+logN+L
    logDx = 2*(mp.log(8*(d+1))+Lpr+10*lam)
    print('log D_x <= lambda^1.1:', logDx <= lam**mp.mpf('1.1'), ' exponent', mp.nstr(mp.log(logDx)/mp.log(lam), 8))
    logfreq = 2+(2*d+1)*logDx
    print('log(4 D_x Q^d) <= lambda^2.3:', logfreq <= lam**mp.mpf('2.3'), ' exponent', mp.nstr(mp.log(logfreq)/mp.log(lam), 8))
    Rp = mp.ceil(lam**mp.mpf('2.5'))
    print('primes available in (lambda^2.9, lambda^3]: lower bound/needed =', mp.nstr((lam**3/(6*mp.log(lam))-lam**mp.mpf('2.9'))/Rp, 6))
    print('log N\' in [%s, %s] as exponents of lambda' % (mp.nstr(mp.log(Rp*mp.mpf('2.9')*mp.log(lam))/mp.log(lam), 8), mp.nstr(mp.log(Rp*3*mp.log(lam))/mp.log(lam), 8)))
    Lampr = lam**3
    print('B_*(Lambda\') <= delta^{-0.0001}:', logBst(Lampr) <= lam/10000, ' delta^0.005 B_* small:', -lam/200+logBst(Lampr) < 0)
    mpr = mp.ceil(C2*Lampr*(mp.log(Lampr)+4*lam))
    print('m\' <= lambda^5:', mpr <= lam**5, ' exponent', mp.nstr(mp.log(mpr)/mp.log(lam), 8))
    lipF = max(mp.log(2*(d+1))+2*d*logDx+Lpr, mp.log(4)+mpr*mp.log(4)+Lpr)
    print('log Lip F\' <= lambda^5:', lipF <= lam**5, ' exponent', mp.nstr(mp.log(lipF)/mp.log(lam), 8))
    for nm, la in (('A largest', logA_hi), ('A smallest', logA_lo)):
        lam_needed = C9*mp.exp(-la)
        print(nm, ': lambda >= C_9/A requires lambda >= 10^', mp.nstr(mp.log10(lam_needed), 8), '(b can always be increased)')
