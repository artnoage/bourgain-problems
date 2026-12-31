"""Formal check of the order (3.2): every inequality between exponents that is used in Sections 5, 6 and 7 has the form
      (sum of fixed multiples of the numbers on the left)  <=  (fixed positive multiple of the number on the right),
with factors that depend only on d and beta.  It is implied by (3.2) if and only if every number on the left stands before
the number on the right.  The list was written down by hand from my own derivation (not from the author's program)."""

ORDER = ['w', 'c0', 'c1', 'cC', 'c2', "c2'", "s2'", "b2'", 's2', "c1'", "s1'", "b1'", 's1', 'bl', 'bC', 'b', 'b0']
POS = {x: i for i, x in enumerate(ORDER)}


def fam(k):
    return dict(c=f'c{k}', s=f's{k}', b='b', cc=f"c{k}'", ss=f"s{k}'", bb=f"b{k}'")


CHECKS = []


def add(place, left, right):
    CHECKS.append((place, left, right))


for k in (1, 2):
    F = fam(k)
    c, s, b, cc, ss, bb = F['c'], F['s'], F['b'], F['cc'], F['ss'], F['bb']
    n = f'[F_{k}] '
    # Section 5
    add(n + '5: F-small is F\'-small', [bb], b)
    add(n + '5: rho^{sigma/2} is F\'-small', [bb], s)
    add(n + '5: r^{-Q l\'} rho^{b_Z} is F\'-small', [ss, bb], 'b0')
    add(n + '5: t-u >= l > 101 l\'', [ss], s)
    add(n + '5.1: (5.1), 1.5(d) with nu=rho^{c_nat}', [c], b)
    add(n + '5.3: number of classes', ['w', c], cc)
    add(n + '5.3: contraction r^{s\'} against the radius rho^{c_nat\'}', [cc], ss)
    add(n + '5 Step1: 1.5(f) first part', [c], s)
    add(n + '5 Step1: rho^{sigma/4N} <= width of the F\' lists', [bb], s)
    add(n + '5 Step1: values of V_t times exceptional mass', [c], cc)
    add(n + '5 Step1: 1.5(f) second part, nu=rho^{c_nat\'}', [cc], ss)
    add(n + '5 Step1: 1.5(f) second part, nu=rho^{c_nat\'}, F\'-small', [cc], bb)
    add(n + '5 Step2: r^{-200 l\'} rho^{b_Z} <= rho^{b_Z/2}', [ss], 'b0')
    add(n + '5 Step2: heavy spaces of dimension p+2 (3.1)', ['w'], 'b0')
    add(n + '5 Step2: number of the Z_1 <= rho^{-Q1^2 w}, n(Z_1)', ['w'], cc)
    add(n + '5 Step2: v_{i1} in Lambda^2 Z_1 with an F\'-small error', ['w', bb], 'b0')
    add(n + '5 Step2: r^{-4a} eps', [ss], bb)
    add(n + '5 Step2: r^{-4a+i2-u} rho^{-2 Q1 w}', ['w'], ss)
    add(n + '5 Step2: eta<1, nu_0=rho^{c_nat\'}', [cc], ss)
    add(n + '5 Step3: n(B_t) >= rho^{c_nat} >= nu_0', [c], cc)
    add(n + '5: exceptional sets against rho^{2 Q1 w}', ['w'], c)
    add(n + '5: exceptional sets against rho^{2 Q1 w} (F\')', ['w'], cc)
    # Section 6.1
    add(n + '6.1: typical words', ['w'], c)
    add(n + '(6.1): 1.5(g), nu=rho^{c_nat}', [c], b)
    add(n + '(6.2): full: n(B)', [c], 's1')
    add(n + '(6.2): full: iota, inclusion', ['bl'], b)
    add(n + '(6.3): r^{-4l}, n(hB)', [s, c], b)
# Section 6.2 to 6.4 (family F_1)
add('(6.4): F-small <= rho^{b_C}', ['bC'], 'b')
add('(6.4): number of values times rho^{2 c_C}', ['c1'], 'cC')
add('(6.4): rho^{b_C circ} <= rho^{b_l}', ['bl'], 'bC')
add('6.3: V\' perp Ad(w)N up to rho^{b_l}', ['s1', 'bl'], 'b')
add('6.4: all b^[a] >> b', ['b'], 'b0')
add('6.4 (Z1): r^{-2s} rho^{4 b^[a+1]} <= rho^{b^[a+1]}', ['s1'], 'b0')
add('6.4 (Z1): exceptional set <= rho^{c0}, D_1(m)', ['w'], 'c0')
add('6.4 (Z2): dimension >= p+2', ['c0'], 'b0')
add('6.4 (Z2): n(Z) >= rho^{sigma_1}', ['c0'], 's1')
add('6.4 (Z3): Ad(h_a) Lambda^2 Z_{a+1} = Lambda^2 Z_a up to rho^{b_C}', ['bC'], 'b0')
add('6.4 (Z3): number of values times rho^{2 c_C}', ['c0'], 'cC')
add('6.4 (Z3): rho^{b_C circ} <= rho^{b_l}', ['bl'], 'bC')
add('6.4: R(m,w_a) against 2.1(c)', ['w'], 'c0')
add('6.4 (6.5): r^{-2L}', ['s1'], 'b0')
add('6.4 (6.6): width of the V-list >= rho^{b^[a+1]}', ['b'], 'b0')
add('6.4 (6.6): r^{-2L} rho^{4 b^(..)} is F-small', ['s1'], 'b')
add('6.4: B against P', ['w'], 'c1')
add('6.4: number of the Z times rho^{2 c_1}', ['c0'], 'c1')
add('6.4: (6.6) gives (3.3)', ['bl'], 'b')
# Section 7 (family F_2)
add('7: values of f_t', ['cC'], 'c2')
add('7.1: r^{-Q L}, rho^{-Q sigma_1} against rho^{b_l}', ['s1', 's2'], 'bl')
add('7.1: rho^{b_C circ} <= rho^{b_l}', ['bl'], 'bC')
add('7.1: 4.3(iii) rho^{-Q_2 sigma_2}', ['s2'], 'bl')
add('7.1: n(B_i) >= rho^{c_nat} (1.5(a),(c))', ['c2'], 'bl')
add('7 (I): (R1), r^{-4L}, F_2-small <= rho^{c(d) b_l}', ['s1', 'bl'], 'b')
add('7 (I): n(h_2 B) >= rho^{Q sigma_1}', ['c2'], 's1')
add('7 (I): 1.5(g), nu=rho^{Q sigma_1}', ['s1'], 'bl')
add('7: typical words for F_2', ['w'], 'c2')
add('7: s_1 multiple of 2 l_2', ['s2'], 's1')

bad = 0
for place, left, right in CHECKS:
    ok = all(POS[x] < POS[right] for x in left)
    bad += (not ok)
    print(('ok   ' if ok else 'WRONG'), place, ' : ', ', '.join(left), '<<', right)
print(len(CHECKS), 'relations,', bad, 'against the order (3.2)')
