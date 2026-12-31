"""Order of the exponents (3.2): my own list of the inequalities that are used in Sections 2-7, in the form
    (constant depending on d, beta) * left <= right,
each with the place where it is used. The script only checks that each of them goes in the direction of (3.2),
so that it can be satisfied by the choice of Q(d,beta) from the right to the left, and that no inequality compares a
number with itself. F1 = F(s1,c1,b), F2 = F(s2,c2,b), F1' = F(s1',c1',b1'), F2' = F(s2',c2',b2')."""

chain = "omega c0 c1 cC c2 c2' s2' b2' s2 c1' s1' b1' s1 bl bC b b0".split()
pos = {x: i for i, x in enumerate(chain)}
fam = {"F1": ("s1", "c1", "b"), "F2": ("s2", "c2", "b"), "F1'": ("s1'", "c1'", "b1'"), "F2'": ("s2'", "c2'", "b2'")}
aux = {"F1": "F1'", "F2": "F2'"}
rel = []


def use(a, b, where):
    rel.append((a, b, where))


for f, (s, c, b) in fam.items():
    use(c, s, f"{f}: Lemma 2.2 applied in Prop. 4.3, r^s <= rho^(4 C1 c#); c_nat << sigma")
    use(s, b, f"{f}: Lemma 4.1 (R2), r^(-2s) rho^(4 b(j)) <= rho^(b(j+1)); small numbers stay small")
    use(b, "b0", f"{f}: Lemma 4.1 (R1), rho^(1/4) <= rho^b; b_Z >> b")
    use("omega", c, f"{f}: exceptional sets rho^(2c) against nu(F_1) >= rho^(Q1 omega)")
    use(s, "b0", f"{f}: Lemma 3.2(b), Section 5: r^(-Q l) rho^(b_Z) small")
for f, g in aux.items():
    s, c, b = fam[f]
    s_, c_, b_ = fam[g]
    use(c, c_, f"5, Step 1 for {f}: rho^(-2 c#) values of V_t against the mass rho^(10 c')")
    use(b_, s, f"5, Step 1 for {f}: rho^(sigma/(4N)) <= width of the lists of {g}")
    use(b_, b, f"5: {f}-small numbers are {g}-small")
    use(s_, s, f"5: l' = m s' much shorter than s; {f}")
    use("omega", s_, f"5, Step 2 for {f}: n(Z_1) >= rho^(3 Q1^2 omega) >= rho^(c_nat')")
    use("omega", c_, f"5, Lemma 5.3 for {f}: rho^(-Q1^2 omega) values")
use("omega", "b0", "3.6 Case II: theta_l against epsilon_l^beta")
use("c1", "cC", "6.2: rho^(2 cC - 2 c#) <= rho^(cC)")
use("bC", "b", "6.2: F1-small numbers are <= rho^(bC)")
use("bl", "bC", "6.2, 7: rho^(bC deg) <= rho^(bl)")
use("s1", "bl", "6.2, 7: factors rho^(-Q s1) are harmless against rho^(bl)")
use("c1", "s1", "6.2: n(B_t) >= rho^(c_nat) >= rho^(s1)")
use("c0", "b0", "6.4 (Z2): l >= p+2")
use("omega", "c0", "6.4: exceptional sets rho^(c0) against rho^(11 omega)")
use("c0", "c1", "6.4: rho^(-Q3 c0) spaces Z against the mass rho^(2 c1)")
use("omega", "c1", "6.4: measure of P >= rho^(3 Q1 omega) against rho^(c1)")
use("c0", "s1", "6.4 (Z2): n(Z_a) >= rho^(5 Q3 c0/beta) >= rho^(s1)")
use("c0", "cC", "6.4 (Z3): rho^(-Q3 c0) values of Z_a against rho^(2 cC)")
use("b", "b0", "6.4: all widths b^[a] >= b")
use("bC", "b0", "6.4 (Z3): F1-small numbers are <= rho^(bC)")
use("s1", "b", "6.4: r^(-Q L) times small numbers")
use("cC", "c2", "7: number of values of f_t = C(h)")
use("s2", "s1", "7: steps short against s1")
use("c2", "s2", "7: n(B_i) >= rho^(c_nat) for F2")
use("s2", "bl", "7: Prop. 4.3(iii) with epsilon = rho^(c bl)")
use("s1", "bC", "7: r^(-2 s1) rho^(bC deg) small")
use("bl", "b", "7: F2-small numbers are <= rho^(c bl)")
use("omega", "c2", "7: typical words exist")

bad = [r for r in rel if not pos[r[0]] < pos[r[1]]]
for a, b, w in rel:
    print(f"{a:>6} << {b:<4} {w}")
print(len(rel), "relations,", len(bad), "against the order (3.2)")
assert not bad
