# Exact arithmetic for all exponents in Sections 9, 10 and Appendices A, B
from fractions import Fraction as Fr
rows=[]
def chk(place, desc, have, need, kind='le', note=''):
    """have <= need (kind 'le') as exponents of 2^{m_n} (App. B) or 'ge' (exponent of a_k resp. A: larger is better)"""
    have=Fr(have); need=Fr(need)
    ok = have<=need if kind=='le' else have>=need
    margin = need-have if kind=='le' else have-need
    rows.append((place,desc,have,need,margin,ok,note))
F=Fr
s=F(1,10)
# ---------------- Appendix B (exponents are coefficients of m_n; Delta = m_{n+1}-m_n in [m_n/4, m_n/4+1])
chi=F(99,100); r=F(5,4)
c1 = s*chi*r           # chi_{n+1}^{-s} <= 2^{c1 m_n + s*chi}
assert c1==F(12375,100000) and s*chi==F(99,1000)
thr=F(4,10)
chk('l.1890','[[F_n]] <= 3^s chi^{-s} r_n <= 2^{-0.27 m}', c1-thr, -F(27,100))
chk('(B.18)','(8/delta) 2^{-0.27m} <= f_n = 2^{-0.265m}', -F(27,100), -F(265,1000), note='absorbs 2^{n+8}')
chk('(B.20)','C delta^{-3} chi^{-s}(2r+q) <= 2^{-0.27m}', c1-thr, -F(27,100), note='absorbs C 2^{3n+15}')
fn=F(265,1000)
kap=fn/s; assert kap==F(265,100)
eps_lo=5*F(1,4)       # eps_n >= 2^{-1.25 m -5}
chk('l.1928','kappa_n <= eps_n', -kap, -eps_lo, note='constant 2^5')
eps_s=5*s*F(1,4); assert eps_s==F(1,8)
chk('l.1928','eps^{-s}kappa^{2s} <= 2^{-0.25m}', eps_s-2*s*kap, -F(1,4), note='constant 2^0.5')
chk('(B.23)','2kappa^s <= 2 2^{-0.25m}', -s*kap, -F(1,4))
# q_{n+1}: 8*2^{-0.4 m - 0.5 Delta} <= 2^{-0.4 m -0.4 Delta}
chk('l.1935','q_{n+1}: -0.5 Delta vs -0.4 Delta (coefficient of Delta)', -F(5,10), -F(4,10), note='absorbs 8')
e1=1-chi*r; assert e1==-F(2375,10000)
chk('l.1948','2^m chi_{n+1} = 2^{-0.2375m}', e1, -F(2375,10000))
chk('l.1952','eps^{-s} 2^m chi <= 2^{-0.11m}', eps_s+e1, -F(11,100), note='absorbs 8*2^1.5')
chk('l.1952','eps^{-s} 2^{-0.27m} <= 2^{-0.11m}', eps_s-F(27,100), -F(11,100))
chk('l.1953','2^{-0.25m}2^{-0.4m} <= 2^{-0.64m}', -F(25,100)-thr, -F(64,100), note='absorbs 6')
chk('l.1955','r-bar: n=0: 0.43+0.07 = 0.5', F(43,100)+F(7,100), F(1,2))
chk('l.1957','r-bar: 0.11+0.43 vs 0.43*5/4', -(F(11,100)+F(43,100)), -F(43,100)*r, note='absorbs 2^{0.43}*2')
chk('l.1958','r-bar: -0.64+0.5375+0.07 < 0 (m_n>=m_0)', -F(64,100)+F(43,100)*r+F(7,100), 0, note='absorbs 2^{0.43}*2')
chk('l.1960','Markov 0.4-0.43', thr-F(43,100), -F(3,100))
chk('(B.26)','4 f_0 <= 2^{-0.2m0}', -fn, -F(2,10))
chk('l.1983','sum kappa_n <= 2^{-2.6 m0}', -kap, -F(26,10))
chk('l.1990','2*2^{-4 m_1} <= 2*2^{-5 m0}', -4*r, -5)
chk('Lemma 24(a)','K_{n+1}2^{-m_{n+1}} vs chi_{n+1}/18 (per m_{n+1})', F(1,2000)-1, -chi)
chk('(d) l.1996','-4 +1 < -2', -4+1, -2)
nB=len(rows)
# ---------------- Sections 4-8 numbers used in Section 9; exponents of a_k (bigger is better)
k=F(1,32); ns=F(11,8)
nu=ns-3*k; tau=ns-2*k; I=ns-k; Ih=1+k
assert (nu,tau,I)==(F(41,32),F(42,32),F(43,32))
def chg(*a,**kw): chk(*a,kind='ge',**kw)
chg('(4.2)','I^2 = nu I a^{2k}', 2*I, nu+I+2*k)
chg('(4.2)','2n_* = nu+I+4k', 2*ns, nu+I+4*k)
chg('(7.10)','min(1-k, n_*-1-2k) = 5/16 = 10k', min(1-k, I-Ih), F(5,16))
chg('(H1) r_j','-tau + tau + (1-k) > 0', -tau+tau+1-k, 0)
chg('(H1) zeta2','-tau + nu + 2k = k > 0', -tau+nu+2*k, 0)
assert -tau+nu+2*k==k
chg('(H2)','A^{20} vs A^{k/20}', 20, k/20)
h3 = s*(k/10 + (-tau+nu+2*k-k/2)); assert h3==F(6,100)*k
chg('(H3)','A^{0.06k} vs A^{0.04k}', h3, F(4,10)*k/10)
chg('(H4)','a^{2k} > 0', 2*k, 0)
chg('(9.6)','0.07 k/10 = 0.007k', F(7,100)*k/10, F(7,1000)*k)
chg('(9.8) a,b','0.2 k/10 = k/50', F(2,10)*k/10, k/50)
chg('(9.8) z*','2.6 s k/10 vs k/50', F(26,10)*s*k/10, k/50)
chg('(9.8) y*, a^+','2k s vs k/50', 2*k*s, k/50)
chg('(9.8) a^B','s(1-k) vs k/50', s*(1-k), k/50)
chg('(9.9) g','k/50 vs k/60', k/50, k/60, note='absorbs C')
chg('(9.9) |K|^2','10k vs 1/4 = 8k', 10*k, F(1,4), note='absorbs a^{-C beta}')
chg('(9.10) P_*','nu+2k = 43/32 vs 21/16', nu+2*k, tau)
chg('(9.10)','21/16 vs 5/4', tau, F(5,4))
chg('(9.10) T_4','A^{200} 2^{m0} : 200 - k/10 > 0', 200-k/10, 0)
# ---------------- Section 10
chg('10.3 inj','(k/60)/s = k/6', k/60/s, k/6)
chg('(1.6) upper','1 - 8 rho0/gamma0 vs 99/100 (rho0<=1e-5 gamma0)', 1-8*F(1,10**5), F(99,100), note='absorbs (3R)^{2d}')
chg('10.3 D_xy','gamma0 R/4 = 2', 8*F(1,4), 2)
chg('10.3 lower','gamma0 r/2 = 2 ; 2 vs 1+3/4', F(4,2), 1+F(3,4))
chg('10.3 lower','2-2beta vs 1+3/4 (beta<=1/100)', 2-2*F(1,100), 1+F(3,4))
chg('Lemma 16','beta+beta^2 < 2 beta (beta=1/100): margin beta-beta^2', 2*F(1,100), F(1,100)+F(1,10**4), note='absorbs (1+2 rho_i)^{K_0}')
chg('(10.8)->(1.7)','2+k vs 1/2+1+k', 2+k, F(1,2)+1+k)
chg('(1.7)','1/4 vs 1/5', F(1,4), F(1,5))
chg('(1.7) lower','33/32 vs 1+k (exponent equal, const 1/2 -> 1/4)', F(33,32), 1+k)
chg('(1.8)','min(5/4,2+2k,2+k) vs 9/8', min(F(5,4),2+2*k,2+k), F(9,8))
chg('(1.7) psi','1/100 vs k/500', F(1,100), k/500)
chg('data lower bd','|z|^2<a^{1/2}: sum a^{1/2}', F(1,2), F(1,128))
print(f"{'place':<16}{'have':>14}{'need':>14}{'margin':>14}  ok  desc")
for p,d,h,n,m,ok,note in rows:
    print(f"{p:<16}{str(h):>14}{str(n):>14}{str(m):>14}  {'OK' if ok else 'FAIL'}  {d} {('['+note+']') if note else ''}")
print('all ok:', all(x[5] for x in rows))
print('smallest positive margins App. B:', sorted((x[4],x[0],x[1]) for x in rows[:nB] if x[4]>0)[:6])
print('smallest positive margins Sec 9/10:', sorted((x[4],x[0],x[1]) for x in rows[nB:] if x[4]>0)[:8])
# C_0, rho_0
for d in (1,2,3):
    C0g=40*(3*ns+24+2*d)     # C_0*gamma_0
    rho=F(1,100)/C0g         # upper bound for rho_0/gamma_0 with l_*=1, beta=1/100
    print('d',d,'C0*gamma0 =',C0g,' rho0/gamma0 <=',float(rho), rho<=F(1,10**5), ' gamma0*C0/2=',C0g/2,' /8=',C0g/8)
