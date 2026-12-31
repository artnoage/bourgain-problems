*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build) that knew only one statement, now called Claim N (it is printed below), and no text of this series. It was asked not to open this repository or other unpublished texts on the question. The text does not concern KdV: it proves, by another method, the abstract counterpart of what Parts 8 and 9 (`NOTE-PART-8.md`, `NOTE-PART-9.md`) prove for one non-local perturbation of KdV, namely that under the hypotheses (H1), (H2), (H3) of the abstract theorem (Theorem 19 in `NOTE-PART-10B.md`) no stability for times $`\varepsilon^{-1-b}`$ holds. Two other AI agents audited it, each of them a part: the first one Theorem 1 and its corollary (Sections 1 to 5, 7 and 8) (`AUDIT-INDEPENDENT-PROOF-LOSS-OF-STABILITY-1.md`); the second one Theorem 2 (Section 6) and, as a second reader, Sections 2 to 4 and 9 (`AUDIT-INDEPENDENT-PROOF-LOSS-OF-STABILITY-2.md`). The first auditor found no mathematical error and no gap; its verdict is "valid" on Lemmas 1 to 3, on Proposition 4 and on the Corollary, and "valid with minor fixes" on Theorem 1 (one word: $`H`$ is only a formal sum), on Sections 7 and 8 and on its part as a whole. The findings concern the wording and credits. The second auditor found no gap and no wrong formula, sign or constant in Sections 2 to 4 and 6; its verdict on Theorem 2 and on its part as a whole is "valid", and its findings are editorial. The independent version is the audited one; the published text contains the corrections. After the audits its author carried out the findings of both reports. No theorem and no constant was changed. The setting, the hypotheses and Claim N are written out now, and it is said that $`H`$ is only a formal sum. In Sections 4 and 6 half-sentences were added which had been left out in the proofs, and the constants $`C_2`$ and $`C_3`$ are given before they are used. A remark after the proof of Theorem 2 (a lower bound for the growth of the $`\lambda_n`$, suggested by the second auditor) is new, and nothing else depends on it. Section 7 now compares the result with known stability theorems, and the credits in Section 8 are more complete. Nobody audited these changes; the agent that coordinated the work read them. The first report contains a second proof of Step 3 of Proposition 4, by a contraction in the place of Brouwer's theorem (Section 4.2 of `AUDIT-INDEPENDENT-PROOF-LOSS-OF-STABILITY-1.md`), and a check of the energy balance of one pulse (4.1 there); the second report contains a second derivation of the estimate (d') in Section 6 (its Section 3). The author of the text read the first of these proofs and found no error; nobody audited them. The programs are in the folder `checks/loss-of-stability`. For the publication the title and a few words were changed (internal names, and where the report and the programs can be found), and indices and powers are written with the signs of HTML. The independent and audited version has 26240 bytes, sha256 `eebdecff3912576af13ffb96413fea8db6bdff13166baeecdbff84dc85c8fd15`. The text is unrefereed, and no human has checked it.*

# Loss of stability soon after the trivial time for an abstract Hamiltonian system with a strictly convex integrable part

**Result.** Claim N (see Section 1) is true, in the strong form: one function F, one index m = 1, κ independent of b, for every s > s' ≥ 0 and every R > 0, and also for a uniformly convex H such as H = Σλ<sub>n</sub>I<sub>n</sub> + ½ΣI<sub>n</sub>². Here H is only a formal sum (see Theorem 1 (A)), and "uniformly convex" refers to the ℓ² norm of the actions, not to the norm of E.

Theorem 1 with Sections 2–5 is a complete proof of Claim N. Theorem 2 (Section 6) is a supplement: the frequencies can be taken of polynomial growth. It is not needed for Claim N.

## 1. Statement

**Setting.** For real s let h<sub>s</sub> be the space of complex sequences z = (z<sub>n</sub>)<sub>n≥1</sub> with |z|<sub>s</sub>² = Σ<sub>n</sub> n<sup>2s</sup>|z<sub>n</sub>|² \< ∞. The actions are I<sub>n</sub>(z) = |z<sub>n</sub>|². For a real sequence ξ let R<sup>ξ</sup><sub>t</sub>z = (e<sup>−itξ<sub>n</sub></sup>z<sub>n</sub>)<sub>n</sub>. Let s > s' ≥ 0, R > 0 and B = {z : |z|<sub>s</sub> ≤ R}. On B the norm |·|<sub>s'</sub> gives the weak topology of h<sub>s</sub>, and B is compact in it. Let E be the space of real sequences h with |h|<sub>E</sub> = Σ<sub>n</sub> n<sup>2s'</sup>|h<sub>n</sub>| \< ∞, and E\* its dual, the space of real sequences ξ with |ξ|<sub>E\*</sub> = sup<sub>n</sub> n<sup>−2s'</sup>|ξ<sub>n</sub>| \< ∞. Let K = I(B), a compact convex subset of E. The hypotheses are:

(H1) ω<sub>n</sub>(I) = λ<sub>n</sub> + Ω<sub>n</sub>(I), where the λ<sub>n</sub> are arbitrary real numbers and Ω = (Ω<sub>n</sub>) is a C¹ map from a neighbourhood of K in E to E\*. Put A(I) = DΩ(I): E → E\*.

(H2) (strict convexity or concavity) If I ∈ K, h ∈ E, h ≠ 0, and h<sub>n</sub> = 0 for all n with I<sub>n</sub> = 0, then ⟨A(I)h,h⟩ ≠ 0.

(H3) X = (X<sub>n</sub>): B → h<sub>s'</sub> is continuous for |·|<sub>s'</sub>, and there is a function F: B → ℝ, continuous for |·|<sub>s'</sub>, such that for all z ∈ B and all ξ ∈ E\*

 F(R<sup>ξ</sup><sub>1</sub>z) − F(z) = −∫<sub>0</sub><sup>1</sup> Σ<sub>n</sub>ξ<sub>n</sub>g<sub>n</sub>(R<sup>ξ</sup><sub>r</sub>z) dr, where g<sub>n</sub>(z) = 2Re(z̄<sub>n</sub>X<sub>n</sub>(z)).

So F is the Hamiltonian of the perturbation. For ε > 0 consider the system

(1)  z<sub>n</sub>' = −iω<sub>n</sub>(I(z))z<sub>n</sub> + εX<sub>n</sub>(z), n = 1, 2, …

A solution on [0,T] is a map z: [0,T] → B whose coordinates are C¹ and satisfy (1).

**Claim N.** There are numbers s > s' ≥ 0 and R > 0, frequencies ω<sub>n</sub> = λ<sub>n</sub> + Ω<sub>n</sub>(I) with (H1) and (H2), and a pair (F,X) with (H3) such that F is the restriction to B of a real analytic function on a neighbourhood of B in h<sub>s</sub>, X = (−i∂F/∂z̄<sub>n</sub>)<sub>n</sub> is a bounded analytic map from this neighbourhood to h<sub>s</sub>, and the following holds: there is κ > 0 such that for every b > 0 there are ε<sub>j</sub> → 0 and solutions z<sup>j</sup>: [0,T<sub>j</sub>] → B of (1) with ε = ε<sub>j</sub> and T<sub>j</sub> ≤ ε<sub>j</sub><sup>−1−b</sup> for which |I<sub>m</sub>(z<sup>j</sup>(T<sub>j</sub>)) − I<sub>m</sub>(z<sup>j</sup>(0))| ≥ κ for one index m that does not depend on j and b.

A function of (z, z̄) is extended to the complexification h<sub>s</sub> × h<sub>s</sub> by replacing z̄<sub>n</sub> by an independent variable w<sub>n</sub>. The points of h<sub>s</sub> are the pairs (z, z̄). The norm of (z,w) is max(|z|<sub>s</sub>, |w|<sub>s</sub>).

Some letters have more than one meaning. m is the index of an action in Claim N and in the statements about it (m = 1), and the number of clock modes elsewhere; r is the variable of integration in (H3) and in its proof in Section 5, and R/4 elsewhere. K is the set I(B) in this section and the function K(t) elsewhere. b, with b<sub>j</sub>, is an exponent of the time in Claim N, in the Corollary and in Section 7; the b<sub>i</sub> in the proof of Lemma 2 are numbers, b in the proof of Lemma 3 is a vector, and b<sub>i,p</sub>, b<sub>\*</sub> in Section 6 are coefficients. η is an arbitrary exponent in Section 3 and a fixed quantity in Section 6. v without index is the vector (n<sup>s</sup>w<sub>n</sub>) of the proof of Lemma 3; the v<sub>p</sub> in Section 6 are the absorber variables. k is an index in the proof of Lemma 1 and the number of absorbers in Section 6, while k<sub>0</sub> and k<sub>n</sub> are forces. q is an index in (6.2) and in the bound of χ, while q<sub>i</sub> and q̃<sub>i</sub> are scalar products. x is a point of 𝒦 in the fixed point argument and t−t<sub>i</sub> in (d'). e is Euler's number, except in the bound of χ, where e and e<sub>q</sub> are small numbers. ρ is the radius of a ball, and ϱ is the modulus |z<sub>1</sub>|.

**Theorem 1.** Let s > s' ≥ 0, R > 0, λ<sub>1</sub> ∈ ℝ, and let (a<sub>n</sub>)<sub>n≥1</sub> be any sequence with 0 \< a<sub>n</sub> ≤ n<sup>2s'</sup> (for instance a<sub>n</sub> = 1 for all n). There are numbers λ<sub>n</sub> ≥ 0 (n ≥ 2), numbers ε<sub>j</sub> > 0 with ε<sub>j</sub> → 0, and a function F: h<sub>s</sub> → ℝ such that, with ω<sub>n</sub>(I) = λ<sub>n</sub> + a<sub>n</sub>I<sub>n</sub>:

(A) (H1) and (H2) hold. Here, formally, ω = ∇H for H(I) = Σλ<sub>n</sub>I<sub>n</sub> + ½Σa<sub>n</sub>I<sub>n</sub>² (the first sum converges for finitely supported I, but not on all of K; H itself is not used), and A(I) = diag(a<sub>n</sub>) is positive definite.

(B) F and X = (−i∂F/∂z̄<sub>n</sub>)<sub>n</sub> extend to entire maps from h<sub>s</sub> × h<sub>s</sub> to ℂ and to h<sub>s</sub>, bounded on bounded sets. Hypothesis (H3) holds.

(C) For every j there are T<sub>j</sub> > 0 and a solution z<sup>j</sup>: [0,T<sub>j</sub>] → B of (1) with ε = ε<sub>j</sub> such that

 |z<sup>j</sup><sub>1</sub>(0)|² = R²/16,  |z<sup>j</sup><sub>1</sub>(T<sub>j</sub>)|² ≥ R²/2,  T<sub>j</sub> ≤ ε<sub>j</sub><sup>-1</sup> exp( C (log 1/ε<sub>j</sub>)<sup>1/2</sup> log log(1/ε<sub>j</sub>) ),

where C depends only on s and R.

**Corollary (Claim N).** Claim N holds with m = 1 and κ = 7R²/16, for every s > s' ≥ 0 and every R > 0. The function F, the frequencies, the sequence ε<sub>j</sub> and the solutions do not depend on b: for each b > 0 one has T<sub>j</sub> ≤ ε<sub>j</sub><sup>-1-b</sup> for all j ≥ j(b).

**Idea.** Mode 1 is coupled to m "clock" modes, m = exp(√log(1/ε)), whose frequencies are large and random. The clock does not come back near an earlier position during the time considered. The perturbation is a sum of M short pulses. Pulse i is the D-th power of the modulus of the scalar product of the clock with its position at time (i+½)τ, D \~ √log(1/ε). It acts only when the clock passes this position, and then it pushes z<sub>1</sub> in the direction which z<sub>1</sub> has at this time. So all pushes add up. The pulses are almost orthogonal polynomials, so their sum is not much larger than one of them. The positions must be those of the true orbit; this is a fixed point problem, solved by Brouwer's theorem.

## 2. Two lemmas

**Lemma 1.** Let m ≥ 1, 0 \< μ ≤ 1, Λ > 0, T' > 0 with 4(1 + 8ΛT'/μ) exp(−mμ²/128) \< 1. There are ν<sub>1</sub>,…,ν<sub>m</sub> ∈ [Λ,2Λ] such that K(t) = (1/m)Σ<sub>l</sub> e<sup>−iν<sub>l</sub> t</sup> satisfies |K(t)| ≤ μ for 4/(μΛ) ≤ |t| ≤ T'.

*Proof.* Let ν<sub>l</sub> be independent and uniform in [Λ,2Λ]. Then |𝔼K(t)| = |sin(Λt/2)/(Λt/2)| ≤ 2/(Λ|t|) ≤ μ/2 if |t| ≥ 4/(μΛ). If Y is a random variable with values in [−1,1], then ψ(h) = log 𝔼e<sup>h(Y−𝔼Y)</sup> has ψ(0) = ψ'(0) = 0, and ψ''(h) is the variance of a variable with values in an interval of length 2, so ψ'' ≤ 1 and ψ(h) ≤ h²/2. Hence for independent Y<sub>1</sub>,…,Y<sub>m</sub> with values in [−1,1] we have P(|(1/m)Σ(Y<sub>l</sub>−𝔼Y<sub>l</sub>)| ≥ x) ≤ 2exp(−mx²/2) (Hoeffding). Apply this with x = μ/8 to the real and imaginary parts: P(|K(t)−𝔼K(t)| ≥ μ/4) ≤ 4exp(−mμ²/128). Use it at the points t<sub>k</sub> = 4/(μΛ) + kδ, δ = μ/(8Λ), 0 ≤ k ≤ T'/δ. There are at most 1 + 8ΛT'/μ of them, so for some choice of the ν<sub>l</sub> we have |K(t<sub>k</sub>)| ≤ 3μ/4 for all k. As |K'| ≤ 2Λ, |K| ≤ 3μ/4 + 2Λδ = μ on [4/(μΛ), T']. Finally |K(−t)| = |K(t)|. ∎

**Lemma 2.** Let c<sub>0</sub>,…,c<sub>M−1</sub> be vectors of a finite dimensional Hermitian space V, d ≥ 1 an integer, and Γ = max<sub>i</sub> Σ<sub>i'</sub> |⟨c<sub>i</sub>,c<sub>i'</sub>⟩|<sup>d</sup>. Then Σ<sub>i</sub> |⟨u,c<sub>i</sub>⟩|<sup>2d</sup> ≤ Γ|u|<sup>2d</sup> for all u ∈ V.

*Proof.* In V<sup>⊗d</sup> put x = u<sup>⊗d</sup>, y<sub>i</sub> = c<sub>i</sub><sup>⊗d</sup>. Then ⟨x,y<sub>i</sub>⟩ = ⟨u,c<sub>i</sub>⟩<sup>d</sup>, ⟨y<sub>i</sub>,y<sub>i'</sub>⟩ = ⟨c<sub>i</sub>,c<sub>i'</sub>⟩<sup>d</sup>, |x| = |u|<sup>d</sup>. With b<sub>i</sub> = ⟨x,y<sub>i</sub>⟩ we get Σ|b<sub>i</sub>|² = ⟨x,Σb<sub>i</sub>y<sub>i</sub>⟩ ≤ |x||Σb<sub>i</sub>y<sub>i</sub>|, and |Σb<sub>i</sub>y<sub>i</sub>|² ≤ Σ<sub>i,i'</sub> ½(|b<sub>i</sub>|²+|b<sub>i'</sub>|²)|⟨y<sub>i</sub>,y<sub>i'</sub>⟩| ≤ ΓΣ|b<sub>i</sub>|². So Σ|b<sub>i</sub>|² ≤ Γ|x|². ∎

## 3. One block: definitions and size

s, s', R, λ<sub>1</sub>, (a<sub>n</sub>) are fixed. Put r = R/4 and Ω = |λ<sub>1</sub>| + a<sub>1</sub>R² + 1. For small ε > 0 put

 L = log(1/ε), m = ⌈e<sup>√L</sup>⌉, G = {m, m+1, …, 2m−1}, μ = m<sup>-1/4</sup>, d = ⌈60√L⌉, D = 2d,
 Λ = ε<sup>-2</sup>, τ = 8/(μΛ) = 8ε²m<sup>1/4</sup>, P = (2m)<sup>-2s</sup>D<sup>-1</sup>L<sup>-D</sup>, T' = τ + 4R√D/(εPμ).

"For small ε" means: for 0 \< ε ≤ ε<sub>\*</sub>, where ε<sub>\*</sub> depends only on s, R, λ<sub>1</sub>, a<sub>1</sub>. The numbers m, D, 1/P are at most exp(C√L log L), hence smaller than ε<sup>-η</sup> for each η > 0 and small ε. So for small ε:

(3.1) T' ≤ ε<sup>-9/8</sup>, T'/τ ≤ ε<sup>-4</sup>, T' ≤ ε<sup>-1</sup>exp(C√L log L) with C = C(s,R);

(3.2) (T'/τ)(2μ)<sup>d</sup> ≤ ε³ and (T'/τ)(2μ)<sup>D−1</sup> ≤ ε<sup>10</sup>;

(3.3) 4(1 + 8ΛT'/μ)exp(−mμ²/128) \< 1.

For (3.2): 2μ ≤ 2e<sup>−√L/4</sup> ≤ e<sup>−√L/8</sup>, d ≥ 60√L and D−1 ≥ 115√L, so (2μ)<sup>d</sup> ≤ ε<sup>7.5</sup> and (2μ)<sup>D−1</sup> ≤ ε<sup>14</sup>. For (3.3): mμ² = m<sup>1/2</sup> ≥ e<sup>√L/2</sup>, while 8ΛT'/μ ≤ ε<sup>-4</sup>.

**Clock.** Lemma 1 for these m, μ, Λ, T' gives numbers in [Λ,2Λ], which we index by G: (ν<sub>n</sub>)<sub>n∈G</sub>. So K(t) = (1/m)Σ<sub>n∈G</sub>e<sup>−iν<sub>n</sub>t</sup> and

(3.4) |K(t)| ≤ μ for τ/2 ≤ |t| ≤ T'.

Put σ<sub>0</sub> = rm<sup>-1/2</sup> and define

(3.5) λ<sub>n</sub> = ν<sub>n</sub> − a<sub>n</sub>n<sup>-2s</sup>σ<sub>0</sub>² (n ∈ G). For small ε, λ<sub>n</sub> ≥ Λ − r² ≥ 0.

Let û(t) = (σ<sub>0</sub>e<sup>−iν<sub>n</sub>t</sup>)<sub>n∈G</sub> ∈ ℂ<sup>G</sup>. Then |û(t)| = r and ⟨û(t),û(t')⟩ = r²K(t−t'), where ⟨u,c⟩ = Σu<sub>n</sub> c̄<sub>n</sub>.

**Number of pulses.** Put γ = (εP/2)∫<sub>−τ/2</sub><sup>τ/2</sup>|K(t)|<sup>D</sup> dt, M = ⌈R/(2γ)⌉, t<sub>i</sub> = (i+½)τ for 0 ≤ i \< M. We have |K(t)| ≥ Re(e<sup>3iΛt/2</sup>K(t)) = (1/m)Σcos((ν<sub>n</sub>−3Λ/2)t) ≥ 1 − Λ²t²/8. So |K(t)|<sup>D</sup> ≥ (1−1/(2D))<sup>D</sup> ≥ 1/2 for |t| ≤ 2/(Λ√D), and this number is ≤ τ/2. Hence

(3.6) γ ≥ εP/(Λ√D) = (εP/2)·τμ/(4√D), γ ≤ ετ/2, and Mτ ≤ Rτ/(2γ) + τ ≤ T'.

(T' was fixed before the ν<sub>n</sub>, so there is no circularity.)

**The perturbation.** For a family 𝒜 = (c<sub>i</sub>,θ<sub>i</sub>)<sub>0≤i\<M</sub>, c<sub>i</sub> ∈ ℂ<sup>G</sup>, θ<sub>i</sub> ∈ ℝ, put, with u = (n<sup>s</sup>z<sub>n</sub>)<sub>n∈G</sub>,

(3.7) F<sub>𝒜</sub>(z) = P Σ<sub>i\<M</sub> |⟨u,c<sub>i</sub>⟩/r²|<sup>D</sup> · Im[e<sup>iθ<sub>i</sub></sup>z<sub>1</sub>].

As D = 2d is even, this is a real polynomial in z<sub>n</sub>, z̄<sub>n</sub>, n ∈ {1}∪G. It is linear in (z<sub>1</sub>,z̄<sub>1</sub>) and homogeneous of degree D in the variables with index in G. Call 𝒜 *admissible* if |c<sub>i</sub> − û(t<sub>i</sub>)| ≤ ε<sup>1/2</sup>r for all i.

**Lemma 3.** For small ε, every admissible 𝒜, every ρ ≥ 0 and all (z,w) with |z|<sub>s</sub>, |w|<sub>s</sub> ≤ ρ,

 |F<sub>𝒜</sub>(z,w)| ≤ 2ρ(ρ/(rL))<sup>D</sup>, |X<sub>𝒜</sub>(z,w)|<sub>s</sub> ≤ 2(ρ/(rL))<sup>D</sup>, where X<sub>𝒜</sub> = (−i∂F<sub>𝒜</sub>/∂w<sub>n</sub>)<sub>n</sub>.

*Proof.* For i ≠ i' we have τ ≤ |t<sub>i</sub>−t<sub>i'</sub>| ≤ T', so |⟨c<sub>i</sub>,c<sub>i'</sub>⟩| ≤ r²(μ+3ε<sup>1/2</sup>) ≤ 2μr², and |c<sub>i</sub>|² ≤ r²(1+3ε<sup>1/2</sup>). So Σ<sub>i'</sub>|⟨c<sub>i</sub>,c<sub>i'</sub>⟩|<sup>d</sup> ≤ r<sup>2d</sup>[(1+3ε<sup>1/2</sup>)<sup>d</sup> + M(2μ)<sup>d</sup>] ≤ 2r<sup>D</sup> by (3.2). Lemma 2 gives

(3.8) Σ<sub>i</sub>(|⟨u,c<sub>i</sub>⟩|/r²)<sup>D</sup> ≤ 2(|u|/r)<sup>D</sup> for all u ∈ ℂ<sup>G</sup>,

and the same with the vectors c̄<sub>i</sub>. In the extension, |⟨u,c<sub>i</sub>⟩/r²|<sup>D</sup> becomes q<sub>i</sub><sup>d</sup>q̃<sub>i</sub><sup>d</sup> with q<sub>i</sub> = ⟨u,c<sub>i</sub>⟩/r², q̃<sub>i</sub> = ⟨v,c̄<sub>i</sub>⟩/r², u = (n<sup>s</sup>z<sub>n</sub>), v = (n<sup>s</sup>w<sub>n</sub>), and Im[e<sup>iθ<sub>i</sub></sup>z<sub>1</sub>] becomes S<sub>i</sub> = (e<sup>iθ<sub>i</sub></sup>z<sub>1</sub> − e<sup>−iθ<sub>i</sub></sup>w<sub>1</sub>)/(2i), |S<sub>i</sub>| ≤ ρ. As |u|,|v| ≤ ρ, (3.8) and |q<sub>i</sub><sup>d</sup>q̃<sub>i</sub><sup>d</sup>| ≤ ½(|q<sub>i</sub>|<sup>D</sup>+|q̃<sub>i</sub>|<sup>D</sup>) give |F<sub>𝒜</sub>| ≤ 2Pρ(ρ/r)<sup>D</sup> and

 |X<sub>1</sub>| = (P/2)|Σ<sub>i</sub> q<sub>i</sub><sup>d</sup>q̃<sub>i</sub><sup>d</sup>e<sup>−iθ<sub>i</sub></sup>| ≤ P(ρ/r)<sup>D</sup>.

For n ∈ G, n<sup>s</sup>X<sub>n</sub> = −in<sup>2s</sup>Pd r<sup>-2</sup>Σ<sub>i</sub> q<sub>i</sub><sup>d</sup>q̃<sub>i</sub><sup>d−1</sup>S<sub>i</sub>c<sub>i,n</sub>. For b ∈ ℂ<sup>G</sup> with |b| = 1, Hölder's inequality with the exponents 2, 2d/(d−1), 2d and (3.8) give

 r<sup>-2</sup>Σ<sub>i</sub>|q<sub>i</sub>|<sup>d</sup>|q̃<sub>i</sub>|<sup>d−1</sup>|S<sub>i</sub>||⟨c<sub>i</sub>,b⟩| ≤ ρ(2(ρ/r)<sup>D</sup>)<sup>1−1/D</sup>(2r<sup>-D</sup>)<sup>1/D</sup> = 2(ρ/r)<sup>D</sup>.

So the h<sub>s</sub>-norm of (X<sub>n</sub>)<sub>n∈G</sub> is at most (2m)<sup>2s</sup>PD(ρ/r)<sup>D</sup> = (ρ/(rL))<sup>D</sup>. Add |X<sub>1</sub>|, and note P ≤ L<sup>-D</sup>. ∎

## 4. One block: the orbit

Consider points with z<sub>n</sub> = 0 for n ∉ {1}∪G, and write y = z<sub>1</sub>, u<sub>n</sub> = n<sup>s</sup>z<sub>n</sub> (n ∈ G). For F = F<sub>𝒜</sub> and q<sub>i</sub> = ⟨u,c<sub>i</sub>⟩/r², system (1) becomes

(4.1) y' = −i(λ<sub>1</sub>+a<sub>1</sub>|y|²)y + k<sub>0</sub>, k<sub>0</sub> = (εP/2)Σ<sub>i</sub>|q<sub>i</sub>|<sup>D</sup>e<sup>−iθ<sub>i</sub></sup>,

(4.2) u<sub>n</sub>' = −i(λ<sub>n</sub>+a<sub>n</sub>n<sup>-2s</sup>|u<sub>n</sub>|²)u<sub>n</sub> + k<sub>n</sub>, k<sub>n</sub> = −i(εPDn<sup>2s</sup>/(2r²))Σ<sub>i</sub>|q<sub>i</sub>|<sup>D−2</sup>q<sub>i</sub> Im[e<sup>iθ<sub>i</sub></sup>y] c<sub>i,n</sub>.

(Use ∂Im[e<sup>iθ</sup>y]/∂ȳ = (i/2)e<sup>−iθ</sup>, ∂q̄<sub>i</sub>/∂ū<sub>n</sub> = c<sub>i,n</sub>/r², u<sub>n</sub>' = n<sup>s</sup>z<sub>n</sub>' and ∂/∂z̄<sub>n</sub> = n<sup>s</sup>∂/∂ū<sub>n</sub>.)

**Proposition 4.** For small ε there are an admissible family 𝒜 and a solution (y,u) of (4.1), (4.2) on [0,Mτ] with |y(0)| = R/4, |y(Mτ)| ≥ 0.745R and |y(t)|² + |u(t)|² ≤ 0.7R² for all t ∈ [0,Mτ].

*Proof.* Write y = ϱe<sup>−iα</sup>, u<sub>n</sub> = J<sub>n</sub><sup>1/2</sup>e<sup>−i(ν<sub>n</sub>t+φ<sub>n</sub>)</sup>. In the region ϱ > 0, J<sub>n</sub> > 0 the system is equivalent, by (3.5), to

(4.3) ϱ' = Re(e<sup>iα</sup>k<sub>0</sub>), α' = λ<sub>1</sub> + a<sub>1</sub>ϱ² − Im(k<sub>0</sub>/y), J<sub>n</sub>' = 2Re(ū<sub>n</sub>k<sub>n</sub>), φ<sub>n</sub>' = a<sub>n</sub>n<sup>-2s</sup>(J<sub>n</sub>−σ<sub>0</sub>²) − Im(k<sub>n</sub>/u<sub>n</sub>).

Put C<sub>1</sub> = 3RΩ/r². For 0 ≤ i ≤ M let 𝒞<sub>i</sub> be the set of all (ϱ,α,(J<sub>n</sub>),(φ<sub>n</sub>)) ∈ ℝ<sup>2+2m</sup> with

 |ϱ − R/4 − iγ| ≤ iγ/100, |α| ≤ Ω·iτ, |J<sub>n</sub>−σ<sub>0</sub>²| ≤ 4C<sub>1</sub>ετσ<sub>0</sub>²·iτ, |φ<sub>n</sub>| ≤ 2C<sub>1</sub>ετ(1+2r²T')·iτ.

𝒞<sub>i</sub> is a compact box and 𝒞<sub>0</sub> is one point. Let 𝒦 = 𝒞<sub>0</sub>×…×𝒞<sub>M−1</sub>. For x = (x<sub>i</sub>)<sub>i\<M</sub> ∈ 𝒦, x<sub>i</sub> = (ϱ<sub>i</sub>,α<sub>i</sub>,J<sup>(i)</sup>,φ<sup>(i)</sup>), define the family 𝒜(x) by

(4.4) θ<sub>i</sub> = α<sub>i</sub> + (λ<sub>1</sub>+a<sub>1</sub>ϱ<sub>i</sub>²)τ/2, c<sub>i,n</sub> = (J<sub>n</sub><sup>(i)</sup>)<sup>1/2</sup> exp(−i[ν<sub>n</sub>t<sub>i</sub> + φ<sub>n</sub><sup>(i)</sup> + a<sub>n</sub>n<sup>-2s</sup>(J<sub>n</sub><sup>(i)</sup>−σ<sub>0</sub>²)τ/2]).

This is the position at time t<sub>i</sub> of the unperturbed orbit which is at x<sub>i</sub> at time iτ.

*Step 1: the boxes are small.* We have Mγ ≤ R/2+γ and Mτ ≤ T'. By (3.1), ετT' ≤ 8ε<sup>15/8</sup>m<sup>1/4</sup> and ετT'² ≤ 8ε<sup>3/4</sup>m<sup>1/4</sup>. So for small ε all points of 𝒞<sub>i</sub>, i ≤ M, satisfy R/4 ≤ ϱ ≤ 0.76R, |J<sub>n</sub>/σ<sub>0</sub>²−1| ≤ ε<sup>1/2</sup>/8, |φ<sub>n</sub>| ≤ ε<sup>1/2</sup>/8. As σ<sub>0</sub>² ≤ r² and a<sub>n</sub>n<sup>-2s</sup> ≤ 1, it follows that 𝒜(x) is admissible for every x ∈ 𝒦.

*Step 2: one segment.* Let x ∈ 𝒦, 0 ≤ i \< M. Claim: the solution of (4.3) for 𝒜 = 𝒜(x) which is at x<sub>i</sub> at time iτ exists on [iτ,(i+1)τ], satisfies there

(4.5) R/8 ≤ ϱ ≤ 0.77R, |J<sub>n</sub>/σ<sub>0</sub>²−1| ≤ ε<sup>1/2</sup>/4, |φ<sub>n</sub>| ≤ ε<sup>1/2</sup>/4,

and is in 𝒞<sub>i+1</sub> at time (i+1)τ.

Consider an interval [iτ,t\*] in the segment on which the solution exists and (4.5) holds. The estimates below hold on it, for small ε.

(a) |J<sub>n</sub><sup>1/2</sup>e<sup>−iφ<sub>n</sub></sup>−σ<sub>0</sub>| ≤ σ<sub>0</sub>ε<sup>1/2</sup>/2, so |u(t)−û(t)| ≤ ε<sup>1/2</sup>r/2. With the admissibility, |q<sub>i'</sub>(t) − K(t−t<sub>i'</sub>)| ≤ 3ε<sup>1/2</sup> for all i'.

(b) If i' ≠ i then τ/2 ≤ |t−t<sub>i'</sub>| ≤ Mτ ≤ T', so |q<sub>i'</sub>| ≤ μ+3ε<sup>1/2</sup> ≤ 2μ by (3.4). By (3.2), Σ<sub>i'≠i</sub>|q<sub>i'</sub>|<sup>D−1</sup> ≤ ε<sup>10</sup>, and the same holds with exponent D. Further |q<sub>i</sub>| ≤ 1+3ε<sup>1/2</sup>, so |q<sub>i</sub>|<sup>D−1</sup>, |q<sub>i</sub>|<sup>D</sup> ≤ 2 and ||q<sub>i</sub>|<sup>D</sup> − |K(t−t<sub>i</sub>)|<sup>D</sup>| ≤ 6Dε<sup>1/2</sup>.

(c) |k<sub>0</sub>| ≤ (εP/2)(2+ε<sup>10</sup>) ≤ 2ε. So |ϱ'| ≤ 2ε, |ϱ−ϱ<sub>i</sub>| ≤ 2ετ, |α'−λ<sub>1</sub>−a<sub>1</sub>ϱ²| ≤ 16ε/R, |α'| ≤ Ω. By (4.4), α(t)−θ<sub>i</sub> = (λ<sub>1</sub>+a<sub>1</sub>ϱ<sub>i</sub>²)(t−t<sub>i</sub>) + ∫<sub>iτ</sub><sup>t</sup>(α'−λ<sub>1</sub>−a<sub>1</sub>ϱ<sub>i</sub>²), so |α(t)−θ<sub>i</sub>| ≤ (|λ<sub>1</sub>|+a<sub>1</sub>R²)τ/2 + τ(4a<sub>1</sub>Rετ+16ε/R) ≤ Ωτ.

(d) Hence |Im[e<sup>iθ<sub>i</sub></sup>y]| = ϱ|sin(θ<sub>i</sub>−α)| ≤ RΩτ, and |Im[e<sup>iθ<sub>i'</sub></sup>y]| ≤ R for the other i'. As PDn<sup>2s</sup> ≤ 1, |c<sub>i',n</sub>| ≤ 2σ<sub>0</sub> and ε<sup>10</sup> ≤ Ωτ,

 |k<sub>n</sub>| ≤ (ε/(2r²))·2σ<sub>0</sub>·(2RΩτ + ε<sup>10</sup>R) ≤ C<sub>1</sub>ετσ<sub>0</sub>.

(e) As σ<sub>0</sub>/2 ≤ J<sub>n</sub><sup>1/2</sup> ≤ 2σ<sub>0</sub>, |J<sub>n</sub>'| ≤ 4C<sub>1</sub>ετσ<sub>0</sub>². Since x<sub>i</sub> ∈ 𝒞<sub>i</sub>, |J<sub>n</sub>(t)−σ<sub>0</sub>²| ≤ 4C<sub>1</sub>ετσ<sub>0</sub>²·t ≤ 4C<sub>1</sub>ετr²T', and |φ<sub>n</sub>'| ≤ |J<sub>n</sub>−σ<sub>0</sub>²| + 2C<sub>1</sub>ετ ≤ 2C<sub>1</sub>ετ(1+2r²T').

(f) ϱ' = (εP/2)Σ<sub>i'</sub>|q<sub>i'</sub>|<sup>D</sup>cos(α−θ<sub>i'</sub>). By (b) and (c), |ϱ' − (εP/2)|K(t−t<sub>i</sub>)|<sup>D</sup>| ≤ (εP/2)(6Dε<sup>1/2</sup>+Ω²τ²+ε<sup>10</sup>) ≤ (εP/2)·7Dε<sup>1/2</sup>.

By (c), (e) and Step 1, on [iτ,t\*] the inequalities (4.5) hold with strict inequality signs. As |α'| ≤ Ω, also α stays bounded, so the solution stays in a compact subset of the region ϱ > 0, J<sub>n</sub> > 0. So it can be continued with (4.5) up to the time (i+1)τ. At this time the bounds for α, J<sub>n</sub>, φ<sub>n</sub> are those of 𝒞<sub>i+1</sub>, by (c) and (e). By (f) and (3.6),

 |ϱ((i+1)τ) − ϱ<sub>i</sub> − γ| ≤ (εP/2)τ·7Dε<sup>1/2</sup> ≤ 28D<sup>3/2</sup>ε<sup>1/2</sup>μ<sup>-1</sup>γ ≤ γ/100.

So the solution is in 𝒞<sub>i+1</sub> at time (i+1)τ. The claim is proved.

*Step 3: fixed point.* For x ∈ 𝒦 let Φ(x)<sub>0</sub> = x<sub>0</sub>, and for 0 ≤ i ≤ M−2 let Φ(x)<sub>i+1</sub> ∈ 𝒞<sub>i+1</sub> be the position at time (i+1)τ of the solution of Step 2. The right-hand side of (4.3) is a smooth function of the time, of the state in the open region ϱ > 0, J<sub>n</sub> > 0 and of the parameters (c<sub>i</sub>,θ<sub>i</sub>). By Step 2 the solutions exist on the closed segments and stay in this region. So their end points depend continuously on the initial points and on the parameters. As 𝒜(x) depends continuously on x, Φ: 𝒦 → 𝒦 is continuous. 𝒦 is a compact convex subset of a finite dimensional space. By Brouwer's theorem there is x ∈ 𝒦 with Φ(x) = x. The auditor of the main theorem also proved Step 3 without Brouwer's theorem, by a contraction (Section 4.2 of AUDIT-INDEPENDENT-PROOF-LOSS-OF-STABILITY-1.md).

Take 𝒜 = 𝒜(x). The solution of (4.3) for this one family 𝒜 which starts at time 0 at x<sub>0</sub> is at x<sub>i</sub> at time iτ for all i \< M (induction), and at time Mτ it is in 𝒞<sub>M</sub>. So it exists on [0,Mτ] and satisfies (4.5) there. In the variables (y,u) it is a solution of the autonomous system (4.1), (4.2). It has |y(0)| = R/4, |y(Mτ)| ≥ R/4+0.99Mγ ≥ 0.745R, and |y|²+|u|² ≤ (0.77R)²+(1+ε<sup>1/2</sup>)²R²/16 ≤ 0.7R². ∎

## 5. Proof of Theorem 1

Choose ε<sub>j</sub> ≤ ε<sub>\*</sub> with L<sub>j</sub> = log(1/ε<sub>j</sub>) ≥ j² and m<sub>j+1</sub> ≥ 2m<sub>j</sub>. Then the sets G<sub>j</sub> = {m<sub>j</sub>,…,2m<sub>j</sub>−1} are disjoint, and 1 ∉ G<sub>j</sub> since m<sub>j</sub> ≥ 2. For n ∈ G<sub>j</sub> let λ<sub>n</sub> be given by (3.5) for ε = ε<sub>j</sub>. For n ≥ 2 in no G<sub>j</sub> put λ<sub>n</sub> = 0. Let F<sub>j</sub> = F<sub>𝒜<sub>j</sub></sub> be the polynomial of Proposition 4 for ε = ε<sub>j</sub>, X<sup>(j)</sup> = X<sub>𝒜<sub>j</sub></sub>, and

 F = Σ<sub>j</sub>F<sub>j</sub>.

**(A).** Ω<sub>n</sub>(I) = a<sub>n</sub>I<sub>n</sub> is linear, and |Ω(h)|<sub>E\*</sub> = sup n<sup>-2s'</sup>a<sub>n</sub>|h<sub>n</sub>| ≤ |h|<sub>E</sub>. So Ω is C¹ from E to E\* with DΩ = diag(a<sub>n</sub>), and ⟨A(I)h,h⟩ = Σa<sub>n</sub>h<sub>n</sub>² > 0 for h ≠ 0.

**(B).** By Lemma 3, on the ball of radius ρ of h<sub>s</sub>×h<sub>s</sub> we have |F<sub>j</sub>| ≤ 2ρ(ρ/(rL<sub>j</sub>))<sup>D<sub>j</sub></sup> and |X<sup>(j)</sup>|<sub>s</sub> ≤ 2(ρ/(rL<sub>j</sub>))<sup>D<sub>j</sub></sup>. As L<sub>j</sub> → ∞ and D<sub>j</sub> ≥ 120j, both series converge uniformly on bounded sets. The F<sub>j</sub> and X<sup>(j)</sup> are polynomials in finitely many coordinates. So F and X = ΣX<sup>(j)</sup> are entire and bounded on bounded sets, and X<sub>n</sub> = −i∂F/∂z̄<sub>n</sub>, because the derivatives of a uniformly convergent series of holomorphic functions converge.

(H3): each F<sub>j</sub> and X<sup>(j)</sup> is a polynomial in finitely many coordinates, hence continuous on B for |·|<sub>s'</sub>. The series converge uniformly on B (note |·|<sub>s'</sub> ≤ |·|<sub>s</sub>), so F: B → ℝ and X: B → h<sub>s'</sub> are |·|<sub>s'</sub>-continuous. For ξ ∈ E\*, z ∈ B, the chain rule for F<sub>j</sub> gives

 (d/dr)F<sub>j</sub>(R<sup>ξ</sup><sub>r</sub>z) = 2ReΣ<sub>n</sub>(∂F<sub>j</sub>/∂z̄<sub>n</sub>)·iξ<sub>n</sub> z̄<sub>n</sub> = −Σ<sub>n</sub>ξ<sub>n</sub>·2Re(z̄<sub>n</sub>X<sup>(j)</sup><sub>n</sub>) at the point R<sup>ξ</sup><sub>r</sub>z

(finite sums; ∂F<sub>j</sub>/∂z̄<sub>n</sub> = iX<sup>(j)</sup><sub>n</sub>). Integrate over r ∈ [0,1] and sum over j. This is allowed since Σ<sub>n</sub>|ξ<sub>n</sub>|·2|z<sub>n</sub>||X<sup>(j)</sup><sub>n</sub>| ≤ 2|ξ|<sub>E\*</sub>|z|<sub>s'</sub>|X<sup>(j)</sup>|<sub>s'</sub>, which is summable in j uniformly on B. This is the identity of (H3).

**(C).** Let (y,u) be the solution of Proposition 4 for ε = ε<sub>j</sub>, T<sub>j</sub> = M<sub>j</sub>τ<sub>j</sub> ≤ T'<sub>j</sub>. Put z<sub>1</sub> = y, z<sub>n</sub> = n<sup>-s</sup>u<sub>n</sub> for n ∈ G<sub>j</sub> and z<sub>n</sub> = 0 for the other n. For j' ≠ j, F<sub>j'</sub> is homogeneous of degree D<sub>j'</sub> ≥ 2 in the variables with index in G<sub>j'</sub>, which vanish here. So X<sup>(j')</sup> = 0 along this curve, and X = X<sup>(j)</sup>, which has only components with index in {1}∪G<sub>j</sub>. So z solves (1) with ε = ε<sub>j</sub> for all n. We have |z(t)|<sub>s</sub>² = |y|²+|u|² ≤ 0.7R², |z<sub>1</sub>(0)|² = R²/16, |z<sub>1</sub>(T<sub>j</sub>)|² ≥ (0.745R)² ≥ R²/2. The bound for T<sub>j</sub> is (3.1). ∎

*Proof of the Corollary.* By (A) and (B), (H1) to (H3) hold, F is real analytic on h<sub>s</sub>, and X is a bounded analytic map from the neighbourhood {|z|<sub>s</sub> \< 2R} of B to h<sub>s</sub>. Further, |I<sub>1</sub>(z<sup>j</sup>(T<sub>j</sub>)) − I<sub>1</sub>(z<sup>j</sup>(0))| ≥ R²/2 − R²/16 = 7R²/16, and exp(C√L<sub>j</sub> log L<sub>j</sub>) ≤ ε<sub>j</sub><sup>-b</sup> for j ≥ j(b), because √L log L = o(L). ∎

## 6. Supplement: frequencies of polynomial growth

In Theorem 1 the λ<sub>n</sub> are as large as ε<sub>j</sub><sup>-2</sup> for n between m<sub>j</sub> and 2m<sub>j</sub>, which is about exp(2(log n)²). This can be avoided.

**Theorem 2.** Let s > s' ≥ 0, R > 0, λ<sub>1</sub> ∈ ℝ and 0 \< a<sub>n</sub> ≤ n<sup>2s'</sup>. The statements (A), (B), (C) of Theorem 1 hold with suitable λ<sub>n</sub> which satisfy in addition 0 ≤ λ<sub>n</sub> ≤ n<sup>2s+4</sup> for all n ≥ 2.

**Idea.** In Section 4 the clock pays the energy which mode 1 gains. This changes its actions by about 1/Λ and its phases by about T/Λ, so Λ had to be larger than T. Now k \~ √L further modes ("absorbers") pay the energy, and the factor Im[e<sup>iθ<sub>i</sub></sup>z<sub>1</sub>] is replaced by a linear form which vanishes to order 2k+1 at the middle of the pulse along the unperturbed orbit.

**Definitions.** L, m, μ, d, D, r, Ω as in Section 3. New: k = ⌈12√L⌉ (≤ m for small ε),

 G = {2m,…,3m−1}, n<sub>p</sub> = 3m+p−1 (1 ≤ p ≤ k), ω<sub>\*</sub> = m<sup>2s+2</sup>, Λ = m<sup>2s+4</sup>, τ = 8/(μΛ), P = (4m)<sup>-2s</sup>D<sup>-1</sup>L<sup>-D</sup>, T' = τ+4R√D/(εPμ).

Then (3.1), (3.2), (3.3) hold for small ε. Define ν<sub>n</sub>, K, σ<sub>0</sub> = rm<sup>-1/2</sup>, λ<sub>n</sub> (n ∈ G), û, γ, M, t<sub>i</sub> as in Section 3 with these new values; (3.4)–(3.6) hold, now with γ ≤ εPτ/2. For the absorbers put λ<sub>n<sub>p</sub></sub> = pω<sub>\*</sub>. As all n ∈ G are ≥ 2m, λ<sub>n</sub> ≤ 2Λ ≤ n<sup>2s+4</sup>; also pω<sub>\*</sub> ≤ m<sup>2s+3</sup> ≤ n<sub>p</sub><sup>2s+4</sup>. For small ε,

(6.1) kω<sub>\*</sub>τ = 8km<sup>-7/4</sup> ≤ 1/m, and εPT' ≤ 5R√D/μ.

Put b<sub>\*</sub> = 24Ωk<sup>1/2</sup>/ω<sub>\*</sub>. For small ε, kb<sub>\*</sub> ≤ 1 and k<sup>1/2</sup>(4m)<sup>2s</sup>b<sub>\*</sub> ≤ 1, (4m)<sup>2s</sup>b<sub>\*</sub> ≤ 1/m.

Write y = z<sub>1</sub>, v<sub>p</sub> = n<sub>p</sub><sup>s</sup>z<sub>n<sub>p</sub></sub>, u<sub>n</sub> = n<sup>s</sup>z<sub>n</sub> (n ∈ G). For 𝒜 = (c<sub>i</sub>,θ<sub>i</sub>,(θ<sub>i,p</sub>)<sub>p</sub>,(b<sub>i,p</sub>)<sub>p</sub>)<sub>i\<M</sub> with real θ<sub>i</sub>, θ<sub>i,p</sub>, b<sub>i,p</sub> put

 F<sub>𝒜</sub> = PΣ<sub>i</sub>|⟨u,c<sub>i</sub>⟩/r²|<sup>D</sup> ℓ<sub>i</sub>, ℓ<sub>i</sub> = Im[e<sup>iθ<sub>i</sub></sup>y] + Σ<sub>p</sub>b<sub>i,p</sub>Im[e<sup>iθ<sub>i,p</sub></sup>v<sub>p</sub>].

𝒜 is called admissible if |c<sub>i</sub>−û(t<sub>i</sub>)| ≤ r/m and |b<sub>i,p</sub>| ≤ b<sub>\*</sub> for all i, p.

**Size.** For admissible 𝒜 and |z|<sub>s</sub>,|w|<sub>s</sub> ≤ ρ: |F<sub>𝒜</sub>| ≤ 4ρ(ρ/(rL))<sup>D</sup> and |X<sub>𝒜</sub>|<sub>s</sub> ≤ 4(ρ/(rL))<sup>D</sup>. The proof is that of Lemma 3 with ε<sup>1/2</sup> replaced by 1/m (note 3/m ≤ μ and (1+3/m)<sup>d</sup> ≤ 3/2), with |S<sub>i</sub>| ≤ ρ replaced by |ℓ<sub>i</sub>| ≤ ρ(1+kb<sub>\*</sub>) ≤ 2ρ. Here ℓ<sub>i</sub> stands for its extension (e<sup>iθ<sub>i</sub></sup>z<sub>1</sub>−e<sup>−iθ<sub>i</sub></sup>w<sub>1</sub>)/(2i)+Σ<sub>p</sub>b<sub>i,p</sub>n<sub>p</sub><sup>s</sup>(e<sup>iθ<sub>i,p</sub></sup>z<sub>n<sub>p</sub></sub>−e<sup>−iθ<sub>i,p</sub></sup>w<sub>n<sub>p</sub></sub>)/(2i). The new components are n<sub>p</sub><sup>s</sup>X<sub>n<sub>p</sub></sub> = (P/2)n<sub>p</sub><sup>2s</sup>Σ<sub>i</sub>q<sub>i</sub><sup>d</sup>q̃<sub>i</sub><sup>d</sup>b<sub>i,p</sub>e<sup>−iθ<sub>i,p</sub></sup>. Their ℓ²-norm is ≤ k<sup>1/2</sup>(4m)<sup>2s</sup>b<sub>\*</sub>P(ρ/r)<sup>D</sup> ≤ (ρ/(rL))<sup>D</sup>.

**The system.** With z<sub>n</sub> = 0 outside {1}∪G∪{n<sub>p</sub>}, y = ϱe<sup>−iα</sup>, v<sub>p</sub> = ϱ<sub>p</sub>e<sup>−iα<sub>p</sub></sup>, u<sub>n</sub> = J<sub>n</sub><sup>1/2</sup>e<sup>−i(ν<sub>n</sub>t+φ<sub>n</sub>)</sup>, ω<sub>0</sub>(ϱ) = λ<sub>1</sub>+a<sub>1</sub>ϱ², ω<sub>p</sub>(ϱ<sub>p</sub>) = pω<sub>\*</sub>+a<sub>n<sub>p</sub></sub>n<sub>p</sub><sup>-2s</sup>ϱ<sub>p</sub>²:

 ϱ' = Re(e<sup>iα</sup>k<sub>0</sub>), α' = ω<sub>0</sub>(ϱ)−Im(k<sub>0</sub>/y), ϱ<sub>p</sub>' = Re(e<sup>iα<sub>p</sub></sup>h<sub>p</sub>), α<sub>p</sub>' = ω<sub>p</sub>(ϱ<sub>p</sub>)−Im(h<sub>p</sub>/v<sub>p</sub>), J<sub>n</sub>' and φ<sub>n</sub>' as in (4.3),

 k<sub>0</sub> = (εP/2)Σ<sub>i</sub>|q<sub>i</sub>|<sup>D</sup>e<sup>−iθ<sub>i</sub></sup>, h<sub>p</sub> = (εP/2)n<sub>p</sub><sup>2s</sup>Σ<sub>i</sub>|q<sub>i</sub>|<sup>D</sup>b<sub>i,p</sub>e<sup>−iθ<sub>i,p</sub></sup>, k<sub>n</sub> = −iεPd n<sup>2s</sup>r<sup>-2</sup>Σ<sub>i</sub>|q<sub>i</sub>|<sup>D−2</sup>q<sub>i</sub>ℓ<sub>i</sub>c<sub>i,n</sub>.

**Boxes.** Put β = rk<sup>-1/2</sup>, C<sub>3</sub> = 14Ω+4a<sub>1</sub>R²+2, C<sub>2</sub> = 3C<sub>3</sub>/r² and η = C<sub>2</sub>(εP)²D(4m)<sup>2s</sup>τ². 𝒞<sub>i</sub> is given by

 |ϱ−R/4−iγ| ≤ iγ/100, |α| ≤ Ωiτ, |ϱ<sub>p</sub>−β| ≤ 2iγ/m, |α<sub>p</sub>| ≤ 2kω<sub>\*</sub>iτ, |J<sub>n</sub>−σ<sub>0</sub>²| ≤ 4ησ<sub>0</sub>²·iτ, |φ<sub>n</sub>| ≤ 2η(1+2r²T')·iτ.

For x<sub>i</sub> = (ϱ<sub>i</sub>,α<sub>i</sub>,(ϱ<sub>i,p</sub>),(α<sub>i,p</sub>),J<sup>(i)</sup>,φ<sup>(i)</sup>) ∈ 𝒞<sub>i</sub>, i \< M, put ω<sub>i,0</sub> = ω<sub>0</sub>(ϱ<sub>i</sub>), ω<sub>i,p</sub> = ω<sub>p</sub>(ϱ<sub>i,p</sub>), θ<sub>i</sub> = α<sub>i</sub>+ω<sub>i,0</sub>τ/2, θ<sub>i,p</sub> = α<sub>i,p</sub>+ω<sub>i,p</sub>τ/2, c<sub>i,n</sub> as in (4.4), and

(6.2) b<sub>i,p</sub> = χ<sub>i,p</sub>ϱ<sub>i</sub>ω<sub>i,0</sub>/(ϱ<sub>i,p</sub>ω<sub>i,p</sub>), χ<sub>i,p</sub> = −Π<sub>q≠p</sub>(ω<sub>i,q</sub>²−ω<sub>i,0</sub>²)/(ω<sub>i,q</sub>²−ω<sub>i,p</sub>²).

By Lagrange interpolation of the polynomials 1, X, …, X<sup>k−1</sup> at the points X = ω<sub>i,p</sub>²,

(6.3) ω<sub>i,0</sub><sup>2l</sup>+Σ<sub>p</sub>χ<sub>i,p</sub>ω<sub>i,p</sub><sup>2l</sup> = 0 for 0 ≤ l ≤ k−1.

*Step 1'.* As in Step 1, R/4 ≤ ϱ ≤ 0.76R in the boxes. Further Mγ ≤ R/2+γ ≤ R, so |ϱ<sub>p</sub>−β| ≤ 2R/m ≤ β/4 in the boxes. By (6.1), ηT'² ≤ 25C<sub>2</sub>R²D²(4m)<sup>2s</sup>τ²μ<sup>-2</sup> ≤ C D²m<sup>−2s−7</sup>, which is ≤ m<sup>-3</sup> for small ε. As T' ≥ 4R/ε ≥ 1 for small ε, also ηT' ≤ ηT'². So |J<sub>n</sub>/σ<sub>0</sub>²−1| ≤ 1/(8m), |φ<sub>n</sub>| ≤ 1/(8m) in the boxes, and |c<sub>i</sub>−û(t<sub>i</sub>)| ≤ r/m.

Bound of χ: ω<sub>i,q</sub> = ω<sub>\*</sub>(q+e<sub>q</sub>) with 0 ≤ e<sub>q</sub> ≤ e := R²/ω<sub>\*</sub>, and |ω<sub>i,0</sub>| ≤ Ω ≤ ω<sub>\*</sub>. So

 |χ<sub>i,p</sub>| ≤ Π<sub>q≠p</sub>(q²/|q²−p²|)·((1+e)²/(1−e))<sup>k−1</sup> ≤ 2·(3/2) = 3 for small ε,

because Π<sub>q≠p, 1≤q≤k</sub>q²/|q²−p²| = 2(k!)²/((k−p)!(k+p)!) ≤ 2, and ke → 0. Hence |b<sub>i,p</sub>| ≤ 3RΩ·2/(βω<sub>\*</sub>) = b<sub>\*</sub>. So 𝒜(x) is admissible, and it is continuous in x.

*Step 2'.* As in Step 2, with (4.5) replaced by

(4.5') R/8 ≤ ϱ ≤ 0.77R, β/2 ≤ ϱ<sub>p</sub> ≤ 2β, |J<sub>n</sub>/σ<sub>0</sub>²−1| ≤ 1/(4m), |φ<sub>n</sub>| ≤ 1/(4m).

(a') |q<sub>i'</sub>−K(t−t<sub>i'</sub>)| ≤ 3/m for all i'.

(b') For i' ≠ i, |q<sub>i'</sub>| ≤ 2μ. So Σ<sub>i'≠i</sub>|q<sub>i'</sub>|<sup>D−1</sup> ≤ ε<sup>10</sup>, also with exponent D. |q<sub>i</sub>|<sup>D−1</sup>, |q<sub>i</sub>|<sup>D</sup> ≤ 2, and ||q<sub>i</sub>|<sup>D</sup>−|K(t−t<sub>i</sub>)|<sup>D</sup>| ≤ 6D/m.

(c') |k<sub>0</sub>| ≤ 2εP, |h<sub>p</sub>| ≤ 2εP/m. So |ϱ−ϱ<sub>i</sub>| ≤ 2εPτ, |ϱ<sub>p</sub>−ϱ<sub>i,p</sub>| ≤ 2εPτ/m, |α'| ≤ Ω, |α−θ<sub>i</sub>| ≤ Ωτ (as in (c)), 0 ≤ α<sub>p</sub>' ≤ 2kω<sub>\*</sub>, |α<sub>p</sub>−θ<sub>i,p</sub>| ≤ 2kω<sub>\*</sub>τ.

(d') *Claim: |ℓ<sub>i</sub>(t)| ≤ C<sub>3</sub>εPτ², with C<sub>3</sub> = 14Ω+4a<sub>1</sub>R²+2 as above.* Put x = t−t<sub>i</sub>, δ<sub>0</sub> = α(t)−θ<sub>i</sub>−ω<sub>i,0</sub>x, δ<sub>p</sub> = α<sub>p</sub>(t)−θ<sub>i,p</sub>−ω<sub>i,p</sub>x. Then δ<sub>0</sub> = ∫<sub>iτ</sub><sup>t</sup>[a<sub>1</sub>(ϱ²−ϱ<sub>i</sub>²)−Im(k<sub>0</sub>/y)] and Im(k<sub>0</sub>/y) = (εP/2)ϱ<sup>-1</sup>Σ<sub>i'</sub>|q<sub>i'</sub>|<sup>D</sup>sin(α−θ<sub>i'</sub>). By (b'), (c') and ε<sup>10</sup> ≤ Ωτ,

 |δ<sub>0</sub>| ≤ (4a<sub>1</sub>R+12Ω/R)εPτ².

In the same way, with n<sub>p</sub><sup>2s</sup>|b<sub>i',p</sub>| ≤ 1/m and ε<sup>10</sup> ≤ kω<sub>\*</sub>τ,

 |δ<sub>p</sub>| ≤ (8β/m+5kω<sub>\*</sub>/(mβ))εPτ².

We have ℓ<sub>i</sub>(t) = −ϱsin(ω<sub>i,0</sub>x+δ<sub>0</sub>)−Σ<sub>p</sub>b<sub>i,p</sub>ϱ<sub>p</sub>sin(ω<sub>i,p</sub>x+δ<sub>p</sub>). Compare with −f<sub>i</sub>(x), f<sub>i</sub>(x) = ϱ<sub>i</sub>sin(ω<sub>i,0</sub>x)+Σ<sub>p</sub>b<sub>i,p</sub>ϱ<sub>i,p</sub>sin(ω<sub>i,p</sub>x). The first terms differ by at most |ϱ−ϱ<sub>i</sub>||α−θ<sub>i</sub>|+ϱ<sub>i</sub>|δ<sub>0</sub>| ≤ (2Ω+4a<sub>1</sub>R²+12Ω)εPτ². For each p the terms (without b<sub>i,p</sub>) differ by at most

 |ϱ<sub>p</sub>−ϱ<sub>i,p</sub>||α<sub>p</sub>−θ<sub>i,p</sub>|+ϱ<sub>i,p</sub>|δ<sub>p</sub>| ≤ εPτ²(4kω<sub>\*</sub>+16β²+10kω<sub>\*</sub>)/m ≤ 15kω<sub>\*</sub>εPτ²/m.

The last step uses 16β² = R²/k ≤ kω<sub>\*</sub>, which holds for small ε. Multiply by b<sub>\*</sub> = 24Ωk<sup>1/2</sup>/ω<sub>\*</sub> and sum over p ≤ k: the result is ≤ 360Ωk<sup>5/2</sup>m<sup>-1</sup>εPτ² ≤ εPτ².

By (6.2), b<sub>i,p</sub>ϱ<sub>i,p</sub>ω<sub>i,p</sub> = χ<sub>i,p</sub>ϱ<sub>i</sub>ω<sub>i,0</sub>. So f<sub>i</sub><sup>(2l+1)</sup>(0) = (−1)<sup>l</sup>ϱ<sub>i</sub>ω<sub>i,0</sub>(ω<sub>i,0</sub><sup>2l</sup>+Σ<sub>p</sub>χ<sub>i,p</sub>ω<sub>i,p</sub><sup>2l</sup>) = 0 for l ≤ k−1 by (6.3), and f<sub>i</sub> is odd. Taylor's formula with ω<sub>i,p</sub> ≤ 2kω<sub>\*</sub> and |x| ≤ τ/2 gives

 |f<sub>i</sub>(x)| ≤ (τ/2)<sup>2k+1</sup>/(2k+1)!·RΩ(1+3k)(2kω<sub>\*</sub>)<sup>2k</sup> ≤ RΩτ(kω<sub>\*</sub>τ)<sup>2k</sup> ≤ RΩτm<sup>-2k</sup> ≤ RΩτε<sup>24</sup> ≤ εPτ².

The sum of the three bounds is C<sub>3</sub>εPτ². This proves the claim.

(e') For i' ≠ i, |ℓ<sub>i'</sub>| ≤ ϱ+kb<sub>\*</sub>·2β ≤ 2R. So |k<sub>n</sub>| ≤ εP(D/2)(4m)<sup>2s</sup>r<sup>-2</sup>·2σ<sub>0</sub>·(2C<sub>3</sub>εPτ²+2Rε<sup>10</sup>) ≤ ησ<sub>0</sub>, because C<sub>2</sub> = 3C<sub>3</sub>/r² and 2Rε<sup>10</sup> ≤ C<sub>3</sub>εPτ² for small ε. Hence |J<sub>n</sub>'| ≤ 4ησ<sub>0</sub>² and |φ<sub>n</sub>'| ≤ 4ηr²T'+2η, as in (e).

(f') |ϱ'−(εP/2)|K(t−t<sub>i</sub>)|<sup>D</sup>| ≤ (εP/2)(6D/m+Ω²τ²+ε<sup>10</sup>) ≤ (εP/2)·7D/m. By (3.6) the increment of ϱ over the segment differs from γ by at most 28D<sup>3/2</sup>m<sup>-3/4</sup>γ ≤ γ/100. In the same way (εP/2)∫Σ<sub>i'</sub>|q<sub>i'</sub>|<sup>D</sup> dt ≤ 1.01γ over the segment, and |ϱ<sub>p</sub>'| ≤ (1/m)(εP/2)Σ<sub>i'</sub>|q<sub>i'</sub>|<sup>D</sup>. So ϱ<sub>p</sub> changes by at most 2γ/m.

By (c') also α and α<sub>p</sub> stay bounded. So the solution exists on the whole segment, stays strictly inside (4.5') there, and is in 𝒞<sub>i+1</sub> at its end.

*Step 3'.* The fixed point argument of Step 3 applies, now with the open region ϱ > 0, ϱ<sub>p</sub> > 0, J<sub>n</sub> > 0. The orbit has |z|<sub>s</sub>² ≤ (0.77R)²+k(β+2R/m)²+r²(1+1/m)² ≤ 0.75R², |y(0)| = R/4, |y(Mτ)| ≥ 0.745R.

*Conclusion.* The blocks {2m<sub>j</sub>,…,3m<sub>j</sub>+k<sub>j</sub>−1} are contained in [2m<sub>j</sub>,4m<sub>j</sub>), so they are disjoint if m<sub>j+1</sub> ≥ 2m<sub>j</sub>. For n ≥ 2 in no block put λ<sub>n</sub> = 0; this replaces the sentence on the n in no G<sub>j</sub> in Section 5. F<sub>j'</sub> is homogeneous of degree D<sub>j'</sub> ≥ 2 in the clock variables of block j'. So on the orbit of block j all first derivatives of F<sub>j'</sub>, j' ≠ j, vanish. The rest is as in Section 5. ∎

**Remark (growth from below).** The λ<sub>n</sub> with n ≥ 2 in no block can be chosen freely: F does not depend on these z<sub>n</sub>, and z<sub>n</sub> = 0 for these n on the orbits used. Put λ<sub>n</sub> = n<sup>2s+3</sup> there instead of 0. Then, if ε<sub>\*</sub> is small enough, 4<sup>−2s−2</sup>n<sup>2s+2</sup> ≤ λ<sub>n</sub> ≤ n<sup>2s+4</sup> for all n ≥ 2. Indeed, for 2m<sub>j</sub> ≤ n ≤ 3m<sub>j</sub>−1 we have λ<sub>n</sub> ≥ m<sub>j</sub><sup>2s+4</sup>−r² ≥ ½m<sub>j</sub><sup>2s+4</sup> ≥ m<sub>j</sub><sup>2s+2</sup> ≥ (n/3)<sup>2s+2</sup>. For n = 3m<sub>j</sub>+p−1, 1 ≤ p ≤ k<sub>j</sub>, we have n \< 4m<sub>j</sub> and λ<sub>n</sub> = pm<sub>j</sub><sup>2s+2</sup> ≥ (n/4)<sup>2s+2</sup>. The upper bounds were shown above, and for n in no block both bounds are clear.

## 7. What this does and does not settle

* It settles Claim N in its strong form: one F for all b, one fixed action, κ = 7R²/16, all s > s' ≥ 0, all R. So (H1)–(H3) do not imply stability of the actions for times ε<sup>-1-b</sup>, for any b > 0, even if F and X are entire on h<sub>s</sub> and bounded on bounded sets, and even for the formal sum H = Σλ<sub>n</sub>I<sub>n</sub> + ½ΣI<sub>n</sub>².
* The time is at most ε<sub>j</sub><sup>-1-b<sub>j</sub></sup> with b<sub>j</sub> = C(log L<sub>j</sub>)/√L<sub>j</sub> → 0, L<sub>j</sub> = log(1/ε<sub>j</sub>). Nothing is claimed for times M/ε with fixed M.
* The λ<sub>n</sub> are chosen for the example, by a random choice in an interval. Nothing is claimed for given frequencies such as λ<sub>n</sub> = n², nor for functions F coming from a partial differential equation.
* The instability is shown for a sequence ε<sub>j</sub> → 0 and for special solutions, not for all small ε and not for generic initial data.
* F is a convergent sum of polynomials of growing degree, not a polynomial.

**Known stability theorems.** Theorem 1 does not contradict the known theorems of Nekhoroshev type for infinitely many degrees of freedom. G. Benettin, J. Fröhlich and A. Giorgilli (*A Nekhoroshev-type theorem for Hamiltonian systems with infinitely many degrees of freedom*, Comm. Math. Phys. 119 (1988), 95–108) assume independent Gaussian frequencies, a cubic pair interaction which decays rapidly, and small initial data localised near one site. D. Bambusi and A. Giorgilli (*Exponential stability of states close to resonance in infinite-dimensional Hamiltonian systems*, J. Statist. Phys. 71 (1993), 569–606) and D. Bambusi (*Nekhoroshev theorem for small amplitude solutions in nonlinear Schrödinger equations*, Math. Z. 230 (1999), 345–387; see J. Pöschel, *On Nekhoroshev estimates for a nonlinear Schrödinger equation and a theorem by Bambusi*, Nonlinearity 12 (1999), 1587–1600, Theorem 1.1) assume that essentially a fixed finite number of frequencies or modes is excited, and the smallness condition depends on them. P. Perfetti (*A Nekhoroshev theorem for some infinite-dimensional systems*, Commun. Pure Appl. Anal. 5 (2006), 125–146) needs frequencies which grow very fast from each degree of freedom to the next. Here z<sup>j</sup> excites m<sub>j</sub>+1 modes with clock frequencies in one interval [Λ<sub>j</sub>,2Λ<sub>j</sub>], coupled by a polynomial of degree D<sub>j</sub>+1, and m<sub>j</sub>, D<sub>j</sub> → ∞.

This comparison is taken from the report on the main theorem. I have compared it with the introductions and the main theorems of four of these papers, but I have not read their proofs (31 December 2026; Benettin, Fröhlich and Giorgilli in a scan with recognition errors, Bambusi and Giorgilli in the version on Giorgilli's page). I know Bambusi's own paper only through Pöschel's.

## 8. What is new, and what is due to others

* Classical tools: Hoeffding's inequality (proved in Lemma 1 in the form needed), an inequality of A. Selberg (E. Bombieri, *A note on the large sieve*, Acta Arith. 18 (1971), 401–404, Proposition 1), which for the vectors c<sub>i</sub><sup>⊗d</sup> gives Lemma 2 (the text proves it directly), Brouwer's fixed point theorem, continuous dependence of solutions of ordinary differential equations on parameters, Lagrange interpolation, and the fact that locally uniform limits of holomorphic maps are holomorphic and that their derivatives converge (used in (B)). No other theorem from the literature is used, and no unrefereed text.
* The idea to couple a fixed degree of freedom with a large number of others, about log(1/ε) of them, is stated in the abstract of J. Bourgain and V. Kaloshin, *On diffusion in high-dimensional Hamiltonian systems*, J. Funct. Anal. 229 (2005), 1–61. I have read only its abstract (record 8516 of research-explorer.ista.ac.at, read 31 December 2026) and the description of it in the introduction of A. Bounemoura, *An example of instability in high-dimensional Hamiltonian systems*, arXiv:1006.2296v2 (8 November 2010). According to this description they obtain, for perturbations of size ε<sub>n</sub> \~ e<sup>-n</sup> in n degrees of freedom, drift times \~ε<sub>n</sub><sup>-1</sup>, and ε<sub>n</sub><sup>-1-c</sup> for every c > 0 for the analytic example of their first part. There the system depends on n. According to the same introduction, the first part of the paper of 2005 (explicit examples) is due to Bourgain and the second part to Kaloshin. I have not read their proofs, and the proof above does not use them.
* There is an earlier example in J. Bourgain, *On diffusion in high-dimensional Hamiltonian systems and PDE*, J. Anal. Math. 80 (2000), 1–35. I have not read this example. The audited version of this text did not mention the paper; both audits pointed it out after the proof was finished. I have read only its first two pages (publisher's preview) and the review by B. Kruglikov for zbMATH (in the copy at portal.mardi4nfdi.de, item Q1580484), both on 31 December 2026. According to the review, the paper proves stability for long times for a nonlinear Schrödinger equation on the circle with typical initial data. On the example the review says only: "At the end of the paper the author exhibits a diffusive Hamiltonian even in a finite-dimensional (though big) space, where a restriction on the ℓ²-bound comparing to the perturbation size ε is violated." Theorem 1 is about one function F on the infinite dimensional space h<sub>s</sub>, the same for all ε<sub>j</sub>. I cannot say how that example compares with Theorem 1 in the integrable part, the regularity and the time, and I cannot exclude that it already uses the idea of coupling one degree of freedom with many others.
* J. Bourgain, *Remarks on stability and diffusion in high-dimensional Hamiltonian systems and partial differential equations*, Ergodic Theory Dynam. Systems 24 (2004), 1331–1357, is according to its abstract a partial survey of KAM theory for infinite-dimensional lattice models and Hamiltonian PDEs, with emphasis on Nekhoroshev stability and growth of higher Sobolev norms, and with some new results. I have read only the abstract (31 December 2026). I do not know whether the paper contains a related example.
* The author found the construction above (random clock, almost orthogonal powers, Brouwer argument, absorbers, one entire F on h<sub>s</sub> for all ε<sub>j</sub>). The clock and the pulses have a forerunner in the coupling lemma of Herman, Marco and Sauzin with its "synchronisation" conditions: there a coupling f⊗g acts on the first factor only when the second factor is at a given point of its periodic orbit. I have read this lemma with its proof as Lemma 3.1 in Bounemoura's paper, arXiv:1006.2296v2. I have not read its source, J.-P. Marco and D. Sauzin, *Stability and instability for Gevrey quasi-convex near-integrable Hamiltonian systems*, Publ. Math. Inst. Hautes Études Sci. 96 (2002), 199–275. I have made no systematic search of the literature, so I make no claim of priority.

## 9. Numerical check (not part of the proof; the programs are in the folder checks/loss-of-stability)

Blocks with 80 clock modes, D = 20, M = 150 pulses, a<sub>n</sub> = 1, weights n<sup>2s</sup> replaced by 1, were integrated numerically, with centres computed along the orbit; then the one autonomous system with all pulses was integrated from time 0. Without absorbers (Λ = 100) |z<sub>1</sub>| grew from 0.25 to 0.321258 (predicted from γ: 0.321273), and the clock actions changed by at most 1.5 %. With two absorbers |z<sub>1</sub>| grew to 0.321273, and the clock actions changed by at most 0.0023 %. The main inequalities used "for small ε" were also evaluated in logarithmic scale for four choices of (s, R, λ<sub>1</sub>, a<sub>1</sub>) and √L = 2.5·10⁴, 10⁵, 10⁶; all of these hold there. Some simple ones, for example k ≤ m and r² ≤ Λ, were not included.
