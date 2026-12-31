*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-TILDE-PROBLEM.md`, the complete text. Its verdict is VALID WITH MINOR FIXES (only in the text): every statement and every proof is VALID, there is no gap. The findings F1 to F8 are corrected in the published version. The inequality of F1 is stated there for sets with at least two elements. Section 12.2 of the book of Graham and McGehee (F2) was not available, and the note says so. At the end of Section 7 (F4) the text of report C (F3) is used. sha256 of the original report: 006b9f606bf906623475c2529764708cfe9558d30f7a638d018df20089ea1271.*

# Audit B of `NOTE-TILDE-PROBLEM.md` (complete note)

**Object.** The audited version, 35872 bytes, sha256 bfb2d199b7c8d0cd9028d49e9c59ebc52d0b54658ba0d4284d8aadadab821f98 (checked). The complete note, Sections 1 to 9. The first note was used only to compare quotations.

**Auditor.** An AI agent that had no part in writing the note (the author of audit B of the first note). I saw no other material of the author and no report of another reader.

**Emphasis.** The complete note; a second derivation of Proposition 2 (Section 5 below) and of Theorem 3 (Section 6 below).

**Notation.** As in the note. ‖·‖ without an index is the supremum norm.

## 1. Result

The mathematics is correct. I derived every statement again line by line and found no gap and no wrong constant. In particular the proof of Theorem 1 holds: in a vector space over F\_p, of any dimension, (T) implies that Λ is a Sidon set. I found no published solution of this problem. One relevant source is not openly available and should be read before publication: Section 12.2 of the book of Graham and McGehee (see F2).

Proposition 2 was derived a second time in another way in all three steps. It comes out with the same statement, even with 2δ^(-2) in place of 32δ^(-2).

All corrections concern the text: the comparison with earlier work, the credits, and Section 7.

| Statement | Verdict |
|---|---|
| Section 1: definitions, remark on Ã, "Sidon implies (T) and (S)" | VALID |
| Lemma 1 | VALID |
| Proposition 2 | VALID |
| Theorem 2 | VALID |
| Lemma 3, and "adding finitely many elements" | VALID |
| Theorem 1 | VALID |
| Theorem 3 | VALID |
| Theorem R | VALID |
| Sections 7 and 9, comparisons and remarks | VALID WITH MINOR FIXES |
| **The whole note** | **VALID WITH MINOR FIXES** |

(There are no corollaries in the note.)

## 2. Findings

None of them affects a statement or a proof. The order is by importance.

**F1. Section 9, item "Definition 1 and Proposition 16", last sentence: "d(Λ\_0) can be much smaller than |W|, so Theorem 2 does not contain Proposition 16."** True for general Γ, but wrong for groups of bounded exponent, which include all groups of Theorems 1 and 3. There Theorem 2 contains Proposition 16 and is much stronger. Seriousness: minor, but the note puts its own result in the wrong place.

*Proof.* Let Γ have exponent q, let Λ\_0 be finite and W = ⟨Λ\_0⟩. Let I be a maximal quasi-independent subset of Λ\_0∖{0} (Σε\_γ γ = 0 with ε\_γ ∈ {-1,0,1} only for ε = 0). For γ ∈ Λ\_0∖(I∪{0}) there is a relation in I∪{γ} in which γ has the coefficient ±1; so Λ\_0 ⊂ ⟨I⟩ and |W| ≤ q^|I|. I is a Sidon set with constant at most 16: take the Riesz products R\_b = Π\_{γ∈I}(1 + ¼Re(b\_γ γ)) and ½(R\_b - iR\_{ib}) as in the proof of Theorem R; the coefficient at γ is b\_γ/8 up to an error of at most 1/16 (the terms with |m| ≥ 2 are at most (1/4)² times those of Π(1 + Re γ) ≥ 0, whose coefficients are at most 1). If C\_{Λ\_0} is 2-isomorphic to a subspace of ℓ\_∞^d, then so is C\_I, and the average of ‖Σ\_I ±γ‖ is at least |I|/16, while in ℓ\_∞^d it is at most C(|I| log(2d))^{1/2}. Hence log(2d(Λ\_0)) ≥ c|I| ≥ c log|W| / log q. With Theorem 2: |Λ\_0| ≤ C'(1 + log d(Λ\_0))², i.e. log d(Λ\_0) ≥ c(Λ)|Λ\_0|^{1/2} for all large finite Λ\_0 ⊂ Λ. Proposition 16 gives only exp(c(log|Λ\_0|)^{1/2}). ∎ (The inequality log d(Λ\_0) ≥ c|I| for a maximal dissociate I ⊂ Λ\_0 is also used in Bourgain's proof of Proposition 16.)

*Corrected text.* "… while Theorem 2 gives a power of log|W|. If Γ has bounded exponent q, then log d(Λ\_0) ≥ c\_q log|⟨Λ\_0⟩|, because Λ\_0 contains a quasi-independent set that generates ⟨Λ\_0⟩, and such a set is a Sidon set with an absolute constant. So for these groups Theorem 2 gives log d(Λ\_0) ≥ c(Λ)|Λ\_0|^{1/2} for all large finite Λ\_0 ⊂ Λ; it contains Proposition 16 and improves the estimate of the paper of 1984. For groups of unbounded exponent it does not contain Proposition 16: there d(Λ\_0) can be much smaller than |W|, or there is no finite subgroup W ≠ {0}."

The last item of Section 9 (review of the paper of 1984, "if G is of bounded order") should refer to this.

**F2. Section 7: "the group ℤ, for which the problem was stated originally."** Not supported by the sources. The problem has a forerunner for compact sets E ⊂ ℝ: Y. Katznelson, C. McGehee, Math. Scand. 23 (1968), 57-68 (open on the journal's page; Ã(E) is called B(E) there). They ask when A(E) = Ã(E), prove A(E) ≠ Ã(E) for every countable non-Helson set E with finitely many accumulation points (Theorem I, p. 61), and ask: "Is A(E) ≠ B(E) whenever E is a countable non-Helson set?" (p. 67). For subsets of discrete groups Blei (Trans. AMS 193 (1974), 55-65), introduction, asks for an arbitrary discrete abelian Γ: "A natural question, the answer to which is still not known, is the following: Can we have a non-Sidon set E ⊂ Γ, and Ã(E) = A(E)?" The book of Graham and McGehee, which states the problem for ℤ, is of 1979. Seriousness: minor (history, credit).

*Corrected text.* "This includes the group ℤ, for which Graham and McGehee state the problem." In Section 9 add: "Katznelson and McGehee (1968) ask for countable compact sets E ⊂ ℝ whether A(E) = Ã(E) implies that E is a Helson set, and prove it if E has finitely many accumulation points. Blei (1974) asks the question for subsets of all discrete abelian groups." (The author should look at Blei's introduction himself; I read it as text in a search index, DOI 10.1090/S0002-9947-1974-0340980-5, where the sign ~ is lost; the meaning is clear from the context. It also says that Ã(E) ≠ A(E) for E in the coset ring.)

*(S) and (T).* One sentence in Section 1 should say that B\_0(Λ) and Ã(Λ) can be different: Katznelson, McGehee, "Un ensemble d'entiers E tel que B\_0(E) ≠ B(E)\_0", C. R. Acad. Sci. Paris 280 (1975), 31-32. (I know only the title, and Chapter 13 of Graham and McGehee, which gives them this credit.)

*A source that should still be read.* The note cites only Chapter 13 of Graham and McGehee for the tilde problem. That chapter refers to Chapter 12 ("Tilde Algebras", pp. 362-401), and according to the table of contents (front matter, open) Section 12.2 there has the title "Subsets of Discrete Groups". It is not openly available; I have not read it, and Section 9 of the note does not mention it. The author should look at it before publication, or say in Section 9 that it was not available.

*Suggestion.* One sentence should say why Theorem 1 does not follow from Blei's theorem. By his Theorem A every non-Sidon set Λ contains a non-Sidon set E of his class, and then Ã(E) ≠ A(E). But it is not clear that (T) passes from Λ to the subset E. (By Blei's theorem this heredity is equivalent to a positive answer to the tilde problem.)

**F3. Credits for Lemma 3 (Section 5, lines after Lemma 3, and Section 9).** The note names only Pisier. For vector spaces over F\_p the criterion is older, in both directions. It is the theorem of M.-P. Malliavin-Brameret and P. Malliavin (C. R. Acad. Sci. Paris 264 (1967), 192-193), and it rests on the theorem of Rado and Horn: if |A| ≤ D dim span A for all finite A ⊂ Λ, then Λ is a union of ⌈D⌉ linearly independent sets. I could not see the note of 1967 itself. The attribution is in the following sources: M. Déchamps-Gondim, Publ. Math. d'Orsay 84-01 (1984), exposé 7, §6 (there the Sidon sets Λ of (Z/pZ)^(ℕ), p prime, are characterised by |Λ∩W| ≤ K dim W for all finite subspaces W; in the text that I read the number of the reference for the direction of Lemma 3 is garbled, but it is most likely the note of 1967); her Séminaire Bourbaki, exposé 623 (1984), p. 187; Bourgain's preprint, Proposition 2; and the chapter of Graham and McGehee that the note cites, Section 13.10. The last three mention only the direction "Sidon implies finite union of independent sets". Seriousness: minor (credit).

*Corrected text.* "This is a special case of a theorem of Pisier. For vector spaces over F\_p it is older and goes back to Malliavin-Brameret and Malliavin (1967), see Déchamps-Gondim (1984): by the theorem of Rado and Horn such a Λ is a union of at most ⌈D⌉ linearly independent sets, and a finite union of such sets is a Sidon set (for example by Drury's theorem on unions, 1970). Conversely, every Sidon set in such a group that does not contain 0 is a finite union of linearly independent sets."

*Two small additions of the same kind.* (i) After Theorem 3: the bound K\_r(Λ)|B| of [N] is, as [N] itself says, a uniform form of a theorem of Bourgain (1984); say so here. (ii) Bourgain's preprint is published in Lecture Notes in Math. 1153 (1985), 96-127.

**F4. Section 7, last sentence (measures κ with "only O(m) coefficients larger than δ").** True, but empty. If |κ̂(-γ)| ≥ ½ for γ ∈ A' and only L characters have |κ̂| > δ, where δ < ½, then |A'| ≤ L at once. So the condition already contains |A'| = O(m), and Proposition 2 is not needed. Seriousness: minor, but the reader gets a wrong idea of what is missing.

*Corrected text.* "If |κ̂(-γ)| ≥ ½ for all γ in a part A' of Λ∩W and L coefficients of κ are larger than δ < ½ in absolute value, Proposition 2 gives |A'| ≤ C\_δ m log(2 + L/m). This is useful only if L is much larger than m, as in Theorem 3. For L = O(m) it says nothing new, since -A' is contained in the set of these L characters. So for a linear bound another idea is needed."

**F5. Remark at the end of Section 5, and Section 7 ("If S has O(m) elements").** Not wrong, because D is fixed in the end, but it hides the point of the proof. The constant is |Ψ|((p²+p+1)D + |Φ| + 1), and D is the quantity that is to be bounded; D enters on the right side only through its logarithm.

*Corrected text.* Add: "The number of these characters is at most C(p,Φ,Ψ)·D·m. So D appears on the right only in a logarithm, and Dm < n becomes false for large D."

**F6. Summary and Theorem 2.** If Γ is torsion-free (e.g. ℤ), W = {0} is the only finite subgroup and Theorem 2 is empty. One sentence after Theorem 2 should say this. The words "quadratic growth" in the title mean "at most quadratic growth".

**F7. Remark on the definition of Ã(Λ).** (i) "Bounded in the quotient norm" gives f\_n whose L¹ norm is at most the quotient norm of φ\_n plus 1; the infimum need not be attained. Add "choose f\_n with …". (ii) The note gives no source for the definition by uniform limits. It is the definition of Katznelson and McGehee, Indiana Univ. Math. J. 21 (1971), 419-436 (for compact sets E ⊂ ℝ). In their paper of 1968 and in Graham-McGehee, Chapter 12, Ã is defined by duality; for Λ this means: φ ∈ c\_0(Λ) with |Σφ(γ)a\_γ| ≤ C‖Σa\_γ γ‖ for all finite sums. By the theorems of Hahn-Banach and Riesz this is again B(Λ)∩c\_0(Λ). One half sentence would be useful.

**F8. Notation.** κ is a measure in Proposition 2 and a number in Lemma 3 and Theorem R; p is a prime and a polynomial; c\_0 is a number and a space; k is a polynomial in Lemma 1 and a number in Proposition 2; S and T are properties, and also a set and an operator. In Section 5(b) write S = (((-Λ∪{0})+Ψ)∩W)∖{0}. In Step 3 write "T is diagonal over ℂ, and as a real-linear map it multiplies volumes by …".

## 3. The single points

**(a) Definitions.** (T) is the tilde problem as in the sources (Blei; Graham-McGehee). The remark on the two definitions is correct; nets give nothing more than sequences, because uniform convergence is metric; weak* cluster points do not need metrizability. "Sidon set" has one meaning. 0 ∈ Λ is allowed; Lemma 3 and Theorem R exclude 0 explicitly, and 0 is put back at the end of the proof of Theorem 1.

**(b) Lemma 1.** Correct for (S) and (T). The choices are in the right order: δ\_{J+1}, Φ\_{J+1}, Ψ\_{J+1} depend only on G\_J and p\_1,…,p\_J. One translation t serves for p and g. Only characters χ ∈ R are used in (2.1), and only μ̂ on -Λ in the end; so nothing outside R is needed for (T).

**(c) Proposition 2.** Correct with all constants (Sections 4 and 5). c\_0 is absolute; δ enters only in β and k.

**(d) Theorems 2 and 1.** Correct. D\_0 depends only on p, δ, |Φ|, |Ψ|. Γ may be uncountable.

**(e) Lemma 3 and Theorem R.** Correct, also for g = -g'. Over F\_2 the index m = -e\_g does occur in the sum for λ\_b(g), and it does no harm because k\_b(-e\_g) = 0.

**(f) Theorem 3.** Correct, also for non-integral l.

**(g) Attempts to refute.** None succeeded (Section 7). The argument does not prove too much: with S = W∖{0} it gives only D ≤ C\_δ(1 + m log p), which is Theorem 2.

**(h) Status and literature.** No published solution was found (Section 8). To correct: F1 to F4. Still to be read: Section 12.2 of Graham and McGehee (F2).

## 4. Protocol of the line-by-line check

**Lemma 1.** The negation gives for all δ, Φ, Ψ a triple (F, p, ν) with |∫p dν| > c‖p‖; c < 1 follows. ν∗k has coefficients ν̂k̂ with |k̂| ≤ 1. δ\_{J+1} ≤ (1/16)/(7/8) = 1/14 < 1. The average over t of ∫G\_J p\_t g\_t is ∫G\_J·∫pg. For χ ∈ R the term ψ = χ gives Ĝ\_J(χ), the other terms sit at χ-ψ ∈ (R+Ψ\_{J+1})∖{0}. 0 ∈ R gives ∫G\_J ∈ [7/8, 9/8] and, as G\_J ≥ 0, bounded norms. The limit on R is a uniform limit of functions with finite support. ∫p\_jG\_j has real part ≥ 7c/8 ≥ c/2, the later changes sum up to at most c/16, so |∫p\_j dμ| > c/4. With f̂ = ∫γ dμ on Λ: ∫p\_j dμ = ∫f(x)p\_j(-x)dx, and it is < c/8 for large j. Contradiction.

**Proposition 2, Step 1.** Sion's theorem applies: Δ compact and convex, L affine and continuous in σ, convex and continuous in a, real-valued; inf\_a may be -∞. The uniform measure is admissible, so max\_σ inf\_a is finite. inf ≤ c\_0 gives an a with value ≤ 2c\_0. λ ≥ 0 because Tp and g\_a have mean 0 (0 ∉ A, 0 ∉ S). S = ∅ is allowed.

**Step 2.** Multisets: binom(4|S|+k, k) ≤ (e(4|S|+k)/k)^k. Σ\_j b\_{χj} = |Re a\_χ|+|Im a\_χ| ≤ √2|a\_χ|, total ≤ √2·2c\_0/δ = β. Hoeffding with t = c\_0/√2 and intervals of length 2β/k: exponent 2t²/(k(2β/k)²) = kc\_0²/(4β²) = kδ²/32, since β² = 8c\_0²/δ². Union bound: N points, two parts, two sides: 4N e^(-kδ²/32) < 1 exactly for k > 32δ^(-2)log(4N).

**Step 3.** K(g\_0,…,g\_3) is compact. T𝓑 is covered because T(i^j p) = i^j Tp. |det\_ℝ T| = Π|κ̂(-γ)|² ≥ 4^(-n). K\_0 ⊂ 3√2c\_0𝓑 = e^(-2)𝓑, so vol K\_0 ≤ e^(-4n)vol 𝓑. The inequality of Brunn-Minkowski for N nonempty compact sets follows from the one for two sets by induction. The average of the translates of K lies in K\_0 since the g\_j have mean 0. 4 - log 4 = 2.6137 > 2.

**Theorem 2.** A measure on H, lifted with the Haar measure of W^⊥, has the coefficient 0 outside W. So Lemma 1 with R = Γ gives (3.1) for S = W∖{0}. k ≥ 1.

**Lemma 3.** E∩A\_s is a basis of span A\_s, also with ties. Integration over s is correct. G → U\_p^E is onto by duality. The mean of m(ωz) is |z| sin(π/p)/(π/p) ≥ 2|z|/π, with equality for p = 2. κ = 2/(πD) ≤ 1.

**Theorem 1.** m ≥ 2 because D ≥ p-1. (5.1) is the minimality of m. (a) P(v ∈ U) = (p^(m-1)-1)/(p^M-1); the quotient is p² + (p²-1)/(p^(m-1)-1) ≤ p²+p+1. (b) -Λ∪{0} ⊂ -(Λ'∪Φ∪{0}); so for each ψ there are at most |Λ'∩V\_ψ|+|Φ|+1 characters. The "+1" covers both 0 ∈ Λ and the character ψ itself, which comes from 0 ∈ R. (c) m ≤ k ≤ C\_pδ^(-2)m because 32 log 2 > 1; the last inequality is Dm < C m log(C'(1+D)) with C, C' independent of W, A\_0 and D; so it is false for D ≥ D\_0.

**Theorem 3.** κ̂ = ρ^|Q|; ρ^r ≥ ½ (Bernoulli); log(1/ρ) ≥ 1/(2r); the number of Q with |Q| ≤ l is at most (M+1)^⌊l⌋ ≤ (M+1)^l. σ∗κ is small on all of W∖{0}. The final constant is fine since log(2M) ≥ log 2.

**Theorem R.** The functional is well defined: Σc\_gF\_g = 0 forces Σ|c\_g| = 0 by (8.1). |||F∘τ\_t||| = |||F|||, F\_g∘τ\_t = F\_g. (8.2) by orthogonality in ω. k\_b(m) = ½τ^|m| b^m(1 - i·i^(Σm\_g)); k\_b(e\_g) = τb\_g, k\_b(-e\_g) = 0. ‖K\_b‖₁ ≤ 1. Error ≤ τ²Σ|φ\_g(m)|² ≤ τ². τ = κ²/2 gives κ⁴/4. The text agrees with Theorem R of [N].

## 5. Second derivation of Proposition 2

H is a finite abelian group, N = |H|, W its dual, u the uniform probability on H. A, S ⊂ W∖{0}, n = |A| ≥ 1, κ, T and c\_0 = e^(-2)/(3√2) as in the note, and (3.1) is assumed. g\_a = Σ\_{χ∈S} a\_χ χ̄. I show

  n ≤ 2k' log(e(1+4|S|/k')), k' = the smallest integer greater than 2δ^(-2)log(4N).

This contains the statement of the note, because x ↦ x log(e(1+b/x)) is increasing for b ≥ 0 (its derivative is 1 + log(1+t) - t/(1+t) > 0, t = b/x) and k' ≤ k.

**Step 1' (separation instead of the minimax theorem).** For a probability measure σ on H let θ(σ) = max\_{χ∈S}|σ̂(χ)| (0 if S = ∅). Let p ∈ C\_A, ‖p‖ ≤ 1.

(∗) Re∫Tp dσ ≤ c\_0 max(1, θ(σ)/δ) for every probability measure σ.

Let s = min(1, δ/θ(σ)) (s = 1 if θ(σ) = 0) and σ' = (1-s)u + sσ. Since 0 ∉ S, σ̂' = sσ̂ on S, so |σ̂'| ≤ δ there, and (3.1) holds for σ'. Since u∗κ = u and ∫p du = 0 (0 ∉ A), ∫p d(σ'∗κ) = s∫p d(σ∗κ) = s∫Tp dσ. This gives (∗).

*Claim:* there is a ∈ ℂ^S with Σ|a\_χ| ≤ c\_0/δ and Re Tp ≤ c\_0 + Re g\_a on H.

Let 𝒟 be the set of all real functions f on H with f ≤ c\_0 + Re g\_a for some a with Σ|a\_χ| ≤ c\_0/δ. 𝒟 is convex and closed (the set of these a is compact), and with f it contains every smaller function. If Re Tp ∉ 𝒟, there is a real λ ≠ 0 on H with Σλ(h)Re Tp(h) > sup\_{f∈𝒟}Σλ(h)f(h). The supremum is finite, so λ ≥ 0; normalise Σλ = 1 and call this probability measure σ. As ∫χ̄dσ = σ̂(χ), the supremum is c\_0 + (c\_0/δ)θ(σ). So Re∫Tp dσ > c\_0(1 + θ(σ)/δ), against (∗).

(The note has 2c\_0 and 2c\_0/δ here.)

**Step 2' (a deterministic choice instead of a random one).** *Let 𝒵 be a finite set of functions on H with |Re z|, |Im z| ≤ β, let g be a convex combination of elements of 𝒵, η > 0 and k > 4β²η^(-2)log(4N). Then there are z\_1,…,z\_k ∈ 𝒵 with |k^(-1)Σz\_l - g| < η on H.*

For chosen z\_1,…,z\_l put D\_l = Σ\_{i≤l}(z\_i - g) and Φ\_l = Σ\_{h∈H}[cosh(s Re D\_l(h)) + cosh(s Im D\_l(h))]; Φ\_0 = 2N. Let Z be random in 𝒵 with mean g. For a real random variable X with mean 0 and values in an interval of length 2β, Hoeffding's lemma gives E e^(±sX) ≤ e^(s²β²/2), so E cosh(s(x+X)) ≤ e^(s²β²/2)cosh(sx). Hence the mean of Φ\_{l+1} over z\_{l+1} = Z is at most e^(s²β²/2)Φ\_l, and some z\_{l+1} ∈ 𝒵 satisfies Φ\_{l+1} ≤ e^(s²β²/2)Φ\_l. So Φ\_k ≤ 2N e^(ks²β²/2). If |D\_k(h)| ≥ kη for one h, then the real or the imaginary part of D\_k(h) is at least kη/√2 in absolute value and Φ\_k > ½e^(skη/√2). With s = η/(√2β²) this gives ½e^(kη²/(2β²)) < 2N e^(kη²/(4β²)), i.e. k < 4β²η^(-2)log(4N). Contradiction.

*Application.* Let a be as in Step 1' and write a\_χ = Σ\_j i^j b\_{χj} with b\_{χj} ≥ 0 and Σ\_j b\_{χj} = |Re a\_χ|+|Im a\_χ| ≤ √2|a\_χ|. With β = √2c\_0/δ, g\_a is a convex combination of 0 and the functions βi^jχ̄. With η = 2c\_0 we have 4β²η^(-2) = 2δ^(-2). So for k' there is g' ∈ 𝒢 (the set of all means of k' elements of 𝒵 = {0}∪{βi^jχ̄}) with |g'-g\_a| < 2c\_0, and Re Tp ≤ 3c\_0 + Re g'. (With the constants of the note, β = 2√2c\_0/δ and η = c\_0, one gets 4β²η^(-2) = 32δ^(-2), exactly the number of the note.)

*Count.* An element of 𝒢 is given by a multiset of k' elements of a set with at most 4|S|+1 elements: log|𝒢| ≤ k' log(e(1+4|S|/k')).

**Step 3' (concavity instead of averaging N sets).** For u = (u\_0,…,u\_3), u\_j real functions on H, let K[u] = {q ∈ C\_A : Re(i^j q) ≤ 3c\_0 + u\_j on H, 0 ≤ j ≤ 3}. These sets are compact and convex in ℝ^(2n). Let φ(u) = (vol K[u])^(1/2n) where K[u] ≠ ∅.

(i) (1-t)K[u] + tK[u'] ⊂ K[(1-t)u+tu']. By the Brunn-Minkowski inequality for two sets φ is concave on the convex set {K[u] ≠ ∅}.

(ii) For y ∈ H let τ\_yf(h) = f(h-y). Then K[τ\_yu] = τ\_yK[u], and τ\_y multiplies the coordinates of C\_A = ℂ^A by unimodular numbers. So φ(τ\_yu) = φ(u).

(iii) If all u\_j have mean 0, then N^(-1)Σ\_y τ\_yu = 0, and Jensen's inequality gives φ(0) ≥ N^(-1)Σ\_y φ(τ\_yu) = φ(u).

So vol K[u] ≤ vol K[0]. (Log-concavity of u ↦ vol K[u] would be enough; it also follows from Prékopa's theorem, since {(q,u) : q ∈ K[u]} is convex.)

**End.** For q ∈ K[0]: |Re q|, |Im q| ≤ 3c\_0, so ‖q‖ ≤ 3√2c\_0 = e^(-2) and vol K[0] ≤ e^(-4n)vol 𝓑. Step 2' for p, ip, -p, -ip gives T𝓑 ⊂ ∪K[Re g\_0,…,Re g\_3] over 𝒢⁴; the g\_j have mean 0, since 0 ∉ S. vol T𝓑 = Π\_{γ∈A}|κ̂(-γ)|² vol 𝓑 ≥ 4^(-n)vol 𝓑. So 4^(-n) ≤ |𝒢|⁴e^(-4n), and n ≤ (4/(4-log 4))log|𝒢| ≤ 1.54 log|𝒢| ≤ 2k' log(e(1+4|S|/k')). ∎

## 6. Second derivation of Theorem 3 from Proposition 2

Let δ ≤ ½ and Φ be as in Lemma 1 for (S), R = Γ, c = c\_0, and L = log\_2(1/δ) ≥ 1. Let B be linearly independent, M = |B| ≥ 1, W = span B; then H = {1,-1}^B, N = 2^M. Let A = (Λ∩[B]\_r)∖Φ; 0 ∉ A.

*The measure.* Let q = 2^(-1/r) and let κ be the law of independent signs y\_b with E y\_b = q. For χ = Σ\_{b∈Q}b we have κ̂(χ) = 2^(-|Q|/r). This is ≥ ½ exactly for |Q| ≤ r, in particular on A = -A.

*The test set.* Let S be the set of all Σ\_{b∈Q}b with 1 ≤ |Q| < rL. For all other χ ∈ W∖{0}, κ̂(χ) ≤ 2^(-L) = δ. If σ is a probability measure on H with |σ̂| ≤ δ on S, then |σ̂κ̂| ≤ δ on W∖{0}. σ∗κ, lifted to G, has coefficients at most δ on Γ∖{0}, and Lemma 1 gives (3.1).

*The count.* Let j ≥ 0 be the largest integer smaller than rL. Each subset of B with at most j elements is the image, without ∗, of a map {1,…,j} → B∪{∗}. So |S| ≤ (M+1)^j - 1 and 1+4|S| ≤ 4(M+1)^j.

*Constants.* k ≤ 32δ^(-2)(M+2)log 2 + 1 ≤ 67δ^(-2)M, because M+2 ≤ 3M and 1 ≤ δ^(-2)M/4. As k ≥ 1, Proposition 2 gives

  |A| ≤ 2k(1 + log(1+4|S|)) ≤ 134δ^(-2)M(1 + log 4 + rL log(M+1)) ≤ 134δ^(-2)(3.45 + L) r M log(2M),

since M+1 ≤ 2M and 1 + log 4 ≤ 3.45 log 2 ≤ 3.45 r log(2M). With |Φ| ≤ 1.45|Φ| r M log(2M):

  |Λ∩[B]\_r| ≤ C r M log(2M), C = 1.45|Φ| + 134δ^(-2)(3.45 + log\_2(1/δ)). ∎

This is the statement of the note with one explicit constant for all r and B. (The note's l is 2 log 2 · rL = 1.39 rL, consistent with this.) Checks: for r = 1 the statement is trivial; for r = M it is weaker than Theorem 2 by the factor log(2M); for fixed r it loses log(2M) against [N].

## 7. Attempts to refute

**Direct examples.** If Theorem 1 is right, the conclusion of Lemma 1 for c = c\_0 = 0.0319 must fail for every non-Sidon set in a vector space over F\_p. I checked this directly, without Proposition 2, for the natural candidates.

1. *Subspaces.* A = W∖{0}, N = |W|. Take ℓ > 4δ^(-2)log(4N) independent uniform points of H, Y the set of these points, ν their empirical measure, p = 1\_Y - |Y|/N. Then ‖p‖ ≤ 1, ∫p dν = 1 - |Y|/N → 1, and |ν̂| ≤ δ on W∖{0} with positive probability.
2. *Sums E+E of an independent set (p = 2).* Take n new letters and a symmetric matrix M with zero diagonal, entries ±1 and norm ≤ 2.1√n. p = n^(-3/2)Σ\_{i\<j}M\_ij(e\_i+e\_j) has ‖p‖ ≤ 1.05. Let ν be the law of the signs of a Gaussian vector with covariance I + 0.45n^(-1/2)M. Then ν̂(e\_i+e\_j) = (2/π)arcsin(0.45n^(-1/2)M\_ij) → 0, words of length 1 have coefficient 0, and ∫p dν ≥ (0.45/π)(1-1/n). For finite Ψ no other characters of ((Λ∪{0})+Ψ)∩W occur. So the conclusion of Lemma 1 fails for c = 0.13.
3. *|Λ∩W| slightly more than linear.* Take n = Dm independent uniform elements γ\_i of F\_2^m, random signs ε\_i, s² = 1/(2D), w = Π(1+sε\_iγ\_i). For each χ the part of ŵ(χ) that comes from products of at least two factors has second moment at most 2^(-m)(1+s²)^n ≤ (√e/2)^m < 0.825^m. So for m → ∞ all |ŵ(γ\_i)| are at most s + o(1), ∫w → 1, and for P = Σε\_iγ\_i we get ∫Pw/‖P‖ ≥ 1/(2√log 2) - o(1) = 0.60 - o(1). A union of such blocks in independent subspaces, with D → ∞ as slowly as one likes (e.g. D = log m), violates the conclusion of Lemma 1 for c = ½. It is not Sidon, and it does not have (T), in agreement with Theorem 1.
4. *Control.* For a Sidon set with constant C the conclusion holds with δ = c/C, Φ = Λ∩{0}, Ψ = {0}. With S = -A Proposition 2 gives |A| ≤ C'·C² log N, the classical bound. The proof of Theorem 1 uses (T) only through the conclusion of Lemma 1 for c = c\_0. So in vector spaces over F\_p this conclusion, for the one value c\_0, characterises the Sidon sets.

**Proves too much?** No. For (S) one has to take S = W∖{0}, and the last inequality of the proof becomes D ≤ C\_δ(1+m log p), no contradiction. Every use of (T) is in Lemma 1, where the test measures have to be small only on R+Ψ.

**Numerics (evidence, not proof; the scripts are in the folder `checks/tilde-problem-b/`).**
- `t1_duality_lp.py`: 160 random cases over F\_2^m, m ≤ 5: duality of Step 1 (difference ≤ 2·10^(-16)), λ ≥ 0, inequality (∗), and Step 1' with c\_0, c\_0/δ.
- `t3_volume.py`: exact volumes for (3.5): 540 random cases over F\_2 and F\_3, 278 of them with a nonempty set; largest quotient of the volumes 0.9992. With a mean value ≠ 0 the inequality fails (1.69), as it should.
- `t4_refute.py`: Gibbs measures on F\_2^m, 40 cases with |A| = Dm: random sets (m ≤ 16, D ≤ 64), words of length 2 and 3 and blocks of subspaces (m ≤ 18). These measures reach ∫p dν = c\_0‖p‖ with all coefficients at most 0.04/√D, also when all characters of W∖{0} are tested. For a basis (Sidon) the largest coefficient stays equal to c\_0.
- `t5_checks.py`: the probability in part (a) by enumeration of all subspaces (p = 2, 3, 5), the greedy basis inequality, k\_b(m), κ̂ and |S| in Theorem 3 for both choices of κ, the deterministic choice of Step 2', example 3 for m = 12, 16, 20 (with s² = 1/(8D)). No assertion failed.

Proposition 2 as a whole cannot be tested in a small case: if A ≠ ∅, (3.1) forces δ ≤ 2c\_0 < 0.064, so k > 7800 log(4N), and the bound is smaller than N only for N > 2·10^5.

## 8. Literature

Read on 31 December 2026, as text in a search index if nothing else is said.

- J. Bourgain, IHES/M/85/11 (Feb. 1985); displayed formulas are partly garbled in the index. The statements of the note about it are correct (Introduction and Section 6; Lemma 6; Definition 1, Proposition 16; the duality (8) and Lemma 12; Theorem 4; Corollary 6), with the exception F1. His proof of Proposition 16 has the duality and the reduction to few characters in common with Proposition 2; then it chooses random points that meet all sets {Re ψ ≤ 1/10}. There are no volumes in it.
- R. C. Blei, Trans. AMS 193 (1974), 55-65: introduction and Theorem A. See F2. The description of his theorem in the note is correct.
- Y. Katznelson, C. McGehee, *Measures and pseudomeasures on compact subsets of the line*, Math. Scand. 23 (1968), 57-68 (complete text; pp. 61 and 67 also compared with the PDF of the journal), and *Some Banach algebras associated with quotients of L¹(ℝ)*, Indiana Univ. Math. J. 21 (1971), 419-436 (introduction and list of questions). See F2 and F7. Both treat compact subsets of ℝ. The proof of Theorem I uses that transforms of measures supported near the accumulation point vary slowly; this is not available for discrete Λ. There are no volumes in it.
- C. C. Graham, O. C. McGehee, *Essays in commutative harmonic analysis* (1979): Chapter 13; abstract of Chapter 12 and the back matter on the publisher's page. The quotation is correct; the chapter also says "Perhaps A(E) = C\_0(E) whenever A(E) = B\_0(E)", and it refers to Chapter 12 for the tilde problem. Table of contents (front matter, publisher's page, open): Section 12.2 is "Subsets of Discrete Groups".
- M. Déchamps-Gondim, *Sur les compacts associés aux ensembles lacunaires, les ensembles de Sidon et quelques problèmes ouverts*, Publ. Math. d'Orsay 84-01 (1984), exposé 7: §6 (see F3) and the list of 16 open questions. The tilde problem and the problem of Pigno and Saeki are not in this list; for more lists she refers to Chapter 13 of Graham and McGehee.
- M. Déchamps-Gondim, Séminaire Bourbaki, exposé 623 (February 1984), Section 3.B (PDF, Numdam): results of Bourgain on Sidon sets up to 1984; nothing on the two problems.
- C. C. Graham, K. E. Hare, *Interpolation and Sidon sets for compact groups* (2013), back matter (publisher's page, open): the index of 18 open problems contains neither the tilde problem nor that of Pigno and Saeki.
- L. T. Ramsey, manuscript of 23 May 1995: quotation correct.
- M. Lewko, arXiv:2606.06669v1 (4 June 2026), on decompositions of Sidon sets in groups of bounded torsion: history of the criterion in F3; nothing on the tilde problem.
- S. Hartman, Colloq. Math. 54 (1987), 103-111: relative multipliers, nothing on the tilde problem.
- zbMATH Open: reviews Zbl 0565.43006 (quoted correctly) and Zbl 0625.43006 (Bourgain, LNM 1267 (1987), 151-156: for bounded groups A(Λ) is analytic, or every finite A ⊂ Λ contains a dissociate set with |A|^c elements). The second is a neighbouring result on the dichotomy problem for the same groups and could be mentioned. Searches for "tilde algebra(s)" gave only papers on closed sets in the circle and on tensor algebras (Katznelson-Körner 1974, Kaufman 1989, Saeki 1973).

No source with a solution of the tilde problem, for the Cantor group or in general, was found. A warning: an automatic summary of a search engine said that the problem "was solved affirmatively" in Trans. AMS 193 (1974), 55-65. That is Blei's paper; it treats only the sets E for which (Δ+E)∩E is finite for all finite Δ with 0 ∉ Δ, and it calls the general question open.

## 9. Not checked, not accessible

- Bourgain's paper of 1984 (Bull. Soc. Math. Belg. 36), the published version of the preprint, Chapter 12 of Graham-McGehee beyond the abstract (in particular Section 12.2), the notes of Malliavin-Brameret and Malliavin (1967) and of Katznelson and McGehee (1975) (only quoted by others), and MathSciNet were not available. A solution of the tilde problem in a source that is not open cannot be excluded.
- The page of the publisher with Blei's paper was not accessible.
- Improvements of constants or of Theorem 2 were not considered.
- No blind reconstruction of Theorem 1 was made; its deduction from Lemma 1, Proposition 2 and Lemma 3 was checked line by line.
