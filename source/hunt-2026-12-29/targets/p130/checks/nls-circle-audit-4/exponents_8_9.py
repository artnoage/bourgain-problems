"""Exact rational check of the exponent inequalities that are used in Sections 8 and 9 (coefficient of m_n, or of the indicated scale;
   additive constants and factors <= 2^{1e-5 m_n} are for 'm_0 large').  mu=1/1000, m_{n+1}=(1+mu)m_n+O(1)."""
from fractions import Fraction as F
mu, g, q, M, s, tau = F(1, 1000), F(1, 10**4), 10**8, F(10**15), F(1, 10), F(2, 10**7)
D = mu                                         # Delta_n / m_n (lower bound; all inequalities are monotone in Delta as noted)
ups = F(1, 10**5)
ok = []
def chk(name, lhs, rhs):
    ok.append(lhs <= rhs); print(('ok   ' if lhs <= rhs else 'FAIL ') + f'{name:78s} {float(lhs): .9f} <= {float(rhs): .9f}')
# (8.1), three cases (in units of x)
chk('(8.1) close-close: (1.2+g+2e-7)/2-0.6', (F(12,10)+g+tau)/2-F(6,10), F(1,10**4))
chk('(8.1) far-close: loss 1e-7 (from <j>^q)', tau/2, F(1,10**4))
# conclusion of Lemma 8.1
xm = 1/(1+mu)                                  # x^- / x (up to O(1)), >= 0.999
chk('x^-/x >= 0.999', F(999,1000), xm)
for a, name in ((F(99,100), 'Thm 1'), (F(98999,100000), 'Thm 2')):
    G = lambda t: max(F(0), a/2-F(6,10)*t)
    ts = [F(i, 2000) for i in range(0, 2001)] + [a/2/F(6,10)]
    m4 = max(-F(2385,1000)*t-4*G(t) for t in ts); m6 = max(-F(3585,1000)*t-6*G(t) for t in ts)
    print(name, 'max -2.385t-4G =', float(m4), ' max -3.585t-6G =', float(m6))
    chk(name+' no loss: exponent', m4*F(999,1000)+F(6,10**4), -F(1753,1000)-ups*10)
    chk(name+' h in supp k: s-th power incl. Y_n and constants', s*(m6*F(999,1000)+F(120021,10**5)+F(6,10**4))+ups, -F(1753,10**4))
# 8.2
chk('E_n in the next system: 0.28 D - 0.2448 <= -0.2(1+D)', F(28,100)*D-F(2448,10**4), -F(2,10)*(1+D))
chk('sum in 8.2 (2n+1 terms): -0.1753 + eps', -F(1753,10**4)+F(1,10**5), -F(1752,10**4))
# Prop 8.2 (units Delta_n)
lead = -1+F(1,8)*(1+mu)
chk('2^{m_n} chi_{n+1} exponent / Delta_n', lead, -F(87,100))
chk('0.28 + that <= -0.59', F(28,100)+lead, -F(59,100)-F(1,1000))
chk('Markov: 0.1725-0.1752', F(1725,10**4)-F(1752,10**4), -F(27,10**4))
chk('A^{0.002} vs 2^{-0.0027 m_0}: 0.99*0.002', F(99,100)*F(2,1000), F(27,10**4))
# Section 9
chk('Phi_n displacement: -0.72+eps <= -0.7', -F(72,100)+2*g+F(1,10**5), -F(7,10))
chk('item 12, rows l in Lambda_n: 3Y_n eps\' 2^{2g m}', -F(72,100)+2*g+F(3,q)+F(1,10**5), -F(7,10))
chk('item 12, sum_{S_n} u_l: -3(M-1)/q <= -(1.2+2g)', -3*(M-1)/q, -(F(12,10)+2*g))
chk('item 12, Thm 2: A^{1-e} sum l^{-M+0.1}: -3(M-1.1)/q', -3*(M-F(11,10))/q, -(F(12,10)+2*g))
chk('Lemma 9.3: -0.7-1.2 <= -1.8', -F(7,10)-F(12,10), -F(18,10)); chk('Lemma 9.3: d_j e_n', -F(2448,1000)+F(3,q), -F(18,10))
chk('Lemma 9.3: d_m e_n', -F(2448,1000)+2*g, -F(18,10))
chk('Lemma 9.4: X_R', -F(1725,1000)+2*g, -F(17,10))
chk('2^{-0.7 m_0} <= A^{0.7} (up to constants): 0.7/0.99 > 0.7', F(7,10), F(7,10)/F(99,100))
chk('Lemma 9.6: K 2^{-1.8 m_n} << chi_{n+1}', F(1,1)*(1+mu)/(2*M)-F(18,10), -(1-mu/8)*(1+mu))
chk('Lemma 9.6: box part', (1+mu)*(-1+F(2,1)/M), -(1-mu/8)*(1+mu))
chk('10.2 with Y_{n+1}: e Y_{n+1} 2^{m_n} chi_{n+1} -> 0', (F(3,q)*(1+mu))/D+lead, -F(8,10))
print('all:', all(ok), len(ok))
