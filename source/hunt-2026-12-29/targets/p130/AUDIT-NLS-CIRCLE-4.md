*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (one file at that time), Sections 8 and 9; the other sections are the subject of the reports `AUDIT-NLS-CIRCLE-1.md`, `AUDIT-NLS-CIRCLE-2.md`, `AUDIT-NLS-CIRCLE-3.md`, `AUDIT-NLS-CIRCLE-5.md`, `AUDIT-NLS-CIRCLE-6.md`. The four remarks in Section 6 are carried out in the published version. In this report v1 is the audited version, and v0 is an earlier version of the same day; v0 and the author's list of the 18 small changes from v0 to v1 ("items") are not published. The programs are in `checks/nls-circle-audit-4`. sha256 of the original report: ac2b4f2d8aa6777d3c970ec592db8ed95637e09a3c3749692fd373d33f35e95d.*

# Audit 4 of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`: Sections 8 and 9

**Object.** v1, the audited version, 209 266 bytes, sha256 f50d5e5fe0cbe084bdd659a85e4d55eff4eced12f33b489ac20935b8ba968c0a (checked). The first pass was made on v0, an earlier version (sha256 48f451ed…b553, checked). I verified mechanically that v0 with the 18 replacements of the author's list of changes is v1 byte by byte. Section 8 is the same in both versions; in Section 9 only item 12 is new.

**Scope.** Sections 8 and 9 line by line, with their use in Section 10.2 and their modifications for Theorem 2 in Section 13.3. The statements of the other sections were taken as given, but I re-derived the ones on which 8 and 9 rest (end of Section 7 below). Four complete passes were made. I did not look for reports of other readers.

## 1. Verdicts (v1)

| Statement | Verdict |
|---|---|
| Lemma 8.1 | VALID |
| Section 8.2: (6.4) for n+1, completion of Prop. 6.1, (8.2) | VALID |
| Proposition 8.2 | VALID |
| Lemma 8.3 | VALID |
| Lemma 9.1 | VALID (in v0: VALID WITH MINOR FIXES; item 12 is the fix) |
| Lemma 9.2 | VALID |
| Lemma 9.3, (9.1) | VALID |
| Lemma 9.4 | VALID |
| Proposition 9.5 | VALID |
| Lemma 9.6 | VALID |
| The changes of Sections 8, 9 for Theorem 2 (Section 13.3) | VALID |
| **Sections 8 and 9 as a whole** | **VALID** |

No gap and no error was found. Section 6 contains four remarks on wording; none is needed for correctness. This is a verdict on my part only: Theorems 1 and 2 depend also on the other parts.

## 2. Item 12 of the change list (proof of Lemma 9.1), checked with care

*What was incomplete in v0.* The row of the derivative of alpha_n contains the entries |∂_{I_l} alpha_n| u_l, l ∈ S_n. From |∂_{s_l} alpha_n| ≤ Cε'/(⟨l⟩u_{n,\*}) and u_l ≤ u_n^+ alone one gets Σ_l 1/⟨l⟩, which is of size log N and not uniform in N. So a reason was missing, although the claim was true.

*The new reason.* I re-derived it.

1. ∂_m F_n, considered with half of the radius in m, satisfies [[∂_m F_n]] ≤ (2/u_{n,\*})^s [[F_n]] (Cauchy; the weights do not contain m). Lemma 4.1 bounds the composition with the flow, and (4.4) gives in the polar system |alpha_n| ≤ Cε u_n^+/u_{n,\*}. The part of alpha_n that contains letters of l ∈ Λ_n is at most Cε u_l/u_{n,\*}, and |∂_{s_l} alpha_n| ≤ Cε/(⟨l⟩u_{n,\*}) for l ∈ S_n. Cauchy's estimates in y_l, θ_l give the three bounds that are written in v1.
2. l ∈ Λ_n: at most 3Y_n entries, each ≤ Cε' u_n^+/u_{n,\*} = Cε' 2^{2g m_n}. The exponent is −0.72 + 0.0002 + 3·10^{-8} + 10^{-5} < −0.7.
3. l ∈ S_n: ∂_{θ_l} alpha_n = 0, and Σ_{l∈S_n} u_l ≤ (A/50) Σ_{|l|>Y_n} |l|^{-M} ≤ Y_n^{1−M} = 2^{−3(M−1)m_n/q} ≤ 2^{−2.9·10^7 m_n}, far below u_{n,\*} = 2^{−1.2002 m_n}. So this part of the row is ≤ Cε', uniformly in N.

The new reason is correct, complete and uniform in N. No other sum over spectators in 6.5, 9.1, 9.2 has the same defect: the entries (h∈Λ_n, l∈S_n) are ≤ Y_nε'⟨l⟩^{-2}, and the entries (h,l∈S_n) are ≤ Y_nε'/(⟨l⟩d_{hl}) with d_{hh}=1. Both are summable over l uniformly in h and N.

*Theorem 2.* By (13.5) u_l ≤ A^{1−ε}⟨l⟩^{−M+0.1}, so the sum over S_n is ≤ Y_n^{1.1−M} and the same conclusion holds. Section 13.3 does not say this (Remark 4 in Section 6).

## 3. Section 8, line by line

### Lemma 8.1

*Assumptions of the change of systems.* The series is re-expanded directly from S_{n'} to S_n. (ii) of Lemma 4.5 is (5.5), which contains u_{n,i}+3a_i. (i) holds with σ̃ = σ in all three cases of (4.8): for y_j, |α| ≤ 2·2^{−0.7x'} and ϱ ≤ 2^{−1.2(x−x')}; for z_j far–far, ϱ ≤ 1; for z_j far–close, J/u_{n',j} ≤ 2.1·2^{−gx'}. So δ is needed only to absorb r^{C(q)}. The expansion of a holomorphic function in a given system is unique and the index k does not depend on the system, so the direct change is legitimate even though the terms had been expanded in intermediate systems before.

*(8.1).* Close–close: 0.495x^- − 0.6x' ≤ (g/2+10^{-7})x', so G ≤ 10^{-4}x. Far–far: ϱ^{1/2} ≤ 2^{−0.6(x−x')} ≤ 2^{−G}. Far–close: (a_j/u_{n',j})^{1/2} ≤ C2^{−0.495x^-+0.6x'+10^{-7}x}, and it is also ≤ C. All correct.

*Cases (1)–(4)* are complete. The minimal-unit mode h of the new monomial is not in Λ_{n'}, or in Λ_{n'} but not in supp k, or in supp k and close at n, or in supp k and far at n.

* (1) One uses the pair ι=(h,h), h ∈ S_{n'}. The factor u_{n,h} cancels, and the sum over h gives #(Λ_n∖Λ_{n'}).
* (2) The letters of h in 𝔪 have index 0, so they form a power of y_h or of z_h z̄_h. For far–close the product z_h z̄_h is the polynomial J/u'+ϱỹ, so the square roots of (4.8) do no harm. Every new letter of h carries ϱ_h.
* (3) The loss is ≤ 2^{1.20021x−1.2x'}, with six letters.
* (4) h was far at n' too, because the sets Λ_n^c increase. |k_h| ≥ 2 and |k_h| = 1 are both treated. In the second case Σjk_j=0 gives h' with ⟨h'⟩ ≥ ⟨h⟩/r, also for h=0. The monotonicity and the slope ≤ q of log2(u_{n'}/u_n) are correct, and h' may be close or far.

Multiplicities, additional pairs z_j z̄_j, and several letters with the same top size are covered, since the k-letters are chosen with multiplicity |k_j| and only |k| ≥ 6 is used. For e≠∅ the weights do not decrease from S_{n'} to S_n.

*Conclusion.* max over x' of −2.385x'−4G is −1.967625x^-, and of −3.585x'−6G is −2.957625x^-, both at x'=0.825x^-. With x^- ≥ 0.999x−1 this gives −1.965x+2 and −1.75383x+3. The factors Y_n(C(q)/δ)^{C(q)}, δ ≥ δ_{n'}, are ≤ 2^{10^{-5}x} by (5.2). The needed margin is 0.175383−0.1753 = 8.3·10^{-5}. Correct.

### Section 8.2

* By (6.14), and because the difference (R_n+W_n)∘Φ_n−(R_n+W_n) is part of E_n, weak terms are carried along unchanged. An index that is weak at n+1 is weak at every earlier generation at which its support is dynamic. So the formula for W_{n+1} follows by induction.
* Lemma 8.1 (with n+1 for n) needs (6.1) for all n' ≤ n on B_{n+1}. This is proved in 6.5 without (6.4) for n+1, so there is no circularity. It is applied with σ=σ_{n+1}, and σ_{n'}−4δ_{n'}−σ_{n+1} ≥ 28δ_{n'}.
* The terms: P_0 by Lemma 5.5(b), n+1 terms E', n terms V, and V_{n+1} directly by (6.13). The sum is ≤ 2^{−0.1752m_{n+1}−1}.
* The same bound holds for [W_n]\_{strong at n+1}, whose monomials are weak at n. This is the point where a mode becomes active.
* (8.2): 0.28Δ_n−0.2448m_n ≤ −0.2m_{n+1} holds (−0.24452 against −0.2002, in units of m_n). For n=0, (6.4) is Lemma 5.5(a), and all indices with D(k)=0 are weak because 𝒜_0=∅.

### Proposition 8.2

* The norms [[R_{n,k}]] belong to B_n and do not depend on B_{n+1}; only the event "k is resonant" does. So the conditional expectation can be taken term by term.
* A resonant index has |k·Ω^{(n)}(v)| ≤ 2χ_{n+1} by 6.3(a). Indices with D(k)≠0 and no active mode are excluded by 6.3(c). Lemma 7.1 applies to all others that are strong at n.
* m_n−(1−μ/8)m_{n+1} ≤ −Δ_n+⅛(1+μ)Δ_n = −0.874875Δ_n, and 0.28−0.874875 = −0.594875 < −0.59. The part |k|>K_{n+1} has the factor e^{−3.2m_{n+1}}, since |𝔪| ≥ |k|.
* Induction x_n ≤ 2·2^{−0.1752m_n}: correct (it needs only Δ_n ≥ 3). Markov: 2·2^{−0.0027m_n}. The sum over n≥1 is ≤ 4·2^{−0.0027m_0} ≤ A^{0.002}, because 0.99·0.002 = 0.00198.
* Everything is uniform in ϑ and N.

### Lemma 8.3

* The box B_n(v) is determined by the v_j with ½a_j > 2^{−m_n}, i.e. ⟨j⟩ ≤ 2^{m_n/M} ≤ Y_n.
* J^{(n+1)} depends on ϑ only through ϑ_j, j∈Λ_n, because F_n does not contain the angles of spectators. So 𝒩(B_{n+1}) and r_n depend on ϑ_j with j∈Λ_{n−1} only.
* There are finitely many boxes and finitely many sets 𝒩. On each piece the coefficients are continuous in ϑ, and r_{n'} is a sum of suprema of continuous functions, so it is lower semicontinuous. Hence 𝔅_n is Borel up to the boundaries of boxes.
* In Section 10.2 the lemma is used for 𝔅_n (coordinates ≤ Y_n) and in the same way for the sets of (10.2) (coordinates ≤ Y_{n+1}). Null sets are harmless, since the law of (v,ϑ) is absolutely continuous. The use is correct.

## 4. Section 9, line by line

**Lemma 9.1.**

* 𝒪_{n+1} ⊂ {|I_h−J_h^{(n)}| ≤ 0.6u_{n,h}}: (¼+2^{−n−3})+2^{−0.7m_n} < 0.6, using that the polar units do not increase in n.
* Φ_n(𝒪_{n+1}) ⊂ 𝒪_n needs 2^{−n−3} ≥ 2·2^{−0.7m_n}. True for m_0 large.
* Derivatives: in the normalization |·|\_n all entries with h,l∈Λ_n are ≤ ε'. The entries with spectators are as in Section 2 above. Row sums ≤ CY_nε' ≤ ½·2^{−0.7m_n}. The minimum min(u_h,u_l) is really needed here, and it is available from the first line of (6.15).
* (b), (c): F_n does not contain θ_l, l∈S_n, and has only monomials with Σk_j=0. Correct.

**Lemma 9.2.**

* Order of composition: Ψ̂_n = Φ̂_0∘…∘Φ̂_{n−1} on 𝒪_n, u^{(0)} = Ψ_n(u^{(n)}), H_n = H_0∘Ψ_n. Consistent.
* |DΨ̂_n ξ|\_0 ≤ 2|ξ|\_n by the chain |·|\_{n'} ≤ |·|\_{n'+1}. The sets 𝒪_n are convex in (I,θ). The telescoping sum is 4·2^{−0.7m_n} per step, 8·2^{−0.7m_0} in total.
* (b): the recursion P_{n'} = DΦ̂_{n'}P_{n'+1} gives 4·2^{−0.7m_ν} at the level ν. By 9.1(b) the maps with n'<ν leave the direction ξ unchanged, so one gets 8 ≤ 16.
* (c): q = 𝒯_n(θ^{(n)}(v)), θ^{(n)}(v) converges by (6.1), and (a), (b) give q = 𝒯(x^0).
* All estimates are relative to each action: u^a_{0,h} ≤ a_h/50 ≤ (4/50)v_h. This is what (1.4) needs. The passage to polar coordinates costs only 2^{2sg m_n} (Lemma 5.3), and 0.0724−0.00002 > 0.0723.

**Lemma 9.3.** u^a_{n,h} ≤ 2^{−1.2m_n}⟨h⟩^{−q} holds for every h (close modes by definition; otherwise a_h < 2^{−(1.2+g)m_n}⟨h⟩^{−q}, also for spectators, because Λ_n^c⊂Λ_n). The segment from J^{(n)} to J^{(n+1)} lies in 𝒫_{Q_n}(v). The bracket is ≤ C2^{−1.9m_n}/⟨j⟩, and the e_n-terms are ≤ CY_n2^{−2.448m_n}/⟨j⟩ and ≤ C2^{(−2.448+2g)m_n}. (9.1) follows from (6.6), or directly from Lemma 5.4 and Σ_n 2^{−1.8m_n}.

**Lemma 9.4.** For n ≥ n_N all modes are active, S_n=∅, W_n=0 and all V^{(l)} vanish. |X_{R_n}|\_n ≤ C2^{−1.725m_n+2gm_n}; the last component comes from ∂_mR_n. The transformation is canonical in the extended phase space; since ṁ=0, the missing column ∂_mΨ̂_n does not matter. Uniform convergence of 𝒯̂_n, the Lipschitz bound 9.2(b) and Ω^{(n)}→ω (N fixed) give locally uniform convergence of y_n(t), and the integrated equation passes to the limit.

**Proposition 9.5.**

* (a) I re-derived the phase algebra. With θ^0 = θ+a_1(θ)1 one has a_1(θ^0+tω) = a_1(θ+tω̂) and a_1(θ^0)=a_1(θ). So e^{−iθ_\*(t)}w(t) = Ξ(𝒯(θ+tω̂+a_1(θ+tω̂)1);m) = 𝒦(θ+tω̂). Lemma 2.2 applies because θ_\*(0)=0 and m = **m**(w(0)). For x = x^0−a_1(x^0)1 one gets 𝒦(x) = Ξ(q;m) = u^0. In Section 10 q = Ξ^{−1}(**u**_N;**m**(**u**_N)), so u^0 is exactly the given initial value. I also confirmed the algebra numerically (Section 8, test 3).
* (b) The bound C·2^{−0.7m_0} ≤ A^{0.7} is correct since 0.7/0.99 > 0.7. ζ_j/v_j^{1/2} = O(A/⟨j⟩), and Cauchy's estimate on complex lines gives the Lipschitz bound with a constant independent of N.
* (c) The argument with M'=M/2 is correct. For fixed j, ε_j(L) is a combination of 2^{−0.7m_ν(L)}, L^{−M/4} and ⟨j⟩^{M/4}; it does not depend on N, v, ϑ.
* (d) is (9.1).

**Lemma 9.6.** 2|k|·C(f)·Σ_ib_{n+1,i} ≤ ¼χ_{n+1} as in 6.3(a), and 4|k|2^{−1.8m_n} ≤ ¼χ_{n+1} because (1−μ/8)(1+μ) < 1.8. Correct. The lemma treats the combination with Ω_\*, so Σk_j≠0 is included.

**Theorem 2 (Section 13.3).** (13.6) is right (−0.989990097m_n+0.00003 ≤ −0.98999m_n). With it (8.1) holds with the same G; in the first case the loss is ≤ 0.6·10^{-4}x. Weak indices have ā_j<2^{−0.99m_{n−1}} and ⟨j⟩ ≤ Y_{n'}, as (13.6) requires. In Section 9 (13.7) replaces the comparison of the polar units, with the harmless factor A^{−2ε}Y_n^4. In 9.5(c), ε_j(L) may depend on the fixed sequence s, and this is sufficient in 10.3. It is indeed nowhere used in 8 and 9 that Λ_n^c is an interval.

## 5. Second derivation of the most critical step (Lemma 8.1)

This derivation makes no distinction between close and far modes. x=m_n, x^-=m_{n−1}, x'=m_{n'}, τ=2·10^{-7}x, u'(w)=u_{n'}(w), u(w)=u_n(w), (y)_+=max(y,0).

**(A) One formula for all letters.** Put b'\_j=max(u_{n',j},a_j), b_j=max(u_{n,j},a_j), θ_j=(b_j/b'\_j)^{1/2} ≤ 1. By (4.8) a k-letter of the mode j, expanded in the letters of S_n, has s-sum ≤ (Cθ_j)^s e^{sσ}. Indeed θ_j = 1 for close–close, (u_{n,j}/u_{n',j})^{1/2} for far–far, and (a_j/u_{n',j})^{1/2} for far–close.

**(B) Bound for θ_j.** Let j∈supp k, k weak at n−1, w=⟨j⟩. Put β(w)=max(2^{−0.99x^-+τ}w^{−q}, 2^{−2.4x}).

* b_j ≤ β(w): if j is close at n, a_j<2^{−0.99x^-} and w^q ≤ 2^τ by (5.3); if j is far at n, b_j=u(w).
* b'\_j ≥ u_{n',j} ≥ 2^{−2gx'}u'(w).

Hence θ_j² ≤ 2^{2gx'−Φ(w)}, Φ=log2(u'/β). As a function of log2 w, Φ is constant, then has slope q, then is constant. So Φ is nondecreasing, has slope ≤ q, and Φ ≥ Φ(1)=0.99x^-−1.2x'−τ.

**(C) Loss of the unit.** Let h∈supp k be the mode of minimal unit of the new monomial. Then u_{n'}(A)/u_{n,h} ≤ u_{n',h}/u_{n,h} ≤ 2^{2gx+φ(w_h)}, φ=log2(u'/u), and φ ≤ Φ+1.2x−0.99x^-+τ, since β/u ≤ 2^{1.2x−0.99x^-+τ}.

**(D) Compensation by two letters.** If |k_h|≥2, take two k-letters of h. If |k_h|=1, take h and h' ∈ supp k with ⟨h'⟩ ≥ ⟨h⟩/r. By monotonicity and slope θ_hθ_{h'} ≤ r^{q/2}2^{2gx'−Φ(w_h)}. With (C) the dependence on w_h cancels:

(u_{n'}(A)/u_{n,h})·θ_hθ_{h'} ≤ r^{q/2}·2^{1.2x−0.99x^-+τ+2gx+2gx'}.

**(E) Four further k-letters** (|k|≥6) give ≤ 2^{4gx'+2τ−2(0.99x^-−1.2x')_+}.

**(F) Sum of the exponents.** The old coefficients divided by their weights are ≤ 2^{−2.385x'}. Since −2.385t−2(0.99−1.2t)_+ ≤ −1.967625 for 0≤t≤1 (maximum at t=0.825), the new ones are at most C(q)r^{q/2} times 2^E with

E ≤ −1.967625x^- + 1.2x − 0.99x^- + 8gx + 3τ ≤ (1.2−2.957625·0.999+0.0008006)x+3 ≤ −1.75386x+3.

**(G) h∉supp k.** Nothing is lost. If h∈Λ_{n'}, the letters of h have index 0 and I_h−J_h^{(n')} = (J_h^{(n)}−J_h^{(n')})+u_{n,h}ỹ_h, so each new letter of h brings u_{n,h}/u_{n',h}. If h∉Λ_{n'}, a new letter of h comes with u_{n,h}∂_{s_h}, and ω_{(h,h)}(A,{1})=1/⟨h⟩≤1. All six k-letters remain, and the exponent is ≤ −1.965x+2. The same holds for e≠∅.

**(H) Norms.** Taking s-th powers, summing over h (factor ≤ 4Y_n) and absorbing r^{C(q)} in e^{sδr}, one gets [[P_w]]\_{n,σ} ≤ (C(q)/δ)^{C(q)}4Y_n2^{−0.175386x+1} ≤ 2^{−0.1753x}. ∎

For Theorem 2 one replaces 0.99 by 0.98999 and gets −1.75383x. The result agrees with the text (−1.75383x), and the critical ratio x'=0.825x^- is the same.

**In absolute terms.** In the original variables a weak term born at the generation n' has a coefficient of size at most about 2^{0.015x'}∏⟨j⟩^{q/2}, i.e. essentially O(1). At the generation n it carries six amplitudes ≤ 2^{−0.495x^-}, and it is divided by a unit ≈ 2^{−1.2x}: −2.97+1.2+0.0125 ≈ −1.757. This is why the bound is almost the one of the initial terms in Lemma 5.5(b) (−1.7668). With four letters it would be −1.98+1.2 = −0.78, and (6.4) would fail.

## 6. Remarks on wording (optional; not needed for correctness)

1. *Lemma 8.3.* For different ϑ the functions F_{n'} have different domains, so "continuous functions of ϑ" deserves one sentence. Suggested: "On 𝐓_{n'} all choices are fixed, and by the recursion of Section 6 and Lemmas 4.1–4.5 the coefficients in S_{n'} are uniformly convergent series of products of earlier coefficients and of the functions J^{(i)}(v), i≤n'; so they are continuous in ϑ by induction."
2. *Lemma 9.1.* "∂_m costs the factor 1/u_{n,\*}": add "(with half of the radius in m)".
3. *Lemma 9.4.* "H_0∘Ψ_n=H_n": add "for all m near m(v)". It is used for the component θ̇_\*=∂_mH and is true by construction.
4. *Section 13.3, paragraph on Section 9.* Add: "Σ_{l∈S_n}u_l ≤ u_{n,\*} remains true by (13.5)."

## 7. Answers to eight groups of questions, (a) to (h)

**(a)** Lemma 8.1: exponents re-derived twice by hand and by linear programming over all type combinations. Six letters are needed. See Sections 3 and 5.

**(b)** (6.4) and (8.2) are correct. New strong terms are ≤ 2^{−0.1752m_{n+1}} when a mode becomes active. The box is good if r_{n+1} ≤ 2^{−0.1725m_{n+1}}, and the difference 0.0027 is what Markov's inequality uses.

**(c)** Good set, summability, measurability, dependence on coordinates ≤ Y_n, use in Section 10: correct.

**(d)** Domains, order, uniform convergence, polar coordinates, relative estimates: correct.

**(e)** Frequencies, linear flow, θ_\* and the phase factor: correct.

**(f)** The Galerkin solution has the given initial value; (b), (c) are uniform in N.

**(g)** All k∈Z^Z_fin∖{0} are treated, not only those of one generation. For each k one generation n_ι is chosen, so late that supp k and the mode i'=L_ι∉supp k are active. Lemma 7.2 (both cases re-derived) bounds the probability also for Σk_j≠0, and Lemma 9.6 transfers the lower bound to ω̂. The bound ½χ_{n_ι+1} does not depend on N, so it survives the limit.

**(h) Does the argument prove too much?** I found no contradiction.

* *f(y)=by.* The equation is integrable, and small data are known to lie on tori. The claims (1.4), (1.5) are consistent with the known form n²+2bm−b|u_n|²+… of the frequencies.
* *Exact resonances.* Take k with modes 2,2,−1 against 0,0,3: Σk_n=Σnk_n=Σn²k_n=0. An exact computation of the second order normal form shows that the coefficient of this monomial (and of all other reduced resonant sextic monomials with |n|≤3) is 0 for the cubic equation, as integrability demands, while the quintic term gives 3f_2 (12f_2 for −3,1,2 against −2,−1,3). For data with k·ω=0 one expects a pendulum, in which the actions move by a relative amount of order A^{1/2}, not A. This is a heuristic statement; I have not written out a proof, but the simulation in Section 8, item 6 agrees with it. So a statement for all data with a bound o(A^{1/2}) should be false. The theorem does not claim it: the actual exceptional sets have probability of order A^{1/2} per resonance, far below the allowed A^{1/1000}.
* *Where the proof stops for such data.* D(k)=0, so k is weak until one of its modes is active, then strong, but |k·Ω^{(n)}(c)|<χ_{n+1} at every generation. The term is never removed. Its coefficient stays ≈A³ while the unit shrinks like 2^{−1.2m_n}, so r_n ≳ 2^{−0.297m_0+0.12m_n}, which exceeds 2^{−0.1725m_n} once m_n>1.016m_0 (about 16 generations). The box is then not good. So the exceptional data are excluded in Prop. 8.2 through Lemma 7.1, as it should be.
* *First-order count.* For a resonant k with top mode h, |δI_h| ≤ A^{1/2}I_h fails with probability ≲ A^{−1/2}ε_k/(a_h a_max), where ε_k=∏a_j^{|k_j|/2} and a_max is the largest action in k. The letters h, h' give a_h. Of the other four, two give ≤ a_max, and by Lemma 3.2(b) two more can be chosen ≥ ch^{1/2}. The result is ≲ A^{1/2}h^{−M/2}, summable over k. With only four letters it is O(A^{−1/2}), i.e. useless. This agrees with the need for six letters and with the remark on the Dirichlet problem in Section 11.

**Statements outside my part.** While judging their use I re-derived Lemmas 2.1, 2.2, all of Sections 3 to 7, Section 10 and Sections 13.1–13.3. I found no error there. This was a check for my purposes and does not replace the other audits.

## 8. Computations (illustrations and exact checks; not part of a proof)

1. `exponents_8_9.py`: the exponent inequalities used in Sections 8, 9 and 10.2, in exact rational arithmetic, for Theorems 1 and 2. All 25 hold.
2. `lp_lemma81.py`: maximum of the exponent of Lemma 8.1 over all combinations of types and modes of six k-letters, with the momentum and activity constraints. Maximum −1.754389 (text −1.75383). With four letters −0.7778. `second_derivation_check.py`: the inequalities of Section 5 in exact arithmetic. `random_lemma81.py`: 450 000 random explicit monomials with exact expansions (4.8); worst exponent −1.7563.
3. `test_phase.py`: four modes, two m-dependent transformations; 𝒦(θ+tω̂) solves the reduced system with residual about 10^{-9}. Without the phase a_1 the residual is 7·10^{-2}.
4. `sextic.py`: exact resonant sextic coefficients (Section 7(h)).
5. `check_item12.py`: exponents of item 12. (A script for the completeness of the change list needs unpublished files and is not published.)
6. `nls_sim.cpp` (illustration for 7(h); M=0 and A is not small, so this is not a test of the theorem): Galerkin system with the modes −2,…,2, f(y)=y+2y², all a_n=A, time 5/A², three data for each A. Here k=2e_1+e_{−2}−2e_{−1}−e_2, and k·ω=−k·I to leading order. The table gives the largest relative change of an action.

| A | 0.004 | 0.002 | 0.001 | 0.0005 | 0.00025 |
|---|---|---|---|---|---|
| data with k·I=0 | 0.18–0.19 | 0.13–0.14 | 0.090–0.099 | 0.064–0.070 | 0.045–0.049 |
| data with 0.6A ≤ abs(k·I) ≤ 0.9A | 0.13–0.20 | 0.067–0.090 | 0.032–0.051 | 0.016–0.028 | not computed |

The first row is 2.8–3.1 times A^{1/2} (the pendulum estimate is 2.7 A^{1/2}). The second row is 31–56 times A.

The output of items 1–5 is in `TEST-OUTPUT.txt`, the output of item 6 in `sim2.out` and `sim3.out`.

## 9. Not checked

The bibliographic statements of Section 12, and the comments in Sections 1.2 and 11 as such. The size of A_\*(f,M) was not computed; only its existence was checked, together with the fact that it does not depend on N, n, v, ϑ (and, for Theorem 2, on s).
