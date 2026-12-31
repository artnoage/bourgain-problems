"""All places of Sections 8 and 11-15 where one of the exponents of (11.1) has to be much smaller than another one
(x << y means x <= y/Q with Q = Q(d, beta)). The list was made by hand from the text; the program only compares it
with the order (11.1), so it is a protection against a use in the wrong direction and no proof."""
order = "vpi c0 c1 cC c2 c2' s2' b2' s2 c1' s1' b1' s1 bl bC b b0".split()
pos = {x: i for i, x in enumerate(order)}
uses = []
def U(where, *pairs):
    for x, y in pairs: uses.append((x, y, where))
fam = [("c1", "s1", "b"), ("c2", "s2", "b"), ("c1'", "s1'", "b1'"), ("c2'", "s2'", "b2'")]
aux = [("c1", "c1'", "s1'", "b1'", "s1", "b"), ("c2", "c2'", "s2'", "b2'", "s2", "b")]
U("1210: L = 10 m s_1 <= K/100", ("s1", "b0"))
U("1219: b_C^o = c(d) b_C >> b_l", ("bl", "bC"))
U("1295, 1297: Lemma 11.2, Cases I and II", ("vpi", "b0"))
U("1302: b_Z = c(d) b_0 >> b", ("b", "b0"))
for c, s, b in fam:
    U("1418: family", (c, s), (s, b))
    U("1437: rho^(1/4) <= rho^b in (R1)", (b if b != "b" else "b", "b0"))
    U("1557: exceptional sets smaller than m(F_1) >= rho^(Q_1 vpi)", ("vpi", c))
    U("1468: c_nat = C(d,beta) c << sigma", (c, s))
for c, c1, s1, b1, s, b in aux:
    U("1492: c << c' << sigma' << b' << sigma << b", (c, c1), (c1, s1), (s1, b1), (b1, s), (s, b))
    U("1492, 1543, 1545: r^(-Q l') rho^(b_Z) is F'-small", (s1, "b0"), (b1, "b0"))
    U("1524: c_sharp, vpi << c'", (c, c1), ("vpi", c1))
    U("1529: Lemma 9.5(f), nu = rho^c_nat, eps = rho^(sigma/2)", (c, s))
    U("1539: sigma >> b', c << c'", (b1, s), (c, c1))
    U("1539: Lemma 9.5(f), eps = rho^(sigma'/2)", (c1, s1))
    U("1543: n(Z_1) >= rho^(3 Q_1^2 vpi) >= rho^(c_nat')", ("vpi", c1), ("vpi", "b0"))
    U("1547, 1551: eta < 1 in Lemma 13.2", (c1, s1), (s1, b1))
U("1570: full", ("s1", "bl"), ("bl", "b"), ("c1", "s1"))
U("1595: Lemma 14.2", ("bC", "b"), ("c1", "cC"), ("bl", "bC"))
U("1608: b^[a] >> b, Q_1 vpi << c^[a] << c_1", ("b", "b0"), ("vpi", "c0"), ("c0", "c1"))
U("1612: (Z2)", ("c0", "b0"), ("c0", "s1"))
U("1614: (Z3)", ("c0", "cC"), ("bl", "bC"), ("bC", "b"))
U("1618-1625: (14.2)", ("vpi", "c0"), ("s1", "b0"), ("c0", "b0"))
U("1627-1631: (14.3)", ("c0", "c1"), ("vpi", "c1"), ("s1", "b"), ("b", "b0"))
U("1642: number of values of f_t", ("cC", "c2"))
U("1652-1662: Lemma 15.1", ("s2", "s1"), ("s1", "bl"), ("bl", "bC"), ("bl", "b"), ("s2", "bl"), ("c2", "s1"))
U("1673-1676: Lemma 15.2", ("s1", "bl"), ("bl", "b"), ("c2", "s1"))
bad = [u for u in uses if pos[u[0]] >= pos[u[1]]]
print(len(uses), "uses,", len({(x, y) for x, y, _ in uses}), "different relations; against the order (11.1):", bad)
need = {(x, y) for x, y, _ in uses}
print("neighbours in (11.1) that are never used directly:", [(x, y) for x, y in zip(order, order[1:]) if (x, y) not in need])
