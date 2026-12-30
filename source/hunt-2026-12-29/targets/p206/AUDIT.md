*Written by an independent AI agent (Grok Bot using Grok Build) about the first version of the proofs, a working note of 29 December 2026. No human has checked it. The corrections that this report asks for are made in the paper `papers/p206-signs-winding-number-rigidity.tex`. Of the additions A1 to A6 only A1 (a second proof of Theorem A) is used there. A few passages of the paper were written after this report (the last step of its Section 4 and shorter arguments in Sections 2 and 5); they were read again by the agent that put the paper here.*

# Audit: P206 (signs and the winding number), two rigidity theorems

Referee report, 29 December 2026. Object: `RESULT.md`, sha256
`0be9e82c74f199201995c521dc1f78cb713810b69b328255308ebe0972722301` (copied first; the hash agrees).
Section, formula and lemma numbers are those of the manuscript. References are listed in Section 10.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Theorem A | **VALID** |
| Theorem B, case (B1) | **VALID** |
| Theorem B, case (B2) | **VALID** |
| Corollary, items 1 and 2 | **VALID** |

I re-derived every step by hand and found no mathematical error. The findings in Section 5 concern the strength of
two statements, wording and credit; none of them affects a proof. (B2) depends on one quoted lemma (curve selection,
[V, Lemma 2.2.3]); I read it in the source, it is quoted correctly and its hypotheses hold. Section 9 contains six
additions of my own (A1-A4 extend the theorems, A5-A6 show limits), with proofs. They have not been refereed.

## 2. Theorem A, step by step

- **Step 1.** On `[kπ,(k+1)π]`, `m(ψ) = 2|sin(ψ/2)|` is monotone, `|m'| = |cos(ψ/2)|`, `H' = 2cos²(ψ/2) ≤ 2|m'|`. The
  subdivision exists by uniform continuity. So `H` is BV and `|dH| ≤ 2|d|p|| ≤ 2|dp|`. Correct.
- **Fact.** Correct; continuity of `q` (no atoms) is used.
- **`0<|p|<2`.** `ψ ∉ πZ`, so `ψ` is a smooth function of `|p|` on compact intervals, and `f = p/(e^{iψ}-1)` is BV there.
  The computation `Im((f̄+ḡ)dp) = (1+cos ψ)dψ = dH` is correct. The open set is a countable union of such intervals.
- **`p=0`.** `{p=0} ⊂ {Re p=0} ∩ {Im p=0}`, so the Fact gives `|dp|({p=0}) = 0`, and then `|dH| ≤ 2|dp|` applies. Correct.
- **`|p|=2`.** `f̄+ḡ = 0`, and `H = ψ ∈ π+2πZ` takes finitely many values on `[0,1]`; the Fact for `H` applies. Correct.
- **Step 3.** Uniform convergence against the finite measure `dp`; `∫e(-nx)dp = 2πi n p^(n)`; the cross terms
  `conj(f^)g^ - f^conj(g^)` are purely imaginary and only real parts enter. Correct.

The equality `|f^| = |g^|` is used only in the last line. So (2.1) is proved for all continuous `f,g: T → S¹` for which
`g - cf(·+s)` has bounded variation (Finding 1).

## 3. Theorem B, step by step

**(B1).** The identities for `u, v, w`, the one-sided spectra, `(1-b̄)uw = iq`, `x_1+x_2 = 1-2κq` and
`x_1x_2 = q²/|1-b|²` are correct. Exceptional cases:
- `q ≡ 0`: `A(D)` is an integral domain, so `g = bf` or `g = f`, and both sides of (1.1) are `0`.
- Common zeros of `u` and `w` on `T` cannot occur: `x_1 = 0` forces `q = 0` and `x_2 = 1`.
- `Δ ≡ 0` is trivial. If `Δ ≢ 0`, its zeros have even order since `Δ = (x_1-x_2)² ≥ 0`, and `±√Δ` is Lipschitz whether
  or not the sign changes at a zero.
- Near a zero of `u` on `T`: `Δ = 1`, `x_2` is analytic, `x_1 = q²/(|1-b|²x_2)`; this gives `|h_1| = |R_1|ϕ_1`.

The factorization is correct: the inner factor of the non-zero polynomial `h_1h_2` is a finite Blaschke product, and
nonnegative singular measures with sum `0` vanish. `L̃ ∈ W^{1,p}` for all `p<∞` gives `C^α` for all `α<1`. Lemma 1 is
correct, with error `O((1-r)^{3α-1})`.

**(B2).**
- *Reductions (4.1).* The four 2-periodic sign sequences are `±1`, `±(-1)^n`, so the three cases are complete. After
  multiplication by `e(x)` the new right side of (1.1) is the old one plus `Σ_{|n|<N}(|g^|²-|f^|²)`. This is `0` by
  Parseval, since the moduli agree for `|n| ≥ N`. Correct.
- *(4.2), (4.3).* Correct; `ρ` is real and `ρ^(n) = 0` for `n ≤ -4N`, so it is a trigonometric polynomial.
- *Lemma 2.* All cases are correct: `ρ ≡ 0`; `w_0 ≠ 0`; `w_0 = 0 ≠ u_0`; `u_0 = w_0 = 0`. In the last case `z_0 ∉ Z` forces
  `ρ_1 ≡ 0`, and the sign of `W` is constant because `V∩D` is connected. So identically vanishing `u`, `v` or `P` and
  common zeros are covered.
- *(4.5).* Correct (also checked symbolically by computer algebra).
- *Lemma 3.* `K` and `A` are bounded and given by functions analytic near the closed ball `B`, so curve selection applies.
  If `x(τ)` is constant, (4.6) makes `𝖦` constant along the arc, which already contradicts `γ(τ) ∈ A`. If it is strictly
  monotone, `∫|x'| = |x(τ)-x_1|` gives the contradiction. Correct.
- *4.5 (a)-(d).* Correct. In (d), the top-order term scales like `(1-r)^{-1-k}`, lower orders and other points are smaller,
  and (c) excludes this for every `k ≥ 0`.

*Remark.* (B2) cannot be reduced to Lemma 1 as (B1) can. (4.1) with `N=1` has solutions of arbitrarily low Hölder
regularity: `g = f(·+1/2)` with `(f(x)-f(x+1/2))/2 = -e(-x)·conj(K(e(2x)))`, where `K ∈ A(D)` is zero-free, `|K| ≤ 1` with equality only
at `1`, and `|K|` is rough. So the longer argument of Section 4 is really needed.

## 4. Corollary

Item 1 follows from Theorem B; the case `f^(n) = 0` is harmless because the relation is then `0 = 0`. Item 2 follows
from Theorem A with `(c,s) = (1,0), (-1,0), (1,1/2), (-1,1/2)`. Both are correct. Item 2 can be strengthened (Finding 2).

## 5. Findings

1. **[minor; Theorem A, used in Section 3 and 4.1]** The cases `a=b` and `ε⁺=ε⁻` use (2.1) for maps that are not a pair, so
   they use more than Theorem A states. *Corrected text:* "**Theorem A.** Let `f,g: T → S¹` be continuous and let
   `g - cf(·+s)` have bounded variation for some `c ∈ S¹`, `s ∈ T`. Then
   `wind g - wind f = lim_{r→1} Σ n r^{|n|}(|g^(n)|²-|f^(n)|²)`. In particular `wind f = wind g` for a pair."
2. **[minor; Corollary, item 2]** The proof gives more, since `H¹(T) ⊂ BV`. *Corrected text:* "In particular
   `Σ_{λ_n=1} n²|f^(n)|² = Σ_{λ_n=-1} n²|f^(n)|² = ∞`, and the same for the sets `λ_n = ±(-1)^n`." This implies the
   stated `ℓ¹` version.
3. **[credit; "What was known"]** Up to its last equality sign, the only place where equal moduli are used, the final display in the
   proof of [E, Theorem 1] is (1.1) for *every* periodic phase sequence that is the same at both ends. The present text
   credits only the statement for pairs. The P206 files come from commit a9f156d (14 December 2026); 6888100 is the later head of the repository.
4. **[credit; Sections 1 and 6]** [TZ] is described as "equal moduli, no signs". Their pair also satisfies `f^(n) = g^(n)`
   for all `n ∉ 6Z` [TZ, Theorem 1.1], which bears directly on Theorem B, and [TZ, Theorem 1.2(i)] is a sharp positive
   result (`f ∈ C^α`, `g ∈ C^β`, `β ≤ α`: equal moduli force equal winding numbers iff `2α+β > 1`). Both should be stated.
5. **[credit; Section 1]** (2.1) with `f ≡ 1` is Korevaar's positive result for Abel means on `C∩BV`, as reported in [K]
   and [BK]. Say that (2.1) contains it.
6. **[minor; Section 5]** The value `0.99998` is no evidence for the theorem. For smooth maps `wind f = Σ n|f^(n)|²`, so
   (1.1) holds automatically. An exact example that (1.1) is not vacuous: `f = e(x)`, `g = 1`, `N = 2`.
7. **[cosmetic; Section 3]** Add that a polynomial whose zeros all lie on `T` is outer, and that inner factors are unique up
   to a unimodular constant.
8. **[cosmetic; 4.5(a)]** Say that (4.5) is applied with `w` replaced by `conj(P_r*v) = P_r*w`.
9. **[cosmetic; notation]** `κ` (constant in Section 3, path in Lemma 3), `ε` (signs, small number), `c`, `P` and `P_r`,
   and `h_0,h_1` (parity) and `h_1,h_2` (Section 3) are used twice.
10. **[optional]** Section 2 can be replaced by half a page without measure theory; see A1 below.

## 6. Numerical tests (evidence only; scripts in `num/`)

- **Theorem A.** Four examples with `f` of Weierstrass type (Hölder exponents 0.10-0.25, numerical variation up to about
  7000), `Var(p)` between 6 and 20. True differences `1, -3, 2, 1`; the sum in (2.1) at `1-r = 2^{-14}` is
  `0.999858, -2.999848, 1.999292, 0.998925`, with error `O(1-r)`. `∫Im((f̄+ḡ)dp) = H(x)-H(0)` holds up to `5·10^{-7}`.
- **(B1).** 20 examples built from `uw = iq/(1-b̄)`, with general `b`, Blaschke factors, and sign changes or kinks at zeros of
  `Δ`. All agree with (1.1). Four have different winding numbers `(1,0), (3,2), (1,0), (2,1)` and infinite spectrum
  at both ends; the finite sum is `-1.0000000000`.
- **(B2).** Eleven non-trivial solutions of (4.1) by Gauss-Newton (`N = 2,3,4`; `P`, `ρ` non-zero, `u`, `w` with frequencies
  beyond `N`). `ρ` is real up to `2·10^{-15}`, with spectrum in `(-4N,4N)` up to `10^{-9}`; (1.1) holds to 9 digits. All have
  equal winding numbers. A separate search for different ones, started near `e(kx), e(lx)` with `k ≠ l`, found none.
- **Limit of these tests.** Solutions of (B1), and those found for (B2), are regular enough that (1.1) is automatic for
  them. These tests check the algebra, not the hard step. Only the test of Theorem A uses really rough maps.

## 7. What happens when a hypothesis is dropped

- **`|f| = |g| = 1` dropped:** false. `f = 1+0.9z+0.9z²`, `g = 1-0.9z-0.9z²` (`z = e(x)`) have no zeros on `T`, `g^ = ±f^`, and winding
  numbers `0` and `1` (zeros of `f`: `|z|² = 1/0.9`; zeros of `g`: `2/3` and `-5/3`). It is false even if `|f|` and `|g|` are
  uniformly as close to `1` as one likes (A5).
- **BV dropped in Theorem A:** false by [BK]. It is even false with `C^{1/3}` in place of BV [TZ, Theorem 1.1, `α = 1/3`].
- **"Outside a finite set" dropped in Theorem B:** false with the exceptional set `6Z`, even for `C^{1/3}` maps [TZ, Theorem 1.1],
  and false for suitable arbitrarily sparse sets with non-real phases [E, Theorem 2].
- **Hypothesis at one end only:** I found neither a proof nor a counterexample.

## 8. Novelty and credit

*Not new:* `wind f = Σ n|f^|²` on `H^{1/2}`; Lemma 1 (Kahane); the sign question [BK, Introduction]; rigidity for a
pattern that is periodic and the same at both ends [E, Theorem 1].

*New, as far as I could find:*
- **Theorem A.** For two maps that are only continuous I found nothing beyond a difference that is a trigonometric polynomial
  [E, Theorem 1] or `C¹` and semialgebraic ([E, Lemma 4] with a `1×1` matrix). Korevaar treats one map. [TZ, Theorem 1.2(i)] needs
  Hölder exponents of `f` and `g` themselves.
- **(B1) with `a ≠ b`, and (B2) with `ε⁻ ≠ ε⁺`.** No source I read allows different patterns at `+∞` and `-∞`.
- **The corollary** in the same range. It is a restriction on solutions of the Bourgain-Kozma sign question, not an answer.

Brezis's Open Problem 5.5 (as quoted in [TZ]) concerns equal moduli under regularity assumptions, not signs.
Bourgain-Kahane concerns one map with one-sided decay. Neither overlaps with Theorems A and B. Searches in arXiv, Crossref,
zbMATH Open and OpenAlex (citing works of [BK], [BKah], Korevaar and Brezis) gave nothing closer. This is
not a proof of novelty.

## 9. Additions of the referee (my own; with proofs, not refereed)

### A1. A shorter proof of Theorem A and a new Hölder range

Let `F = cf(·+s)`, `p = g-F`, `d = wind g - wind f`, `O_t(x) = max{|p(y)-p(y')| : y,y' ∈ [x,x+t]}`, `D_t(x) = |F(x+t)-F(x)|`.

**Proposition.** With an absolute constant `C`, for all small `t>0`,
```
| 2πd - (1/t) Σ_n (|g^(n)|²-|f^(n)|²) sin(2πnt) |  ≤  (C/t) ∫_0^1 ( O_t D_t² + O_t^{3/2} ) dx.
```
*Proof.* Let `φ_F, φ_g` be lifts, `ψ = φ_g-φ_F`, `Δh(x) = h(x+t)-h(x)`, `k(y) = y - sin y`. Then `∫_0^1 Δψ = 2πdt` and
`∫ sin(Δφ_g) = Im ∫ g(x+t)conj(g(x))dx = Σ|g^(n)|² sin(2πnt)`; the same for `F`. So `t` times the left side is
`|∫[k(Δφ_g)-k(Δφ_F)]|`, and as `0 ≤ k'(y) ≤ y²/2` the integrand is at most `|Δψ|(|Δφ_F|²+|Δψ|²)`. Take `t` so small that all
increments over intervals of length `≤ t` are `≤ 1`. Let `J = ψ([x,x+t])` and `m(y) = 2|sin(y/2)|`, so `|p| = m(ψ)` and
`osc_J m ≤ O_t(x)`.
(α) If `J` has distance `≥ 1` from `π+2πZ`, then `|m'| ≥ sin(1/2)` on `J` off `2πZ`, so `|Δψ| ≤ |J| ≤ 5O_t`. As
`|Δφ_F| ≤ (π/2)D_t`, the integrand is `≤ C(O_tD_t²+O_t³)`.
(β) Otherwise `J` lies within `2` of a point `π+2πk`, where `m = 2cos(η/2)`, `η = y-π-2πk`. Then `osc_J m ≥ |J|²/(4π²)`, so
`|J| ≤ 2πO_t^{1/2}`. As `F = p/(e^{iψ}-1)` with `|e^{iψ}-1| ≥ 2cos 1 > 1`, also `D_t ≤ O_t+|J| ≤ CO_t^{1/2}`; the integrand is
`≤ CO_t^{3/2}`. Finally `O_t ≤ 4`, so `O_t³ ≤ 8O_t^{3/2}`. ∎

- *`p ∈ BV`:* `∫O_t ≤ ∫|dp|([x,x+t])dx = t·Var(p)`, and `sup O_t, sup D_t → 0`, so the right side tends to `0`. This is Theorem A,
  and (2.1) with the factor `sin(2πnt)/(2πnt)` instead of `r^{|n|}`; in Sections 3 and 4.1 the sums are finite, so nothing changes.
- *New range:* if `p ∈ C^γ`, `f ∈ C^α`, `γ > 2/3` and `2α+γ > 1`, the right side is `O(t^{γ+2α-1}+t^{3γ/2-1}) → 0`. So such pairs
  have equal winding numbers. For `α ≤ 1/3`, `γ < 1` this follows neither from Theorem A nor from [TZ, Theorem 1.2]. I do
  not know whether `γ > 2/3` is necessary.

Credit: the start (`2πkt = ∫Δφ`, comparison of `y` with `sin y`) is the estimate (6.1) of [TZ], after Kahane and Brezis. New is
the pointwise comparison of the two maps, which puts an increment of `p` into the error.

### A2. Periodic phases of any period, with a BV remainder

**Proposition.** Let `μ` be a `q`-periodic sequence in `S¹`, `T_μf = Σ μ_n f^(n)e(nx)`, `f,g: T → S¹` continuous, and let
`p = g-T_μf` be BV. Then `wind g - wind f = lim_{r→1} Σ n r^{|n|}(|g^(n)|²-|f^(n)|²)`. (`q=1` is Theorem A; `p` a
trigonometric polynomial is [E, Theorem 1].)

*Proof.* Let `F = (f(x+j/q))_{0≤j<q}`, `G` likewise, `X = UF` with the unitary circulant matrix `U` of `T_μ`, `P = G-X`, and
`⟨a,b⟩ = Σ ā_jb_j`. The set `K = {(P,z) : z ∈ (S¹)^q, Uz+P ∈ (S¹)^q}` is real algebraic. Near a point of `K` let
`h = Σ_j(arg(Uz+P)_j - arg z_j) - Im⟨P,Uz⟩`. Along `C¹` arcs in `K`, with `X = Uz`, `dh = Im⟨2X+P,dP⟩`.

(∗) *For `κ_0 = (P_0,z_0) ∈ K`, `X_0 = Uz_0`, `ε>0` and all `κ ∈ K` near `κ_0`:
`|h(κ)-h(κ_0)-Im⟨2X_0+P_0,P-P_0⟩| ≤ ε|P-P_0|`.* Otherwise curve selection gives an analytic arc in `K` from `κ_0` that violates
this for `τ>0`. If `P` is constant on it, then `h` is constant: no violation. If not, `P(τ)-P_0 = τ^k(a+O(τ))` with `a ≠ 0`, so
`∫_0^τ|P'| ≤ C|P(τ)-P_0|`, and the left side is `|∫_0^τ Im⟨2X+P-2X_0-P_0,dP⟩| = o(1)|P(τ)-P_0|`: contradiction.

Let `H(x) = Σ_j(φ_g-φ_f)(x+j/q) - Im⟨P,X⟩`. By (∗) each `x` has a `δ(x)>0` such that
`|H(y)-H(x)-Im⟨(2X+P)(x),P(y)-P(x)⟩| ≤ ε|P(y)-P(x)|` for `|y-x|<δ(x)`. Cousin's lemma gives partitions of `[0,1]` of arbitrarily small mesh with
tags `t_i ∈ [x_{i-1},x_i] ⊂ (t_i-δ(t_i),t_i+δ(t_i))`. Hence `|H(1)-H(0)-Σ Im⟨(2X+P)(t_i),P(x_i)-P(x_{i-1})⟩| ≤ ε Var(P)`. So
`2πq(wind g-wind f) = ∫_0^1 Im⟨G+X,dP⟩ = q Im∫conj(g+T_μf)dp`, and Step 3 of the manuscript with `T_μf` for `f` finishes the proof. ∎

*Consequence.* If `f,g` answer the sign question, then `Σ_{λ_n≠ε_n} n²|f^(n)|² = ∞` for **every** periodic sign sequence `ε`,
of any period.

### A3. (B1) with infinite exceptional sets

**Proposition.** Let `a ≠ b` in `S¹`, `P_+` and `P_-` the projections onto `n ≥ 0` and `n < 0`, `f,g: T → S¹` continuous, and
`p = g-aP_+f-bP_-f ∈ C^β` with `2/3<β<1`. Then `f,g ∈ C^{β/2}` and
`wind g-wind f = lim_{r→1} Σ n r^{2|n|}(|g^(n)|²-|f^(n)|²)`, which is `0` for a pair. Example: `g^(n) = af^(n)` (`n ≥ 0`),
`bf^(n)` (`n<0`) off a set `E` with `Σ_E |n|^β|f^(n)| < ∞` (moduli equal on `E`).

*Proof.* Let `a=1`, `c_1 = 1/(1-b)`, and `u, v, w, q, x_1, x_2, κ, Δ` as in Section 3. Then `u = U+c_1p`, `w = W-c̄_1p̄` with
`U = P_+f` and `W = conj(P_-f)` in `A(D)` (continuous, since `u, w, p` are), and `(1-b̄)uw = iq` with `q` real and continuous.

(1) *If `h ∈ C^β`, `Y ∈ A(D)`, then `P_-(hY) ∈ C^β`.* The function `Φ(z) = Σ_{n<0}(hY)^(n)z̄^{|n|}` satisfies
`∂_{z̄}Φ(z) = ∫h(y)Y(y)e(y)(1-z̄e(y))^{-2}dy`. The integral vanishes for `h ≡ 1` (only frequencies `≥ 1` occur), so
`|∂_{z̄}Φ(re(x))| ≤ C∫|h(y)-h(x)||1-re(y-x)|^{-2}dy ≤ C(1-r)^{β-1}`; use Hardy-Littlewood. Applied to
`uw = UW+c_1pW-c̄_1p̄U-|c_1|²|p|²` this gives `P_-q ∈ C^β`, so `q = 2Re P_-q+q^(0) ∈ C^β`.

(2) `δ = x_1-x_2` is continuous and `δ² = Δ ∈ C^β`. If `δ(y),δ(y')` have the same sign, `|δ(y)-δ(y')|² ≤ |Δ(y)-Δ(y')|`; otherwise compare
both with a zero in between. So `δ`, `x_1`, `x_2` are in `C^{β/2}`.

(3) `|u|+|w| ≥ |f| = 1`, so `T` is covered by `{|u|>1/3}` and `{|w|>1/3}`. Let `|u|>1/3` on an arc `I`, and let `ũ = U+c_1P[p]`
(Poisson extension of `p`). It is continuous on the closed disc, `|∂_{z̄}ũ| ≤ C(1-|z|)^{β-1}`, and `|ũ| ≥ 1/4` on `Q = D∩`(small disc
around a point of `I`). So `∂_{z̄}ũ/ũ ∈ L^σ(Q)` for `σ<1/(1-β)`, and its Cauchy transform `k` is in `C^{1-2/σ}`; one can choose `σ` with
`1-2/σ ≥ β/2` because `2β-1>β/2`. Now `log ũ-k` is holomorphic in `Q` and continuous up to `I`, with real part
`½log x_1-Re k ∈ C^{β/2}` on `I`. By Privalov's theorem (localized by a cut-off and the reflection principle) it is in
`C^{β/2}` locally on `I`; so are `u` and `w = iq/((1-b̄)u)`. The same with `u` and `w` exchanged. So `f,g ∈ C^{β/2}`, and `β/2>1/3`
allows Lemma 1. ∎

For `p` a trigonometric polynomial this is a second proof of (B1), without inner-outer factorization.

### A4. Different patterns at the two ends, any period, one residue class

**Proposition.** Let `ε⁺, ε⁻` be `q`-periodic sequences in `S¹` that agree off one residue class `a` mod `q`. Let `f,g: T → S¹` be
continuous with `g^(n) = ε⁺_nf^(n)` for all `n ≢ a`, and, for `n ≡ a`, `g^(n) = ε⁺_nf^(n)` if `n ≥ N` and `g^(n) = ε⁻_nf^(n)` if
`n ≤ -N`. Then (1.1) holds; pairs have equal winding numbers.

So, for example, `λ_n = 1` for `3∤n` and `λ_n = sgn n` for `3|n`, `|n| ≥ N`, does not occur in a solution of the sign question.

*Proof.* Let `η = ε⁻_a·conj(ε⁺_a)`; if `η = 1` use A2. Let `R = T_{ε⁺}`, `g' = R^{-1}g`, and let the index `a` denote the part with
frequencies `≡ a`. Then `g'-f = g'_a-f_a`. Put `v = (g'_a-f_a)/(η-1)`, `u = f_a-v`, `w = v̄`. These are continuous, `f_a = u+v`,
`g'_a = u+ηv`, and `u^(n) = w^(n) = 0` for `n ≤ -N`. On the vectors `(h(x+j/q))_j`, `R` is a constant unitary matrix, so
`Σ_j|g(x+j/q)|² = Σ_j|f(x+j/q)|²` gives `|g'_a| = |f_a|`, i.e. `Re((η̄-1)uw) = 0`. Hence `(η̄-1)uw = iτ` with a real trigonometric
polynomial `τ`. If `τ ≡ 0`, then `u ≡ 0` or `w ≡ 0`, so `g = T_{ε^±}f`; use A2 with `p = 0`. Let `τ ≢ 0` and let `Z` be the set of its zeros
on `T`. For `z_0 ∈ T\Z` we have `w = W(z,u)` with `W(z,s) = iτ(z)/((η̄-1)s)` for `|z| ≤ 1` near `z_0`, which is Lemma 2. Instead of (4.5),
```
Σ_j Im( conj(g_j)dg_j - conj(f_j)df_j ) = q Im( (η̄-1)(w du - u dw) ),      h_j(x) = h(x+j/q).
```
Lemma 3 holds with the same proof for `Θ = Σ_j(φ_g-φ_f)(x+j/q)` and the variables `x`, `f_b` (`b ≠ a`), `u`, `w`. Section 4.5 then applies word
for word to `S = q Im((η̄-1)E)-Θ'`: `⟨S,1⟩ = 2πq[Σ_{|n|<N} n(|g^(n)|²-|f^(n)|²) - d]`, `S = 0` off `Z`, (c) holds, so `S = 0`. ∎

`q = 1` is (B1) again; `q = 2` is the case `P ≡ 0` of (B2).

*Twist.* It is enough that `ε^±_{n+q} = κε^±_n` with the same `κ ∈ S¹` at both ends: choose `s` with `e(qs) = κ` and replace `g` by
`g(·-s)`; all phases are multiplied by `e(-ns)` and become `q`-periodic. (The same holds for A2.) Example with `q = 2`, `κ = -1`:
`λ_n = (-1)^{⌊n/2⌋}` for `n ≥ 0`, `λ_n = (-1)^{⌈n/2⌉}` for `n < 0`, with finitely many exceptions at odd `n`. These signs have period 4,
differ at the two ends, and do not occur in a solution of the sign question.

### A5. (B1) is not stable

**Proposition.** For every `δ>0` there are continuous `f,g: T → C` with `g^(n) = f^(n)` for `n ≥ 0`, `g^(n) = -f^(n)` for `n<0`,
`| |f|²-1 | < δ`, `| |g|²-1 | < δ`, and `wind g = wind f + 1`.

So a numerical near-solution of the sign question is no evidence for a solution: near-solutions with different winding numbers
exist even for the pattern `sgn n`, which Theorem B excludes. Any proof of Theorem B must use `|f| = |g| = 1` exactly.

*Proof.* Let `0<ε<δ/π`, `ρ = tanh(1/(4ε))`, `t(z) = -2iε artanh(ρz)`. The Taylor coefficients of `artanh` are `≥ 0` and live on all odd
powers, so on `T` `|t| ≤ 2ε artanh ρ = 1/2`, with equality only at `±1`, where `t(±1) = ∓i/2`. Also `|Re t| = 2ε|Im artanh(ρz)| < πε/2`.
On `T` let `R = (1-4|t|²)^{1/2}`, and `x_1 = (1+R)/2` on the upper, `x_1 = (1-R)/2` on the lower half circle. As `t ≠ 0` on `T`, `x_1` is
positive and Lipschitz, so there is a zero-free `u ∈ A(D)` with `|u|² = x_1` on `T`. Let `w = t/u`, `f = u+w̄`, `g = u-w̄`. Since `w(0) = 0`, the
coefficients are as claimed. `x_1(1-x_1) = |t|²` gives `|u|²+|w|² = 1`, so `|f|² = 1+2Re t` and `|g|² = 1-2Re t`.
On the upper half circle `f = u(1+t̄/x_1)`, `g = u(1-t̄/x_1)`; on the lower one `f = w̄(1+x_1/t̄)`, `g = -w̄(1-x_1/t̄)`; the quotients have
modulus `<1` except at `±1`. From `z = 1` to `z = -1` the factor `1+t̄/x_1` goes from `1+i` to `1-i`, and from `z = -1` to `z = 1` the
factor `1+x_1/t̄` goes from `1+i` to `1-i`. So relative to `u`, `w̄` the argument of `f` changes by `-π/2` on each half circle, that of `g` by
`+π/2`. The total difference is `2π`. ∎

### A6. Isotropy alone does not give `S = 0`

For every pair of periodic patterns the constraint set is isotropic (the analogue of the identity in A4 shows that
`Im Σ_b(η̄_b-1)dw_b∧du_b = 0` on it), and (c) holds. This is not enough for `S = 0`:

**Example.** There are a union `K ⊂ C²` of six real planes with `Im(dw∧du) = 0` on each, and continuous `u,w` on `T` with
`u^(n) = w^(n) = 0` for `n ≤ -2` and `(u,w)(T) ⊂ K`, such that `Im(w∂_xu-u∂_xw)` is a positive measure without atoms on a Cantor set.

*Construction.* Let disjoint circles `c_1,c_2,c_3` bound a bounded triply connected domain `Ω`, `c_i = A_i(R∪{∞})` with `A_i ∈ SL(2,C)`, and
`K = ∪_i(A_iR² ∪ iA_iR²)`. Let `ϖ: D → Ω` be the universal covering, `Γ` its group, `Λ` the limit set. `Γ` is free on two generators without
parabolic elements, so `Λ` is a Cantor set; `ϖ` extends analytically and locally injectively across `T\Λ` (reflection in the `c_i`), and
`D̄\Λ = Γ𝒦` with `𝒦` compact.
(1) *`|ϖ'(z)| ≥ c/dist(z,Λ)`.* Let `z = γ(ζ)`, `ζ ∈ 𝒦`, `γ ≠ id`. Then `|ϖ'(z)| = |ϖ'(ζ)|/|γ'(ζ)|`, and for `λ ∈ Λ`
`|z-γ(λ)|² = |γ'(ζ)||γ'(λ)||ζ-λ|²`, `|γ'(λ)|/|γ'(ζ)| = |ζ-p|²/|λ-p|²`, `p = γ^{-1}(∞)`. These `p` are the reflected points of the orbit of `0`:
they are bounded, lie outside `D̄` and accumulate only at `Λ`, so `|ζ-p| ≥ c`. Hence `dist(z,Λ) ≥ c|γ'(ζ)|`, and `|ϖ'| ≥ c` on `𝒦`.
(2) Let `Λ_2 = {z ∈ T: z² ∈ Λ}`, `μ` a probability measure without atoms on `Λ_2`, `Ψ(z) = i∫(ζ+z)/(ζ-z)dμ(ζ)`. Then `Im Ψ(re(x)) = P_r*μ > 0`,
`Ψ` is real on `T\Λ_2`, and `|Ψ| = o(1/dist(z,Λ_2))`. Let `w = (Ψ/(4πi z²ϖ'(z²)))^{1/2}`, `u = ϖ(z²)w`; `zw` is holomorphic in `D` since `Ψ` and
`ϖ'` have no zeros there. By (1) `|w|² ≤ C|Ψ|dist(z,Λ_2) → 0` at `Λ_2`, so `u,w` are continuous on `T`. Now
`w∂_xu-u∂_xw = w²∂_x(ϖ(z²)) = Ψ`, so the distribution is `lim P_r*μ = μ`. On `T\Λ_2` locally `(u,w) = A_iσ(r_1,r_2)` with `r_1,r_2` real, `|σ| = 1`, and
`Ψ = σ²(r_2r_1'-r_1r_2')`. So `σ² = ±1` where `Ψ ≠ 0`, and `u = w = 0` where `Ψ = 0`: the curve lies in `K`. ∎

*Checks.* The pointwise inequality in A1 was sampled at 4·10⁶ points (largest ratio 2.04), and the identities in A2 and A4 were
tested on random data (relative error below `10^{-12}`). Claim (∗) in A2 was tested at regular and singular points of `K` for `q = 2,3,4`:
the quotient tends to `0`. A5 was also computed (`ε = 0.05`: moduli within `0.082` of `1`, winding numbers `-1` and `0`). The estimate for
`dist(z,Λ)` in A6 was tested on one Schottky group. The arguments themselves have only been checked by me, by hand.

### What stays open

- The sign question itself.
- Patterns of period `≥ 3` that differ on two or more classes, or with exceptional `n` in other classes. The defect distribution `S`
  still exists, and 4.5 (a), (c) hold; `S = 0` if its support is countable (a non-empty countable closed set has an isolated point,
  and (d) is local). So a solution of the sign question with signs eventually periodic at both ends would need an uncountable
  support of `S`. The obstacle is (b): for period 2 the cross-ratio gives the holomorphic relation (4.3) and a finite `Z`. For period
  `≥ 3` I found no such relation, and by A6 isotropy does not replace it. I have no counterexample.
  *Numerical observation (random points of the constraint sets, no exceptional `n`):* among the 112 sign patterns of period 3 to 6, up
  to symmetry, that differ on `k ≥ 2` classes, there are `k` independent polynomials `Σ c_{bb'}u_bw_{b'}` that are real on the
  constraint set only in the cases of (B1), (B2) and A4 with the twist. For the other patterns of period 3 the only real
  polynomials of bidegree up to `(4,4)` are those in the Parseval relation `Σ_b(η̄_b-1)u_bw_b ∈ iR`.
- A hypothesis at one end only. The packets in [E, Theorem 2] have harmonics `±1, ±2` and a translation, so that construction does
  not become one-sided. Known: `Σ_{n>0} n|f^(n)|² < ∞` implies `f ∈ H^{1/2}` [BKah, Théorème 1], hence equal winding numbers for pairs.

## 10. Sources read, and limits

- [BK] Bourgain, Kozma, arXiv:math/0612192v1 (7 Dec 2006), Introduction.
- [E] Eriksson, `P206/proof.tex` and `README.md`, GitHub lluiseriksson/bourgain-problems-lean, commit a9f156d (14 Dec 2026), complete. The
  sentence the manuscript quotes from the README is quoted correctly. Not refereed.
- [K] Kahane, arXiv:1003.5748v1 (30 Mar 2010), complete.
- [BKah] Bourgain, Kahane, arXiv:1003.5747v1 (30 Mar 2010), introduction with Théorèmes 1 and 2.
- [TZ] Tao, Zou, arXiv:2612.23661v1 (15 Dec 2026), Section 1 and the proof of Theorem 1.2(i) in Section 6. Preprint.
- [V] Valette, arXiv:2507.23622v1 (31 July 2025), Section 1.1 and Lemma 2.2.3. Preprint.
- Frank, Ivanisvili, arXiv:2607.25862v1 (28 July 2026), Introduction. Preprint.
- Not openly available to me: Korevaar, Selecta Math. 5 (1999), 107-122, and Brezis, "New questions related to the topological degree" (2006);
  the publisher's open link for Brezis, Rend. Lincei 34 (2023), 307-335, returned an error. Statements about them are taken from [BK], [K] and [TZ].
