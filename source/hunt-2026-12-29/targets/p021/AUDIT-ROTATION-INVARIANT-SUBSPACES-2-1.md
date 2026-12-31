*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text; it had audited `NOTE-ROTATION-INVARIANT-SUBSPACES.md`, the first part of this text, and `NOTE-EQUIVALENT-FORM-W-STAR-PROJECTIONS.md` before (`AUDIT-THIRD-NOTE-5.md`). No human has checked it. The object is the audited version of `NOTE-ROTATION-INVARIANT-SUBSPACES-2.md`, Sections 1 to 4 and 7 (Theorems A, B and E), and the passage for the sheet of the problem. Its findings F1 and F2 are carried out in the published version, in other words, and F3 on the sheet of the problem; F4 asks for no change. The second derivation in Section 4 is not printed there; the note refers to it. The programs are in `checks/rotation-invariant-2-1/`. sha256 of the original report: 1d3422f7a07c9c62f6beae85f1deee34722c26d70c80ba7026a27ee0051692fc.*

# Audit 1 of `NOTE-ROTATION-INVARIANT-SUBSPACES-2.md`: Sections 1 to 4 and 7, and the text for the sheet of the problem

Auditor 1 of 2 (an AI agent). I have not seen any other report on this text.

**Object** (the audited versions):

* `NOTE-ROTATION-INVARIANT-SUBSPACES-2.md`, 58151 bytes, sha256 1041d2f6c37e1eff3f7d013c911f8ee7654ef15169518beb9a01b23fcb64340e
* the text for the sheet of the problem, 2660 bytes, sha256 b557779ff91647b08ca019b1f59c5fc4f6f0e89b8e7d716f184d16de42de619c
* a list of the places of the earlier notes that are used (only for the auditors, not published), 4200 bytes, sha256 1fa1597091a901d76dbfdaba8457bb1e4c3cdb320925d93b33da517cf80353c8
* for the quoted places: [I] e0391238…, [S] 588c91bc…, [R] 07842c5b…, and the audit report A 80fd6092…, which is `AUDIT-INVARIANT-COMPLEMENTED-SUBSPACES-A.md` in the folder of P031. The four files are identical with the files on the main branch of the collection.

[I], [S], [R] have the same meaning as in the note. "MPS" is the theorem of McGehee, Pigno and Smith.

## 1. Result

**I found no mathematical error in my part.** Every line of Sections 1 to 4 and 7 was derived at least twice, in separate passes. No statement and no proof has to be changed. The one fix that I ask for concerns the credits (finding F1, Section 9 of the note): the method of Steps 2 and 3 of Theorem A is in the literature for scalar measures, at places which are openly available, and the note says that it has not looked.

| Statement | Verdict |
|---|---|
| Lemma 1 (with (1.3) and the paragraph "Isomorphisms with H^∞") | VALID |
| Proposition 2 | VALID |
| Theorem A | VALID |
| Corollary 3 | VALID |
| Corollary 4 | VALID |
| Lemma 5 (with (4.1)) | VALID |
| Theorem B | VALID |
| Theorem E | VALID |
| Corollary 12 | VALID |
| Corollary 13 | VALID |
| Text for the sheet | VALID |
| **The part as a whole** | **VALID WITH MINOR FIXES** (only F1; the mathematics is valid as it stands) |

Sections 5, 6, 8 and 9 are not my part. I read them completely, re-derived Sections 5 and 6 as well, and saw no error (Section 6 below).

## 2. Findings

### F1. Section 9, first item: credits for the method of Theorem A. Minor, but it should be done before publication.

The note says about the w\*-limits χ of characters and the products χ|χ|^{2q}: "We know this from general knowledge; we have not looked up the literature". This is honest, but the places can be found, and they are close to the proof. I read them in the open scans on Numdam.

* B. Host, J.-F. Méla, F. Parreau, *Analyse harmonique des mesures*, Astérisque 135–136 (1986), <http://www.numdam.org/item/AST_1986__135-136__1_0/> (Zbl 0589.43001).
  * Chapter III, Lemma 2, p. 88, attributed there to Méla: if ‖χ‖\_∞ ≤ 1, |∫χdμ| ≥ 1 and |∫χ|χ|^{2k}dμ| ≤ ε for all k ≥ 1, then ‖μ‖ ≥ C|log ε| with an absolute constant C. This is a quantitative form of the end of the proof of (3.6).
  * Chapter III, Section 4, pp. 104–107: a proof of Kessler's theorem on semi-idempotent measures, i.e. with information on the coefficients on one side only. It uses limits φ of characters from the half-line Γ_+ and the products φ|φ|^{2k}, which are again such limits. This is the scalar model of (3.4) with n ≥ 0.
  * Chapter VII, Section 3, proof of Proposition 5, pp. 214–215: arithmetic progressions {γ_iγ_j^l : 0 ≤ l ≤ k} on which |μ̂| > ε, found with two limits of characters one after the other. There γ_j (the difference) is chosen before γ_i (the first term). The note needs the other order, because it needs n' < N.
* B. Host, F. Parreau, *Sur un problème de I. Glicksberg : les idéaux fermés de type fini de M(G)*, Ann. Inst. Fourier 28, no. 3 (1978), 143–164. Section 2.4, p. 147: the closure of the characters is a semigroup which is stable under conjugation and contains |χ|² = χχ̄. Proposition 5, p. 150, for measures with integer Fourier–Stieltjes coefficients: different elements of this closure have distance ≥ 1 in the norm, so the powers of |φ| become stationary. This is the model of the way in which (3.5) and (1.3) are combined in (3.6).

None of these places contains one of the Theorems A to E or a corollary: they treat scalar measures and no subspaces of H^∞.

*Corrected text for the first sentences of the item (the author should look at the places before he cites them):*

> * The use of w\*-limits χ of characters x^{−n_s} in the spaces L^∞(ρ), and of the products χ|χ|^{2q}, is a known method in the theory of the convolution algebra M(T) (generalised characters in the sense of Šreider). For scalar measures the steps of the proof of Theorem A have models in B. Host, J.-F. Méla and F. Parreau, *Analyse harmonique des mesures*, Astérisque 135–136 (1986): Chapter III, Lemma 2 (p. 88, due to Méla; a quantitative form of the end of the proof of (3.6)) and Section 4 (pp. 104–107; limits of characters with non-negative index in a proof of Kessler's theorem on semi-idempotent measures), and Chapter VII, proof of Proposition 5 (pp. 214–215; arithmetic progressions on which a Fourier–Stieltjes transform stays large, found with two such limits one after the other). See also B. Host and F. Parreau, Ann. Inst. Fourier 28, no. 3 (1978), 143–164, Section 2. What is added here is the passage to infinite matrices of measures (row-wise limits of idempotent matrices, and the estimate (3.5), which is uniform in the rows) and the order of the choices which gives n' < N. No theorem of this theory is used.

### F2. Introduction or Section 9: the analogue for L_1. Optional.

For complemented subspaces of L_1[0,1] the division into spaces with and without the Schur property is due to M. Popov, as quoted by A. Acuaviva, arXiv:2609.17283v1 (15 September 2026), p. 2. There the analogue of the first statement of Corollary 3 is false: a complemented subspace of L_1[0,1] without the Schur property need not be ≅ L_1[0,1] (Theorem B there). A reader who knows this can be surprised by Corollary 3. One sentence would help, for example:

> Corollary 3 is a statement on X, not on its predual: if X_\* does not have the Schur property, then X ≅ H^∞, but X_\* need not be ≅ L^1/H^1_0 [R, Proposition 2.6]. For complemented subspaces of L_1[0,1] the corresponding statement is false (A. Acuaviva, arXiv:2609.17283, Theorem B; the question is attributed there to M. Popov).

### F3. Text for the sheet, the optional sentence in "Idea": one name is missing. Optional.

The proof of Theorem C also uses de Finetti's theorem (Step 3). Corrected text: "(theorems of Ramsey, Ryll-Nardzewski, de Finetti, Aldous and Hoover)".

### F4. Section 3: letters with two meanings. Harmless, no change needed.

c is the constant in (i) and the lower bound for |ν̂_{i_0j_0}(n_s)|; t is a real variable in (3.3), (3.5) and an index in (3.7) and Step 3; δ is 1/16 in Theorem A and a lower bound for ‖x_s‖ in Corollary 3. No confusion is possible.

## 3. The main points

**(a) Lemma 1.** Correct.

* *Averaging.* (R_{−t}PR_t)\_\* = (R_t)\_\*P_\*(R_{−t})\_\* is strongly continuous in t, because (R_t)\_\* is an isometric and strongly continuous group on l^1(J;L^1/H^1_0). So Q is the adjoint of a Bochner integral, and w\*-continuous. X = ker(id−P) is w\*-closed, so Q maps into X, and Q = id on X.
* *E(n) for every n ≥ 0.* Yes. If R_th = e^{int}h for all t, then only the n-th coefficient of h is ≠ 0; this gives Q(z^nv) = z^nE(n)v also for n = 0. ‖z^nv‖ = ‖v‖ and ‖f̂(n)‖ ≤ ‖f‖ give ‖E(n)‖ ≤ ‖Q‖. v ↦ z^nv and f ↦ f̂(n) are w\*-continuous, so E(n) is a w\*-continuous operator in l^∞, hence a matrix with rows in l^1. Q² = Q on z^nv gives E(n)² = E(n).
* *Hahn–Banach.* For a polynomial f with finitely many coordinates (Qf)\_i is a polynomial, and |(Qf)\_i(1)| ≤ ‖Q‖‖f‖. The dual of c_0(J;C(T)) is l^1(J;M(T)) also for infinite J. With the reflection x ↦ x̄ one gets ∫x^{−n}dν_{ij} = E(n)\_{ij} for n ≥ 0, with the right sign. Nothing is said about n < 0, and nothing is needed.
* *w\*-continuity of Q'.* Bounded w\*-null sequences go to bounded sequences which tend to 0 pointwise in D for each coordinate (dominated convergence in x and in j). The predual is separable, so Krein–Šmulian applies. Q' = Q on the w\*-dense set of the finite sums Σz^nv_n.
* *X by ran E(n).* Both inclusions are right; the second one uses only that X is w\*-closed.

**(b) [I, Theorem 1] and [R, Proposition 1.1].** Quoted with exactly their hypotheses. [I, Section 0] says: "it is enough to have bTa close to c·ι_k with |c| ≥ c_0 > 0, c_0 independent of k; and it is enough to have it with Z_k instead of A_k". [I, Theorem 1] speaks of complemented subspaces of H^∞. X is isomorphic to one: by [R, Proposition 1.1] there are U, V with VU = id, and UQV is a projection of H^∞ onto U(X) (for finite J one first embeds H^∞(D;l^∞(J)) as a complemented subspace into l^∞(H^∞)). The use of the number κ in Proposition 2 is allowed, because κ is fixed before K and δ.

**(c) Do introduction and sheet say exactly what is proved?** Yes; I compared each sentence.

* The constants (1/6), the uniformity in i (Theorems B, C, Corollary 6), and the cases of finite dimension (Theorems B, D, E, Corollaries 4, 9, 12, 13) agree with the theorems. The "for instance" clauses are Corollaries 9, 12 and 13.
* "In other words" for Theorem A is right by the equivalence in Corollary 3. The "or" there is inclusive: X_\* has the Schur property for X ≅ l^∞ and also for some X ≅ H^∞ (ψ(n) = log(1+n²) in [R]).
* The results are real restrictions. The entries of the projection for ψ(n) = Σ_{l≥1}(1−cos(2πn2^{−l})) [R, Proposition 2.6] do not tend to 0, and no ν_{ij} has an atom; so Theorem A says more than [R, Remark 3.1]. For ψ(n) = log(1+n²) all entries tend to 0, but the condition of Theorem C holds.
* The Cantor measure: ν̂(3^k) = −Π_{i≥1}cos(2π3^{−i}) for all k ≥ 0, which is ≠ 0. Correct.
* *Section 8.* The open case is described correctly: neither (i) nor (b). It does not depend on Q: E(n) = E'(n)E(n) gives r_i(n) ≤ ‖Q‖r'\_i(n), and (b) is equivalent to (a). The translation with Corollary 6 is right. "That X ≅ H^∞ in this case is proved here only under the hypothesis of Theorem C" is exact, because this hypothesis is equivalent to (i), and every proof of X ≅ H^∞ in the note goes through (i).

**(d) Novelty and credits.** The sentence "We have not found Theorems A to E and their corollaries in the literature; we made no systematic search" is fair. I know no place which contains one of them. A short search of my own (arXiv, zbMATH Open, one query in OpenAlex) gave only results on translation-invariant complemented subspaces for scalar functions; I saw only their titles. For the method of Theorem A see F1, for the division by the Schur property F2.

**(e) Proposition 2.** Correct.

* *(2.1), (2.2).* ν_{ij}^\* has the coefficients conj ν̂_{ij}(n) and the norm σ_{ij}, so ‖γ_i‖ ≤ Σ_jσ_{ij} ≤ C. r_i(n)² = (Σσ_{ij}^{1/2}·σ_{ij}^{−1/2}|ν̂_{ij}(n)|)² ≤ Cγ̂_i(n), and |ν̂_{ij}(n)|²/σ_{ij} ≤ |ν̂_{ij}(n)|. The operator Λ_i costs only the factor ‖Q‖ ≤ C.
* *Step 2.* (2.3) is right for all l ∈ ℤ. The limit satisfies λ̂(l) ≥ c²/C for all l ≥ 1. Wiener's theorem is used in the one-sided form (means over 1 ≤ l ≤ M), which is true for complex measures; so λ has an atom.
* *Step 3.* N_0 ≥ 1 with κ ≠ 0 exists by the inversion formula, and N_0 and κ depend on λ only. A set of positive lower density minus finitely many sets of density 0 is infinite; so q > N_0 can be demanded.
* *Step 4.* k ∈ S is chosen after q. n'' = n'\_k+N_0N_k < (N_0+1)N_k ≤ qN_k = N''. n''+lN'' = n'\_k+(N_0+ql)N_k. b is an average of rotations after the multiplication by z^{n''}, so ‖b‖ ≤ 1; this uses 0 ≤ n'' < N''. The error is ≤ Σ_{l≤K}|f̂(l)|·2δ ≤ 2Kδ‖f‖.

**(f) Theorem A.** Correct.

* *(3.1), (3.2).* The limits are taken row by row. No multiplicativity of g ↦ [g] is used, only that a limit of idempotent matrices is idempotent. The second sum in (3.2) needs dominated convergence over j with the majorant 2C|A_{ij}|.
* *(3.3).* Right, also where χ_i = 0 (then the claim is 1−|χ_{i,l}| ≤ l²).
* *(3.4).* The first limit is s_0 → ∞ with the other indices fixed; so n ≥ 0 from some point on, although n_{s_a}−n_{t_a} can be negative.
* *(3.5), (3.6).* max t^q(1−t) ≤ 1/(q+1). If F_{q_0} = 0 with q_0 ≥ C, then ‖F_{q_0+1}‖ < 1, so F_{q_0+1} = 0 by (1.3), and so on. The moment argument is applied to the fixed entry (i_0,j_0) and gives ∫χ_{i_0}dν_{i_0j_0} = 0, a contradiction.
* *Step 3.* Order of the choices: k, δ; q; v and i; n' (from the last limit to the first); t; s with n_s−n_t > n'. Nothing is used before it is chosen. 4δ = 1/4, so the constant 1/4 is right.
* *Choice of the rows; finitely many large rows.* i depends on q, hence on k. It must be so: in the example ψ(n) = Σ_l(1−cos(2πn2^{−l})) every fixed row of F_q tends to 0 for q → ∞, although ‖F_q‖ ≥ 1 for all q. (i) allows this. If only finitely many rows are large (for instance J finite), the proof does not change; then some row serves for infinitely many k.

**(g) Corollary 3.** Correct.

* *First direction.* X_\*^\* = X, and f̂_i(n) → 0 for f ∈ X, so x_s → 0 weakly; ‖Q(z^{n_s}e_j)‖ ≤ C gives ‖x_s‖ ≥ c/C.
* *Second direction.* In (3.10) one splits the sum over n where |E(n)\_{ij}| is small, then uses dominated convergence over j. The hypotheses of [R, Lemma 2.4] are satisfied: y_{s,i} → 0 weakly in L^1/H^1_0, (h_s)\_i bounded in H^∞, ‖(h_s)\_i‖\_2 → 0. The argument for uniformly small tails in [R, Section 2.7] (disjoint blocks, functionals of norm one, Schur's theorem in l^1) works for l^1(J;L^1/H^1_0) with every countable J. ⟨h_s,y_s⟩ = ⟨Qh_s,x_s⟩ = h_s(x_s), because h_s ∈ X.

**(h) Theorem B and Lemma 5.** Correct.

* *(4.1).* w_s(x) = Δ(x−2h)+½Δ(x−3h) with h = 2^{s−1} is right at the nodes h, 2h, 3h, 4h; h is an integer, so Δ gives a Fejér kernel. w̃_sw_s = w_s also for s = 0 and s = 1.
* *(b) ⟹ (c).* The series before (4.3) converges absolutely. For fixed l at most N of the numbers α_l(s) are ≥ 1/6, and they contribute at most N·(9/2)·(3/2)·C² = 6.75·NC² ≤ 7NC² in total. The other pairs give at most (1/6)·3 = ½ times Σ_{s≤S+1}α_i(s), and B_i < ∞ because S is finite. So B_i ≤ 14NC²+(3/2)C for all S and i. The number 1/6 has no special meaning: the same proof works for every threshold < 1/3.
* *(c) ⟹ (d), (d) ⟹ (a).* Σ_jg_{ij}∗f_j converges absolutely, Sf has coefficients in ran E(n), so S is a projection of L^∞(T×J) onto X. The theorem of Lindenstrauss gives X ≅ l^∞ or dim X < ∞.
* *(a) ⟹ (d).* l^∞ and the finite-dimensional spaces are injective. S_0 commutes with the rotations, because the mean is invariant and R_u is w\*-continuous. S_0(z^nv) = 0 for n < 0. The theorem of F. and M. Riesz gives g_{ij} ∈ H^1.
* *(d) ⟹ (b), Lemma 5.* 2^{s−2} < p < 2^{s+1} holds for at most three s. If p, p' ∉ I_s, then w_s(p+p') = 0. (9/4)·2·(3+3) = 27, √27 ≤ 6, and s = 0 is counted separately.
* *Finite dimension.* It is included on both sides of (a) ⟺ (b). For X ≠ {0} the inequality α ≤ 3α² for α = sup α_i(s), which follows from (4.3), gives α ≥ 1/3; this agrees with the threshold 1/6.

**(i) Theorem E and Corollaries 12, 13.** Correct.

* *First case.* F is finite, so one i ∈ F has r_i(n) ≥ c_0 for infinitely many n. Dominated convergence gives an entry which does not tend to 0, and Theorem A applies.
* *Second case.* The complex conjugate of ν_{ij} has the coefficients q ↦ conj ν̂_{ij}(−q). So its spectrum is in {−m_1 < … < −m_k < 1 < 2 < …}, and the a-th element for a ≤ k is −m_a. The sum over j and over i ∈ F gives pC_0C, and k_0 does not depend on F. At most two of the w_s(n) are ≠ 0 for each n; so at most 2k_0 values s.
* *Form of MPS.* The first statement in Section 4.2 of the audit report A (μ̂(j) = 0 for all j ∈ ℕ∖{λ_1 > … > λ_N}, where λ_N ≥ 0; nothing is assumed for j < 0; C_0 = 28) is exactly the part that is needed, with 0 allowed as a frequency. I re-derived its proof: ‖h_l‖\_2 ≤ √2·2^{−l}, |F| ≤ C_1 = 1/(1−e^{−1/4}), error (√2/3)4^{−l} < ½4^{−l}, 4^l < 3k on S_l, 6C_1 < 28. The passage from polynomials to measures with Fejér means is right, because a truncation can only lower the rank a of a frequency.
* *Corollary 12.* Integers: c_0 = 1. A finite set: c_0 is the least modulus ≠ 0. One finite set for all n, i, j is meant, and it is so formulated.
* *Corollary 13.* [R, Section 3, Steps 1, 2] is used for a bounded projection, not necessarily w\*-continuous, onto a w\*-closed invariant X_m with finite J_m; that is what is proved there, and the norm of the row measures is ≤ ‖P_m‖. The average over G_m is an average of projections onto the same space, hence a projection onto it. (U_π^{−1}Q_mU_πf)\_i = Σ_jμ_{π^{−1}(i)π^{−1}(j)}∗f_j gives the invariance ν_{π(i)π(j)} = ν_{ij}. F meets every orbit; so max_{i∈F}r_i(n) = ‖E_m(n)‖, which is 0 or ≥ 1. |G_m| and |J_m| do not enter into the bounds. dim X_m = Σ_n rank E_m(n). The remarks on trivial G_m and on blocks with one point are right.
* *Second way (last item of the list of the places used).* Correct: n ∈ (2^{s−1},2^{s+1}) lies in the block s−1 or s, there are at most pK pairs (i',s') with M_{i'}(s') ≥ c_0, so at most 2pK values s ≥ 1, and s = 0. It gives the dichotomy without MPS, but not the bound for |S_F|. It uses Theorem C, so it is really independent of the first way. The other lines of this list are right; there is no circle in the dependences.

**(j) The text for the sheet.** Each sentence agrees with the note.

* *Item (14).* Sentence 2 is Corollary 3 (last statement), sentence 3 is Lemma 1, sentence 4 is Theorem C, sentence 5 is Corollary 12. "The conjecture is true for X" is the right expression, because the conjecture says nothing on finite-dimensional X.
* *The insertion in "What remains open".* The spaces which are named are exactly the open case of Section 8: by Theorem B "infinite-dimensional and ≇ l^∞" is the failure of (b), and by Corollary 6 the failure of the block condition for every c is the failure of (i).
* *The credits, and the sentence in "Idea".* The two credits are right. For the sentence in "Idea" see F3. The label and the paragraph on the audits have to be adapted.
* *Test.* The three places which are to be replaced occur exactly once in the sheet on the main branch (commit 53286374), and (13) is the last item. A private copy with all insertions, with and without the sentence in "Idea", compiles without errors and without overfull boxes; the sheet has 6 pages and the item has 6 printed lines.

**General points.** No constant is used before it is chosen, and none depends on something it must not depend on. Order in Proposition 2: c; (i_k,n'\_k,N_k); S, λ; N_0, κ; K, δ; q; k. In Corollary 3: δ, B; η; J_0; s. In Theorem B: N, C; then S and i arbitrary. In Theorem E: p, c_0, C; k_0; then F, i. No assumption of smallness or genericity is hidden. The quoted theorems are used with their hypotheses.

## 4. Second derivation of the most critical step (Steps 2 and 3 of Theorem A)

This derivation does not use (3.3) or the limits χ_{i,l}, and it replaces the moment argument in (3.6). It also gives a second proof of Proposition 2 without Wiener's theorem and without densities.

**Lemma Z.** Let ρ ≥ 0 be a measure on T with ρ(T) ≤ C, β ∈ M(T) with |β| ≤ ρ, n_1 < n_2 < … natural numbers with x^{−n_s} → χ w\* in L^∞(ρ), u = χ|χ|^{2q}, κ_q = ∫u dβ. Let k ≥ 1, δ > 0 and q+1 ≥ 2k²C²/δ². Then there are integers 0 ≤ n' < N, n' of the form (3.7), with |∫x^{−n'−lN}dβ−κ_q| ≤ 3δ for l = 1,…,k.

*Proof.* We have ∫|x^{−(n_s−n_t)}−1|²|u|²dρ = 2∫(1−Re(x^{−n_s}x^{n_t}))|u|²dρ. For s → ∞ and then t → ∞ this tends to 2∫(1−|χ|²)|χ|^{4q+2}dρ ≤ C/(q+1), because τ^{2q+1}(1−τ) ≤ 1/(2q+2) on [0,1]. So there are differences N_r = n_{s_r}−n_{t_r} → ∞ with ∫|x^{−N_r}−1|²|u|²dρ ≤ 2C/(q+1). As |x^{−lN}−1| ≤ l|x^{−N}−1|, the Cauchy–Schwarz inequality gives |∫x^{−lN_r}u dβ−κ_q| ≤ kC(2/(q+1))^{1/2} ≤ δ for l ≤ k. After passing to a subsequence x^{−lN_r} → θ_l w\* for l ≤ k; so |∫θ_lu dβ−κ_q| ≤ δ. Now u is an iterated limit of functions x^{−n'} with n' ≥ 0 as in (3.7); choose n' with |∫(x^{−n'}−u)θ_ldβ| ≤ δ for l ≤ k, and then r with N_r > n' and |∫x^{−n'}(x^{−lN_r}−θ_l)dβ| ≤ δ for l ≤ k. Put N = N_r. ∎

**(3.6) for all q ≥ 0, without moments.** For Re z ≥ 0 let F_z = [χ_i|χ_i|^{2z}], where the function is 0 at the points with χ_i = 0. The entries of F_z²−F_z are bounded and continuous for Re z ≥ 0 and analytic for Re z > 0 (the series over l converges uniformly, because |(F_z)\_{il}| ≤ ‖ν_{il}‖), and by (3.4) they are 0 at z = 1,2,3,…. As Σk/(1+k²) = ∞, Blaschke's condition for the half-plane shows that they are 0 everywhere. So F_x is idempotent for all real x ≥ 0. x ↦ F_x is continuous in the norm, because ‖F_x−F_y‖ ≤ C·max_{0≤t≤1}|t^{2x+1}−t^{2y+1}|. By (1.3) the set {x ≥ 0 : F_x = 0} is open and closed in [0,∞). F_0 has the entry ∫χ_{i_0}dν_{i_0j_0} ≠ 0; so the set is empty, and F_q ≠ 0 for all q ≥ 0.

**End of the proof of Theorem A.** Let q be as in Lemma Z, F_qv = v, ‖v‖ = 1, |v_i| ≥ 1/2, β = Σ_jv_jν_{ij}. Then |β| ≤ ρ_i, κ_q = v_i and ∫x^{−n}dβ = (E(n)v)\_i for n ≥ 0. With 3δ ≤ 1/4 Lemma Z gives r_i(n'+lN) ≥ 1/4 for l ≤ k, i.e. (i).

**The factorisation without Proposition 2.** Let a(f) = Q(z^{n'}f(z^N)v) for f ∈ Z_k and b(h) = Σ_{l≥0}ĥ_i(n'+lN)z^l for h ∈ X. Then ‖a‖ ≤ C, ‖b‖ ≤ 1 (because 0 ≤ n' < N), ba(z^l) = (E(n'+lN)v)\_iz^l, and ‖ba−v_iι_k‖ ≤ 3δk, where 1/2 ≤ |v_i| ≤ 1 and δ is chosen after k and ε. So the A_k factor uniformly through X.

**Proposition 2 with Lemma Z.** Let λ be the limit measure of Step 2, so λ̂(l) ∈ [c²/C,C] for l ≥ 1. Apply Lemma Z to β = λ, ρ = |λ| and any sequence for which the limit χ exists. κ_q is an iterated limit of numbers λ̂(n), n ≥ 1; so κ_q ∈ [c²/C,C] for every q. Then Step 4 works with n'' = n'\_k+n'N_k < NN_k = N''. The number κ_q depends on K and δ, but it is ≥ c²/C, and this is enough by [I, Section 0].

*Other independent ways which are in the note itself:* Theorem C contains Theorem A with another constant in (i), and its proof does not use Theorem A; Corollary 6 gives a second proof of the dichotomy in Theorem E.

## 5. Attempts to break the statements

No attempt was successful. The following examples show that the hypotheses are needed. They are not defects of the text.

1. *n' < N in (i) cannot be dropped.* For ψ(n) = |n| we have X^ψ ≅ l^∞ [R, Theorem S]. But r_i(n) ≥ c for 2^i ≤ n ≤ 2^{i+1}, so with N = 1 and n' = 2^i there are progressions of every length. The proof of Proposition 2 uses n'\_k < N_k to get n'' < N'', and n'' < N'' to get ‖b‖ ≤ 1.
2. *In Corollary 13 the number of orbits must be bounded, and in Theorem E the number p.* For K ≥ 3 let J_K have K points, let a = 2^K+1−n, let u_i, 0 ≤ i < K, be smooth functions of log_2a with Σ_iu_i² = 1, u_i(n) ≠ 0 only for 2^{i−1} < a < 2^{i+1} if i < K−1, and u_{K−1}(n) = 1 for n ≤ 2^{K−1}. Let E(n) = u(n)u(n)^T for 0 ≤ n ≤ 2^K, E(n) = 0 for n > 2^K, with a smooth cut-off for n < 0. The norms sup_iΣ_j‖ν_{ij}‖ are bounded uniformly in K (by the argument of Lemma 10 of the note, because the second differences of u_iu_j have the size 4^{−i} on an interval of the length 2^i; numerically they are ≤ 2.42 for 3 ≤ K ≤ 13). dim X_K = 2^K+1 < ∞, but A_{2^{K−1}} factors through X_K with constant 1. So (ΣX_K)\_∞ ≅ H^∞, although all blocks are finite-dimensional. It also shows that the exponential growth in p of the bound for |S_F| is necessary: here p = K, c_0 = 1, |S_F| = 2^K+1.
3. *Uniform estimates are needed for infinite J.* In the example of (f) all F_q are ≠ 0, but every row of F_q tends to 0 for q → ∞. So one cannot pass to a limit of F_q for q → ∞; the estimate (3.8), which is uniform in the rows, is really needed, and it is there.
4. *Simple cases.* E(n) = E ≠ 0 for all n: X = H^∞(D;ran E) ≅ H^∞, in agreement with Theorems A and E. E(n) = projection onto e_n: X ≅ l^∞, each row has at most 2 dyadic pieces ≠ 0. E(n) = 1 for n < k, 0 for n ≥ k: the least possible norm of ν is Landau's constant (known; I did not look it up), which grows like (1/π)log k; so the exponential growth in C of the bound in Theorem E is necessary, too.

*Numerical tests* (programs and outputs in `checks/rotation-invariant-2-1/`; they illustrate and prove nothing):

* `kernels.py`: (4.1), the splitting of w_s, w̃_sw_s = w_s, the counting in Lemma 5: 0 violations in exact rational arithmetic. ‖W_0‖\_1 = 1.2732, ‖W_s‖\_1 = 1.0635 for 1 ≤ s ≤ 10 (bound 3/2). Largest quotient found in Lemma 5: 1.84 (bound 27).
* `theorem_a.py`: the proof of Theorem A carried out for ψ(n) = Σ_l(1−cos(2πn2^{−l})) with n' as in (3.7) and N = n_s−n_t > n'. For k = 2, 5, 10, 20, 40 the rows are i = 7, 9, 11, 13, 15; min_lr_i(n'+lN) lies between 1.56 and 1.59, and max_l|(E(n'+lN)v)\_i−v_i| falls from 0.0044 to 0.0001. (q+1)‖F_{q+1}−F_q‖ stays between 0.47 and 0.57 for the tested q ≤ 10^5, so the order in (3.5) is right. ‖F_q‖ ≥ 1.47 for these q.
* `theorem_be.py`: α_i(s) for ψ = |n| (few large pieces near s = i) and for ψ = log(1+n²) (large for all s ≤ 14); example 2 for K = 3,…,13; r_i(n) ≥ 1.29 in example 1; circulant idempotents ≠ 0 have norm ≥ 1.
* `landau.py`: Landau's constants compared with Σ_{a≤k}1/a for k ≤ 10^6.

## 6. The rest of the text (not my part)

I re-derived Sections 5 and 6 as well and saw no error.

* *Section 5.* Steps 0 and 1; the use of Ramsey's theorem with |B| ≥ m+L; Lemma 8 (equality of the total variations, h = h∘R_s, tail measurability); the formula for Γ̂_0 on G_q; Step 4 (Lemma 7 and closed sets); separate exchangeability of the array in Step 5; H^{(j)} as a function of (ω,η_j); (5.5); the constants 1/(16C)+1/(16C) in Step 6; 0 < n' < N in Step 7. Corollary 6: a progression with n' < N skips no dyadic block, because consecutive terms have a quotient ≤ 2.
* *Section 6.* Lemma 10 (δ²F, supports, w̃_s = 1 on [N/2,2N]), Lemma 11 (3D_q; Lemma 10 is used only for h ≥ 2), the constants 2Y+6m_s+4Z and 14(2V+C), 1/16+1/12 < 1/6, Corollary 9 with 0^0 = 1.
* *Section 8:* see (c). *Section 9:* see F1. The list in Section 9 contains all theorems which my part uses by name.

## 7. Sources and limits

* *Read at the quoted places:* [I, Section 0, Theorem 1], [R, Proposition 1.1, Lemma 1.2, Sections 2.1, 2.7, 2.10, 3], [S, Remark 2.2], the audit report A, Section 4.2; the Astérisque volume, pp. 85–88, 104–107, 209–215, and Ann. Inst. Fourier 28 (1978), pp. 147–151 (open scans on Numdam); arXiv:2609.17283v1, pp. 1–3.
* *Not read:* the original papers of McGehee, Pigno and Smith, of Bourgain (the page of the conjecture is quoted from [I]), of Popov, and of Méla (Studia Math. 72 (1982)). For the other classical theorems which are used by name I checked that their hypotheses are satisfied; I did not look them up.
* My search of the literature was short. That I found no earlier place for Theorems A to E does not prove that there is none.
* This is an audit by an AI agent. No human has checked it.
