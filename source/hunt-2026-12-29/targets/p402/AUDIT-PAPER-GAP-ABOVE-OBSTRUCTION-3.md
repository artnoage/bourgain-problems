*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p402-essential-spectral-gap-above-obstruction.tex`, and that had audited another part of `NOTE-GAP-ABOVE-OBSTRUCTION.md` before. The part of this auditor: Sections 9 to 12; the other sections as a reader. The report is about the version of the paper before the corrections (43 pages, sha256 of the .tex `08c927f9b8c1f68d2024abc5b67053d8829baa438799bf54888afb98293a13a3`); numbers of lines refer to that version. It found no wrong lemma, proposition or formula in Sections 9 to 12. One normalisation was missing (F1): the ball that contains the limit set and the poles of the maps has to be chosen independently of the group, since otherwise the exponent in Lemma 9.5 could depend on the group; in the published version it is the closed unit ball (Section 3.1). F2 concerns a remark that said more than is proved, F3 to F7 the wording; all are carried out, F4 to F7 partly in other words. The remark of F2 is also corrected in `NOTE-GAP-ABOVE-OBSTRUCTION.md`. The second derivations in Section 4 of the report are not used in the paper. The programs are in `checks/paper-gap-above-obstruction-3/`. No human has checked the paper or this report. sha256 of the original report: `ae41479aef9fa863d4ddedc790c34c6074a079322a1356148fdad17f0b3a43d0`.*

# Audit C (Sections 9 to 12) of "Uniform improvements of the essential spectral gap for convex cocompact hyperbolic manifolds of higher dimension"

Object: `papers/p402-essential-spectral-gap-above-obstruction.tex`, version before the corrections, sha256 `08c927f9b8c1f68d2024abc5b67053d8829baa438799bf54888afb98293a13a3` (checked). "l." means a line of this file. Date: 31 December 2026.

Scope: Sections 9-12 line by line, twice, every lemma derived again; the interface with Section 8 and every use of my lemmas in Sections 13-15; the rest as a reader. I formed my opinion before I opened the public note and its audits; the comparison is in Section 7 below.

## 1. Verdict

**Paper as a whole: VALID WITH MINOR FIXES.** For Sections 1-8 and 13-16 this is the opinion of a reader, not of the auditor in charge.

I found no wrong lemma, proposition or formula in Sections 9-12. One proof is incomplete in one respect: the proof of Lemma 9.5 (d), (e), (f), (h) does not show that the exponent N is independent of the group, and the main theorem needs this. The statement is true, and one sentence in Section 3.1 completes the proof (finding F1). Because the repair is one sentence and changes nothing else, I do not call it a GAP.

| Statement | lines | verdict | what the constants depend on |
|---|---|---|---|
| (9.1) | 1011-1015 | VALID | c = 1/18 works for all d |
| Lemma 9.1, (9.2) | 1019-1046 | VALID | exact statement |
| Lemma 9.2, (9.3)-(9.5) | 1049-1065 | VALID | exact statement |
| Lemma 9.3 | 1067-1073 | VALID | exact statement |
| Lemma 9.4, (9.6) | 1076-1101 | VALID | exact statement; all three items fail for d >= 3p+2 |
| **Lemma 9.5** | 1112-1149 | **VALID WITH MINOR FIXES** (F1) | (a), (b), (c), (g): N, C depend on d. (d), (e), (f), (h): as written, N and C may depend on the ball B\_0, so on the group; after the repair on d |
| Lemma 10.1, (10.1), (10.2) | 1152-1194 | VALID | factors: C\_0, D\_0; exponents: D\_0 |
| (11.1), choice of the constants | 1200-1214 | VALID (needs F1) | d, beta |
| (11.2)-(11.4), linking pairs | 1216-1239 | VALID | d, beta |
| Prop. 11.1 from Claims 1 and 2; Theorem 1 from Prop. 11.1 | 1241-1261 | VALID | eps\_\*, N\_0, number of cells: d, beta; T\_0: group, beta |
| (11.5)-(11.7) | 1264-1278 | VALID | exponents: d, beta; factors: group |
| Lemma 11.2 | 1283-1302 | VALID | Q\_1: d, beta; b\_Z: d; "T large": group |
| Lemma 11.3, (11.8)-(11.10) | 1304-1350 | VALID | exponents: d, beta; "T large": group |
| Prop. 12.1, (12.1)-(12.6) | 1354-1413 | VALID | Q\_2: d; Q\_3: d, beta; "rho small": group, beta, c, sigma |
| Lemma 12.2 | 1426-1440 | VALID | exponents: d; "T large": group |
| Lemma 12.3, (12.7) | 1442-1465 | VALID | exponents: d; "T large": group |
| Prop. 12.4 | 1467-1478 | VALID | c\_nat = C(d,beta) c |
| Section 12.4 (types) | 1480-1481 | VALID | uses only Lemma 9.5(a), (c) |

As a reader I found no error in Theorem 1, Corollary 1, Theorem 2, Claims 1 and 2 and the other statements of Sections 2-8 and 13-15.

## 2. Findings

**F1. Lemma 9.5: it is not shown that the exponent N is independent of the group.** Place: l. 343 (definition of B\_0), l. 1110, 1113, 1130 (Section 9.4), l. 1201 (Section 11.2). The repair is small, but the point touches the main claim.

- In items (d), (e), (f), (h) the compact set Xi in Lojasiewicz's inequality contains one or three points of the ball B\_0. By l. 343 the centre and the radius of B\_0 depend on the group. So "We use it for finitely many triples (Xi, f, g) for every d" (l. 1130) is not right, and the proof does not show that N depends only on d (l. 1113).
- The paper needs this. By l. 1201, N and C depend only on d and beta, and Q\_0 in (11.1) is chosen after them. For example, rho^{sigma/(4N)} has to be F'-small in Step 1 of Section 13 (l. 1529-1539); this is a condition b' \<\< sigma that involves N. Line 1695 says itself that eps depends on the exponents in Lojasiewicz's inequality. If N depended on the group, so would eps.
- The text also contradicts itself: l. 1110 lets constants depend on the radius of B\_0 (they may also depend on its centre), l. 1201 does not.
- **Repair (complete).** Add in l. 343 after the definition of B\_0: *"Every similarity of R^d extends to an isometry of H^{d+1} that fixes infinity. So, after a further conjugation, we may and do assume that B\_0 is the closed unit ball."* The poles of R(s) and the numbers alpha\_j do not change, lambda\_gamma \<= C remains true, and all triples depend only on d. Lines 239, 1110, 1113, 1130 have to be adapted. Nothing else changes. The public note has this normalisation; the sentence was lost in the paper (see Section 7 of this report).
- The same repair inside Section 9: S(x) = (x-x\_0)/R\_0 has the lift S\~ v(x) = R\_0 v(Sx) in O(B) with |S\~|, |S\~^{-1}| \<= C(B\_0). It carries the data of (d), (e), (f), (h) over to the unit ball and changes eps and nu only by factors C(B\_0). So N and the exponent of nu are those of the unit ball; only a factor depends on the group, and "T large" absorbs it.
- The other place with a compactness argument is (A4) in Section 7 of the paper. Its data depend only on d, so it does not have this problem. The exponent in Prop. 6.1 is explicit.

The other findings concern the wording. None affects a proof.

**F2 (l. 1302).** "The sphere that belongs to Z is heavy: it carries mass >= rho^{Q\_1 varpi}" says more than is proved: only a neighbourhood carries this mass. Corrected: "the points x in Lambda with dist(v(x),Z) \<= rho^{b\_Z} have mass >= rho^{Q\_1 varpi}". The sentence is not used.

**F3 (l. 1297).** "eps° = rho^{8b\_1}, where 8b\_1 = ..." introduces a number b\_1 that is not used again and looks like b\_1' of (11.1). Corrected: "eps° = rho^{c(d)b\_0}, c(d) = (4(d+2))^{-(d+2)}/8".

**F4 (l. 1168, used in l. 1217).** The nodes in Section 10 depend on choices. The text should say that they are made once, before the maps T\_V and b\_V are given. Otherwise C(h) in Section 11.3 is not a well-defined function on W\_{s\_1}, and "is a linking pair" is not a function of the path.

**F5 (l. 1185).** One subspace may belong to several nodes. The proof is right in this case, but this should be said: if one of these nodes is not exceptional, the inequality with eps° holds on the subspace; so the sets in (b) and (c) lie in the union of the sets A' of the exceptional nodes.

**F6 (l. 1367).** "The second statement is the first one for the set of the inverse maps": these maps need not form a subset of W\_s, because S need not be closed under inversion. The argument is right, since the proof uses of H only that lambda has the size r^s, that p and q are in B\_0, and (4.3) for p and for q. Half a sentence should say so.

**F7 (l. 248, table of notation).** L is not the "length of a block of steps". A block of F\_1 has the length m s\_1, and L = 10 m s\_1 bounds the distance j'-j in a linking pair.

In the version that I read two places were left open for later additions (l. 225 and l. 1706-1707).

*General questions.* No constant is used before it is chosen. Sentences that say more than is proved: those in F1 and F2. I found no superfluous passage.

## 3. Six groups of questions, (a) to (f)

**(a) Section 9.** All right.
- (9.1): with the Gram matrix G and u = Gw/|Gw| we have B(w,u) = |Gw| >= 1 for |w| = 1; moreover |alpha| \<= 2/n(B), |u'| \<= 3/n(B), and so -B(w,w) >= n(B)^2/18.
- Lemma 9.1(a): so(1,l-1) is simple for l >= 4, B is absolutely irreducible, and the dimensions l(l-1)/2 > l > 1 differ. (b)-(d) recomputed from (2.6). (9.3)-(9.5) recomputed, and also checked exactly in rational arithmetic. Lemma 9.3 is right.
- Lemma 9.4: (9.6) is right, and each of the inequalities 4p+4-d >= p+3 and 3p+3-d >= 2 says exactly d \<= 3p+1. The word "exactly" in l. 1103 is right also in the strong sense. Let d >= 3p+2, B(f\_0,f\_0) = 1, and let P\_0, P\_1, P\_2 be mutually orthogonal negative definite spaces of dimension p+1, orthogonal to f\_0. Then (a) fails for B = B\_1 = R f\_0 + P\_1, E = P\_0, E\_1 = P\_2. (b) fails for B = P\_0 + R(f\_0 + f/2) with f in P\_2, B(f,f) = -1, B\_1 = R f\_0 + P\_1, E\_1 = P\_2. (c) fails for B = R f\_0 + P\_0, B\_1 = R f\_0 + P\_1, E\_2 = P\_2.

**(b) Lemma 9.5.** The proof of Lojasiewicz's inequality in l. 1130 is right. In every item Xi is compact, everything is semialgebraic, f and g are continuous, and f = 0 implies g = 0:

| item | variables | f | g | reason |
|---|---|---|---|---|
| (a) | B, V | iota(B,V) | n(B) dist(V, Inv B) | definition |
| (b) | B, B\_1, V | iota(B,V) + iota(B\_1,V) + max dist(X,V), X in L^2 B | n(B) n(B\_1) max dist(X,V), X in L^2 B\_1 | Lemma 9.3, last claim |
| (c) | (B,V) in Xi\_tau, (B\_1,V\_1) in Xi\_tau1 | dist(V,V\_1) | n(B) n(B\_1) | Lemma 9.3 |
| (d) | (B,V) in Xi\_tau, y in B\_0, v | max dist(om,V), om in v | n(B), or n(B) max dist(v(y)^w, v), w in E | Lemma 9.1(b) |
| (e) | as in (d) | as in (d) | n(B) (max dist(om, L^2 B) + dist(v(y),B)) | Lemma 9.1(c) |
| (f) | (B,V) in Xi\_tau, x in B\_0 (and U) | dist(v(x),B) (+ max of the norm of P L\_x om) | n(B) min\_U max of the norm of P L\_x om, or n(B) | Lemma 9.1(d) |
| (g) | B, B\_1, E, E\_1, E\_2 | maxima of kappa and of the form B | n(B) n(B\_1), in the third claim times the maximum on B x E\_1 | Lemma 9.4 |
| (h) | B, E\_2, three points of B\_0 | sum of the small quantities | product of the distances | dimension count |

- The sets Xi\_tau are treated correctly. The part n(B) > 0 of the closure is Xi\_tau^0, because O(B) acts transitively with continuous local sections and, for a fixed B, the invariant spaces of a given type form a compact set. The factor n(B) makes g continuous on the closure.
- The exponent depends only on d in (a), (b), (c), (g). In (d), (e), (f), (h) this needs F1.
- **The new item (b) is right.** It even holds with exponent one, see 4.2.

**(c) Lemma 10.1.** V(g) exists for every g: the sets A\_i are disjoint and have measure >= theta\_{l-1}, so the choice of hyperplanes stops, and V(g) = V on the rest. (b) and (c) are right, (c) also in the bilinear version: |b(w\_k,w\_k')| \<= eps\_\* + 2 eps\_l, and two factors 4 eps\_l^{-1/(4D\_0)} give C eps\_l^{1-1/(2D\_0)} \<= eps°. The masses add up: (C\_0/theta\_l) theta\_l^3 = C\_0 theta\_l^2. A check by hand of (c), for b = om\_1 om\~\_2 - om\_2 om\~\_1: if |b| \<= eps\_\* for all pairs, then all vectors are within eps\_\*^{1/2} of one hyperplane on which b = 0, as (c) predicts.

**(d) Section 11.**
- The order (11.1) has no circle. N, C, Q\_1, ..., Q\_4 are fixed before Q\_0; then the numbers are chosen from right to left; then k, eps\_5, eps\_6 (from d, kappa, varpi); then c\_\*, N\_0, K; then T.
- Ranges of length \<= 2L are compatible with every splitting, since the sets in the definition have distances >= 6K'.
- Prop. 11.1: j\_1 >= j\_0 + 3L > j\_0' + s\_1; v\_1 + L \<= v\_2 means 6L \<= 2K; N\_0/2 \<= N\_0 - 2L \<= u\_2; v\_i \<= 4N\_0. Both pairs lie in the third window. The condition u >= N\_0/2 is needed for N\_0/4 \<= j and in the mirror image in Section 14 (l. 1635), and it is satisfied.
- Lemma 11.2: the masses with the exponents 30, 11, 12(p+1), 13(p+2) times varpi fit together; Case II contains the negation of Case I; Q\_1 >= max(200\*3^{d+2}, 41p/beta) is enough for this lemma; the case p = d is allowed.
- (11.9) and (11.10) recomputed with all factors. The error O(lambda) is harmless, since lambda \<= C r^{v-u} is much smaller than rho^{1/2}.
- Lemma 11.3: the exponents are 1/2 - 4b\_0 in (a) and 1/2 - 2b\_0 - 3/100 in (b), also in the mirror statement; both are > 1/4. (c) is right.

**(e) Section 12.**
- Step 0: the excluded sets have mass C rho^{2c}, much less than rho^c. Q\_3 >= 2(p+8)/beta gives r^s \<= theta^{p+8}.
- Step 1 is right. The eigenvector is isotropic because z > 1, and it is a multiple of some v(P) because its last coordinate is not 0.
- Step 2: the spectrum lies on the circles of radius t^{-1}, 1, t. For t \<= 1/2 the circle of radius t^{1/2} has distance >= 0.29 t^{1/2} from them, and the circle of radius t^{-1/2} has distance >= 0.41. The two norms on L^2 V differ at most by factors C theta^{-4}. So R\_0 = C theta^{-8} t^{-1/2} \<= C r^{-2s}. (12.5) is right, and (12.6) is r^{-s} r^{-4s} r^{-2s} = r^{-7s}. No N-th root occurs, and B is chosen before X, X', eps.
- Lemma 12.2: both orders of the levels in (R1), and the widths and masses in (R2) and in its mirror image recomputed: 4b^{(2a+1)} - 2 sigma >= b^{(2a+2)} and 2c^{(a+1)} - 3^D c^{(a)} >= c^{(a+1)}.
- Persistent steps: at most 2D-2 \< m strict changes of dimension. Lemma 12.3: at most rho^{-3c\_#} classes.
- Prop. 12.4: (12.7) holds for all h\_1 in H\_t with the same four spaces. V\_t depends only on g and on the position in the block, N\_t^+ only on g'; V\_t^+ and N\_t are fixed in the definition of H\_t.

**(f) Which constants depend on the group?** After F1 only the factors C and c, the number c\_Gamma, and what "T large" and "rho small" mean. No exponent depends on it, nor do k, N\_0 and the number of cells. So eps(d,alpha\_\*) = min(eps\_\*, 1/N\_0)/20 is independent of the group.

**Uses in Sections 13-15.** At every use of 9.5(a)-(h), 10.1(b), (c), 11.3(b), (c) and 12.2-12.4 I compared the situation with the hypotheses (dimensions, n(B) >= nu, the order c \<\< sigma \<\< b, which variable is free in Lemma 10.1). They are satisfied, also for the auxiliary families and for the stronger form of Claim 2 in Section 15, which uses 9.5(b), the third and fourth statement of 9.5(g), and 12.4(iii).

## 4. Two second derivations

**4.1. Prop. 12.1, Steps 1 and 2, without the eigenvalue equation and without the compression A\_X.**

*Fixed points.* For a Moebius map gamma, |gamma(x) - p\_gamma| = lambda\_gamma/|x - q\_gamma| and |gamma'(x)| = lambda\_gamma/|x - q\_gamma|^2. Let h = h\_k, h' = h\_k', g = h h'^{-1}, and let D be the closed ball with centre p\_h and radius theta/2. Since |p\_h - p\_h'| >= theta, D has distance >= theta/2 from p\_h', the pole of h'^{-1}; so h'^{-1} maps D into a ball of radius C r^s/theta about q\_h'. This ball has distance >= theta/2 from q\_h, because |q\_h - q\_h'| >= theta and r^s is much smaller than theta^2. So h maps it into the ball of radius C r^s/theta about p\_h, a part of D. Hence g is a contraction of D with |g'| \<= C r^{2s} theta^{-4}, and it has a fixed point P with |P - p\_h| \<= C r^s/theta and t := |g'(P)| \<= C r^{2s} theta^{-4}. From g\~ v(P) = t^{-1} v(P) we get t^{-1} \<= |g\~| \<= C r^{-2s}. The same argument for g^{-1} gives a fixed point Q with |Q - p\_h'| \<= C r^s/theta, and g\~ v(Q) = t v(Q), because B(v(P),v(Q)) = |P-Q|^2 is invariant and not 0. This is (12.3), with theta^{-1} in place of theta^{-6}.

*Projections.* Let eps\_1 = C r^{-2s} eps be the bound for dist(A om, X), om a unit vector in X, A = Ad(g), and let R\_0 be the bound of the resolvent of A on the two circles, as in the text. If eps\_1 R\_0 > 1/2, (12.5) is trivial. Otherwise let P\_X be the orthogonal projection to X and A' = A - (1-P\_X) A P\_X. Then A'X is contained in X, |A'-A| \<= eps\_1, and |(z-A')^{-1}| \<= 2R\_0 on both circles. Let Pi'(r\_0) be the spectral projection of A' for the circle of radius r\_0. The resolvent identity gives |Pi'(r\_0) - Pi(r\_0)| \<= 2 r\_0 R\_0^2 eps\_1. As z - A' is invertible and maps the complexification of X into itself, its inverse does so, too; so Pi'(r\_0) X is contained in X. This is (12.5). With ad(v(P)^v(Q)) = |P-Q|^2 (1 - Pi(t^{1/2}) - Pi(t^{-1/2})) we get (12.6), even with C theta^{-16} r^{-5s} eps.

**4.2. Lemma 9.5(b) with exponent one, without Lojasiewicz's inequality.** Let B, B\_1 be Lorentzian of dimension >= 3, n(B), n(B\_1) >= nu, iota(B,V), iota(B\_1,V) \<= eps \<= 1, and L^2 B in V up to eps. *Then L^2 B\_1 is in V up to C nu^{-C} eps, C = C(d).* Let iota\_X be the maximum of dist([X,om],V) over unit vectors om in V, as in Step 2 of Prop. 12.1; (12.4) holds for it. "Small" means \<= C nu^{-C} eps.

1. *Frames.* Let om\_0 in B, |om\_0| = 1, B(om\_0,om\_0) = n(B), f\_0 = n(B)^{-1/2} om\_0, and let f\_1, ..., f\_q be an orthonormal basis for -B of the orthogonal complement of om\_0 in B. By (9.1) for the line R om\_0, |f\_i| \<= C/nu. For u in the unit sphere S^{q-1} the vector b\_u = f\_0 + sum u\_i f\_i is isotropic. Every unit vector of B is a combination of a bounded number of vectors b\_u with coefficients \<= C/nu.
2. *General position.* Let c be an isotropic unit vector, l\_0 = B(c,f\_0); after a change of sign l\_0 > 0. From c = l\_0 f\_0 + c', -B(c',c') = l\_0^2 and (9.1) we get |c'| \<= C l\_0/nu, so l\_0 >= c(d) nu. And B(c,b\_u) = l\_0 (1 + \<v,u>) with |v| \<= 1 by Bessel's inequality. So B(c,b\_u) >= c(d) nu outside a small cap of the sphere. As q >= 2, for at most three given vectors c there is one u that works for all of them.
3. *Products of B and B\_1.* Let a in B and c in B\_1 be isotropic unit vectors. By 2, first for B\_1 and then for B, there are isotropic unit vectors e in B\_1 and b in B such that |B(c,e)|, |B(a,b)|, |B(c,b)|, |B(e,b)| >= c(d) nu^C. Lemma 9.2 needs only that a, b, c, e are isotropic and that these four numbers are not 0. So a^c is obtained from a^b in L^2 B and c^e in L^2 B\_1 by a bounded number of brackets and linear combinations with coefficients \<= C nu^{-C}; by (12.4) iota\_{a^c} is small. Now [a^c, a^b] = B(a,c) a^b - B(a,b) a^c. As a^b is in V up to eps and iota\_{a^c} is small, the left side is in V up to a small error, and so is a^c. By 1, for all unit vectors b in B, c in B\_1: *b^c is in V up to a small error, and iota\_{b^c} is small.* (Only for products: if B and B\_1 almost intersect, a unit vector of the space B^B\_1 can need large coefficients.)
4. *L^2 B\_1.* For b, b' in B and c, e in B\_1, [b^c, b'^e] = B(c,b') b^e - B(b,b') c^e + B(c,e) b'^b - B(b,e) b'^c. Take unit vectors b, b' proportional to b\_u and b\_{-u}, so |B(b,b')| >= c(d) nu^2, and any unit vectors c, e. By 3 the left side and all terms on the right except c^e are in V up to small errors. So c^e is, too. This is the claim.

For eps = 0 this is another proof of the last claim of Lemma 9.3. The paper may keep its shorter proof. This one shows that item (b), and so its use in Claim 2, is independent of F1.

## 5. Tests (tests are not proofs)

- `section9_tests`: (9.3)-(9.5) in exact rational arithmetic for d = 1, 2, 3, 5, 200 random configurations each: true. Random subspaces for d = 2, 3, 5: (9.1), where the minimum of -B(w,w)/(n(B)^2|w|^2) over 20000 partly nearly degenerate spaces is >= 1.0; Lemma 9.1(b)-(d) and the invariance of (9.2); the dimensions of the algebras generated in Lemmas 9.2 and 9.3, also for four points on a circle; (9.6), with equality in most cases. No violation.
- `section12_tests`, 160 digits: (12.3) for lambda = 1e-14 and 1e-18, theta from 1 to 0.01, d = 2, 3, 5: the quotients of the two sides stay below 4. (12.5) for d = 2, 3: the left side is at most 0.061 times the right side. (12.2) in a model (maps that preserve a round p-sphere, slightly perturbed spaces): B is the space of this sphere, and iota(B,X)/eps is far below r^{-7s}. The model is special, so this is a weak test.
- `second_derivation_95b`, `second_derivation_95b_steps`: the two commutator formulas in 4.2 exactly; dist(L^2 B\_1,V)/eps \<= 0.28 for perturbed spaces; steps 1 and 2 numerically; the warning in step 3 (coefficients up to 1/angle).
- From my earlier audit of the note, for Lemma 9.4 with p = 2: the minima of the three forms are positive for d = 7 and at most 1e-10 for d = 8. The counterexamples in (a) above were checked exactly for p = 2 and 3.
- My own mistakes on the way, all corrected: a floating point comparison in the exact test; a model for (12.2) in which the hypothesis of Step 0 failed; in 4.2, step 3, a first version for all unit vectors of B^B\_1, which is false.

## 6. Readability

An expert can read Sections 9-12 from beginning to end. The order is good, and the remarks on why something is defined in this way (ranges, C(h) instead of h, levels) help. The largest burden is the number of letters with several meanings: a (type, level, length, fixed parts), b (widths, vectors, blocks), c (masses, vectors, constants), m (words, 2D, measure), rho (scale, radius of a circle). I would not change this now.

## 7. Comparison with the public note and its audits

I made this comparison last, when the verdict and all findings were written down. (From an earlier audit I knew Sections 5-7 of `NOTE-GAP-ABOVE-OBSTRUCTION.md`, which are Sections 13-15 here.)

- *It confirms F1 and shows where it comes from.* Section 1.2 of the note says: "After a similarity the ball B\_0 of [D3, 1.2] is the closed unit ball; all points below are in B\_0." In the paper this has become "a fixed closed ball B\_0" (l. 1110). So the repair of F1 restores what the note had.
- I compared Sections 1-4 of the note with Sections 9-12 statement by statement. I found no other hypothesis or normalisation that was lost.
- The paper takes into account the findings of the four audits that change a proof or a statement in this part: the bound for Ad(h) has a proof (Lemma 2.3), (4.5) is stated for subspaces of V, too, the points x^j are in B\_0, the neighbourhoods on the right side are treated (l. 1299), r^s \<= theta^{p+8}, the numbers Q in exponents are fixed before Q\_0, and (12.2) holds for every eps.
- The sentence in F2 is in the note, too (end of 3.6).
- Audits 1 and 2 of the note have derivations of its Lemma 1.5(b) and Prop. 4.3 without Lojasiewicz's inequality; Steps 1 and 2 of the proof of Prop. 12.1 are close to audit 2. I had written 4.1 and 4.2 before I saw these audits.

I did not open the reports of the other auditors of this paper.

## 8. Limits

- Sections 1-8 and 13-16: read once, not derived again, apart from the interface (11.5), (11.6) and the uses named in Section 3. I opened none of the quoted papers; my part quotes no external theorem.
- No numerical test of Lemma 10.1 and of the lemmas on lists (12.2, 12.3); they were only derived.

The programs `section9_tests`, `section12_tests`, `second_derivation_95b`, `second_derivation_95b_steps` and their outputs are in `checks/paper-gap-above-obstruction-3`.
