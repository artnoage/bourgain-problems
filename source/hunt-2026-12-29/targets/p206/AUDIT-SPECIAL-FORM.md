*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. It read the first version of `NOTE-SPECIAL-FORM.md` (sha256 e6dd2d82dd79f2f987343bfecee841da515e211f7c982a97e87525186082ce68); its findings are carried out in the public version. "v1" is the first version of `NOTE-SIGN-PARTNERS.md`. The original of this report has the sha256 816a06d526cca0ff3538920cb5c043e24d598edbeac0600db80f5f1712f159c1; internal file names were removed.*

# Audit of the note on the special form g = conj(f) (Theorem S)

Object: the first version of the note, 7265 bytes, sha256 e6dd2d82dd79f2f987343bfecee841da515e211f7c982a97e87525186082ce68 (hash checked).
Main text: first version of the note on sign partners, sha256 c21b3fa0…e34f (hash checked), called v1 below. Date: 30 December 2026. Referee: an AI agent.
I have not looked at the reports of the author's own readers.

## 1. Result

**The proof of Theorem S is correct and complete, given the solution of (RR) that v1 constructs in Sections 2–7.** I did not audit that construction (other referees do). I found no gap, and no finding touches Proposition S1 or Theorem S.

One sentence with mathematical content is false. Remark 3 says that an odd ϑ "would follow from a symmetric version of (RR), with q odd and h even". For odd d, so in particular for d = ±1, the four-sheet construction cannot give this. The remark concerns an open question, and nothing depends on it. The other corrections are small.

| Item | Verdict |
|---|---|
| Proposition S1 | VALID |
| Theorem S | VALID (conditional on the solution of (RR) from v1) |
| Remark 1 | VALID |
| Remark 2 | VALID (for the f constructed in the proof) |
| Remark 3 | INVALID (second sentence, for odd d); the rest is correct; corrected text below |
| R1 | VALID WITH MINOR FIXES |
| R2 | VALID |
| R3 | VALID WITH MINOR FIXES |
| **The part as a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings

### Finding 1. Remark 3, second sentence. False for odd d, imprecise for even d. Minor, because nothing depends on it.

**Odd d.** Every f from Proposition S1 has uhat(n) = 0 for n ≡ 2 mod 4 and vhat(n) = 0 for odd n. Together with the symmetry of an odd ϑ this forces an even winding number; the proof is in the corrected text. Two symmetries have to be considered, because −i·f exchanges Re f and Im f up to a sign and keeps the spectra disjoint.

**Even d.** The idea works, but not with (RR) as it stands. (RR) has no solution with q odd and h even, and none with q even and h odd, about any centre; so another kink is needed. Proof: let R be a reflection of T.
* Case q∘R = −q, h∘R = h. Then q(Rc_1) = −1, so by (3) and (2) Rc_1 ∈ (c_1,c_2) and b(Rc_1) = π. As h = 0 on [c_0,c_1], h = 0 on the reflected arc, which starts at Rc_1 and runs to the right. As long as this arc is in [c_1,c_2], b = π on it. If it reaches c_2, then b(c_2) = π, a contradiction. If not, q = −1 on it, so q = 1 on [c_0,c_1], against q(c_0) = 0.
* Case q∘R = q, h∘R = −h. We have h ≥ 0 on C. Let t_1 be the last zero of b in [c_1,c_2]. Just after t_1, h > 0, so the reflected points are outside C. But q(Rt_1) = 1, so Rt_1 ∈ C. So Rt_1 is an end point of C, where q = 0, a contradiction.

**Corrected text.**

> 3. Not settled: whether ϑ can be chosen odd (up to a translation of x), that is, Re f even and Im f odd. The functions constructed here are not of this kind if d ≠ 0, because of the following fact.
>
> *Let f = u+iv be continuous and unimodular, uhat(n) = 0 for n ≡ 2 mod 4 and vhat(n) = 0 for odd n. If f(−x) = conj f(x) for all x, or f(−x) = −conj f(x) for all x, then wind(f) is even.*
>
> Proof. Let f = e^{iϑ}, D = wind(f). ϑ(x)+ϑ(−x) is constant and ϑ(½) = ϑ(−½)+2πD, so ϑ(½) = ϑ(0)+πD and f(½) = (−1)^D f(0). We show f(½) = f(0). v has period ½, so v(½) = v(0). In the second case u is odd, so u(0) = u(½) = 0. In the first case v is odd, so v(0) = v(½) = 0, and v(¼) = v(−¼) = −v(¼), so v(¼) = 0 and u(¼) = ±1. The function u(x)+u(x+½) has only frequencies in 4Z, so it has period ¼, and since u is even, u(0)+u(½) = u(¼)+u(¾) = 2u(¼) = ±2; so u(0) = u(½). ∎
>
> The function of Proposition S1 and all its translates have this pattern and winding number −1. So for odd d the four sheets of Proposition S1 cannot give an odd ϑ, whatever symmetry q and h have.
>
> For even d an odd ϑ would follow from a solution of a symmetric version of (RR) with another kink, for example: (1); q even, h odd; q = cos b, h = ½ sin b on [−κ,κ] with a continuous odd b, b(κ) = π/2; qh = 0, |q| ≤ 1, |h| ≤ ½ elsewhere; q = h = 0 near ½. (Take the four sheets of S1 on [0,½], with ψ from 0 to π/2 on the half of the free interval, and u_l(y) = −u_{−l−1}(1−y), v_l(y) = v_{−l−1}(1−y) on [½,1]. This gives f(−x) = −conj f(x) and wind(f) = −2, so −i·f(−(d/2)x) has an odd ϑ and winding number d.) The iteration was not carried out with such a symmetry.

I did not examine whether another number of sheets helps for odd d. The question itself stays open.

### Finding 2. R1. Minor.

The theorem is quoted correctly: Tao–Zou, arXiv:2612.23661v1 (15 Dec 2026), Theorem 1.2(i), says for 0 < β ≤ α ≤ 1 that the implication holds for all f ∈ C^{0,α}, g ∈ C^{0,β} if and only if 2α+β > 1. Two corrections:
* The last sentence needs **d ≠ 0**, since the proof takes f = 1 for d = 0. Write: "For g = conj(f) with d ≠ 0 this means: f is in no class C^{0,α} with α > 1/3."
* "(For α = β this is due to Kahane, as quoted there.)" The attribution is right, but [TZ] is not the place for it. The Introduction of [TZ] credits Kahane with the *formula* deg f = lim Im A_f(t)/t for Hölder exponents > 1/3 (A_f is the autocorrelation), from which the implication follows at once. The implication itself is stated as Kahane's result in H. Brezis, "New questions related to the topological degree" (2006), Corollary 3. Write: "(For α = β > 1/3 this is due to Kahane; see Brezis, New questions related to the topological degree (2006), Corollary 3.)"

I also checked the conclusion directly. Disjoint spectra give |fhat(n)| = |fhat(−n)|, so ∫ sin(ϑ(x+t)−ϑ(x)) dx = Σ|fhat(n)|² sin(2πnt) = 0 for all t. Since ∫(ϑ(x+t)−ϑ(x)) dx = 2πdt, we get

|2πdt| ≤ (1/6)∫|ϑ(x+t)−ϑ(x)|³ dx = O(|t|^{3α}), (*)

so d = 0 if α > 1/3.

### Finding 3. R3. Wording.

"The proof gives no modulus of continuity, for two reasons" should be "The proof gives no **explicit** modulus of continuity". Only reason (1) is about this; reason (2) concerns Hölder classes. Both agree with v1: Lemma 2.3 is proved by contradiction and compactness; N = (N_1,…,N_1^m) in 5.8; the changes are bounded as in 5.3(b). The growth of the number of fast variables, only asserted in R3, follows from 5.6(2): b^ν ∈ T² for ν ∈ {1,2} ∪ (K∖{0}), so m''_{i+1} ≥ 2^{m''_i+1}+2. R3 is a comment on the method, not a theorem, and it correctly leaves the Hölder question open.

### Finding 4. Remark 2. Clarification.

The statement holds for the function f constructed in the proof, not for every f as in Theorem S. Begin with: "For the function f constructed above, d ≠ 0: …".

### Finding 5. Cosmetic.

* Step 1 does not mention c_0. The same formula is used on both sides, with value (0,δ_l), so nothing is missing.
* u, v are both the end points of I and the functions; f_1 is both the sheet l = 1 and the function of Proposition S1. Rename one of each.
* "b runs from 0 to π/2" means the end values; (RR) allows b to go beyond π/2 in between. This is harmless.
* Remark 1, last sentence, is clearer as: "The case of odd a−b is covered by the Main Theorem of v1, not by Theorem S."

*Optional simplification, not a defect:* hypothesis (4) and the ψ-path are not needed in S1. If T is cut at c_2, all four sheets have the value (1,0) at both ends, and (S.2) is trivial.

## 3. Line-by-line check

**Hypotheses, and (3').** S1 uses only: q, h real and continuous, (1), (2), qh = 0 and |q| ≤ 1 off C, (3'), (4). Nothing else about the construction is used; the strict inequality |q| < 1 is not needed. The constructed solution satisfies (3'):
* t ∉ F_0: Section 7, paragraph (3), shows |h(t)| ≤ (C_3+2)α_1 ≤ ½. C_3 depends only on the absolute constants C_2 and R_0, and p is fixed after them and before the iteration, so the choice is not circular.
* t ∈ F_0∖C = [−ι,−ι/4) ∪ (ι/2,ι]: h = H_K. By 5.1, H_K = 0 outside [c_1,3ι/4] and 0 ≤ H_K ≤ ½ on [c_3,3ι/4].

**Step 1.** The cross is the union of three closed sets that meet only at (0,0), where the formulas agree. The coefficients in (S.1) are:

| Piece | a_1 | a_2 | b_2 |
|---|---|---|---|
| q = 0 | 0 | 0 | sqrt(1−k²) |
| k = 0, q ≥ 0 | 0 | 2 sqrt(q(1−q)) | 1−q |
| k = 0, q ≤ 0 | 2 sqrt(\|q\|(1−\|q\|)) | 0 | 1−\|q\| |
| [c_1,c_3] | 0 | 0 | 0 |
| [0,v] | 0 | 0 | 1 |
| [u+1,1] | sin ψ | sin ψ | cos ψ |

They are real, and continuous because a_1 = (u_0−u_2)/2, a_2 = (u_1−u_3)/2, b_2 = (v_0−v_1+v_2−v_3)/4. u_l²+v_l² = 1 holds on every piece. Values (u_l,v_l) at the junctions: c_0: (0,δ_l); c_1: (0,1); c_2 and c_3: (1,0); v and u+1: (0,δ_l); y = 0: (0,δ_l); y = 1: (0,−δ_l) = (0,δ_{l+1}). So all pieces fit, and (S.2) holds for all l ∈ Z/4.

**Step 2.** By (S.2), u and v are well defined and continuous on T. Over Z/4 the constant sequence has frequency 0, γ and σ have frequencies ±1, δ has frequency 2. So uhat(n) = 0 for n ≡ 2 mod 4, vhat(n) = 0 for odd n, uhat(4j) = khat(j) = 2hhat(j) and vhat(4j) = qhat(j). With (1) for every j, j = 0 included, uhat(n)vhat(n) = 0 for every n.
Second derivation: v(x+½) = v(x), so vhat(n) = 0 for odd n; u(x)+u(x+½) = 2k(4x), so uhat(n) = 0 for n ≡ 2 mod 4 and uhat(4j) = khat(j); v(x)+v(x+¼) = 2q(4x), so vhat(4j) = qhat(j).

**Step 3.** All product formulas are correct. The increment of the argument of f along T is the sum of the increments of the arguments of the f_l along [0,1], which is the increment for Π = f_0f_1f_2f_3. Π = 1 off [c_1,c_2] and Π = e^{−4ib} on it. The increment is −4·π/2 = −2π, so wind(f) = −1.

**Second derivation of Step 3, the most critical step.** Off [c_1,c_2] and I, f_l = F_l(q,k) with F_l continuous on the cross. The cross is contractible, so F_l has a continuous argument there, and increments depend only on the end values of (q,k), however rough q and h are. From (0,0) to (1,0): even sheets are constant i; sheet 1 goes from −i through 1 to i; sheet 3 from −i through −1 to i. From (0,1) to (0,0): even sheets go from 1 to i, odd sheets from 1 to −i. On [0,v] the f_l are constant. Increments of arg f_l:

| l | v → c_0 | c_0 → c_1 | c_1 → c_2 | c_2 → c_3 | c_3 → u+1 | u+1 → 1 | sum |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | −π/2 | 0 | +π/2 | −π | −π |
| 1 | 0 | +π | −π/2 | 0 | −π/2 | +π | +π |
| 2 | 0 | 0 | −π/2 | 0 | +π/2 | +π | +π |
| 3 | 0 | −π | −π/2 | 0 | −π/2 | −π | −3π |

The total is −2π, so wind(f) = −1. If all u_l, v_l have bounded variation, there is a third check: 2π·wind(f) = Σ_l∫(u_l dv_l − v_l du_l) = 4∫(k dq − q dk) = −4·π/2.

**Proof of Theorem S.** For d ≠ 0, f(x) = f_1(−dx) has at n the coefficient of f_1 at −n/d if d | n, and 0 otherwise, and wind(f) = (−d)(−1) = d. For d = 0, Re f and Im f have the spectra {0} and ∅. The last equation is linearity: u, v are real, so conj f = u−iv and (conj f)^(n) = uhat(n)−i·vhat(n). Correct.

**Remark 1.** (e(jx)f, e(jx)conj f) has winding numbers (j+d, j−d), which gives all pairs with even difference. Correct. **Remark 2.** The minus sign on 2d+4dZ and the plus sign on odd multiples of d follow from Step 2. Correct.

**R2.** Complete. If f is continuous and of bounded variation, so is ϑ, and ∫(u dv − v du) = 2πd; also ∫(u dv + v du) = 0. The coefficients of the measure dv are 2πin·vhat(n), and the Fejér means of u converge uniformly, so ∫u dv is the stated limit, in which every term is 0. Second proof, from (*): |2πdt| ≤ (1/6)·sup_x|ϑ(x+t)−ϑ(x)|²·|t|·Var(ϑ) = o(|t|), so d = 0.

## 4. Attempts to break the statements, and numerical tests

Numerical results are evidence, not proof. No test contradicts the text, except for the sentence in Finding 1.

* **Exact symbolic check** of all pieces: u_l²+v_l² = 1, Fourier pattern over Z/4, Π, junction values, (S.2). All correct.
* **Explicit pair (q,h) with (2)–(4) and (3').** f with 30 digits; Fourier integrals over [0,1] with 20 digits, computed without using the four-sheet structure. ||f|²−1| ≤ 3.0e−31; winding number −1; sheet increments −π, π, π, −3π. For n = 0,…,12, 17, 18, −1, −2, −4: |uhat(n)vhat(n)| ≤ 1.94e−23 if 4 ∤ n; |uhat(4j)−khat(j)| ≤ 2.2e−22; |vhat(4j)−qhat(j)| ≤ 1.6e−22. For 4 | n the products are between 5.6e−3 and 1.1e−2, as expected, since this pair does not have disjoint spectra.
* **Six rough random pairs** (2^20 points on each sheet, many excursions into all arms of the cross, b up to 0.70π): ||f|−1| ≤ 3.3e−16; winding number −1 to 12 decimals; computed products 0 for all n with 4 ∤ n; coefficient errors ≤ 5.6e−17. For a smooth pair on grids with an odd number of points, where nothing cancels by symmetry, max |uhat(n)vhat(n)| over 1 ≤ n ≤ 40, 4 ∤ n, falls from 2.0e−5 (1001 points) to 2.0e−10 (4000037 points).
* **f(x) = f_1(−dx)** for d = −3, −2, −1, 1, 2, 5: winding number d; coefficient formula and signs of Remark 2 confirmed for |n| ≤ 60 (error ≤ 2.5e−8).
* **Finding 1:** two separately written programs for the symmetric kink of the corrected text give winding number −2 and an odd ϑ for −i·f. A mirrored double kink with q odd, h even also gives −2. **Cut at c_2** (optional simplification): sheet increments 0, 0, 0, −2π.
* **Known obstructions.** Theorem S is consistent with the formula of Kahane and Brezis (Hölder exponent > 1/3, W^{1/3,3}), with Korevaar's result for bounded variation, and with Eriksson's rigidity for periodic sign sequences: by v1 the signs of stage i have for large |n| the period 3^{e_i} → ∞, so the limit need not have a periodic sign sequence. For f as in Theorem S and every even summation process, σ_{−n} = σ_n with nσ_n bounded, Σ nσ_n|fhat(n)|² = 0, not d. This does not contradict Cieszyński's Proposition 4.1, where the process depends on f and is not even.

## 5. Novelty

I found no earlier source for Theorem S, and none for the weaker statement that a continuous f : T → S^1 with wind(f) ≠ 0 can satisfy |fhat(n)| = |fhat(−n)| for all n. This describes a search, not a proof of novelty.

Read at the relevant places:
* J. Bourgain, G. Kozma, arXiv:math/0612192v1 (7 Dec 2006), J. Eur. Math. Soc. 9 (2007) 637–658: asks for ghat = ±fhat; nothing about conj f.
* H. Tao, W. Zou, arXiv:2612.23661v1 (15 Dec 2026): pairs of degrees 1 and 0 with equal moduli; nothing about conj f or about ghat = ±fhat.
* L. Eriksson, AIRR record ARR-2026-661T1SYYZ48Q8VYP v1 (14 Dec 2026): arbitrary signs off a sparse set of frequencies; says that the question with signs at every frequency remains open.
* R. Frank, P. Ivanisvili, arXiv:2607.25862v1 (28 Jul 2026), and M. Cieszyński, arXiv:2607.23598v1 (26 Jul 2026): summation processes. The first uses |(conj f)^(n)| = |fhat(−n)| only to make a process odd.
* J.-P. Kahane, "Winding numbers and Fourier series", arXiv:1003.5748v1 (30 Mar 2010), and "Summation processes viewed from the Fourier properties of continuous unimodular functions on the circle", Banach Center Publ. 95 (2011) 75–87; J. Bourgain, J.-P. Kahane, arXiv:1003.5747v1 (30 Mar 2010); J. Korevaar, Selecta Math. 5 (1999) 107–122, Observation 2.2.
* H. Brezis, "New questions related to the topological degree" (2006), Section 3 with Open Problem 2 and Corollaries 2, 3 (author's page); "Some of my favorite open problems", Rend. Lincei 34 (2023) 307–335, Theorems 5.5, 5.6 and Open Problems 5.5–5.8.
* Pauli problem and phase retrieval, looked at for this question only, all on different questions: arXiv:1209.1225v2 (11 Feb 2013), 1501.03905v1 (16 Jan 2015), 2403.16255v3 (6 May 2024), 2410.12065v1 (15 Oct 2024), 2601.00403v1 (1 Jan 2026), 2604.25662v1 (28 Apr 2026), 2605.23079v1 (21 May 2026), 2612.01046v1 (1 Dec 2026).

Databases, up to 30 December 2026: arXiv (39 queries), zbMATH Open, Zenodo, Hexagon, AIRR, GitHub (partly rate-limited), web search. OpenAlex refused all queries (HTTP 429), and three of nine zbMATH queries returned an error.
Not read: J.-P. Kahane, "Winding numbers and summation processes", Complex Var. Elliptic Equ. 55 (2010) 911–922. I found no open copy and saw only the abstract.

## 6. Limits of this audit

* Sections 2–7 of v1 were not audited. I used from them only that (RR) is solved, the bound in Section 7(3) and the definition of the kink in 5.1; for R3 also the places named in Finding 3. If that construction fails, Theorem S has no proof, but Proposition S1 stands.

The programs `sym_check.*`, `num_test_hp.*`, `num_test_rough.*`, `num_test_side.*`, `num_test_side2.*` and `num_test_side3.*` with their outputs are in `checks/special-form-audit`.
