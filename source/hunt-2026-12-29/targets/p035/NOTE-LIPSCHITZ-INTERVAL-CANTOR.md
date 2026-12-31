*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It decides no case of the question of P035 itself: the case α = 1 stays open. (Added on 31 December 2026: for d = 2 this case is decided now, with a positive answer; see `NOTE-DUNFORD-PETTIS-PLANE.md`, Theorem Q. For d ≥ 3 it stays open.) Two other AI agents, who had no part in writing the text, audited it line by line in a hostile way: the first one Sections 0 to 5 and 8 to 10 (`AUDIT-LIPSCHITZ-INTERVAL-CANTOR-A.md`), the second one Sections 6 to 8, and Section 9 as far as these sections use it (`AUDIT-LIPSCHITZ-INTERVAL-CANTOR-B.md`). The verdicts are "valid with minor fixes" and "valid"; no gap and no mathematical error was found. The fixes are made in this version, and the second auditor confirmed the changed lines in Sections 6 to 9. The fixes concern the wording of Remark 5, the credit to Bourgain's paper of 1984, missing references, and explanations; no theorem was changed, and in the proofs only explanations, one notation and one count were changed. Four pieces of Section 0 were added after the audits: Remarks 6 and 7, whose proofs are taken from Sections 2.1 and 2.2 of the first report, with some details added, and the paragraphs "Subsets of ℝ<sup>d</sup>" and "Products with Cantor sets and the square", which carry out finding F3 of the same report. The AI agent that prepared the publication checked these pieces line by line and found them correct. The reports contain second proofs of some critical steps: Lemma 2.1, (4.8) and the step from Theorem 1 to Theorem 2 (Section 4 of the first report), and the estimate of Lemma 7.1 (Section 5 of the second one); there is no independent proof of the whole. The text is not refereed, and no human has checked it. sha256 of the audited version: fa0025269725d9dac07dd6d61938987d471f47ba47ee419818d10734e7ee3bd7.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# The Dunford–Pettis property for functions that are Lipschitz in one direction and Hölder continuous in the others

(Problem P035, Bourgain's question on the DPP of the bidual of C<sup>(1)</sup>(𝕋<sup>d</sup>). This note continues `NOTE-TREES-AND-SCALES.md` in the same folder, which is quoted as [T].)

## 0. Result, consequences, and what is not settled

Property (L), the finite form of the Dunford–Pettis property (DPP) of the paper [P] (*A betting argument for the Dunford–Pettis property*, file `papers/p035-betting-dunford-pettis.tex` of this collection), is defined in [T, Section 2]. If a space E has (L), then E and all its duals have the DPP, and if E = Z<sup>\*</sup>, then Z has it, too ([T, Proposition 2.1]).

Let m ≥ 2, R ≥ 2 be integers. For N ∈ ℕ∪{∞} let $`C_N=\{1,\dots,m\}^{N}`$ with the ultrametric $`|c-c'|=R^{-i}`$, where i is the first place at which c and c′ differ, and let $`M_N=[0,1]\times C_N`$ with the metric $`|t-t'|+|c-c'|`$.

**Theorem 1.** The space Lip<sub>0</sub>(M<sub>∞</sub>) has property (L), for arbitrary moduli F, G. So $`\mathrm{Lip}_0([0,1]\times C_\infty)`$, all its duals and the Lipschitz-free space ℱ([0,1]×C<sub>∞</sub>) have the DPP. The spaces Lip<sub>0</sub>(M<sub>N</sub>), N < ∞, have property (L) uniformly.

Recall that a metric space is *doubling* if there is a number D ∈ ℕ, a *doubling constant*, such that every ball is contained in the union of at most D balls of half the radius.

**Theorem 2 (one Lipschitz direction, Hölder continuity in the other directions).** Let (Y,ρ) be a doubling metric space, let 0 < α < 1, let I = [0,1] or I = ℝ, and let I×Y have the metric $`|t-t'|+\rho(y,y')^\alpha`$. Then Lip<sub>0</sub>(I×Y) has property (L). So this space, all its duals and the Lipschitz-free space of I×Y have the DPP.

For example, let $`Y=[0,1]^{d-1}`$, d ≥ 2, with the Euclidean metric. Then Lip<sub>0</sub>([0,1]×Y) is the space of all functions f on the cube [0,1]<sup>d</sup> with f(0) = 0 and $`|f(t,y)-f(t',y')|\le L(|t-t'|+|y-y'|^\alpha)`$ for some L. For α = 1 this is the space Lip<sub>0</sub>([0,1]<sup>d</sup>) of Bourgain's question. (With I = ℝ, Y = ℝ and α = ½ one gets the functions of a space variable t and a time variable y which are Lipschitz continuous for the parabolic metric.) The theorem says nothing about α = 1, and the constants in its proof tend to infinity for α → 1.

The same can be said for the torus. We write the points of 𝕋<sup>d</sup>, 𝕋 = ℝ/ℤ, as (t,y), t ∈ 𝕋, y ∈ 𝕋<sup>d−1</sup>. For 0 < α ≤ 1 and f ∈ C<sup>∞</sup>(𝕋<sup>d</sup>) let
```math
\|f\|_{1,\alpha}=\max\Bigl\{\|f\|_\infty,\ \|\partial_tf\|_\infty,\ \sup_{t,\,y\ne y'}\frac{|f(t,y)-f(t,y')|}{|y-y'|^\alpha}\Bigr\},
```
and let $`C^{1,\alpha}_*(𝕋^d)`$ be the completion of C<sup>∞</sup>(𝕋<sup>d</sup>) in this norm. For α = 1 this is C<sup>(1)</sup>(𝕋<sup>d</sup>) with an equivalent norm.

**Corollary 3.** Let d ≥ 2 and 0 < α < 1. Then $`C^{1,\alpha}_*(𝕋^d)`$ has property (L). So its bidual $`C^{1,\alpha}_*(𝕋^d)^{**}`$ and all its duals have the DPP. The same is true for the space $`ℒ^{1,\alpha}(𝕋^d)`$ of all functions f on 𝕋<sup>d</sup> with ‖f‖<sub>1,α</sub> < ∞, where ‖∂<sub>t</sub> f‖<sub>∞</sub> stands for the Lipschitz constant in the variable t.

For α = 1 the statement on the bidual of $`C^{1,\alpha}_*(𝕋^d)`$ is Bourgain's question. For α < 1 the DPP of the space $`C^{1,\alpha}_*(𝕋^d)`$ itself and of its dual follows already from Bourgain's paper of 1984 (Remark 6). The bidual and the higher duals are not covered by that argument.

**Corollary 4 (subsets, Cantor sets).** (a) Let I×Y be as in Theorem 2 and let M be a metric space which is bi-Lipschitz equivalent to a non-empty subset of I×Y. Then Lip<sub>0</sub>(M) has property (L); so Lip<sub>0</sub>(M), all its duals and ℱ(M) have the DPP.
(b) The same is true if Y is a bounded doubling ultrametric space and M is a metric space which is bi-Lipschitz equivalent to a non-empty subset of [0,1]×Y, with the metric $`|t-t'|+\rho(y,y')`$ of Theorem 1. In particular it holds for $`M=[0,1]\times Y_0\subsetℝ^2`$, $`Y_0=\{\sum_{i\ge1}\varepsilon_i4^{-i}:\varepsilon_i\in\{0,1\}\}`$, with the Euclidean metric.

**Remark 5 (these spaces are not complemented subspaces of C(K)-spaces).** Let Y contain a subset that is homeomorphic to {0,1}<sup>ℕ</sup> (if Y is compact, this means that Y is uncountable), as in Theorem 2 or in Corollary 4(b). Then Lip<sub>0</sub>([0,1]×Y) is not isomorphic to ℓ<sub>∞</sub>, and ℱ([0,1]×Y) is not isomorphic to a subspace of an L<sub>1</sub>-space, by [KK, Theorem A]. So Lip<sub>0</sub>([0,1]×Y) is not isomorphic to a complemented subspace of a C(K)-space: such a dual space is injective; since ℱ([0,1]×Y) is separable, its dual Lip<sub>0</sub>([0,1]×Y) is isometric to a subspace of ℓ<sub>∞</sub>, so it would be complemented in ℓ<sub>∞</sub> and, by a theorem of J. Lindenstrauss, isomorphic to ℓ<sub>∞</sub>. The product is essential: for infinite doubling Y the space Lip<sub>0</sub>(Y,ρ<sup>α</sup>) alone is isomorphic to ℓ<sub>∞</sub> (see [B, Theorem 4.9]), and Lip<sub>0</sub>([0,1]) is isometric to L<sub>∞</sub>[0,1].

### Proofs of Theorem 2, Corollary 3 and Corollary 4 from Theorem 1

We call a Banach space *good* if for some m, R it is isomorphic to a complemented subspace of an ℓ<sub>∞</sub>-sum of spaces X<sub>N,N′</sub> (Section 1, with these m, R). By (10.1) and [T, Proposition 2.1(iii),(iv)] good spaces have property (L). By the proof of Theorem 1 in Section 10 the space Lip<sub>0</sub>(M<sub>∞</sub>), $`M_\infty=[0,1]\times C_\infty(m,R)`$, is good, for all m, R.

**(0.1)** *Let K ≥ 1 and m, R be fixed, and let (E<sub>a</sub>)<sub>a∈A</sub> be a family of Banach spaces for which there are operators $`𝖠_a:E_a\to\mathrm{Lip}_0(M_\infty)`$, $`𝖡_a:\mathrm{Lip}_0(M_\infty)\to E_a`$ with 𝖡<sub>a</sub> 𝖠<sub>a</sub> = id and $`\|𝖠_a\|,\|𝖡_a\|\le K`$. Then the ℓ<sub>∞</sub>-sum of the family (E<sub>a</sub>) is good.* Indeed, Lip<sub>0</sub>(M<sub>∞</sub>) is a complemented subspace of an ℓ<sub>∞</sub>-sum of spaces X<sub>N,N′</sub>, and we can apply all these operators in every coordinate.

**Lemma 0.2.** *Let (Y,d) be a doubling ultrametric space with diam Y ≤ 1 and with the doubling constant D, and let m = max(2,D<sup>3</sup>), $`M_\infty=[0,1]\times C_\infty(m,4)`$. There are operators $`𝖠:\mathrm{Lip}_0([0,1]\times Y)\to\mathrm{Lip}_0(M_\infty)`$, $`𝖡:\mathrm{Lip}_0(M_\infty)\to\mathrm{Lip}_0([0,1]\times Y)`$ with 𝖡𝖠 = id and ‖𝖠‖, ‖𝖡‖ ≤ K(D). The same is true for every non-empty subset of [0,1]×Y in place of [0,1]×Y.*

*Proof.* For y ≠ y′ let $`d'(y,y')=4^{-i}`$, where i ≥ 0 and $`4^{-i-1}<d(y,y')\le4^{-i}`$. Then d′ is an ultrametric with d ≤ d′ ≤ 4d. A ball $`\{y':d(y,y')\le4^{-i}\}`$ is the disjoint union of balls $`\{y':d(y'',y')\le4^{-i-1}\}`$, and there are at most m of them: the ball is contained in the union of D<sup>3</sup> balls of radius 4<sup>−i</sup>/8, and every one of these, having a diameter ≤ 4<sup>−i</sup>/8, meets only one of the smaller balls. We number them by 1, 2, …. In this way every y ∈ Y gets a sequence $`c(y)\in C_\infty=C_\infty(m,4)`$, whose i-th digit is the number of the ball of radius 4<sup>−i</sup> around y in the ball of radius 4<sup>−i+1</sup> around y, and $`|c(y)-c(y')|=d'(y,y')/4`$. So [0,1]×Y is bi-Lipschitz equivalent, with constants at most 4, to a subset of M<sub>∞</sub>.

It remains to show that for every non-empty M′ ⊂ M<sub>∞</sub> there is a linear extension operator $`\mathrm{Lip}_0(M')\to\mathrm{Lip}_0(M_\infty)`$ with a norm that depends only on m; the restriction is a left inverse. We may assume that M′ is closed and contains the base point (the choice of the base point does not change the spaces up to isometry). Let k<sub>0</sub> be the smallest integer with $`2^{k_0}\ge m`$, and let $`v_1,\dots,v_m\in\{0,2\}^{k_0}`$ be different vectors. The map $`c\mapsto\sum_{i\ge1}4^{-i}v_{c_i}`$ is bi-Lipschitz from C<sub>∞</sub>(m,4) into ℝ<sup>k<sub>0</sub></sup>: if i is the first place where c, c′ differ, then in the maximum norm the distance of the images is at least $`2\cdot4^{-i}-\sum_{j>i}2\cdot4^{-j}=\frac43\,4^{-i}`$ and at most $`\frac83\,4^{-i}`$. So M<sub>∞</sub> is bi-Lipschitz equivalent to a compact subset M″ of $`ℝ^{1+k_0}`$. By Whitney's extension theorem there is for every closed set $`\emptyset\ne A\subsetℝ^{1+k_0}`$ a linear extension operator $`\mathrm{Lip}_0(A)\to\mathrm{Lip}_0(ℝ^{1+k_0})`$ whose norm depends only on k<sub>0</sub>. We apply this to the image A of M′ and restrict the extended functions to M″. □

*Proof of Corollary 4(b).* Let s = max(1, diam Y). If we divide the metric of [0,1]×Y by s and write τ = t/s, we get $`[0,1/s]\times(Y,\rho/s)`$, a subset of $`[0,1]\times(Y,\rho/s)`$, and diam(Y,ρ/s) ≤ 1. So the first part follows from Lemma 0.2, including its last sentence on subsets, and from (0.1), since a bi-Lipschitz bijection and the multiplication of the metric by a constant give isomorphic spaces. If i is the first place where the digits of y, y′ ∈ Y<sub>0</sub> differ, then $`\frac23\,4^{-i}\le|y-y'|\le\frac43\,4^{-i}`$. So Y<sub>0</sub> is bi-Lipschitz equivalent to C<sub>∞</sub>(2,4). □

**Lemma 0.3 (random ultrametrics).** *Let (Y,ρ) be a finite metric space with at least two points, diam Y ≤ 1, with the doubling constant D, and let 0 < α < 1. There are a finite probability space (Ω,ℙ) and ultrametrics d<sub>ω</sub> on Y, ω ∈ Ω, with values in [0,1], such that*
```math
\rho(y,y')^\alpha\le d_\omega(y,y')\quad(\omega\in\Omega),\qquad𝔼_\omega d_\omega(y,y')\le K(D,\alpha)\,\rho(y,y')^\alpha\qquad(y,y'\in Y),
```
*and such that the doubling constants of the spaces (Y,d<sub>ω</sub>) are at most K(D,α).*

*Proof.* Let J be so large that 2<sup>−J</sup> is smaller than all distances of different points. Let 𝒫<sub>0</sub> = {Y}. For 1 ≤ j ≤ J let $`Z_j=\{z_1,z_2,\dots\}\subset Y`$ be a maximal set of points with mutual distances > 2<sup>−j−2</sup>, and let u<sub>j</sub> be uniformly distributed in $`[2^{-j-2},2^{-j-1}]`$ (it does not matter whether the u<sub>j</sub> are independent). For every y ∈ Y there is z ∈ Z<sub>j</sub> with $`\rho(y,z)\le2^{-j-2}\le u_j`$. Let 𝒫<sub>j</sub> be the partition of Y for which y belongs to the cell with the number i, if i is the smallest number with $`\rho(y,z_i)\le u_j`$. The cells have diameters $`\le2u_j\le2^{-j}`$.

(a) *$`ℙ(𝒫_j\text{ separates }y,y')\le8D^3\,2^j\rho(y,y')`$.* If y, y′ are in different cells, let i be the smallest number for which $`\{\rho(y,z_i),\rho(y',z_i)\}`$ contains a number ≤ u<sub>j</sub>. Then exactly one of the two numbers is ≤ u<sub>j</sub>, so u<sub>j</sub> lies between them. For a given i this has the probability at most $`\rho(y,y')/2^{-j-2}`$. Only points $`z_i\in B(y,2^{-j-1})\cup B(y',2^{-j-1})`$ are possible, and there are at most 2D<sup>3</sup> of them, since a ball of radius 2<sup>−j−1</sup> is covered by D<sup>3</sup> balls of radius 2<sup>−j−4</sup>, and each of these contains at most one point of Z<sub>j</sub>.

(b) Let 𝒬<sub>j</sub> be the common refinement of 𝒫<sub>0</sub>, …, 𝒫<sub>j</sub>. Its cells have diameters ≤ 2<sup>−j</sup>, 𝒬<sub>0</sub> = {Y}, 𝒬<sub>J</sub> consists of single points, and by (a) $`ℙ(𝒬_j\text{ separates }y,y')\le16D^3\,2^j\rho(y,y')`$. A cell b of 𝒬<sub>j</sub> contains at most D<sup>6</sup> cells of 𝒬<sub>j+1</sub>: these cells correspond to the cells of 𝒫<sub>j+1</sub> which meet b, and the points $`z_i\in Z_{j+1}`$ which belong to them lie in a ball of radius $`2^{-j}+2^{-j-2}\le2^{-j+1}`$, which is covered by D<sup>6</sup> balls of radius 2<sup>−j−5</sup>, and each of these contains at most one point of Z<sub>j+1</sub>.

(c) For y ≠ y′ let $`d_\omega(y,y')=2^{-\alpha j}`$, if j is the largest number for which y, y′ are in the same cell of 𝒬<sub>j</sub>. This is an ultrametric, and $`\rho(y,y')\le2^{-j}`$ gives ρ<sup>α</sup> ≤ d<sub>ω</sub>. Let $`2^{-j_0}\le\rho(y,y')<2^{-j_0+1}`$. Since 𝒬<sub>j+1</sub> separates y, y′ if $`d_\omega(y,y')=2^{-\alpha j}`$,
```math
𝔼_\omega d_\omega(y,y')\le\sum_{j\ge j_0}2^{-\alpha j}+\sum_{0\le j< j_0}2^{-\alpha j}\,32D^3\,2^{j}\rho(y,y')\le\frac{2^{-\alpha j_0}}{1-2^{-\alpha}}+32D^3\,\frac{2^{(1-\alpha)j_0}}{2^{1-\alpha}-1}\,\rho(y,y')\le K(D,\alpha)\,\rho(y,y')^\alpha ,
```
because $`2^{-j_0}\le\rho(y,y')`$ and $`2^{j_0}\le2/\rho(y,y')`$. (Here α < 1 is used.)

(d) *Doubling.* Let n be the smallest integer with $`2^{-\alpha n}\le\frac12`$. Let 0 < r < 1, and let j ≥ 1 be the integer with $`2^{-\alpha j}\le r<2^{-\alpha(j-1)}`$. A ball of radius r of (Y,d<sub>ω</sub>) is a cell of 𝒬<sub>j</sub> (a point, if j ≥ J). By (b) it is the union of at most D<sup>6n</sup> cells of $`𝒬_{\min(j+n,J)}`$, and each of these is contained in a ball of radius $`2^{-\alpha(j+n)}\le\frac12\,2^{-\alpha j}\le r/2`$, or it is a point. For r ≥ 1 the ball is Y ∈ 𝒬<sub>0</sub>, and the same argument applies with j = 0. So the doubling constants are at most D<sup>6n</sup>.

There are only finitely many sequences (𝒬<sub>j</sub>)<sub>j≤J</sub> of partitions of the finite set Y. So we may take for Ω the finite set of these sequences with the law of the random sequence. □

*Proof of Theorem 2.* *Step 1. Reduction to finite sets Y with uniform constants.* A doubling space is separable. If Y is a point, then Lip<sub>0</sub>(I×Y) is isometric to L<sub>∞</sub>(I), a complemented subspace of a good space. So let Y have at least two points. Let (t<sub>0</sub>,y<sub>0</sub>) be the base point, let Y<sub>1</sub> ⊂ Y<sub>2</sub> ⊂ … be finite sets with at least two points, y<sub>0</sub> ∈ Y<sub>1</sub>, whose union is dense in Y, let $`I_j=I\cap[t_0-j,t_0+j]`$, and let $`E_j=\mathrm{Lip}_0(I_j\times Y_j)`$ with the metric |t−t′|+ρ<sup>α</sup>. The space E = Lip<sub>0</sub>(I×Y) is complemented in the ℓ<sub>∞</sub>-sum of the E<sub>j</sub>, with constants 1: take $`f\mapsto(f|_{I_j\times Y_j})_j`$, and as a left inverse the map that sends (g<sub>j</sub>)<sub>j</sub> to the continuous extension of the function $`(t,y)\mapsto\lim_{j\to𝔘}g_j(t,y)`$, t ∈ I, y ∈ ⋃Y<sub>j</sub>, where 𝔘 is a free ultrafilter on ℕ. (The limits exist, because |g<sub>j</sub>(t,y)| is at most ‖g<sub>j</sub>‖ times the distance of (t,y) from the base point.)

Let $`s_j=\max(1,|I_j|,(\mathrm{diam}\,Y_j)^\alpha)`$. We divide the metric of I<sub>j</sub>×Y<sub>j</sub> by s<sub>j</sub>; this changes Lip<sub>0</sub> only by an isometry (multiplication of the norm by a constant). The new metric has the form $`|\tau-\tau'|+\rho_j(y,y')^\alpha`$, where τ = t/s<sub>j</sub> runs through an interval I<sub>j</sub>′ of length at most 1, and $`\rho_j=s_j^{-1/\alpha}\rho`$, so $`\mathrm{diam}(Y_j,\rho_j)\le1`$. The doubling constants of the (Y<sub>j</sub>,ρ<sub>j</sub>) are at most D<sup>2</sup>, where D is the doubling constant of Y. After a translation I<sub>j</sub>′ ⊂ [0,1], and the retraction of [0,1] onto I<sub>j</sub>′ shows that $`\mathrm{Lip}_0(I_j'\times Y_j)`$ is 1-complemented in $`E_j':=\mathrm{Lip}_0([0,1]\times(Y_j,\rho_j^\alpha))`$, the space for the metric $`|t-t'|+\rho_j^\alpha`$. So E is isomorphic to a complemented subspace of the ℓ<sub>∞</sub>-sum of the E<sub>j</sub>′.

*Step 2. Random ultrametrics.* Let (Ω<sub>j</sub>,ℙ<sub>j</sub>), d<sub>ω</sub> be as in Lemma 0.3 for (Y<sub>j</sub>,ρ<sub>j</sub>), and $`E_{j,\omega}=\mathrm{Lip}_0([0,1]\times(Y_j,d_\omega))`$. The space E<sub>j</sub>′ is complemented in the ℓ<sub>∞</sub>-sum of the E<sub>j,ω</sub>, ω ∈ Ω<sub>j</sub>, with constants that do not depend on j: since ρ<sub>j</sub><sup>α</sup> ≤ d<sub>ω</sub>, the map f ↦ (f)<sub>ω</sub> has norm at most 1, and since $`𝔼_\omega d_\omega\le K\rho_j^\alpha`$, the map $`(g_\omega)_\omega\mapsto𝔼_\omega g_\omega`$ has norm at most $`K=\max(1,K(D^2,\alpha))`$; it is a left inverse.

So E is isomorphic to a complemented subspace of the ℓ<sub>∞</sub>-sum of all E<sub>j,ω</sub>, j ∈ ℕ, ω ∈ Ω<sub>j</sub>. By Lemma 0.3 and Lemma 0.2 (with one m for all j, ω, since a doubling constant may be replaced by any larger integer) and (0.1) this sum is good. So E is good and has property (L). By [T, Proposition 2.1] the DPP follows for E, its duals and its predual. □

*Proof of Corollary 4(a).* By Assouad's theorem (Y,ρ<sup>α</sup>) is bi-Lipschitz equivalent to a subset of some ℝ<sup>k</sup>. So I×Y is bi-Lipschitz equivalent to a subset of ℝ<sup>1+k</sup>, and as at the end of the proof of Lemma 0.2 Whitney's extension theorem gives a bounded linear extension operator $`\mathrm{Lip}_0(M)\to\mathrm{Lip}_0(I\times Y)`$ (we may assume that M is a subset of I×Y that contains the base point, and we apply the theorem to the closure of the image of M in ℝ<sup>1+k</sup>). So Lip<sub>0</sub>(M) is isomorphic to a complemented subspace of a good space. □

*Proof of Corollary 3.* Let $`ℒ=ℒ^{1,\alpha}(𝕋^d)`$.

(i) *ℒ is good, so it has property (L).* Let ϕ<sub>1</sub>+ϕ<sub>2</sub> = 1 be a partition of unity on 𝕋 by Lipschitz functions such that supp ϕ<sub>i</sub> lies in the interior of an arc B<sub>i</sub> ⊂ 𝕋 of length less than 1. The maps $`f\mapsto(f|_{B_i\times𝕋^{d-1}})_{i=1,2}`$ and $`(g_1,g_2)\mapsto\phi_1(t)g_1+\phi_2(t)g_2`$ show that ℒ is isomorphic to a complemented subspace of the sum of two spaces, each of which is isomorphic to $`\mathrm{Lip}_0([0,1]\times𝕋^{d-1})\oplus𝕂`$, with the metric $`|t-t'|+|y-y'|^\alpha`$. By (the proof of) Theorem 2 these spaces are good with the same m, R (the scalar field is a complemented subspace of X<sub>1,2</sub>), and so is their sum.

(ii) Let σ<sub>j</sub> be the convolution with a smooth probability density on 𝕋<sup>d</sup> with support in the ball of radius 1/j around 0. The norm is translation invariant, so σ<sub>j</sub> maps ℒ into $`C^\infty(𝕋^d)\subset C^{1,\alpha}_*(𝕋^d)\subsetℒ`$ and $`\|\sigma_jf\|_{1,\alpha}\le\|f\|_{1,\alpha}`$. For f ∈ C<sup>∞</sup>(𝕋<sup>d</sup>) we have σ<sub>j</sub> f → f in C<sup>1</sup>(𝕋<sup>d</sup>), hence in the norm ‖·‖<sub>1,α</sub>, and by density this holds for all $`f\in C^{1,\alpha}_*(𝕋^d)`$.

(iii) Let (x<sub>i</sub>)<sub>i≤n</sub>, (y<sub>i</sub>)<sub>i≤n</sub> be an (F,G,δ)-system in $`C^{1,\alpha}_*(𝕋^d)`$. For large j the elements x<sub>i</sub> ∈ ℒ and $`\sigma_j^*y_i\inℒ^*`$ form an (F,G,δ/2)-system in ℒ, exactly as in the last step of the proof of [T, Proposition A]. So $`C^{1,\alpha}_*(𝕋^d)`$ has (L), and [T, Proposition 2.1(i),(ii)] applies. □

### What this settles, what it does not settle, and what is due to others

**What this settles.** Theorem 2 and Corollary 3 give a positive answer to the analogue of Bourgain's question in which the first derivatives in all directions but one are replaced by Hölder conditions of an arbitrary order α < 1. The essential case is Theorem 1. It contains the difficulty of infinite ramification: the boxes I×b with a common end point in the time direction meet in Cantor sets. In this respect the sets [0,1]×C are different from the trees and the gaskets of [T]. By Remark 5 the spaces Lip<sub>0</sub>([0,1]×Y) considered there are not isomorphic to complemented subspaces of C(K)-spaces; so their DPP cannot be obtained from the DPP of the C(K)-spaces by passing to a complemented subspace. For every bounded M ⊂ ℝ<sup>d</sup> the space Lip<sub>0</sub>(M) is isomorphic to a complemented subspace of W<sup>1,∞</sup>(𝕋<sup>d</sup>), by linear extension and [T, Appendix A]. So the DPP of Lip<sub>0</sub>(M) for the bounded sets M ⊂ ℝ<sup>d</sup> of Corollary 4 is a necessary condition for a positive answer to Bourgain's question for this d, and it is satisfied. Examples are $`[0,1]\times Y_0\subsetℝ^2`$ and the surface [0,1]×Γ ⊂ ℝ<sup>3</sup>, where Γ ⊂ ℝ<sup>2</sup> is the von Koch curve, which is bi-Lipschitz equivalent to ([0,1],|·|<sup>α</sup>) with α = log 3/log 4. By [T, Theorem 10] the method of proof of [T, Theorem 1] is not sufficient for Theorem 1, if one uses only that the lost sets are small. The proof below uses that the lost sets come from Lipschitz functions.

**What this does not settle.** Bourgain's question for C<sup>(1)</sup>(𝕋<sup>d</sup>) and the DPP of Lip<sub>0</sub>(ℝ<sup>d</sup>) are not decided for any d ≥ 2: the case α = 1 is not contained in Theorem 2, and the argument gives nothing for α → 1, because K(D,α) → ∞. (*Added on 31 December 2026:* for d = 2 both are decided now, with a positive answer; see `NOTE-DUNFORD-PETTIS-PLANE.md`, Theorem Q. For d ≥ 3 they stay open.) In the proof of Theorem 1 the strands [0,1]×{c} are straight and parallel, and different cells of C have a positive distance, so that test functions can be cut between them without any cost. In Theorem 2 the cost of these cuts is a geometric series over the scales; for α = 1 all scales contribute equally.

*Subsets of ℝ<sup>d</sup>.* Let d ≥ 2. If a set M ⊂ ℝ<sup>d</sup> is not porous, then Lip<sub>0</sub>(M) is isomorphic to Lip<sub>0</sub>(ℝ<sup>d</sup>) (R. J. Aliaga, *Lipschitz spaces over non-porous sets*, arXiv:2507.12119v2 (25 February 2026), Theorem 3.7). So the DPP of Lip<sub>0</sub>(M) for one set M of this kind would give a positive answer to Bourgain's question for this d, by [T, Appendix A], since a ball is a Lipschitz retract of ℝ<sup>d</sup>. Corollary 4 does not decide the question in this way: all subsets of ℝ<sup>d</sup> to which it applies are porous (Remark 7).

*Products with Cantor sets and the square.* Corollary 4(b) applies to [0,1]×Δ ⊂ ℝ<sup>2</sup>, where Δ is the middle-third Cantor set. Whether Lip<sub>0</sub>([0,1]×Δ) is isomorphic to Lip<sub>0</sub>([0,1]<sup>2</sup>) is left open in [KK, Section 6]. As is said there, a negative answer would give a negative answer to Question 3 of Aliaga's paper, and a positive answer would give a positive answer to his Question 4. For Bourgain's question the two cases have different consequences.
(i) If the two spaces are isomorphic, or if Lip<sub>0</sub>([0,1]<sup>2</sup>) is at least isomorphic to a complemented subspace of Lip<sub>0</sub>([0,1]×Δ), then Lip<sub>0</sub>([0,1]<sup>2</sup>) has the DPP by Corollary 4(b), and Bourgain's question has a positive answer for d = 2 by [T, Appendix A].
(ii) If they are not isomorphic, then nothing follows for Bourgain's question. In any case Lip<sub>0</sub>([0,1]×Δ) is isomorphic to a complemented subspace of Lip<sub>0</sub>([0,1]<sup>2</sup>), so Corollary 4(b) says only that a necessary condition for a positive answer is satisfied.
Corollary 4(b) applies also to [0,1]×K with the thinner Cantor set $`K=\{\sum_{j\ge1}\omega_j2^{-j(j+5)/2}:\omega_j\in\{0,1\}\}`$. For this set S. Hamad, *A third isomorphism class of Lipschitz spaces over planar sets*, Hexagon 2612.05198v1 (21 December 2026), states that Lip<sub>0</sub>([0,1]×K) is not isomorphic to Lip<sub>0</sub>(ℝ<sup>2</sup>) (Theorem 1), and that the proof even rules out a complemented copy of Lip<sub>0</sub>([0,1]<sup>2</sup>) in Lip<sub>0</sub>([0,1]×K) (introduction, p. 2). If this is correct, then the way (i) is closed for K in place of Δ; it says nothing about Δ, and nothing about the DPP of Lip<sub>0</sub>([0,1]<sup>2</sup>). This preprint is not refereed. According to its acknowledgments the manuscript was generated by an AI system, and I have not verified its proof.

**What is due to others.** The question goes back to J. Bourgain, *The Dunford–Pettis property for the ball-algebras, the polydisc-algebras and the Sobolev spaces*, Studia Math. 77 (1984), no. 3, 245–253, quoted as [Bo]. There it is proved that the spaces C<sup>(k)</sup>(𝕋<sup>d</sup>) and their duals have the DPP (a consequence of [Bo, Theorem 1]), and the introduction (p. 245) says: "The proof of Th. 1, which is rather soft, is based on sequence arguments and at this point it is not clear how they can be localized in order to show DPP of the bidual spaces." Property (L), the averaging over randomly chosen labels, and Lemmas 2.2 and 2.3 of [T] come from the paper [P] (see [T, Section 13]). The DPP of ℱ(M) alone, for all M ⊂ ℝ<sup>d</sup>, is due to F. Mason, arXiv:2609.28842v1, Corollary 2. By Assouad's theorem I×Y in Theorem 2 is bi-Lipschitz equivalent to a subset of some ℝ<sup>1+k</sup>; so the DPP of the Lipschitz-free space alone is contained in Mason's theorem also in Theorem 2. New, as far as I know, are property (L) and the DPP of Lip<sub>0</sub>(I×Y) and of its duals. For the small space $`C^{1,\alpha}_*(𝕋^d)`$ of Corollary 3 the DPP of the space itself and of its dual is not new: it follows from [Bo, Proposition 2] in the same way as for C<sup>(k)</sup>(𝕋<sup>d</sup>) in [Bo, Section 4]; see Remark 6. New in Corollary 3, as far as I know, are property (L), the DPP of the bidual and of the higher duals of $`C^{1,\alpha}_*(𝕋^d)`$, and the statements on $`ℒ^{1,\alpha}(𝕋^d)`$. [KK] is T. Kania, J. Kąkol, *Kwapień's property (K) in Lipschitz-free spaces*, arXiv:2610.36194v1 (26 October 2026); I have read its introduction with the statement of Theorem A and its Section 6. [B] is J. Bíma, *Lipschitz free spaces and subsets of finite-dimensional spaces*, arXiv:2303.03265v1 (6 March 2023); I have read only the abstract and the statement of Theorem 4.9. That snowflakes of doubling spaces embed stochastically into ultrametric spaces, and that stochastic embeddings give complemented subspaces, is known: see C. Gartland, *Hyperbolic metric spaces and stochastic embeddings*, Forum Math. Sigma 13 (2025), e29, arXiv:2406.10986, Theorem 4.16 and Corollary 3.2. A short proof is included (Lemma 0.3), because we also need a uniform bound for the doubling constants of the ultrametrics. Standard tools: Whitney's extension theorem, Assouad's embedding theorem, Hahn–Banach theorem, and Lindenstrauss' theorem on complemented subspaces of ℓ<sub>∞</sub> (only in Remark 5). Apart from the part of Corollary 3 which was named above, I know no source for Theorems 1 and 2 and Corollaries 3 and 4; I made only a general search (30 December 2026) and do not claim that there is none.

**Remark 6 (the small space $`C^{1,\alpha}_*(𝕋^d)`$ and its dual).** Let d ≥ 2, 0 < α < 1 and $`X=C^{1,\alpha}_*(𝕋^d)`$. That X and X<sup>\*</sup> have the DPP follows already from [Bo, Proposition 2], in the same way as for C<sup>(k)</sup>(𝕋<sup>d</sup>) in [Bo, Section 4]. The following proof is taken from Section 2.1 of the audit report `AUDIT-LIPSCHITZ-INTERVAL-CANTOR-A.md`, which was also written by an AI system; some details were added.

*Proof.* Let 𝕂 ∈ {ℝ,ℂ} be the field of scalars, $`G=𝕋\times𝕋^{d-1}\times𝕋^{d-1}`$, and let C(G,𝕂<sup>3</sup>) be the space of the continuous functions G → 𝕂<sup>3</sup> with the maximum norm.

*(1) Embedding.* For f ∈ C<sup>∞</sup>(𝕋<sup>d</sup>), (t,y,y′) ∈ G and a = |y−y′|<sup>α</sup> let
```math
\iota f(t,y,y')=\Bigl(f(t,y),\ \frac{f(t+a,y)-f(t,y)}a,\ \frac{f(t,y)-f(t,y')}a\Bigr)\ \ (y\ne y'),\qquad\iota f(t,y,y)=\bigl(f(t,y),\,\partial_tf(t,y),\,0\bigr).
```
This function is continuous on G, because $`|f(t,y)-f(t,y')|/a\le\|\nabla f\|_\infty|y-y'|^{1-\alpha}`$ and α < 1. The second component tends to ∂<sub>t</sub> f for a → 0, it is at most ‖∂<sub>t</sub> f‖<sub>∞</sub> in modulus, and for y = y′ it is ∂<sub>t</sub> f. The suprema of the first and of the third component are the other two terms in the definition of ‖f‖<sub>1,α</sub>. So $`\|\iota f\|=\|f\|_{1,\alpha}`$, and ι extends to an isometry of X onto a closed subspace of C(G,𝕂<sup>3</sup>). (The elements of X are functions on 𝕋<sup>d</sup>: the first component of ιf determines the others, since the points with y ≠ y′ are dense in G.)

*(2) Multiplication by smooth functions.* Let ϕ ∈ C<sup>∞</sup>(G) be scalar-valued, |ϕ| ≤ M, let L be its Lipschitz constant for the metric $`|t-t_1|+|y-y_1|+|y'-y_1'|`$, and let $`\phi_0(t,y)=\phi(t,y,y)`$. Then for all f ∈ X with ‖f‖<sub>1,α</sub> ≤ 1
```math
\|\phi\cdot\iota f-\iota(\phi_0f)\|\le\omega_\phi(\|f\|_\infty),\qquad\omega_\phi(u)=C(\phi,d)\bigl(u+u^{1/(1+\alpha)}\bigr).
```
The multiplication by ϕ<sub>0</sub> is a bounded operator on X, so it suffices to prove this for f ∈ C<sup>∞</sup>(𝕋<sup>d</sup>). Let u = ‖f‖<sub>∞</sub>, y ≠ y′, ϕ = ϕ(t,y,y′), and let q<sub>2</sub>, q<sub>3</sub> be the second and the third component of ιf(t,y,y′). The three components of $`\phi\cdot\iota f-\iota(\phi_0f)`$ at (t,y,y′) are
```math
\bigl(\phi-\phi_0(t,y)\bigr)f(t,y),\qquad\bigl(\phi-\phi_0(t,y)\bigr)q_2-\frac{\phi_0(t+a,y)-\phi_0(t,y)}a\,f(t+a,y),
```
```math
\bigl(\phi-\phi_0(t,y)\bigr)q_3-\frac{\phi_0(t,y)-\phi_0(t,y')}a\,f(t,y').
```
We have $`|\phi-\phi_0(t,y)|\le\min(L|y-y'|,2M)`$ and $`|q_2|,|q_3|\le\min(1,2u|y-y'|^{-\alpha})`$. So the products $`|\phi-\phi_0(t,y)||q_i|`$ are at most $`Lu^{1/(1+\alpha)}`$ if $`|y-y'|\le u^{1/(1+\alpha)}`$, and otherwise at most $`4Mu|y-y'|^{-\alpha}\le4Mu^{1/(1+\alpha)}`$. The two quotients with ϕ<sub>0</sub> are at most L and $`2L|y-y'|^{1-\alpha}\le2Ld`$ in modulus, so the terms which contain them are at most 2Ldu, and the first component is at most 2Mu. This proves the estimate for y ≠ y′, and by continuity for y = y′.

*(3) Compactness.* For ϕ ∈ C(G) let $`S_\phi:X\to C(G,𝕂^3)/\iota(X)`$, $`S_\phi f=\phi\cdot\iota f+\iota(X)`$. The unit ball of X is relatively compact in C(𝕋<sup>d</sup>) by the Arzelà–Ascoli theorem, because its elements satisfy |f| ≤ 1 and $`|f(t,y)-f(t_1,y_1)|\le|t-t_1|+|y-y_1|^\alpha`$. Let ϕ ∈ C<sup>∞</sup>(G). Every sequence in the unit ball of X has a subsequence (f<sub>n</sub>) that converges uniformly, and (2), applied to $`(f_n-f_m)/2`$, gives $`\|S_\phi f_n-S_\phi f_m\|\le2\omega_\phi(\|f_n-f_m\|_\infty/2)\to0`$ for n, m → ∞. So S<sub>ϕ</sub> is compact. Since $`\|S_\phi-S_{\phi'}\|\le\|\phi-\phi'\|_\infty`$ and C<sup>∞</sup>(G) is dense in C(G), S<sub>ϕ</sub> is compact for every ϕ ∈ C(G).

*(4) The bidual.* The bidual of $`C(G,𝕂^3)/\iota(X)`$ is $`C(G,𝕂^3)^{**}/\iota^{**}(X^{**})`$, and $`S_\phi^{**}x^{**}=\phi\cdot\iota^{**}x^{**}+\iota^{**}(X^{**})`$, where the second adjoint of the multiplication by ϕ is denoted in the same way. The operator S<sub>ϕ</sub><sup>\*\*</sup> is compact, so it maps weakly null sequences to norm null sequences. Hence for every ϕ ∈ C(G) and every weakly null sequence (x<sub>n</sub><sup>\*\*</sup>) in X<sup>\*\*</sup>
```math
\lim_{n\to\infty}\,\mathrm{dist}\bigl(\phi\cdot\iota^{**}x_n^{**},\ \iota^{**}(X^{**})\bigr)=0 .
```
This is the analogue of [Bo, Lemma 7].

*(5) Conclusion.* In [Bo, Proposition 2] the functions have values in a finite-dimensional Hilbert space. So we take now the Euclidean norm on 𝕂<sup>3</sup>. This replaces the norm of X by an equivalent one, and (4) remains true. Suppose that X<sup>\*</sup> does not have the DPP. Then there are δ > 0 and weakly null sequences (x<sub>n</sub><sup>\*</sup>) in the unit ball of X<sup>\*</sup> and (x<sub>n</sub><sup>\*\*</sup>) in the unit ball of X<sup>\*\*</sup> with $`|\langle x_n^*,x_n^{**}\rangle|>\delta`$ for all n. By (4) the hypothesis (*) of [Bo, Proposition 2] is satisfied: for given ϕ ∈ C(G) and ε > 0 take the sequence (x<sub>n</sub><sup>\*\*</sup>) and replace finitely many of its terms by 0. (The same is true for every subsequence. This is used in the inductive step of the proof in [Bo], where the indices are taken from a given infinite set.) So there is a sequence (x<sub>k</sub>) in X, equivalent to the unit vector basis of c<sub>0</sub>, with $`\sup_n|\langle x_n^*,x_k\rangle|>\delta/2`$ for all k. Let Z be the closed linear span of the x<sub>k</sub>. The restrictions of the x<sub>n</sub><sup>\*</sup> to Z form a weakly null sequence in Z<sup>\*</sup>, and Z<sup>\*</sup> is isomorphic to ℓ<sub>1</sub>. By the Schur property of ℓ<sub>1</sub> their norms tend to 0, so there is n<sub>0</sub> with $`|\langle x_n^*,x_k\rangle|\le\delta/4`$ for all n ≥ n<sub>0</sub> and all k. Since (x<sub>k</sub>) is weakly null, $`|\langle x_n^*,x_k\rangle|\le\delta/4`$ also for all n < n<sub>0</sub>, if k is large. This is a contradiction. So X<sup>\*</sup> has the DPP, and hence X has it, too. □

The argument gives nothing for the bidual: in (3) the multipliers ϕ are continuous on G, and for X<sup>\*\*</sup> one would need multipliers from C(G)<sup>\*\*</sup>. It does not apply to $`ℒ^{1,\alpha}(𝕋^d)`$ either, because ∂<sub>t</sub> f need not be continuous there. (A closed subspace X of a space C(K) of scalar functions is called strongly tight if the operators f ↦ gf+X from X to C(K)/X are compact for all g ∈ C(K). That X and X<sup>\*</sup> have the DPP in this case is stated in S. F. Saccone, *Tight uniform algebras*, in: Holomorphic Spaces, MSRI Publ. 33 (1998), 135–154, Theorem 2.9, as a consequence of [Bo]. Here we need the vector-valued form with scalar multipliers, as in [Bo].)

**Remark 7 (the subsets of ℝ<sup>d</sup> in Corollary 4 are porous).** A set M ⊂ ℝ<sup>d</sup> is called *porous* if there is a number λ > 0 such that every ball B(p,r), p ∈ ℝ<sup>d</sup>, r > 0, contains a ball B(x,λr) that does not meet M (Aliaga, loc. cit., Definition 2.1). Let d ≥ 2, and let M ⊂ ℝ<sup>d</sup> be a set to which Corollary 4(a) or (b) applies. Then M is porous. The following proof is taken from Section 2.2 of the same audit report; some details were added.

*Proof.* By hypothesis there are a number L ≥ 1 and a map (t,y): M → ℝ×Y with
```math
L^{-1}|x-x'|\le|t(x)-t(x')|+\sigma(y(x),y(x'))\le L|x-x'|\qquad(x,x'\in M),
```
where σ = ρ<sup>α</sup> with a metric ρ and 0 < α < 1, or σ is an ultrametric. Suppose that M is not porous. Choose δ ∈ (0,¼) with $`(4\delta)^{-d}>1+4L^2/\delta`$; this is possible because d ≥ 2. Let n ∈ ℕ be large, and ε = 1/n. Since M is not porous, there is a ball B(p,r) such that every ball $`B(x,\varepsilon r)\subset B(p,r)`$ meets M. So every point of B(p,r/2) has a distance ≤ εr from M.

Let z<sub>1</sub>, …, z<sub>k</sub> be a maximal set of points of B(p,r/2) with mutual distances ≥ 2δr. The balls B(z<sub>i</sub>,2δr) cover B(p,r/2), so k ≥ (4δ)<sup>−d</sup>. Choose x<sub>i</sub> ∈ M with $`|x_i-z_i|\le\varepsilon r`$. If ε ≤ δ/2, then $`\delta r\le|x_i-x_j|\le2r`$ for i ≠ j.

Let i ≠ j. We divide the segment from z<sub>i</sub> to z<sub>j</sub> into n equal parts, whose length is at most εr. We replace z<sub>i</sub>, z<sub>j</sub> by x<sub>i</sub>, x<sub>j</sub> and every dividing point by a point of M at a distance ≤ εr. This gives a chain in M from x<sub>i</sub> to x<sub>j</sub> with n steps of length ≤ 3εr, and in every step the σ-distance is at most 3Lεr. If σ = ρ<sup>α</sup>, then the triangle inequality for ρ gives $`\sigma(y(x_i),y(x_j))\le\bigl(n(3L\varepsilon r)^{1/\alpha}\bigr)^\alpha=3L\varepsilon^{1-\alpha}r`$. If σ is an ultrametric, then $`\sigma(y(x_i),y(x_j))\le3L\varepsilon r`$. In both cases the bound is at most δr/(2L) if n is large. Hence $`|t(x_i)-t(x_j)|\ge\delta r/L-\delta r/(2L)=\delta r/(2L)`$ for all i ≠ j. On the other hand $`|t(x_i)-t(x_j)|\le2Lr`$. So $`k\le1+4L^2/\delta`$. This is a contradiction. □

**Scalars.** The scalars are real. Theorem 1 holds for complex scalars, too. Indeed, let (x<sub>i</sub>), (y<sub>i</sub>) be an (F,G,δ)-system in the complex space $`E=\mathrm{Lip}_0(M_N;ℂ)`$, N ∈ ℕ∪{∞}. We multiply the y<sub>i</sub> by unimodular numbers and may assume $`\langle x_i,y_i\rangle\ge\delta`$. Every real-linear functional of norm ≤ 1 on E or on E<sup>\*</sup> is the real part of a complex-linear functional of norm ≤ 1. So (x<sub>i</sub>), (Re y<sub>i</sub>) is an (F,G,δ)-system in the real space E, which is isomorphic to the ℓ<sub>∞</sub>-sum of two copies of the space of the real functions. This sum has property (L), uniformly in N, by the proof in Section 10, because repeated summands are allowed in (10.1). The same argument applies to the spaces in Theorem 2 and in Corollaries 3 and 4: let E<sub>ℂ</sub> be the space of the complex functions and E the space of the real functions; as a real space E<sub>ℂ</sub> is isomorphic to E⊕E, which has property (L), because E (for $`C^{1,\alpha}_*(𝕋^d)`$: $`ℒ^{1,\alpha}(𝕋^d)`$, as in step (iii) of the proof of Corollary 3) is good.

The proof of Theorem 1 (Sections 1 to 10) is self-contained, except for [T, Proposition 2.1, Lemma 2.2, Lemma 2.3].

Notation. In Sections 1 to 10 C denotes constants which depend only on m and R; they may change from line to line. Constants which depend on more are written with their arguments.

## 1. The model

### 1.1. Functions
Fix 1 ≤ N < ∞ and N′ > N, and let h = R<sup>−N′</sup>. Let X = X<sub>N,N′</sub> be the space of all functions $`f:[0,1]\times C_N\toℝ`$ which are affine in t on the intervals of length h with end points in hℤ (*atoms*) and which vanish at (0,c<sub>\*</sub>), $`c_*=(1,\dots,1)\in C_N`$, with the norm
```math
\|f\|=\max\Bigl\{\sup_{t,c}|f'(t,c)|,\ \sup_t\max_{c\ne c'}\frac{|f(t,c)-f(t,c')|}{|c-c'|}\Bigr\},\qquad f'=\partial_tf .
```
The points c ∈ C<sub>N</sub> are called *strands*. We extend every f ∈ X to ℝ×C<sub>N</sub> by $`f(t,c)=f(0,c)`$ for t < 0 and $`f(t,c)=f(1,c)`$ for t > 1. If ‖f‖ ≤ 1, then |f| ≤ 2.

### 1.2. Cells and nodes
A *cell of rank* i, 1 ≤ i ≤ N+1, is the set of all strands with i−1 prescribed first digits. A cell of rank N+1 is one strand. We split every cell of rank i ≤ N into its m subcells of rank i+1 by m−1 successive binary splittings. This gives a binary tree 𝔹 of subsets of C<sub>N</sub>, called *nodes*: the root is C<sub>N</sub>, the leaves are the strands, and every node β which is not a strand has two children β<sup>1</sup>, β<sup>2</sup>, β = β<sup>1</sup>∪β<sup>2</sup> (disjoint). A node β which is not a strand has the rank i = rk β if it is contained in a cell of rank i but not in a cell of rank i+1; strands have rank N+1. Put $`r(\beta)=R^{-\mathrm{rk}\,\beta}`$. Then
```math
|c-c'|=r(\beta)\quad(c\in\beta^1,\ c'\in\beta^2),\qquad\mathrm{diam}\,\beta=r(\beta),\qquad(1.1)
```
for all nodes which are not strands. The rank of a child is rk β or rk β + 1, and at most m−1 consecutive nodes on a path have the same rank.

For f ∈ X with ‖f‖ ≤ 1 and a node β which is not a strand let
```math
D_f(t,\beta)=\frac1{r(\beta)}\max_{c\in\beta^1,\,c'\in\beta^2}|f(t,c)-f(t,c')|\le1 .
```
If D<sub>f</sub>(t,β) ≤ μ, then
```math
|f(t,c)-f(t,c')|\le2\mu\,r(\beta)\qquad\text{for all }c,c'\in\beta,\qquad(1.2)
```
since two points of β<sup>1</sup> can be compared with one point of β<sup>2</sup>.

### 1.3. Functionals
By the Hahn–Banach theorem every $`y\in B_{X^*}`$ has the form
```math
y(f)=\sum_{𝐣}\sum_ch\,f'(𝐣,c)\,v(𝐣,c)+\sum_{t}\sum_{c}h\,f(t,c)\,g(t,c),\qquad(1.3)
```
where 𝐣 runs through the atoms in [0,1], t runs through 𝕋 = hℤ∩[0,1], f′(𝐣,c) is the slope of f(·,c) on 𝐣, and where $`\sum_{𝐣}\sum_ch|v(𝐣,c)|\le1`$, $`g(t,c)=\sum_{c'}(\Gamma_t(c,c')-\Gamma_t(c',c))`$ with $`\sum_t\sum_{c,c'}h|c-c'||\Gamma_t(c,c')|\le1`$. For a node b let $`g(t,b)=\sum_{c\in b}g(t,c)`$. (The maximum over t of $`|f(t,c)-f(t,c')|`$ is attained in 𝕋.) Then g(t,C<sub>N</sub>) = 0 and
```math
\sum_t\sum_{\beta}\sum_{e=1,2}h\,r(\beta)\,|g(t,\beta^e)|\le C.\qquad(1.4)
```
Indeed, a pair (c,c′) with $`c\in\beta_0^1,c'\in\beta_0^2`$ (or conversely) contributes to g(t,b) only if b contains exactly one of the points c, c′, so b = β<sup>e</sup> with β ⊂ β<sub>0</sub>, and the sum of r(β) over these β is at most $`2(m-1)\sum_{i\ge\mathrm{rk}\,\beta_0}R^{-i}\le Cr(\beta_0)=C|c-c'|`$.

### 1.4. Windows
Let 𝒢<sub>n</sub>, n ∈ ℤ, be the set of the intervals $`[aR^{-n},(a+1)R^{-n}]`$, a ∈ ℤ. (From Section 6 on we shall also use the shifted grids τ+𝒢<sub>n</sub>, τ ∈ hℤ; everything in this subsection holds for them, too.) Let Λ = R<sup>λ</sup>, λ ∈ ℕ. A *Λ-window* is a pair W = (I,β) of the following kind:

* β is a node, not a strand, and I ∈ 𝒢<sub>n(β)</sub>, n(β) = rk β − λ. So $`|I|=\Lambda r(\beta)=:L_\beta`$;
* or β = c is a strand and I ∈ 𝒢<sub>n</sub> with N+1−λ ≤ n ≤ N′;
* or β = C<sub>N</sub> is the root and I ∈ 𝒢<sub>n</sub> with $`-n_*\le n\le1-\lambda`$; here n<sub>\*</sub> is a large number, the same for all λ that will occur, with n<sub>\*</sub> ≥ λ; see (1.6) and Section 9.

The number n with |I| = R<sup>−n</sup> is the *index* of W. We only use windows whose interval I meets the open interval (0,1). The windows form a forest: the *children* of a window (I,β) are the windows (I′,β′) ≠ (I,β), I′ ⊂ I, β′ ⊂ β, which are maximal with these properties. So for β not a strand and e ∈ {1,2} we have either the child (I,β<sup>e</sup>) (if rk β<sup>e</sup> = rk β), or the children (I′,β<sup>e</sup>) with I′ ⊂ I, |I′| = |I|/R (if $`\mathrm{rk}\,\beta^e=\mathrm{rk}\,\beta+1`$). A window of the second or third kind with |I| > h, or $`|I|>L_{C_N}`$, respectively, has the children (I′,β), |I′| = |I|/R. The *final windows* are the pairs (𝐣,c), 𝐣 an atom in [0,1]. The *roots* are the windows (I,C<sub>N</sub>), $`I\in𝒢_{-n_*}`$. We write W′ ≤ W (or W′ ⊂ W) if I′ ⊂ I, β′ ⊂ β, and W<sup>−</sup> for the parent of W. The diameter of β satisfies
```math
\mathrm{diam}\,\beta\le|I|/\Lambda\qquad\text{for every window }W=(I,\beta).\qquad(1.5)
```
For f ∈ X, ‖f‖ ≤ 1 and a window W = (I,β) let I<sup>\*</sup> be the union of I and the two adjacent intervals of the same length, and
```math
O_f(W)=\frac1{|I|}\max_{c\in\beta}\,\mathrm{osc}_{I^*}\,f(\cdot,c),\qquad\mathrm{osc}_{I^*}\,g=\max_{I^*}g-\min_{I^*}g .
```
If W′ is a child of W, then I′<sup>\*</sup> ⊂ I<sup>\*</sup>, so $`O_f(W')\le R\,O_f(W)`$. Since |f| ≤ 2,
```math
O_f(W)\le4R^{-n_*}\quad\text{for the roots }W.\qquad(1.6)
```
We choose n<sub>\*</sub> so large that $`4R^{-n_*}`$ is smaller than all the numbers κ<sub>k</sub>, k ≤ q, below.

## 2. The rules

### 2.1. Data
Let F, G be moduli and 0 < δ ≤ 1. In Section 9 we choose finite sets $`I_1,I_2,\dots\subsetℕ`$, $`\max I_j<\min I_{j+1}`$, probabilities π<sub>j</sub> on I<sub>j</sub> with π<sub>j</sub>(i) > 0, and numbers $`\eta_j,\kappa_j,\mu_j,\gamma_j\in(0,\frac12]`$, $`\Lambda_j=R^{\lambda_j}`$ with λ<sub>1</sub> ≤ λ<sub>2</sub> ≤ …, which depend only on F, δ, m, R. Then q is chosen, which depends on G, too. Let $`(x_i)_{i\le\max I_q}`$, (y<sub>i</sub>) be an (F,G,δ)-system in X, y<sub>i</sub>(x<sub>i</sub>) ≥ δ; we write f<sub>i</sub> = x<sub>i</sub>. We want a contradiction. The elements of I<sub>1</sub>∪…∪I<sub>q</sub> are called *labels*. For a label i ∈ I<sub>k</sub> we use the Λ<sub>k</sub>-windows of the grids 𝒢<sub>n</sub> (*k-windows*). Let $`n_k(\beta)=\mathrm{rk}\,\beta-\lambda_k`$ for nodes β which are not strands; the k-windows (K,β) with $`K\in𝒢_{n_k(\beta)}`$ are called *the k-windows at β* (for the root β = C<sub>N</sub> there are other k-windows (K,β), with longer K).

**Status.** Let i ∈ I<sub>k</sub>. The label i is *busy* at a k-window V if $`O_{f_i}(V)\ge\kappa_k`$; otherwise it is *quiet* at V. Let β be a node which is not a strand, and V = (K,β) a k-window at β. The label i is *active* at V if it is busy at V, or if $`D_{f_i}(t,\beta)>\mu_k`$ for some t ∈ K. The sets I<sub>k</sub>, π<sub>k</sub> will be such that
```math
\pi_k\{i\in I_k:\ i\text{ is busy at }V\}\le\gamma_k,\qquad\pi_k\{i\in I_k:\ i\text{ is active at }V'\}\le\gamma_k\qquad(2.1)
```
for all k-windows V, and for all k-windows V′ at nodes β which are not strands.

All labels are quiet at the roots, by (1.6) and the choice of n<sub>\*</sub>. A *start window* of i is a k-window at which i is busy and whose parent is quiet. If W = (I,b) is a start window, then its parent has the form (I<sup>−</sup>,b<sup>−</sup>) with |I<sup>−</sup>| = R|I|; indeed $`O_f(I,\beta^e)\le O_f(I,\beta)`$. If i is busy at V, let $`W_1(V)=W_1^i(V)`$ be the start window with V ⊂ W<sub>1</sub>(V) such that i is busy at all k-windows between V and W<sub>1</sub>(V).

For two intervals K, K′ of the same grid 𝒢<sub>n</sub> let $`d(K,K')=R^n|\min K-\min K'|\inℕ_0`$. If K ⊂ K<sub>1</sub>, K′ ⊂ K<sub>1</sub>′, $`K_1,K_1'\in𝒢_{n_1}`$, n<sub>1</sub> ≤ n, then $`d(K_1,K_1')\le d(K,K')`$. Let K<sup>(2)</sup> be the union of all K′ ∈ 𝒢<sub>n</sub> with d(K,K′) ≤ 2, an interval of length 5|K|.

Let $`𝒥=I_1\times\dots\times I_q`$, and let $`J=(i_1,\dots,i_q)\in𝒥`$ be random with the law π<sub>1</sub>⊗…⊗π<sub>q</sub>.

### 2.2. Conflicts and time-served points
Let J ∈ 𝒥, let W = (I,b) be a start window of i<sub>k</sub> and s its index. For n ≤ s let I<sub>n</sub> ∈ 𝒢<sub>n</sub> be the interval with I ⊂ I<sub>n</sub>. There is a *conflict for J at W* if for some j ≠ k the label i<sub>j</sub> is busy at some j-window V = (K,b′) of index n with b′∩b ≠ ∅, d(K,I<sub>n</sub>) ≤ 5 and

* (e) j < k and n = s−1, or
* (l) j > k and $`s-(\lambda_j-\lambda_k)\le n\le s`$.

**Lemma 2.1.** Let J ∈ 𝒥, j < k. Suppose that i<sub>k</sub> is busy at the k-window V = (K,β) of index n, that i<sub>j</sub> is busy at the j-window V′ = (K′,β) of index n′ (the same node β), where either β is not a strand and n = n<sub>k</sub>(β), n′ = n<sub>j</sub>(β), or β is a strand and n = n′ = N′. Let K′<sub>n</sub> ∈ 𝒢<sub>n</sub> be the interval that contains K′ (note that n ≤ n′). If d(K,K<sub>n</sub>′) ≤ 5, then there is a conflict for J at W<sub>1</sub>(V) or at W<sub>1</sub>(V′).

*Proof.* Let W<sub>1</sub>(V) = (I,b) have the index s ≤ n and $`W_1(V')=(I',b')`$ the index s′ ≤ n′. We have β ⊂ b∩b′.

*Case 1: s′ < s.* Then s′ ≤ s−1 ≤ n′. On the path from W<sub>1</sub>(V′) to V′ there is a j-window V″ = (K″,b″) of index s−1, and i<sub>j</sub> is busy there. We have β ⊂ b″∩b, and K″ ∈ 𝒢<sub>s−1</sub> contains K′, hence K′<sub>n</sub>; the interval I<sub>s−1</sub> contains K. So $`d(K'',I_{s-1})\le d(K_n',K)\le5`$, and (e) holds at W<sub>1</sub>(V) for the earlier label i<sub>j</sub>.

*Case 2: s ≤ s′ ≤ n.* On the path from W<sub>1</sub>(V) to V there is a k-window V″ = (K″,b″) of index s′, i<sub>k</sub> is busy there, and as before b″∩b′ ≠ ∅, d(K″,I′) ≤ 5. So (l) holds at W<sub>1</sub>(V′) for the later label i<sub>k</sub>, with n = s′.

*Case 3: n < s′.* Then β is not a strand, and $`n\ge s'-(\lambda_k-\lambda_j)`$, because $`s'\le n'=n+\lambda_k-\lambda_j`$. Since K′ ⊂ I′, the interval of 𝒢<sub>n</sub> which contains I′ is K<sub>n</sub>′. So (l) holds at W<sub>1</sub>(V′) with the window V itself. □

A final point (𝐣,c) is *time-served for i<sub>k</sub>* if i<sub>k</sub> is busy at the final window (𝐣,c) and there is no conflict for J at W<sub>1</sub>(𝐣,c). Let Σ<sub>J</sub>(k) be the set of these points. By Lemma 2.1 (with K = K′ = 𝐣)
```math
\Sigma_J(1),\dots,\Sigma_J(q)\ \text{ are pairwise disjoint.}\qquad(2.2)
```
If (𝐣,c) is any final point at which i<sub>k</sub> is not busy, then $`|f'_{i_k}(𝐣,c)|\le O_{f_{i_k}}(𝐣,c)<\kappa_k`$.

### 2.3. Served nodes
Let 𝒩<sub>J</sub>(k) be the set of all pairs (𝐣,β), 𝐣 an atom, β a node which is not a strand, for which there is a k-window V = (K,β) at β such that i<sub>k</sub> is busy at V, there is no conflict for J at W<sub>1</sub>(V), and 𝐣 ⊂ K<sup>(2)</sup>.
```math
𝒩_J(1),\dots,𝒩_J(q)\ \text{ are pairwise disjoint.}\qquad(2.3)
```
Indeed, let $`(𝐣,\beta)\in𝒩_J(k)\cap𝒩_J(j)`$, j < k, with the windows (K,β) and (K′,β). Then $`𝐣\subset K'^{(2)}\subset(K'_n)^{(2)}`$, and 𝐣 ⊂ K<sup>(2)</sup>. So d(K,K<sub>n</sub>′) ≤ 4, a contradiction to Lemma 2.1.

### 2.4. Units: first come, first served
Let i ∈ I<sub>k</sub> and let β be a node which is not a strand. Let U<sub>i</sub>(β) be the union of all intervals K<sup>(2)</sup> such that (K,β) is a k-window at β at which i is active. The components Θ of the closed set U<sub>i</sub>(β) are closed intervals, unions of intervals of $`𝒢_{n_k(\beta)}`$. The pairs (β,Θ) are called the *units* of i. A unit (β,Θ) of i<sub>k</sub> is *owned in J* if there is no j ≠ k with $`\min\Theta\in U_{i_j}(\beta)`$. Let 𝒞<sub>J</sub>(k) be the set of all (𝐣,β) such that 𝐣 ⊂ Θ for a unit (β,Θ) of i<sub>k</sub> which is owned in J.
```math
𝒞_J(1),\dots,𝒞_J(q)\ \text{ are pairwise disjoint.}\qquad(2.4)
```
Indeed, let 𝐣 ⊂ Θ∩Θ′, where (β,Θ), (β,Θ′) are owned units of i<sub>k</sub> and i<sub>j</sub>, j ≠ k. We may assume min Θ ≤ min Θ′. Then $`\min\Theta'\in\Theta\subset U_{i_k}(\beta)`$, so (β,Θ′) is not owned.

### 2.5. Probabilities
Let
```math
\gamma_j'=22(\lambda_j+1)m^{\lambda_j+2}\gamma_j .
```
**Lemma 2.2.** Let l ∈ I<sub>k</sub>. For every start window W of l and every unit (β,Θ) of l
```math
ℙ_J(\text{conflict for }J\text{ at }W\,|\,i_k=l)\le\sum_{j\ne k}\gamma_j',\qquadℙ_J((\beta,\Theta)\text{ is not owned in }J\,|\,i_k=l)\le\sum_{j\ne k}\gamma'_j .
```
Moreover, for every j ≤ q, every final point (𝐣,c) and every (𝐣,β)
```math
ℙ_J((𝐣,c)\in\Sigma_J(j))\le\gamma_j,\qquadℙ_J((𝐣,\beta)\in𝒩_J(j)\cup𝒞_J(j))\le10\gamma_j .
```
*Proof.* Let W = (I,b) have the index s; then rk b = s+λ<sub>k</sub> if b is neither a strand nor the root; for a strand $`\mathrm{rk}\,b=N+1\le s+\lambda_k`$, and for the root s ≤ 1−λ<sub>k</sub>. For j < k the windows V = (K,b′) in (e) have b′∩b ≠ ∅ and at most m possible nodes b′ (all of them contain b or are equal to b), and there are 11 possible intervals K. For j > k there are at most λ<sub>j</sub>+1 possible indices n, 11 intervals K for each n, and for each n the nodes b′ are strands of b, or the root, or nodes of rank $`n+\lambda_j\le s+\lambda_j`$ which meet b; there are at most $`m^{\lambda_j+2}`$ of them. (If b′ is a strand, then b contains at most $`m^{\lambda_j+1}`$ strands: n ≥ N+1−λ<sub>j</sub>, so $`\mathrm{rk}\, b\ge\min(N+1,s+\lambda_k)\ge\min(N+1,n)\ge N+1-\lambda_j`$, unless b is the root and s < 1−λ<sub>k</sub>; in the last case $`N+1-\lambda_j\le n\le s\le-\lambda_k`$, so N < λ<sub>j</sub>, and b has m<sup>N</sup> strands.) So the first estimate follows from (2.1). A given time belongs to K<sup>(2)</sup> for at most 6 intervals $`K\in𝒢_{n_j(\beta)}`$; this gives the second estimate. The last two estimates follow from (2.1), since 𝐣 ⊂ K<sup>(2)</sup> holds for 5 intervals $`K\in𝒢_{n_j(\beta)}`$. □

## 3. Admissible functions, and the reduction to one label

**Definition.** Let J ∈ 𝒥, k ≤ q. An *admissible function for (J,k)* is a function $`𝐅:[0,1]\times C_N\toℝ`$, affine on the atoms, for which there are numbers 𝐅(t,β), t ∈ 𝕋, β ∈ 𝔹, with $`𝐅(t,\{c\})=𝐅(t,c)`$, such that
```math
|𝐅'(𝐣,c)|\le\begin{cases}1&\text{if }(𝐣,c)\in\Sigma_J(k),\\\eta_k&\text{otherwise,}\end{cases}\qquad |𝐅(t,\beta^e)-𝐅(t,\beta)|\le\begin{cases}r(\beta)&\text{if }(𝐣_t,\beta)\in𝒩_J(k)\cup𝒞_J(k),\\\eta_kr(\beta)&\text{otherwise.}\end{cases}\qquad(3.1)
```
Here 𝐣<sub>t</sub> is the atom with the right end point t if t > 0, and 𝐣<sub>0</sub> is the first atom. Let 𝒜<sub>J</sub>(k) be the set of these functions, a compact convex symmetric set modulo constants.

The functionals (1.3) are defined for all functions which are affine on the atoms, and they vanish on constants. If 𝐅(t,β) are any node values for 𝐅, then, as $`g(t,\beta)=\sum_eg(t,\beta^e)`$ and g(t,C<sub>N</sub>) = 0,
```math
\sum_c𝐅(t,c)g(t,c)=\sum_\beta\sum_{e}(𝐅(t,\beta^e)-𝐅(t,\beta))\,g(t,\beta^e).\qquad(3.2)
```

**(3.3)** *Let 𝐅<sub>k</sub> ∈ 𝒜<sub>J</sub>(k) for k ≤ q, and let $`\sum_j\eta_j\le1`$. Then $`\Phi=\sum_k𝐅_k`$ satisfies |Φ′| ≤ 2 and $`|\Phi(t,c)-\Phi(t,c')|\le C|c-c'|`$.* By (2.2) $`|\Phi'|\le1+\sum\eta_k`$. By (2.3) and (2.4) every (𝐣<sub>t</sub>,β) belongs to at most two of the sets $`𝒩_J(k)\cup𝒞_J(k)`$, so $`|\Phi(t,\beta^e)-\Phi(t,\beta)|\le3r(\beta)`$ for the sums of the node values. If c ∈ β<sup>1</sup>, c′ ∈ β<sup>2</sup>, we add these estimates over all nodes on the paths from β to c and to c′; the sum of the numbers r(·) is at most $`2(m-1)\sum_{i\ge\mathrm{rk}\,\beta}R^{-i}\le Cr(\beta)`$.

**Proposition 3.1 (one label).** There is a number c<sub>0</sub> > 0, which depends only on m and R, such that for the parameters chosen in Section 9 and for all k ≤ q, l ∈ I<sub>k</sub>
```math
𝔼_J\Bigl[\max_{𝐅\in𝒜_J(k)}y_l(𝐅)\,\Big|\,i_k=l\Bigr]\ge c_0\delta .
```

**Proposition 3.1 implies that X contains no (F,G,δ)-system of length max I<sub>q</sub>.** We shall have
```math
\eta_j=2^{-j}\varepsilon_0,\qquad\gamma_j\le2^{-j}\varepsilon_0,\qquad(3.4)
```
where ε<sub>0</sub> = c<sub>1</sub>δ with a small constant $`c_1=c_1(m,R)>0`$. For every J and k let 𝐅<sub>k</sub><sup>J</sup> be a maximizer in 𝒜<sub>J</sub>(k) of the functional y<sub>i<sub>k</sub></sub>, and $`\Phi_J=\sum_k𝐅_k^J`$. By (3.3) $`\|\Phi_J-\Phi_J(0,c_*)\|\le C`$. Let l ∈ I<sub>k</sub> and j ≠ k. By (1.3), (3.2), (3.1), Lemma 2.2 and (1.4)
```math
𝔼_J\bigl[|y_l(𝐅_j^J)|\,\big|\,i_k=l\bigr]\le(\eta_j+10\gamma_j)\Bigl(\sum h|v_l|+\sum_t\sum_\beta\sum_ehr(\beta)|g_l(t,\beta^e)|\Bigr)\le C(\eta_j+\gamma_j);\qquad(3.5)
```
note that the events in the last part of Lemma 2.2 depend on all components of J, but they are contained in the events that i<sub>j</sub> is busy or active at certain windows, and these depend only on i<sub>j</sub>, which is independent of i<sub>k</sub>. So by Proposition 3.1 $`𝔼_J[y_{i_k}(\Phi_J)]\ge c_0\delta-C\sum_j(\eta_j+\gamma_j)\ge c_0\delta/2`$, if c<sub>1</sub> is small enough. Since $`|y_{i_k}(\Phi_J)|\le C`$, we get $`ℙ_J(y_{i_k}(\Phi_J)\ge c_0\delta/4)\ge c_2\delta`$ for k = 1, …, q, with $`c_2=c_2(m,R)>0`$. Let $`\Theta(J)=\{k\le q:|y_{i_k}(\Phi_J)|\ge c_0\delta/4\}`$. Since (y<sub>i</sub>) is G-null, $`\{i_k:k\in\Theta(J)\}\in𝔊_{r_0}`$ with $`r_0=r_0(\delta,m,R)`$. This contradicts [T, Lemma 2.3], applied to 𝔊<sub>r<sub>0</sub></sub>, p<sub>0</sub> = c<sub>2</sub>δ and (I<sub>j</sub>,π<sub>j</sub>)<sub>j</sub>, if q is the number given by that lemma. □

## 4. One label: duality and copies

In Sections 4–8 we fix k ≤ q and l ∈ I<sub>k</sub> and prove Proposition 3.1. We write f = f<sub>l</sub>, Λ = Λ<sub>k</sub> = R<sup>λ</sup>, κ = κ<sub>k</sub>, μ = μ<sub>k</sub>, η = η<sub>k</sub>, ε<sub>1</sub> = κΛ, and v, g for the functions in (1.3) for y<sub>l</sub>. All J satisfy i<sub>k</sub> = l, and 𝔼<sub>J</sub> means $`𝔼_J[\,\cdot\,|\,i_k=l]`$. *Busy, quiet, active, start window, unit* refer to the label l.

### 4.1. Duality
Let $`\mathrm{val}_J=\max\{y_l(𝐅):𝐅\in𝒜_J(k)\}`$.

**Lemma 4.1.** For every J there are numbers φ<sub>J</sub>(𝐣,c) and D<sub>J</sub>(t,β<sup>e</sup>) (𝐣 an atom in [0,1], t ∈ 𝕋, β a node which is not a strand, e = 1, 2) such that
```math
y_l(𝐅)=\sum_{𝐣,c}h\,𝐅'(𝐣,c)\varphi_J(𝐣,c)+\sum_{t}\sum_{\beta,e}h\,(𝐅(t,\beta^e)-𝐅(t,\beta))\,D_J(t,\beta^e)\qquad(4.1)
```
for all functions 𝐅 which are affine on the atoms and all node values 𝐅(t,β), and
```math
\mathrm{val}_J=\sum_{𝐣,c}h\,u_J(𝐣,c)|\varphi_J(𝐣,c)|+\sum_t\sum_{\beta,e}h\,w_J(𝐣_t,\beta)\,r(\beta)|D_J(t,\beta^e)| ,\qquad(4.2)
```
where u<sub>J</sub> = 1 on Σ<sub>J</sub>(k), w<sub>J</sub> = 1 on $`𝒩_J(k)\cup𝒞_J(k)`$, and u<sub>J</sub> = η, w<sub>J</sub> = η elsewhere.

*Proof.* Let E be the space of all systems $`(𝐅(t,\beta))_{t\in𝕋,\beta\in𝔹}`$, and let 𝐓: E → ℓ<sub>∞</sub> map such a system to all numbers 𝐅′(𝐣,c)/u<sub>J</sub>, $`(𝐅(t,\beta^e)-𝐅(t,\beta))/(w_Jr(\beta))`$. The kernel of 𝐓 consists of the constants, and y<sub>l</sub> vanishes there. So y<sub>l</sub> is a linear functional on 𝐓(E), its norm is val<sub>J</sub>, and we extend it to ℓ<sub>∞</sub> with the same norm. □

For every J we fix one choice of φ<sub>J</sub> and D<sub>J</sub>. It depends only on J; it is made before the copies in Section 4.2 and the shift τ in Section 6 are chosen.

Put $`T_J(𝐣,c)=v(𝐣,c)-\varphi_J(𝐣,c)`$ for atoms 𝐣 ⊂ [0,1], T<sub>J</sub>(𝐣,c) = 0 for the other atoms, and $`T_J(𝐣,b)=\sum_{c\in b}T_J(𝐣,c)`$ for nodes b. For t ∈ hℤ let $`𝐣_{t-},𝐣_{t+}`$ be the atoms to the left and to the right of t, and $`\Delta T_J(t,b)=T_J(𝐣_{t+},b)-T_J(𝐣_{t-},b)`$. Then
```math
\Delta T_J(t,\beta^e)=h\,(g(t,\beta^e)-D_J(t,\beta^e))\quad(t\in𝕋),\qquad T_J(𝐣,C_N)=0 .\qquad(4.3)
```
Indeed, we apply (4.1) to the function 𝐅 with 𝐅(t′,β′) = 1 if t′ = t and β′ ⊂ b, and = 0 otherwise. By (1.3) the left side is $`\sum_{c\in b}(v(𝐣_{t-},c)-v(𝐣_{t+},c))+hg(t,b)`$ (with v = 0 outside [0,1]). The right side is $`\sum_{c\in b}(\varphi_J(𝐣_{t-},c)-\varphi_J(𝐣_{t+},c))+hD_J(t,b)`$ if b = β<sup>e</sup>; if b = C<sub>N</sub>, the second sum in (4.1) is 0. Since g(t,C<sub>N</sub>) = 0, T<sub>J</sub>(·,C<sub>N</sub>) is constant in time, so it is 0.

Let $`m_J=\sum h|\varphi_J|+\sum_t\sum_{\beta,e}hr(\beta)|D_J(t,\beta^e)|`$. Then m<sub>J</sub> ≤ val<sub>J</sub>/η, and by (1.4)
```math
\sum_{𝐣,c}h|T_J(𝐣,c)|\le1+m_J,\qquad\sum_\beta r(\beta)\sum_t\sum_e|\Delta T_J(t,\beta^e)|\le C+m_J .\qquad(4.4)
```

**The assumption for contradiction.** Let 0 < c<sub>0</sub> ≤ 1 and suppose from now on that
```math
𝔼_J\mathrm{val}_J< c_0\delta .\qquad(4.5)
```
We shall derive a contradiction if $`c_0=c_0(m,R)`$ is small enough and the parameters are as in Section 9.

### 4.2. Copies of the later labels
Let $`𝒥_<=I_1\times\dots\times I_{k-1}`$, $`𝒥_>=I_{k+1}\times\dots\times I_q`$ with the product laws π<sub><</sub>, π<sub>></sub>, so $`J=(J_<,l,J_>)`$. (For k = 1 the set 𝒥<sub><</sub> and for k = q the set 𝒥<sub>></sub> consists of one point, and the corresponding sum in (4.6) is 0.) Let ℰ be the set of all start windows and of all units of l. We say that J is *bad for* e ∈ ℰ if there is a conflict for J at the start window e, or if the unit e is not owned in J, respectively. If this is caused by a label i<sub>j</sub> with j < k (j > k), we say that J<sub><</sub> (J<sub>></sub>) is bad for e. So J is bad for e if and only if J<sub><</sub> or J<sub>></sub> is bad for e. By (the proof of) Lemma 2.2
```math
\pi_<\{J_<\text{ is bad for }e\}\le\sum_{j< k}\gamma_j',\qquad\pi_>\{J_>\text{ is bad for }e\}\le\sum_{j>k}\gamma_j'=:\gamma_>.\qquad(4.6)
```
Let n<sub>3</sub> = 4R+1, m<sub>2</sub> = 24n<sub>3</sub>, and
```math
𝒮=𝒥_<\times\{1,\dots,m_2\},\qquadℙ=\pi_<\otimes(\text{uniform distribution}),\qquad\pi_{\min}=\min_{s\in𝒮}ℙ(s)>0 .
```
This finite probability space depends only on $`I_1,\pi_1,\dots,I_{k-1},\pi_{k-1}`$ and on R. Let $`𝐉=(𝐉_1,\dots,𝐉_{m_2})`$ be independent random elements of 𝒥<sub>></sub> with the law π<sub>></sub>. For s = (J<sub><</sub>,r) ∈ 𝒮 let $`J(s)=(J_<,l,𝐉_r)`$. For e ∈ ℰ let r<sub>1</sub>(e) be the smallest r for which 𝐉<sub>r</sub> is bad for e (if there is one), and
```math
ℒ(e)=\{(J_<,r)\in𝒮:\ J_<\text{ is bad for }e,\text{ or }r=r_1(e)\},\qquad𝒳(e)=\{s\in𝒮\setminusℒ(e):\ J(s)\text{ is bad for }e\}.
```
We shall have $`\sum_{j<k}\gamma'_j\le1/(24n_3)`$. Then
```math
ℙ(ℒ(e))\le\frac1{12n_3}\qquad\text{for all }e\inℰ\text{ and all values of }𝐉 .\qquad(4.7)
```
If $`s=(J_<,r)\in𝒳(e)`$, then 𝐉<sub>r</sub> and some 𝐉<sub>r′</sub>, r′ ≠ r, are bad for e. Since 𝐉<sub>r′</sub> is independent of 𝐉<sub>r</sub>, we have for every function 𝐆 ≥ 0 of J
```math
𝔼_{𝐉}𝔼_s\bigl[1_{𝒳(e)}(s)\,𝐆(J(s))\bigr]\le m_2\gamma_>\,𝔼_J𝐆(J) .\qquad(4.8)
```
Here 𝔼<sub>s</sub> is the expectation on 𝒮. Note that for random 𝐉 and s the element J(s) has the law of J (under i<sub>k</sub> = l), so $`𝔼_{𝐉}𝔼_s𝐆(J(s))=𝔼_J𝐆(J)`$.

**Until the end of Section 7 the value of 𝐉 is fixed.** We write $`\varphi_s,D_s,T_s`$ for φ<sub>J(s)</sub> etc., 𝔼 = 𝔼<sub>s</sub>, and
```math
B_{𝐉}=3+𝔼\Bigl[\sum_{𝐣,c}h|T_s(𝐣,c)|+\sum_\beta r(\beta)\sum_t\sum_e|\Delta T_s(t,\beta^e)|+m_{J(s)}\Bigr],\qquad𝔼_{𝐉}B_{𝐉}\le\frac C\eta=:B .\qquad(4.9)
```
The last inequality follows from (4.4), (4.5) and m<sub>J</sub> ≤ val<sub>J</sub>/η. All estimates below are linear in B<sub>𝐉</sub>.

## 5. Static weights

In this section (𝒮,ℙ) is any finite probability space with ℙ(s) > 0 for all s. For n: 𝒮 → ℝ and $`u\in\{\frac13,\frac23\}`$ let
```math
\Psi_u(n)=\max\{𝔼[an]:\ 0\le a\le1,\ 𝔼a=1-u\},\qquad\pi(n)=3\Psi_{1/3}(n)-3\Psi_{2/3}(n).
```
So π(n) is the mean of the middle third of the values of n. The functions Ψ<sub>u</sub> are convex, homogeneous of degree 1, and $`|\Psi_u(n)-\Psi_u(n')|\le𝔼|n-n'|`$. Hence π(tn) = tπ(n) for t ≥ 0, and $`|\pi(n)-\pi(n')|\le6\,𝔼|n-n'|`$. There are a number q<sub>u</sub> and a maximizer a<sub>u</sub> with a<sub>u</sub> = 1 on {n > q<sub>u</sub>}, a<sub>u</sub> = 0 on {n < q<sub>u</sub>}, a<sub>u</sub> constant on {n = q<sub>u</sub>}, and we can take $`q_{1/3}\le q_{2/3}`$ and $`a_{1/3}\ge a_{2/3}`$. Let
```math
b_n=3(a_{1/3}-a_{2/3}).\qquad\text{Then }0\le b_n\le3,\quad𝔼b_n=1,\quad𝔼[b_nn]=\pi(n),\quad b_n=0\text{ outside }\{q_{1/3}\le n\le q_{2/3}\}.\qquad(5.1)
```
b<sub>n</sub> depends only on the direction of n: b<sub>tn</sub> = b<sub>n</sub> for t > 0 (we make the choice so).

**Lemma 5.1.** Let 𝒫 be a finite forest, succ(P) the set of the children of P, and let $`N(P),\lambda(P):𝒮\toℝ`$ be functions with $`N(P)=\lambda(P)+\sum_{P'\in\mathrm{succ}(P)}N(P')`$ for all P ∈ 𝒫. Then
```math
\sum_{P\in𝒫}\sum_{P'\in\mathrm{succ}(P)}\bigl|𝔼[b_{N(P)}N(P')]-\pi(N(P'))\bigr|\le12\sum_{P\in𝒫}𝔼|\lambda(P)| .
```
*Proof.* Let a<sub>u</sub> belong to n = N(P). Then $`\Psi_u(N(P'))-𝔼[a_uN(P')]\ge0`$, and
```math
\sum_{P'\in\mathrm{succ}(P)}\bigl(\Psi_u(N(P'))-𝔼[a_uN(P')]\bigr)=\sum_{P'}\Psi_u(N(P'))-\Psi_u(N(P))+𝔼[a_u\lambda(P)].
```
We sum over P; the right sides give at most $`-\sum_{P\text{ root}}\Psi_u(N(P))+\sum_P𝔼|\lambda(P)|\le2\sum_P𝔼|\lambda(P)|`$, since N(P) is the sum of λ(P″) over P″ = P and all descendants P″ of P. The left side of the lemma is at most 3 times the sum of these bounds for u = ⅓ and u = ⅔. □

**Lemma 5.2.** Let n: 𝒮 → ℝ and ℒ ⊂ 𝒮, ℙ(ℒ) ≤ 1/12. There is $`a=a_{ℒ,n}:𝒮\toℝ`$ with
```math
0\le a\le4,\qquad a=0\ \text{on }ℒ,\qquad𝔼a=1,\qquad𝔼[an]=\pi(n).
```
*Proof.* Let $`p=𝔼[b_n1_{ℒ}]\le\frac14`$. If p = 0, let $`a=b_n1_{𝒮\setminusℒ}`$. Let p > 0 and $`z=p^{-1}𝔼[b_n1_{ℒ}n]\in[q_{1/3},q_{2/3}]`$. The functions $`e_-=(1-a_{1/3})1_{𝒮\setminusℒ}`$ and $`e_+=a_{2/3}1_{𝒮\setminusℒ}`$ have values in [0,1], $`𝔼e_\pm\ge\frac13-\frac1{12}=\frac14`$, n ≤ q<sub>1/3</sub> where e<sub>−</sub> > 0, and n ≥ q<sub>2/3</sub> where e<sub>+</sub> > 0. So $`d_\pm=e_\pm/𝔼e_\pm\le4`$, and $`𝔼[d_-n]\le z\le𝔼[d_+n]`$. Choose θ ∈ [0,1] with $`\theta\,𝔼[d_-n]+(1-\theta)𝔼[d_+n]=z`$, and let $`a=b_n1_{𝒮\setminusℒ}+p(\theta d_-+(1-\theta)d_+)`$. □

The point is that the mean π(n) does not depend on ℒ. We fix one choice of a<sub>ℒ,n</sub> for all ℒ, n, with $`a_{ℒ,tn}=a_{ℒ,n}`$ for t > 0. If $`n_1,n_2,n_3:𝒮\toℝ`$ and $`𝔼|n_i-n_{i'}|\le\varepsilon`$ for all i, i′, then
```math
\bigl|𝔼[(a_{ℒ,n_1}-a_{ℒ',n_2})n_3]\bigr|\le14\,\varepsilon ,\qquad(5.2)
```
since $`|𝔼[a_{ℒ,n_1}n_3]-\pi(n_1)|=|𝔼[a_{ℒ,n_1}(n_3-n_1)]|\le4\varepsilon`$, the same for n<sub>2</sub>, and $`|\pi(n_1)-\pi(n_2)|\le6\varepsilon`$.

## 6. Flows, potentials and energies

### 6.1. Test windows, masses, variation
Let $`\tau\in hℤ\cap[0,R^{n_*})`$; it will be chosen in 6.5, after the T<sub>s</sub>. From now on *windows* are windows of the shifted grids τ+𝒢<sub>n</sub> (*test windows*), except when we speak of k-windows (which belong to the grids 𝒢<sub>n</sub> and which define the status of l). *Long windows* are Λ-windows, *short windows* are R-windows, both with respect to τ+𝒢<sub>n</sub>. They form two forests 𝒲<sub>Λ</sub> and 𝒲<sub>R</sub>. Statements for 𝒲<sub>Λ̃</sub> hold for Λ̃ ∈ {Λ,R}. A *window at β* is a window (I,β) with |I| = Λ̃r(β), β not a strand. For such a window W = (I,β) the pairs $`(I,\beta^1),(I,\beta^2)`$ are called its *halves*. Let 𝒲<sup>+</sup><sub>Λ̃</sub> be the set of all windows and all halves. Every element Y of 𝒲<sub>Λ̃</sub><sup>+</sup> which is not a final window is divided into *parts*: a window at β into its two halves (*cell splitting*); a half (I,β<sup>e</sup>) which is not a window, a window (I,c) at a strand, and a window (I,C<sub>N</sub>) with $`|I|>\tilde\Lambda r(C_N)`$ into the pairs (I′,·), I′ ⊂ I, |I′| = |I|/R, I′∩(0,1) ≠ ∅ (*time splitting*).

For an interval I with end points in hℤ and a node b let
```math
N_s(I,b)=\sum_{𝐣\subset I}hT_s(𝐣,b),\qquad\theta_{𝐣}(b)=\varepsilon_*\frac{|b|}{|C_N|}\ (𝐣\subset[0,1]),\quad\theta_{𝐣}(b)=0\ \text{(other atoms)},\qquad\varepsilon_*=\frac1{n_*+2},
```
```math
\rho_{𝐣}(b)=𝔼|T_s(𝐣,b)|+\theta_{𝐣}(b),\qquad\rho(I,b)=𝔼|N_s(I,b)|+\sum_{𝐣\subset I}h\theta_{𝐣}(b),\qquad n_s(I,b)=N_s(I,b)/\rho(I,b).
```
We write $`N_s(Y),\rho(Y),n_s(Y)`$ for Y = (I,b), and $`n(Y)=(n_s(Y))_{s\in𝒮}`$. If I meets (0,1), then ρ(I,b) > 0, and
```math
𝔼|n_s(Y)|\le1,\qquad|n_s(Y)|\le\pi_{\min}^{-1}.\qquad(6.1)
```
N<sub>s</sub> is additive, and $`\rho(I,b)\le\sum_i\rho(I_i,b_i)`$ if I×b is the disjoint union (up to end points) of the I<sub>i</sub>×b<sub>i</sub>. For Y ∈ 𝒲<sup>+</sup><sub>Λ̃</sub> with the parts Y′ let $`\mathrm{fr}(Y)=\sum_{Y'}\rho(Y')-\rho(Y)\ge0`$. Then
```math
\sum_{w\text{ final}}\rho(w)\le B_{𝐉},\qquad\sum_{Y}\mathrm{fr}(Y)\le B_{𝐉}.\qquad(6.2)
```
For a node β which is not a strand and an interval I let
```math
H(I,\beta)=\sum_{t\in hℤ,\ t\in\mathrm{int}\,I}\ \sum_{e=1,2}\bigl(𝔼|\Delta T_s(t,\beta^e)|+|\theta_{𝐣_{t+}}(\beta^e)-\theta_{𝐣_{t-}}(\beta^e)|\bigr).
```
By (4.9)
```math
\sum_\beta r(\beta)H(ℝ,\beta)\le CB_{𝐉}.\qquad(6.3)
```
Let 𝐣 ⊂ I be an atom. Since $`N_s(I,b)-|I|T_s(𝐣,b)=\sum_{𝐣'\subset I}h(T_s(𝐣',b)-T_s(𝐣,b))`$, we have
```math
\sum_{e}\bigl|\rho(I,\beta^e)-|I|\rho_{𝐣}(\beta^e)\bigr|\le|I|H(I,\beta),\qquad\bigl|\rho(I,\beta)-|I|\rho_{𝐣}(\beta)\bigr|\le|I|H(I,\beta).\qquad(6.4)
```
For a window W = (I,β) at β let $`\rho^\Sigma(W)=\rho(I,\beta^1)+\rho(I,\beta^2)=\rho(W)+\mathrm{fr}(W)`$,
```math
\bar w_e(W)=\frac{\rho(I,\beta^e)}{\rho^\Sigma(W)},\qquad\bar q(W)=\frac{\rho(I,\beta^1)\rho(I,\beta^2)}{\rho^\Sigma(W)}\le\min_e\rho(I,\beta^e),\qquad\Delta n_s(W)=n_s(I,\beta^1)-n_s(I,\beta^2).
```
Then
```math
\bar w_2N_s(I,\beta^1)-\bar w_1N_s(I,\beta^2)=\bar q(W)\,\Delta n_s(W).\qquad(6.5)
```

### 6.2. Potentials
For t ∈ hℤ let 𝐣(t) = 𝐣<sub>t+</sub> if 0 ≤ t < 1, the first atom of [0,1] if t < 0, and the last atom of [0,1] if t ≥ 1; $`\rho_t(b)=\rho_{𝐣(t)}(b)>0`$,
```math
w_e(t,\beta)=\frac{\rho_t(\beta^e)}{\rho_t(\beta^1)+\rho_t(\beta^2)}.
```
For nodes b′ ⊂ b let ω<sub>t</sub>(b′|b) be the product of the weights w along the path from b to b′. Since $`\rho_t(\beta)\le\rho_t(\beta^1)+\rho_t(\beta^2)`$,
```math
\rho_t(b)\,\omega_t(b'|b)\le\rho_t(b').\qquad(6.6)
```
Let $`P(t,b)=\sum_{c\in b}\omega_t(\{c\}|b)f(t,c)`$. So $`P(t,\{c\})=f(t,c)`$, $`P(t,\beta)=w_1P(t,\beta^1)+w_2P(t,\beta^2)`$, and P(·,b) is constant for t ≤ 0 and for t ≥ 1. Let
```math
u_\beta(t)=P(t,\beta^1)-P(t,\beta^2).\qquad\text{By (1.1)}\quad|u_\beta(t)|\le r(\beta),\quad|P(t,b)-f(t,c)|\le r(b)\ (c\in b).\qquad(6.7)
```
For a function ϕ on hℤ and I = [t<sub>0</sub>,t<sub>1</sub>] let $`[\phi]_I=\phi(t_1)-\phi(t_0)`$. For $`Y=(I,b)\in𝒲^+_{\tilde\Lambda}`$ let
```math
x(Y)=\frac{[P(\cdot,b)]_I}{|I|},\qquad x^p(Y)=\sum_{c\in b}\omega_{t_0}(\{c\}|b)\frac{[f(\cdot,c)]_I}{|I|},\qquad z(Y)=x(Y)-x^p(Y).
```
So x<sup>p</sup>(Y) is an average of slopes of strands, and z(Y) comes from the change of the weights. Since $`|I|z(Y)=\sum_c(\omega_{t_1}-\omega_{t_0})(\{c\}|b)f(t_1,c)`$ is a difference of two averages of f(t<sub>1</sub>,·) over b,
```math
|z(Y)|\le r(b)/|I|\le1/\tilde\Lambda\ (\text{for all }Y=(I,b)\in𝒲^+_{\tilde\Lambda}\text{ for which }b\text{ is not a strand}),\qquad|x(Y)|\le2.\qquad(6.8)
```
For strands z(I,{c}) = 0. For a window W = (I,β) at β let $`\upsilon(W)=x(I,\beta^1)-x(I,\beta^2)=[u_\beta]_I/|I|`$. With
```math
\sigma^1(t)=w_2(t,\beta),\qquad\sigma^2(t)=-w_1(t,\beta)\qquad\text{we have}\qquad P(t,\beta^e)-P(t,\beta)=\sigma^e(t)u_\beta(t),\quad x(I,\beta^e)-x(W)=\frac{[\sigma^eu_\beta]_I}{|I|}.\qquad(6.9)
```
Let $`V(W)=\max\{|w_1(t,\beta)-\bar w_1(W)|:t=\min I,\max I\}`$, and let I<sup>•</sup> be the union of I and the atom to the right of I. Then
```math
\rho^\Sigma(W)\,V(W)\le|I|\,H(I^\bullet,\beta),\qquad\sum_{W\in𝒲_{\tilde\Lambda}\text{ at nodes}}\frac{\rho^\Sigma(W)V(W)}{\tilde\Lambda}\le CB_{𝐉}.\qquad(6.10)
```
For the first part we use, for a, b ≥ 0 < a+b, A, A′ ≥ 0 < A+A′ and c > 0,
```math
\Bigl|\frac a{a+b}-\frac A{A+A'}\Bigr|=\frac{|a(A'-cb)-b(A-ca)|}{(a+b)(A+A')}\le\frac{|A-ca|+|A'-cb|}{A+A'}\qquad(6.11)
```
with a = ρ<sub>t</sub>(β<sup>1</sup>), b = ρ<sub>t</sub>(β<sup>2</sup>), A = ρ(I,β<sup>1</sup>), A′ = ρ(I,β<sup>2</sup>), c = |I|, and (6.4) for I<sup>•</sup>; note that 𝐣(t) ⊂ I<sup>•</sup> for both end points t of I, because I meets (0,1), and that (6.4) remains true with 𝐣 ⊂ I<sup>•</sup> and H(I<sup>•</sup>,β) on the right side. The second part follows from |I| = Λ̃r(β) and (6.3).

### 6.3. Three estimates
A *skeleton* is a set 𝒬 ⊂ 𝒲<sub>Λ̃</sub><sup>+</sup> that contains all roots. For Q ∈ 𝒬 let ends(Q) be the set of the maximal elements of 𝒬 strictly below Q and of those final windows w ⊂ Q, w ≠ Q, which are not contained in such an element. So Q is the disjoint union of its ends if Q is not final. Final windows have no ends. In Lemma 6.1, in Lemma 6.2 and in (6.15) the sums over Q ∈ 𝒬 run through the elements Q of 𝒬 which are not final. Every final window which is not in 𝒬 is an end of exactly one Q.

**Lemma 6.1 (energy of the splittings).** For every skeleton 𝒬
```math
\sum_{Q\in𝒬}\sum_{E\in\mathrm{ends}(Q)}\rho(E)\,𝔼|n_s(E)-n_s(Q)|^2\le2\pi_{\min}^{-2}B_{𝐉},\qquad\sum_{W\in𝒲_{\tilde\Lambda}\text{ at nodes}}\bar q(W)\,𝔼|\Delta n_s(W)|^2\le2\pi_{\min}^{-2}B_{𝐉}.
```
*Proof.* For fixed s
```math
\sum_{E}\rho(E)(n_s(E)-n_s(Q))^2=\sum_E\frac{N_s(E)^2}{\rho(E)}-\frac{N_s(Q)^2}{\rho(Q)}+n_s(Q)^2\Bigl(\sum_E\rho(E)-\rho(Q)\Bigr).
```
We sum over Q. The first two terms telescope, and by (6.1) their sum is at most $`\pi_{\min}^{-2}\sum_w\rho(w)`$, w final. The sum of the last terms is at most $`\pi_{\min}^{-2}\sum_Q(\sum_E\rho(E)-\rho(Q))\le\pi_{\min}^{-2}\sum_w\rho(w)`$. For the second estimate take 𝒬 = 𝒲<sub>Λ̃</sub><sup>+</sup> and note that $`\sum_e\rho(I,\beta^e)(\nu_e-\nu)^2\ge\bar q(W)(\nu_1-\nu_2)^2`$ for all $`\nu,\nu_1,\nu_2\inℝ`$. □

**Lemma 6.2 (convex potentials).** Let Ψ ≥ 0 be a convex function on ℝ with Ψ(0) = 0 and let ψ(x) be subgradients of Ψ, |ψ| ≤ A. Let $`𝔅(y|x)=\Psi(y)-\Psi(x)-\psi(x)(y-x)\ge0`$. Then for every skeleton 𝒬 ⊂ 𝒲<sup>+</sup><sub>Λ̃</sub>
```math
\sum_{Q\in𝒬}\Bigl|\sum_{E\in\mathrm{ends}(Q)}\rho(E)\Psi(x(E))-\rho(Q)\Psi(x(Q))-\sum_{E\in\mathrm{ends}(Q)}\rho(E)𝔅(x(E)|x(Q))-\varrho_Q\Psi(x(Q))\Bigr|\le CA\tilde\Lambda B_{𝐉},\qquad(6.12)
```
$`\varrho_Q=\sum_E\rho(E)-\rho(Q)\ge0`$, and
```math
\sum_{Q\in𝒬}\sum_{E\in\mathrm{ends}(Q)}\rho(E)\,𝔅(x(E)|x(Q))\le\sum_{w\text{ final}}\rho(w)\Psi(x(w))+CA\tilde\Lambda B_{𝐉}.\qquad(6.13)
```
*Proof.* The expression between the bars in (6.12) is $`\psi(x(Q))\sum_E\rho(E)(x(E)-x(Q))`$. Let 𝒴(Q) be the set of all Y ∈ 𝒲<sub>Λ̃</sub><sup>+</sup>, Y ⊂ Q, which are not contained in an end of Q. For Y ∈ 𝒲<sub>Λ̃</sub><sup>+</sup>, not final, let $`\mathrm{lin}(Y)=\sum_{Y'}\rho(Y')(x(Y')-x(Y))`$, the sum over the parts of Y. Then
```math
\sum_{E}\rho(E)(x(E)-x(Q))=\sum_{Y\in𝒴(Q)}\bigl(\mathrm{lin}(Y)+\mathrm{fr}(Y)(x(Y)-x(Q))\bigr),
```
because $`\mathrm{lin}(Y)+\mathrm{fr}(Y)(x(Y)-x(Q))=\sum_{Y'}\rho(Y')(x(Y')-x(Q))-\rho(Y)(x(Y)-x(Q))`$. The sets 𝒴(Q) are disjoint. By (6.8) and (6.2) it remains to show $`\sum_Y|\mathrm{lin}(Y)|\le C\tilde\Lambda B_{𝐉}`$.

*Cell splitting.* Let Y = W = (I,β) be a window at β. Since $`\bar w_1\sigma^1+\bar w_2\sigma^2=\bar w_1w_2-\bar w_2w_1=\bar w_1-w_1`$, (6.9) gives
```math
\mathrm{lin}(W)=\rho^\Sigma(W)\,|I|^{-1}[(\bar w_1(W)-w_1(\cdot,\beta))u_\beta]_I,\qquad|\mathrm{lin}(W)|\le2\rho^\Sigma(W)V(W)r(\beta)/|I|,\qquad(6.14)
```
and the sum over W is at most CB<sub>𝐉</sub> by (6.10).

*Time splitting.* Let Y = (I,b) have the parts (I′,b). If I′ ⊂ I, |I′| = |I|/R, does not meet (0,1), then ρ(I′,b) = 0 and $`[P(\cdot,b)]_{I'}=0`$. So we may sum over all these I′, and $`\sum_{I'}|I'|(x(I',b)-x(I,b))=0`$. Let 𝐣 ⊂ I∩[0,1] be an atom. Then $`\mathrm{lin}(Y)=\sum_{I'}(\rho(I',b)-|I'|\rho_{𝐣}(b))(x(I',b)-x(I,b))`$. If Y = (I,β<sup>e</sup>) is a half of a window at β, then $`|\mathrm{lin}(Y)|\le4|I|H(I,\beta)`$ as in (6.4), and the sum is at most $`C\tilde\Lambda\sum r(\beta)H(ℝ,\beta)\le C\tilde\Lambda B_{𝐉}`$. If b = {c} is a strand, c = β<sup>e</sup>, I ∈ τ+𝒢<sub>n</sub>, n ≥ N+1−λ̃ (Λ̃ = R<sup>λ̃</sup>), then also $`|\mathrm{lin}(Y)|\le4|I|H(I,\beta)`$ (only the variation of T<sub>s</sub>(·,c) is needed), and the sum over I and n is at most $`CR^{\tilde\lambda-N-1}H(ℝ,\beta)\le C\tilde\Lambda r(\beta)H(ℝ,\beta)`$. If b = C<sub>N</sub>, then $`T_s(\cdot,C_N)=0`$ and $`|\mathrm{lin}(Y)|\le4\varepsilon_*\cdot2`$; there are at most 2(n<sub>\*</sub> + 2) such Y with a time splitting of the third kind, because at most two intervals of length ≥ 1 of a grid meet (0,1). (The intervals of length less than 1 do not occur: $`|I|>\tilde\Lambda r(C_N)=\tilde\Lambda/R\ge1`$.)

This proves (6.12). For (6.13) we sum the identity in (6.12) over Q: the terms ρΨ(x) telescope to $`\sum\rho(w)\Psi(x(w))`$ over final windows minus the sum over the roots, which is ≥ 0, and ϱ<sub>Q</sub> Ψ(x(Q)) ≥ 0. □

For A > 0 let Φ<sub>A</sub>(x) = x<sup>2</sup> if |x| ≤ A and $`\Phi_A(x)=2A|x|-A^2`$ if |x| > A. Then |Φ<sub>A</sub>′| ≤ 2A, $`\Phi_A(x)\le2A|x|`$, and $`𝔅(y|x)=(y-x)^2`$ if |x|, |y| ≤ A. Since $`|x(w)|=|f'(w)|\le1`$ for final w, (6.13) gives for every skeleton
```math
\sum_Q\sum_{E\in\mathrm{ends}(Q)}\rho(E)\,𝔅_{\Phi_A}(x(E)|x(Q))\le CA\tilde\Lambda B_{𝐉}.\qquad(6.15)
```

**Lemma 6.3 (change of the weights).**
```math
\sum_{Y}\rho(Y)z(Y)^2\le\frac{C}{\tilde\Lambda}B_{𝐉},\qquad\text{where }Y\text{ runs through all windows at nodes in }𝒲_{\tilde\Lambda}\text{ and all their halves.}
```
*Proof.* Let Y = (I,b), I = [t<sub>0</sub>,t<sub>1</sub>], |I| = Λ̃r(β), $`b\in\{\beta,\beta^1,\beta^2\}`$; we may assume that b is not a strand. So $`r(\beta)/R\le r(b)\le r(\beta)`$. Let $`\delta(b')=|w_1(t_1,b')-w_1(t_0,b')|\le1`$ for nodes b′ ⊂ b (not strands). By induction from the strands to b
```math
|I|\,z(Y)=\sum_c(\omega_{t_1}-\omega_{t_0})(\{c\}|b)f(t_1,c)=\sum_{b'\subset b}\omega_{t_0}(b'|b)\,(w_1(t_1,b')-w_1(t_0,b'))\,u_{b'}(t_1).\qquad(6.16)
```
For every rank the nodes b′ ⊂ b of this rank on a path number at most m−1, so $`\sum_{b'\subset b}\omega_{t_0}(b'|b)r(b')^{1/2}\le Cr(b)^{1/2}`$. By the Cauchy–Schwarz inequality and $`|u_{b'}|\le r(b')`$, δ<sup>2</sup> ≤ δ,
```math
|I|^2z(Y)^2\le Cr(b)^{1/2}\sum_{b'\subset b}\omega_{t_0}(b'|b)\,\delta(b')\,r(b')^{3/2} .
```
By (6.4) $`\rho(Y)\le|I|\rho_{t_0}(b)+|I|H(I,b)`$ (note 𝐣(t<sub>0</sub>) ⊂ I). By (6.6), and by (6.11) with c = 1, $`\rho_{t_0}(b)\omega_{t_0}(b'|b)\delta(b')\le\rho_{t_0}(b')\delta(b')\le H(I^\bullet,b')`$. For the other term we use $`|I||z(Y)|\le r(b)`$. So
```math
\rho(Y)z(Y)^2\le\frac C{\tilde\Lambda r(b)}\Bigl(r(b)^{1/2}\sum_{b'\subset b}r(b')^{3/2}H(I^\bullet,b')+r(b)^2H(I,b)\Bigr).
```
For fixed b we sum over I, and then over b. Since $`\sum_{b\supset b'}(r(b')/r(b))^{1/2}\le C`$, we get at most $`C\tilde\Lambda^{-1}\sum_{b'}r(b')H(ℝ,b')`$. □

### 6.4. Quiet, mild and large windows
A long window W = (I,b) is *quiet* if there is a k-window (K,b) with |K| = |I|, int K∩int I ≠ ∅, at which l is quiet. Then I ⊂ K<sup>\*</sup>, and so
```math
\mathrm{osc}_I\,f(\cdot,c)\le\kappa|I|\quad(c\in b)\qquad\text{if }W=(I,b)\text{ is quiet}.\qquad(6.17)
```
Otherwise W is *busy*; then l is busy at all k-windows (K,b), |K| = |I|, int K∩int I ≠ ∅. The roots are quiet. A long window W = (I,β) at a node β is *mild* if $`\mathrm{osc}_I\,f(\cdot,c)\le R^2\kappa|I|`$ for all c ∈ β. Recall ε<sub>1</sub> = κΛ.

**Lemma 6.4.** (i) $`\displaystyle\sum_{W\text{ long, at nodes, mild}}\bar q(W)\upsilon(W)^2\le C(\varepsilon_1+\Lambda^{-1})B_{𝐉}`$.
(ii) Let 𝒫 be the set of all quiet long windows, a skeleton. Then $`\displaystyle\sum_{P\in𝒫}\ \sum_{P'\in\mathrm{ends}(P)\cap𝒫}\rho(P')|x(P')-x(P)|^2\le C(\varepsilon_1+\Lambda^{-1})B_{𝐉}`$.

*Proof.* (i) Let κ′ = R<sup>2</sup>κ, W = (I,β) mild, $`x_e=x(I,\beta^e)`$, $`z_e=z(I,\beta^e)`$. Then $`|x^p(I,\beta^e)|\le\kappa'`$. *Case 1: $`|z_1|,|z_2|\le\kappa'`$ and V(W) ≤ κ′Λ/2.* Then |x<sub>e</sub>| ≤ 2κ′, and by (6.14) $`|x(W)|\le2\kappa'+2V(W)r(\beta)/|I|\le3\kappa'`$. For A = 3κ′ we have $`\sum_e\rho(I,\beta^e)𝔅_{\Phi_A}(x_e|x(W))\ge\bar q(W)\upsilon(W)^2`$. By (6.15) for 𝒬 = 𝒲<sup>+</sup><sub>Λ</sub> these windows contribute at most Cκ′ΛB<sub>𝐉</sub>. *Case 2: |z<sub>e</sub>| > κ′ for some e.* Then $`\upsilon(W)^2\le8\kappa'^2+4z_1^2+4z_2^2\le12(z_1^2+z_2^2)`$ and $`\bar q(W)\le\rho(I,\beta^e)`$. So Lemma 6.3 gives CΛ<sup>−1</sup>B<sub>𝐉</sub>. *Case 3: $`|z_1|,|z_2|\le\kappa'`$ and V(W) > κ′Λ/2.* Then $`\upsilon(W)^2\le16\kappa'^2`$ and $`\bar q(W)\le\rho^\Sigma(W)\le2\rho^\Sigma(W)V(W)/(\kappa'\Lambda)`$. By (6.10) these windows contribute at most Cκ′B<sub>𝐉</sub>.

(ii) By (6.17) |x<sup>p</sup>(P)| ≤ κ for P ∈ 𝒫. If $`|z(P)|,|z(P')|\le\kappa`$, then $`|x(P)|,|x(P')|\le2\kappa`$, and (6.15) with A = 2κ, 𝒬 = 𝒫 gives at most CκΛB<sub>𝐉</sub>. Otherwise $`|x(P')-x(P)|^2\le8\kappa^2+4z(P')^2+4z(P)^2\le12(z(P')^2+z(P)^2)`$. Now $`\sum\rho(P')z(P')^2\le C\Lambda^{-1}B_{𝐉}`$: for windows at nodes by Lemma 6.3; for strands z = 0; for the (at most 2(n<sub>\*</sub> + 2)) windows (I,C<sub>N</sub>), $`|I|>L_{C_N}`$, we have |z| ≤ Λ<sup>−1</sup> and ρ ≤ ε<sub>\*</sub>. Finally, for the sums over the P ∈ 𝒫 which are not final (final windows have no ends), $`\sum_{P}z(P)^2\sum_{P'}\rho(P')\le\sum_Pz(P)^2\rho(P)+\Lambda^{-2}\sum_P(\sum_{E\in\mathrm{ends}(P)}\rho(E)-\rho(P))\le C\Lambda^{-1}B_{𝐉}`$. □

Now let $`A_2\in(0,\frac18]`$. A short window Y ∈ 𝒲<sub>R</sub> is *large* if there is a short window Y<sub>1</sub> ⊃ Y with $`|x(Y_1)|\ge2A_2`$ such that |x| > A<sub>2</sub> at all short windows Y″, Y ⊂ Y″ ⊂ Y<sub>1</sub>. If Y is large, let top(Y) be the largest short window Y<sub>1</sub> ⊃ Y such that all windows between Y and Y<sub>1</sub> are large. The parent of a top is not large, so $`|x(Y_1)|\ge2A_2`$ for every top Y<sub>1</sub>. An *exit* is a short window which is not large and whose parent is large; there |x| ≤ A<sub>2</sub>. If Y is not large, then |x(Y)| < 2A<sub>2</sub>. Since $`|x|\le4R^{-n_*}`$ at the roots, the roots are not large (n<sub>\*</sub> is so large that $`4R^{-n_*}<A_2`$, see Section 9).

**Lemma 6.5.** (i) $`\displaystyle\sum_{Y\text{ top}}\rho(Y)+\sum_{Y\text{ exit}}\rho(Y)\le CA_2^{-1}B_{𝐉}`$.
(ii) Let 𝒲′ be the set of all long windows W = (I,β) at nodes such that no short window (Î,β) at β with Î ⊂ I is large. Then $`\displaystyle\sum_{W\in𝒲'}\bar q(W)\upsilon(W)^2\le C\bigl(A_2+A_2^{-1}\Lambda^{-1}\bigr)B_{𝐉}`$.

*Proof.* (i) Let $`\Psi(x)=\max(|x|-A_2,0)`$, |ψ| ≤ 1, and for Y ∈ 𝒲<sub>R</sub>, not final, let $`D(Y)=\sum_{Y'}\rho(Y')\Psi(x(Y'))-\rho(Y)\Psi(x(Y))`$, the sum over the children. By (6.12) for 𝒬 = 𝒲<sub>R</sub> we have D(Y) ≥ −err(Y), $`\sum_Y\mathrm{err}(Y)\le CB_{𝐉}`$. So
```math
\sum_{Y\text{ not large}}D(Y)\le\sum_YD(Y)+\sum_Y\mathrm{err}(Y)\le\sum_{w\text{ final}}\rho(w)\Psi(x(w))+CB_{𝐉}\le CB_{𝐉}.
```
On the left side the terms ρΨ(x) of the windows which are not large and not final cancel, except those of the roots and of the exits, which are 0. There remain the terms $`\rho(Y)\Psi(x(Y))\ge A_2\rho(Y)`$ of the tops and non-negative terms of final windows. So $`A_2\sum_{\text{tops}}\rho(Y)\le CB_{𝐉}`$. Every exit lies below exactly one top Y<sub>1</sub> such that all windows between Y<sub>1</sub> and the parent of the exit are large; the exits that belong to Y<sub>1</sub> are disjoint, and the sum of their masses is at most $`\rho(Y_1)+\sum\mathrm{fr}(Y)`$, where Y runs through the elements of 𝒲<sub>R</sub><sup>+</sup> between. These sets of Y are disjoint for different tops. So (6.2) gives the estimate for the exits.

(ii) For short windows Y = (Î,β) at β we write q̂ = q̄(Y), υ̂ = υ(Y). Let Y be not large. We call it *good* if $`|x(\hat I,\beta^e)|\le4A_2`$ for e = 1, 2, otherwise a *jump*. By (6.15) with A = 4A<sub>2</sub>, Λ̃ = R, 𝒬 = 𝒲<sub>R</sub><sup>+</sup>
```math
\sum_{Y\text{ good}}\hat q\,\hat\upsilon^2\le CA_2B_{𝐉},\qquad\sum_{Y\text{ jump}}\hat q\le CA_2^{-1}B_{𝐉}.
```
For the second estimate note that $`𝔅_{\Phi_A}(y|x)\ge4A_2^2`$ if |x| ≤ 2A<sub>2</sub>, |y| ≥ 4A<sub>2</sub> = A, and $`\hat q\le\rho(\hat I,\beta^e)`$. Let W = (I,β) ∈ 𝒲′. The function $`Q(a,b)=ab/(a+b)`$ has partial derivatives in [0,1]. So by (6.4) (both quotients are compared with $`Q(\rho_{𝐣}(\beta^1),\rho_{𝐣}(\beta^2))`$, 𝐣 ⊂ Î∩[0,1])
```math
\Bigl|\frac{\bar q(W)}{|I|}-\frac{\hat q(Y)}{|\hat I|}\Bigr|\le2H(I,\beta)\qquad\text{for all short windows }Y=(\hat I,\beta),\ \hat I\subset I .
```
We have $`\bar q(W)\upsilon(W)^2=\frac{\bar q(W)}{|I|}\cdot\frac{[u_\beta]_I^2}{|I|}`$, $`[u_\beta]_I=\sum_{\hat I\subset I}[u_\beta]_{\hat I}`$ (the intervals Î which do not meet (0,1) contribute 0), and $`|[u_\beta]_I|\le2r(\beta)`$. In the following minima and sums Î runs through the intervals which meet (0,1). If there is no jump (Î,β), Î ⊂ I, then $`\frac{[u_\beta]_I^2}{|I|}\le\sum_{\hat I}\frac{[u_\beta]_{\hat I}^2}{|\hat I|}`$, and
```math
\bar q(W)\upsilon(W)^2\le\min_{\hat I}\frac{\hat q}{|\hat I|}\sum_{\hat I}\frac{[u_\beta]^2_{\hat I}}{|\hat I|}+2H(I,\beta)\frac{4r(\beta)^2}{|I|}\le\sum_{\hat I}\hat q\hat\upsilon^2+\frac8\Lambda r(\beta)H(I,\beta).
```
If there is a jump Y = (Î,β), Î ⊂ I, then $`\bar q(W)\upsilon(W)^2\le\bigl(\frac{\hat q(Y)}{|\hat I|}+2H(I,\beta)\bigr)\frac{4r(\beta)^2}{|I|}\le\frac4\Lambda\hat q(Y)+\frac8\Lambda r(\beta)H(I,\beta)`$. Now we sum over W ∈ 𝒲′ and use (6.3). □

### 6.5. Boundaries, and the choice of τ
For Λ̃ ∈ {Λ,R} and k<sub>0</sub> ≥ 0 let
```math
ℜ_{\tilde\Lambda}(k_0)=\sum_\beta r(\beta)\sum_{k>k_0}\ \sum_{t}H\bigl([t-2R^{\lceil k/2\rceil}\tilde\Lambda r(\beta),\,t+2R^{\lceil k/2\rceil}\tilde\Lambda r(\beta)],\beta\bigr),
```
where β runs through the nodes which are not strands and, for given β, k with $`R^k\tilde\Lambda r(\beta)\le R^{n_*}`$, t runs through the end points of the intervals of length R<sup>k</sup> Λ̃r(β) of the shifted grid. The numbers T<sub>s</sub> do not depend on τ. If τ is uniformly distributed on $`hℤ\cap[0,R^{n_*})`$, then a given point of hℤ lies in the interior of the interval around t for on average at most $`4R^{\lceil k/2\rceil-k}`$ of the points t. By (6.3) the mean of ℜ<sub>Λ̃</sub>(k<sub>0</sub>) is at most $`CR^{-k_0/2}B_{𝐉}`$. So for every k<sub>0</sub> we can fix τ such that
```math
ℜ_R(0)\le CB_{𝐉},\qquadℜ_\Lambda(k_0)\le CR^{-k_0/2}B_{𝐉}.\qquad(6.18)
```
The number k<sub>0</sub> will be chosen in Section 9 (depending only on δ, η, 𝒮).

**Lemma 6.6.** Let 𝒬 ⊂ 𝒲<sub>Λ̃</sub> and $`M=\sum_{Q\in𝒬}\rho(Q)`$. Let 𝒟 be a set of windows of 𝒲<sub>Λ̃</sub> at nodes, and for every W = (I,β) ∈ 𝒟 let $`Q(W)=(I_Q,b_Q)\in𝒬`$ with W ⊂ Q(W), and $`|I_Q|=R^{k(W)}|I|`$.
(i) For every k ≥ 0: $`\displaystyle\sum_{W\in𝒟,\,k(W)=k}\rho^\Sigma(W)\le C(M+(k+1)B_{𝐉})`$.
(ii) Suppose that for every W = (I,β) ∈ 𝒟 the intervals I and I<sub>Q(W)</sub> have a common end point. Then for every k<sub>0</sub> ≥ 0
```math
\frac1{\tilde\Lambda}\sum_{W\in𝒟}\rho^\Sigma(W)\le\frac{C(k_0+1)}{\tilde\Lambda}\bigl(M+(k_0+1)B_{𝐉}\bigr)+4ℜ_{\tilde\Lambda}(k_0).
```
*Proof.* (i) For fixed Q the windows W ⊂ Q at nodes with $`|I|=R^{-k}|I_Q|`$ belong to nodes of one rank, and they can be divided into at most m−1 families of disjoint windows. For a family of disjoint elements E of 𝒲<sup>+</sup><sub>Λ̃</sub> in Q we have $`\sum\rho(E)\le\rho(Q)+\sum\mathrm{fr}(Y)`$, where Y ⊂ Q runs through the elements of 𝒲<sub>Λ̃</sub><sup>+</sup> that contain strictly some E. We apply this to the halves of the W. Then $`|I|\le|I_Y|\le R^k|I|=|I_Q|`$. For given Y and k there are at most m(k+1) windows Q ⊃ Y with $`|I_Q|\le R^k|I_Y|`$. So (i) follows from (6.2).

(ii) The windows with k(W) ≤ k<sub>0</sub> are estimated by (i). Let k = k(W) > k<sub>0</sub>, W = (I,β), and let t be a common end point of I and I<sub>Q</sub>. Let Ī ⊂ I<sub>Q</sub> be the interval with the end point t and with $`|\bar I|=R^{\lceil k/2\rceil}|I|`$. By (6.4), applied to I and to Ī and an atom 𝐣 ⊂ I∩[0,1],
```math
\frac{\rho^\Sigma(W)}{\tilde\Lambda}=r(\beta)\frac{\rho^\Sigma(I,\beta)}{|I|}\le r(\beta)\frac{\rho^\Sigma(\bar I,\beta)}{|\bar I|}+2r(\beta)H(\bar I,\beta)=\frac{R^{-\lceil k/2\rceil}}{\tilde\Lambda}\rho^\Sigma(\bar I,\beta)+2r(\beta)H(\bar I,\beta),
```
where $`\rho^\Sigma(\bar I,\beta)=\sum_e\rho(\bar I,\beta^e)`$ is at most the sum of ρ<sup>Σ</sup> over the windows (I′,β), I′ ⊂ Ī, |I′| = |I|. As in (i), the sum of the first terms over all W with k(W) = k is at most $`C\tilde\Lambda^{-1}R^{-k/2}(M+(k+1)B_{𝐉})`$, and we can sum over k. For given β, k and t there are at most two windows W, and $`\bar I\subset[t-2R^{\lceil k/2\rceil}|I|,t+2R^{\lceil k/2\rceil}|I|]`$. So the sum of the second terms is at most $`4ℜ_{\tilde\Lambda}(k_0)`$. □

A long window W = (I,β) at a node is *loud* if it is not mild and if there is a large short window (Î,β) with Î ⊂ I. Let W = (I<sub>−</sub>,β) and V = (I<sub>+</sub>,β) be consecutive long windows at β, $`t=\max I_-=\min I_+\in(0,1)`$. The pair (W,V) is called an *L-pair* if one of the two windows is loud, and

* (D1) the other one is mild, or
* (D2) there is no large short window at β in the other one, or
* (D3) the other one is loud, too, and there is a quiet long window which contains exactly one of the windows W, V.

**Lemma 6.7.** Suppose that $`R^3\varepsilon_1\le A_2/4`$. Then
```math
S_L:=\frac1\Lambda\sum_{(W,V)\ L\text{-pair}}\bigl(\rho^\Sigma(W)+\rho^\Sigma(V)\bigr)\le C\lambda^2A_2^{-2}B_{𝐉}.
```
*Proof.* For all intervals $`I',I''\subset I_-\cup I_+`$ which meet (0,1), by (6.4),
```math
r(\beta)\Bigl|\frac{\rho^\Sigma(I',\beta)}{|I'|}-\frac{\rho^\Sigma(I'',\beta)}{|I''|}\Bigr|\le4r(\beta)H(I_-\cup I_+,\beta),\qquad(6.19)
```
and the sum of the right sides over all pairs of consecutive windows is at most CB<sub>𝐉</sub>. So for every L-pair we may choose one short window Y = (Î,β), $`\hat I\subset I_-\cup I_+`$, and it suffices to estimate the sum of the numbers $`r(\beta)\rho^\Sigma(Y)/|\hat I|=\rho^\Sigma(Y)/R`$. A short window Y is chosen by at most two pairs. We divide the L-pairs into two classes, according to whether the chosen short window lies in the earlier or in the later window of the pair. In each class every short window is chosen at most once, so we may apply Lemma 6.6 to each class separately; this gives a factor 2.

(D1) and (D2). If the other window (say V) is mild and contains a large Y = (Î,β), we choose Y. Then $`|x^p(Y)|\le R^2\kappa\Lambda r(\beta)/(Rr(\beta))=R\varepsilon_1\le A_2/4`$ and |x(Y)| > A<sub>2</sub>, so $`|z(Y)|>A_2/2`$. By Lemma 6.3 for Λ̃ = R the sum of ρ(Y) over all short windows Y at nodes with $`|z(Y)|>A_2/2`$ is at most $`CA_2^{-2}B_{𝐉}`$, and $`\rho^\Sigma(Y)=\rho(Y)+\mathrm{fr}(Y)`$. Otherwise we are in case (D2). Then in I<sub>−</sub> ∪ I<sub>+</sub> there are two consecutive short windows Y = (Î,β), Y′ = (Î′,β) such that Y is large and Y′ is not; let t′ be their common end point. Let Q<sub>1</sub> = top(Y). If Y′ ⊄ Q<sub>1</sub>, then t′ is an end point of the interval of Q<sub>1</sub>, and we choose Y ⊂ Q<sub>1</sub>. If Y′ ⊂ Q<sub>1</sub>, then there is an exit Q<sub>2</sub> with Y′ ⊂ Q<sub>2</sub> ⊂ Q<sub>1</sub>. We have Y ⊄ Q<sub>2</sub>, because all windows between Y and Q<sub>1</sub> are large. So t′ is an end point of the interval of Q<sub>2</sub>, and we choose Y′ ⊂ Q<sub>2</sub>. By Lemma 6.6(ii) (Λ̃ = R, k<sub>0</sub> = 0, 𝒬 the set of all tops and exits), Lemma 6.5(i) and (6.18) the sum is at most $`CA_2^{-1}B_{𝐉}`$.

(D3) Let P′ = (I′,b′) be quiet and let it contain exactly one of the windows, say X = (I<sub>X</sub>,β). Then t is an end point of I′. Since X is not mild and by (6.17) for P′, $`R^2\kappa|I_X|<\kappa|I'|`$, so $`|I'|>R^2\Lambda r(\beta)`$. Let Y = (Î,β), Î ⊂ I<sub>X</sub>, be large. Let $`Q_*=(\hat I_*,\beta_*)`$ be a short window with Y ⊂ Q<sub>\*</sub> and $`|\hat I_*|=|I'|/\Lambda`$ (if there are several such windows, we choose one of them; note $`|I'|/\Lambda>R^2r(\beta)>|\hat I|`$). Then Î<sub>\*</sub> ⊂ I′ and β<sub>\*</sub> ⊂ b′: if P′ is a window at the node b′, then $`|\hat I_*|=r(b')`$, so $`\mathrm{rk}\,\beta_*=\mathrm{rk}\,b'+1`$; otherwise b′ = C<sub>N</sub>. By (6.17) $`|x^p(Q_*)|\le\kappa|I'|/|\hat I_*|=\varepsilon_1\le A_2/4`$. If Q<sub>\*</sub> is large, then $`|z(Q_*)|>A_2/2`$, and we put Q̂ = Q<sub>\*</sub>. If Q<sub>\*</sub> is not large, then $`\hat Q:=\mathrm{top}(Y)\subset Q_*`$. In both cases Q̂ belongs to the set $`\hat{𝒬}`$ which consists of the tops, of the short windows at nodes with |z| > A<sub>2</sub>/2, and of the short windows (·,C<sub>N</sub>) with intervals of length > 1; its total mass is at most $`CA_2^{-2}B_{𝐉}`$ (the last windows have a total mass $`\le2(n_*+2)\varepsilon_*=2`$). Let $`\hat Q=(I_{\hat Q},b_{\hat Q})`$, so $`\hat I\subset I_{\hat Q}\subset I'`$. If $`|I_{\hat Q}|<|I_X|`$, we choose Y ⊂ Q̂; then $`|I_{\hat Q}|=R^k|\hat I|`$ with k < λ, and by Lemma 6.6(i) the sum over all these pairs is at most $`C\sum_{k<\lambda}(A_2^{-2}+k+1)B_{𝐉}`$. If $`|I_{\hat Q}|\ge|I_X|`$, then $`I_X\subset I_{\hat Q}\subset I'`$, and t is an end point of I<sub>X</sub> and of I′, so also of I<sub>Q̂</sub>. We choose the short window (Î<sub>t</sub>,β), Î<sub>t</sub> ⊂ I<sub>X</sub>, with the end point t. It is contained in Q̂, and Lemma 6.6(ii) (Λ̃ = R, k<sub>0</sub> = 0) gives at most $`CA_2^{-2}B_{𝐉}`$. □

## 7. The test functions

The copies 𝐉 and the shift τ are fixed. We construct functions 𝐅<sub>s</sub>, s ∈ 𝒮, with 𝔼𝐅<sub>s</sub> = f, and insert them into (4.1). It is not claimed that 𝐅<sub>s</sub> belongs to 𝒜<sub>J(s)</sub>(k), not even after multiplication by a small constant, and this is not needed: only the representation (4.1), the formula (4.2) and means over s are used. In this section "window" means long test window if nothing else is said. Let ε<sub>8</sub> ∈ (0,1). We suppose $`R^3\varepsilon_1\le A_2/4`$, μ ≤ ½.

### 7.1. Reference windows
For every window W we define a window ref(W) ⊃ W. If W is a root, then ref(W) = W. If W′ is a child of W, then ref(W′) = ref(W) if $`𝔼|n_s(W')-n_s(\mathrm{ref}(W))|\le\varepsilon_8`$, and ref(W′) = W′ otherwise. So
```math
𝔼|n_s(W)-n_s(\mathrm{ref}(W))|\le\varepsilon_8\quad\text{for all }W;\qquad\mathrm{ref}(W'')=\mathrm{ref}(W)\ \text{ if }\ W\subset W''\subset\mathrm{ref}(W).\qquad(7.1)
```
Let 𝒦 be the set of all windows ref(W). It is a skeleton, and $`𝔼|n_s(Q')-n_s(Q)|>\varepsilon_8`$ if Q′ ∈ 𝒦 is a maximal element of 𝒦 strictly below Q ∈ 𝒦. By Lemma 6.1 and $`(𝔼|\cdot|)^2\le𝔼|\cdot|^2`$ (the mass of the roots is at most 2ε<sub>\*</sub>)
```math
\sum_{Q\in𝒦}\rho(Q)\le4\pi_{\min}^{-2}\varepsilon_8^{-2}B_{𝐉}.
```
Let P(W) be the smallest quiet window that contains W, and for a quiet window P which is not a root let P<sup>−</sup> be the smallest quiet window that contains P strictly. Let 𝒦′ be the set of all quiet windows P, not roots, with ref(P) ≠ ref(P<sup>−</sup>). If P ∈ 𝒦′ and Q = ref(P), then P<sup>−</sup> ⊄ Q by (7.1), so there is no quiet window P″ with P ⊊ P″ ⊂ Q. Hence the windows P ∈ 𝒦′ with ref(P) = Q are disjoint, and the elements Y ∈ 𝒲<sub>Λ</sub><sup>+</sup> with P ⊊ Y ⊂ Q for such a P are windows with ref(Y) = Q or halves of such windows. So $`\sum_{P\in𝒦'}\rho(P)\le\sum_{Q\in𝒦}\rho(Q)+\sum_Y\mathrm{fr}(Y)`$, and
```math
\sum_{Q\in𝒦\cup𝒦'}\rho(Q)\le C\pi_{\min}^{-2}\varepsilon_8^{-2}B_{𝐉}.\qquad(7.2)
```
A window W = (I,β) at a node is *dirty* if there is $`Q=(I_Q,b_Q)\in𝒦\cup𝒦'`$ with W ⊂ Q such that I and I<sub>Q</sub> have a common end point. By Lemma 6.6(ii), (7.2) and (6.18)
```math
\frac1\Lambda\sum_{W\text{ dirty}}\rho^\Sigma(W)\le C\Bigl(\frac{(k_0+1)^2}{\pi_{\min}^2\varepsilon_8^2\Lambda}+R^{-k_0/2}\Bigr)B_{𝐉}.\qquad(7.3)
```

### 7.2. The weights
*Slope weights.* For a quiet window P let ℰ(P) ⊂ ℰ consist of

* the start windows W<sub>1</sub>(V) of all k-windows V = (K,b′) at which l is busy and for which there is a child (I′,b′) of P with |K| = |I′|, int K∩int I′ ≠ ∅;
* the unit (β,Θ) of l with int Θ∩int I ≠ ∅, if P = (I,β) is a window at a node β and if there is such a unit.

There is at most one such unit, because I is contained in the union of two adjacent intervals of $`𝒢_{n_k(\beta)}`$, and Θ is a component of a union of such intervals. P has at most 2R children, so ℰ(P) has at most 4R+1 = n<sub>3</sub> elements. Let $`ℒ(P)=\bigcup_{e\inℰ(P)}ℒ(e)`$. By (4.7) $`ℙ(ℒ(P))\le\frac1{12}`$. With Lemma 5.2 let
```math
a_s(P)=a_{ℒ(P),\,n(P)}(s)\quad(P\text{ quiet}),\qquad a_s(W)=a_s(P(W))\quad(W\text{ any window}).\qquad(7.4)
```
*Register weights.* For a window W = (I,β) at a node let $`ℒ^C(W)=ℒ((\beta,\Theta))`$ if there is a unit (β,Θ) of l with int Θ∩int I ≠ ∅, and ℒ<sup>C</sup>(W) = ∅ otherwise. Let
```math
A_s(W)=a_{ℒ^C(W),\,n(\mathrm{ref}(W))}(s).\qquad(7.5)
```
So $`0\le a_s,A_s\le4`$, $`𝔼a_s(W)=𝔼A_s(W)=1`$. If W, W′, W″ are windows with $`\mathrm{ref}(W)=\mathrm{ref}(P(W'))=\mathrm{ref}(W'')`$ then by (5.2) and (7.1)
```math
\bigl|𝔼[(A_s(W)-a_s(W'))N_s(W'')]\bigr|\le28\,\varepsilon_8\,\rho(W''),\qquad(7.6)
```
and the same holds for $`a_s(W')-a_s(W''')`$ if also ref(P(W‴)) is the same window.

**(7.7)** *Let W = (I,b) be busy and let V = (K,b) be a k-window with |K| = |I| and int K∩int I ≠ ∅. Then l is busy at V, and $`W_1(V)\inℰ(P(W))`$.* The first part is the definition of "busy" for test windows. Let 𝐣 ⊂ K∩I be an atom. The windows between W and the child W′ of P(W) with W ⊂ W′ are busy and contain 𝐣×b. So l is busy at all k-windows (K<sub>1</sub>,b<sub>1</sub>) with 𝐣 ⊂ K<sub>1</sub> for which there is a window (I<sub>1</sub>,b<sub>1</sub>), $`W\subset(I_1,b_1)\subset W'`$, $`|K_1|=|I_1|`$; these are the k-windows on the path from V to a k-window V′ which meets W′. So $`W_1(V)=W_1(V')\inℰ(P(W))`$.

### 7.3. The registers
Let β be a node which is not a strand, r = r(β), u = u<sub>β</sub>, and let W<sup>1</sup>, …, W<sup>p</sup>, W<sup>i</sup> = (I<sup>i</sup>,β), $`I^i=[t_{i-1},t_i]`$, be the windows at β in their order in time. Let
```math
\mathrm{tr}(u)=\mathrm{sign}(u)\min(|u|,\mu r),\qquad\mathrm{exc}(u)=u-\mathrm{tr}(u),
```
```math
Z_s^e(t;W)=\sigma^e(t)\bigl[\mathrm{tr}(u(t))+A_s(W)\,\mathrm{exc}(u(t))\bigr]\qquad(t\in\{t_0,\dots,t_p\},\ W\text{ a window at }\beta).
```
**(7.8)** *If exc(u(t<sub>i</sub>)) ≠ 0, then there is a unit (β,Θ) of l with t<sub>i</sub> ∈ int Θ; so $`ℒ^C(W)=ℒ((\beta,\Theta))`$ for the windows $`W\in\{W^i,W^{i+1}\}`$. Moreover Θ ⊃ K<sup>(2)</sup> for every k-window (K,β) at β with t<sub>i</sub> ∈ K and int K∩(0,1) ≠ ∅.* Indeed $`\mu r<|u(t_i)|\le r\,D_f(t_i,\beta)`$, so l is active at these (K,β). (If t<sub>i</sub> ∉ (0,1), we may replace t<sub>i</sub> by 0 or 1, since f and u are constant for t ≤ 0 and for t ≥ 1.) In particular, $`Z_s^e(t_i;W^i)=Z_s^e(t_i;W^{i+1})`$ if $`\mathrm{ref}(W^i)=\mathrm{ref}(W^{i+1})`$.

**Frozen windows.** A window W at β is *frozen of type 𝖪* if it is busy and ref(W) ≠ ref(P(W)). It is *frozen of type 𝖫* if it is loud (Section 6.5) and ref(W) = ref(P(W)). Loud windows are not mild, so they are busy by (6.17).

**Correcting windows.** For 1 ≤ i < p let W = W<sup>i</sup>, V = W<sup>i+1</sup>, t = t<sub>i</sub>. We consider three rules.

* (R1) If ref(W) ≠ ref(V) and W ⊄ ref(V), then V is called correcting.
* (R2) If ref(W) ≠ ref(V) and W ⊂ ref(V), then W is called correcting, and we put W̃<sup>i</sup> = V.
* (R3) If ref(W) = ref(V), P(W) ≠ P(V), and W, V are both frozen: if V is of type 𝖫, then V is called correcting; if V is of type 𝖪, then W is called correcting, and we put W̃<sup>i</sup> = V.

Moreover all windows which are not frozen are called correcting. If W̃<sup>i</sup> is not defined by (R2) or (R3), let W̃<sup>i</sup> = W<sup>i</sup>.

**(7.9)** (a) *In (R2), V ⊄ ref(W). In (R1) the window V is dirty, in (R2) the window W is dirty.*
(b) *Let ref(W) = ref(V) = Q. If W is frozen of type 𝖪, and V is not frozen of type 𝖪, then V is dirty. If V is frozen of type 𝖪, and W is not frozen of type 𝖪, then W is dirty. If both are frozen of type 𝖪, then P(W) = P(V).*

*Proof.* (a) Suppose that W ⊂ ref(V) and V ⊂ ref(W). Both references contain W, so one contains the other, say ref(W) ⊂ ref(V). Then V ⊂ ref(W) ⊂ ref(V), and (7.1) gives $`\mathrm{ref}(\mathrm{ref}(W))=\mathrm{ref}(V)`$, that is, ref(W) = ref(V). The other case is the same. In (R1) the window Q = ref(V) ∈ 𝒦 contains V but not W, so t is an end point of its interval. (R2) is similar with Q = ref(W).

(b) Let W be frozen of type 𝖪 and V not. Then ref(P(V)) = Q (if V is quiet, P(V) = V), so P(V) ⊂ Q. Let P″ be the largest quiet window with V ⊂ P″ ⊂ Q; ref(P″) = Q by (7.1). If W ⊂ P″, then W ⊂ P(W) ⊂ P″ ⊂ Q and $`\mathrm{ref}(P(W))=Q=\mathrm{ref}(W)`$, a contradiction. So W ⊄ P″, P″ ≠ Q, Q is not quiet (otherwise P″ = Q); in particular P″ is not a root. Hence (P″)<sup>−</sup> ⊄ Q, and ref((P″)<sup>−</sup>) ≠ Q. So P″ ∈ 𝒦′, and t is an end point of its interval. The second statement is proved in the same way. If both are of type 𝖪, then neither P(W) ⊂ Q nor P(V) ⊂ Q (as before, by (7.1)); so both contain Q ⊃ W∪V, and by minimality $`P(W)\subset P(V)\subset P(W)`$. □

**Definition of Y<sub>s</sub><sup>e</sup>.** Y<sub>s</sub><sup>e</sup>(·,β) is the continuous function on [t<sub>0</sub>,t<sub>p</sub>] which is affine on the intervals I<sup>i</sup> and has the values
```math
Y_s^e(t_0)=Z_s^e(t_0;W^1),\qquad Y_s^e(t_i)=\begin{cases}Z_s^e(t_i;\widetilde W^i)&\text{if }W^i\text{ is correcting},\\ Y_s^e(t_{i-1})+a_s(W^i)\,[\sigma^eu]_{I^i}&\text{if }W^i\text{ is not correcting}.\end{cases}
```

**(7.10)** *Let W<sup>i</sup> be not correcting, and let j < i be the largest index such that W<sup>j</sup> is correcting (j = 0 if there is none). Then $`W^{j+1},\dots,W^i`$ are frozen, $`P(W^{j+1})=\dots=P(W^i)`$, $`\mathrm{ref}(W^{j+1})=\dots=\mathrm{ref}(W^i)`$, and*
```math
Y_s^e(t_i)=Z_s^e(t_j;W^{j+1})+a_s(W^i)\,\bigl(\sigma^e(t_i)u(t_i)-\sigma^e(t_j)u(t_j)\bigr).
```
*Proof.* If two consecutive windows W, V are both not correcting, then they are frozen, by (R1) and (R2) their references are the same, and by (R3) P(W) = P(V). It remains to show $`Y_s^e(t_j)=Z_s^e(t_j;W^{j+1})`$ if j ≥ 1. Let W = W<sup>j</sup>, V = W<sup>j+1</sup>. If ref(W) ≠ ref(V), then (R1) does not apply, because V is not correcting. So (R2) applies, and W̃<sup>j</sup> = V. If ref(W) = ref(V), then $`Z_s^e(t_j;W)=Z_s^e(t_j;V)`$ by (7.8), and W̃<sup>j</sup> ∈ {W,V}. □

By (7.10), since |σ<sup>e</sup> u| ≤ r and $`0\le a_s,A_s\le4`$, and since $`𝔼a_s=𝔼A_s=1`$,
```math
|Y_s^e|\le13\,r(\beta),\qquad𝔼Y_s^e(t_i)=\sigma^e(t_i)u(t_i)=P(t_i,\beta^e)-P(t_i,\beta).\qquad(7.11)
```

**(7.12) Clean windows.** *Let W<sup>i</sup> be correcting and not dirty, Q = ref(W<sup>i</sup>). Then ref(P(W<sup>i</sup>)) = Q and $`Y_s^e(t_i)=Z_s^e(t_i;W^i)`$. Moreover one of the following two statements holds.*

* (N) $`Y_s^e(t_{i-1})=Z_s^e(t_{i-1};W^i)`$; and W<sup>i</sup> is not loud, or $`(W^{i-1},W^i)`$ is an L-pair.
* (M) i ≥ 2, W<sup>i−1</sup> is not correcting, $`(W^{i-1},W^i)`$ is an L-pair, and all the windows $`W^{j+1},\dots,W^{i-1}`$ in (7.10) (for i−1 in place of i) and P(W<sup>i−1</sup>) have the reference Q.

*Proof.* If W<sup>i</sup> were frozen of type 𝖪, it would be called correcting by (R1) or (R2) and would be dirty by (7.9a) ((R3) calls only windows of type 𝖫 correcting: if V is of type 𝖪 in (R3), then P(W) ≠ P(V) and (7.9b) show that W is of type 𝖫). So ref(P(W<sup>i</sup>)) = Q: this is clear if W<sup>i</sup> is quiet, and otherwise it follows because W<sup>i</sup> is not of type 𝖪. If W̃<sup>i</sup> ≠ W<sup>i</sup>, then (R2) or the second part of (R3) applies to $`(W^i,W^{i+1})`$, and W<sup>i</sup> is dirty by (7.9). So W̃<sup>i</sup> = W<sup>i</sup>.

If W<sup>i</sup> is loud, then it is frozen of type 𝖫, and it is called correcting by (R3) for the pair $`(W^{i-1},W^i)`$, since (R1), (R2) and the second part of (R3) would make it dirty. Then W<sup>i−1</sup> is frozen, and not of type 𝖪 by (7.9b); so it is loud. And $`P(W^{i-1})\neq P(W^i)`$. One of these two quiet windows contains exactly one of the windows W<sup>i−1</sup>, W<sup>i</sup> (otherwise they would be equal by minimality). So $`(W^{i-1},W^i)`$ is an L-pair by (D3).

Let i = 1, or let W<sup>i−1</sup> be correcting. We show the equation in (N). It is clear for i = 1. Let W = W<sup>i−1</sup>, V = W<sup>i</sup>. If ref(W) ≠ ref(V), then (R1) does not apply, since V is not dirty; so (R2) gives $`\widetilde W^{i-1}=V`$. If ref(W) = ref(V), then $`Z_s^e(t_{i-1};W)=Z_s^e(t_{i-1};V)`$ by (7.8).

Let i ≥ 2 and let W = W<sup>i−1</sup> be not correcting. Then W is frozen. As V = W<sup>i</sup> is not dirty and W is not correcting, (R1) and (R2) do not apply, so ref(W) = Q. By (7.9b) W is not of type 𝖪 (V is not of type 𝖪 and not dirty). So W is loud and ref(P(W)) = Q. By (7.10) all windows $`W^{j+1},\dots,W^{i-1}`$ have the reference Q. If V is not loud, then (W,V) is an L-pair by (D1) or (D2). If V is loud, this was shown above. □

### 7.4. The register part of the slopes
For a window W = W<sup>i</sup> at β let
```math
S_s^e(W)=\frac1{|I^i|}\bigl[Y_s^e-a_s(W)\,\sigma^eu\bigr]_{I^i},\qquad𝔇=\sum_{W\text{ at nodes}}\sum_{e=1,2}𝔼\bigl[S_s^e(W)\,N_s(I,\beta^e)\bigr]\quad(W=(I,\beta)).
```
By (7.11) and 𝔼a<sub>s</sub> = 1 we have $`𝔼S_s^e(W)=0`$.

**Lemma 7.1.**
```math
|𝔇|\le C\Bigl\{\frac{(k_0+1)^2}{\pi_{\min}^2\varepsilon_8^2\Lambda}+R^{-k_0/2}+(\mu+\varepsilon_8)\frac{\lambda^2}{A_2^2}+\frac1{\pi_{\min}}\Bigl(\varepsilon_1+A_2+\frac{\lambda^2}{A_2^2\Lambda}\Bigr)^{1/2}\Bigr\}B_{𝐉}.
```
*Proof.* If W is not correcting, then S<sub>s</sub><sup>e</sup>(W) = 0. If W is dirty, then $`|S_s^e(W)|\le Cr(\beta)/|I|=C/\Lambda`$ by (7.11), and $`𝔼|N_s(I,\beta^e)|\le\rho(I,\beta^e)`$. So by (7.3) the dirty windows contribute at most the first two terms.

Let W = W<sup>i</sup> be correcting and not dirty, $`I=I^i=[t_{i-1},t_i]`$, and write a<sub>s</sub> = a<sub>s</sub>(W), A<sub>s</sub> = A<sub>s</sub>(W), $`N^e=N_s(I,\beta^e)`$, $`\bar w_e=\bar w_e(W)`$, q̄ = q̄(W). Since $`w_1+w_2=1=\bar w_1+\bar w_2`$, (6.5) gives for all t
```math
\sigma^1(t)N^1+\sigma^2(t)N^2=w_2N^1-w_1N^2=\bar q\,\Delta n_s(W)+(\bar w_1-w_1(t))\,N_s(W).\qquad(7.13)
```
*Case (N).* Let $`\phi_s(t)=(1-a_s)\,\mathrm{tr}(u(t))+(A_s-a_s)\,\mathrm{exc}(u(t))`$. Then $`|I|S^e_s(W)=[\sigma^e\phi_s]_I`$, and by (7.13)
```math
|I|\sum_e𝔼[S_s^eN^e]=\bar q\,𝔼\bigl[[\phi_s]_I\Delta n_s(W)\bigr]+(\bar w_1-w_1(t_i))𝔼[\phi_s(t_i)N_s(W)]-(\bar w_1-w_1(t_{i-1}))𝔼[\phi_s(t_{i-1})N_s(W)].
```
Since tr and exc are non-decreasing with sum u, $`|[\phi_s]_I|\le4|[u]_I|=4|I||\upsilon(W)|`$. By (7.6) (ref(W) = ref(P(W)))
```math
\bigl|𝔼[\phi_s(t)N_s(W)]\bigr|\le4\mu r\rho(W)+28\varepsilon_8r\rho(W).
```
So the contribution of W is at most $`4\bar q|\upsilon(W)|\,𝔼|\Delta n_s(W)|+C(\mu+\varepsilon_8)\Lambda^{-1}V(W)\rho(W)`$. By (6.10) the sum of the second terms is at most $`C(\mu+\varepsilon_8)B_{𝐉}`$.

*Case (M).* Let j be as in (7.10) for W<sup>i−1</sup>, $`a_s'=a_s(W^{i-1})`$, $`A_s'=A_s(W^{j+1})`$, and $`\phi_s'=(1-a_s')\,\mathrm{tr}(u(t_j))+(A_s'-a_s')\,\mathrm{exc}(u(t_j))`$. By (7.10) $`Y_s^e(t_{i-1})=\sigma^e(t_j)\phi_s'+a_s'\sigma^e(t_{i-1})u(t_{i-1})`$, so
```math
|I|S_s^e(W)=\sigma^e(t_i)\phi_s(t_i)-\sigma^e(t_j)\phi'_s-(a_s'-a_s)\sigma^e(t_{i-1})u(t_{i-1}).
```
We use (7.13) for $`t=t_i,t_j,t_{i-1}`$. The coefficients of q̄Δn<sub>s</sub>(W) are at most Cr. In the coefficients of N<sub>s</sub>(W) the factors $`|\bar w_1-w_1(t)|`$ are at most 1, and by (7.6) (all references are equal to Q) the numbers $`|𝔼[\phi_s(t_i)N_s(W)]|`$, $`|𝔼[\phi_s'N_s(W)]|`$, $`r|𝔼[(a_s'-a_s)N_s(W)]|`$ are at most $`C(\mu+\varepsilon_8)r\rho(W)`$. So the contribution of W is at most $`C\Lambda^{-1}\bar q\,𝔼|\Delta n_s(W)|+C(\mu+\varepsilon_8)\Lambda^{-1}\rho(W)`$. By Lemma 6.7 the sum of the second terms is at most $`C(\mu+\varepsilon_8)\lambda^2A_2^{-2}B_{𝐉}`$.

The first terms of both cases are estimated by the Cauchy–Schwarz inequality and Lemma 6.1:
```math
\sum_W\bar q\,\xi_W𝔼|\Delta n_s(W)|\le\Bigl(\sum_W\bar q\,\xi_W^2\Bigr)^{1/2}\bigl(2\pi_{\min}^{-2}B_{𝐉}\bigr)^{1/2},\qquad\xi_W=4|\upsilon(W)|\ \text{ or }\ \xi_W=C/\Lambda .
```
If W is in case (N) and not loud, then W is mild, or there is no large short window (Î,β), Î ⊂ I, and we use Lemma 6.4(i) and Lemma 6.5(ii). If W is in case (N) and loud, or in case (M), then W belongs to an L-pair, ξ<sub>W</sub> ≤ C/Λ (note $`|\upsilon(W)|\le2r/|I|`$), q̄ ≤ ρ<sup>Σ</sup>(W), and by Lemma 6.7 the sum of q̄ξ<sub>W</sub><sup>2</sup> over these windows is at most $`C\Lambda^{-1}S_L\le C\lambda^2A_2^{-2}\Lambda^{-1}B_{𝐉}`$. Altogether $`\sum_W\bar q\xi_W^2\le C(\varepsilon_1+A_2+\lambda^2A_2^{-2}\Lambda^{-1})B_{𝐉}`$. □

### 7.5. The functions 𝐅<sub>s</sub>
For a window W = (I,b) let ℓ<sub>W</sub> be the affine function on I which is equal to P(·,b) at the end points of I, and let ℓ<sub>W</sub><sup>e</sup> (if b = β is a node which is not a strand and W is a window at β) be the affine function on I which is equal to P(·,β<sup>e</sup>) at the end points. For an atom 𝐣 ⊂ [0,1] and a strand c let $`W_0\supset W_1\supset\dots\supset W_K=(𝐣,c)`$ be the windows that contain (𝐣,c), $`W_i=(I_i,b_i)`$, W<sub>0</sub> a root. For t ∈ 𝐣 let
```math
𝐅_s(t,c)=\ell_{W_0}(t)+\sum_{i< K}𝐟_i(t),\qquad𝐟_i(t)=\begin{cases}Y_s^e(t,b_i)+a_s(W_i)\bigl(\ell_{W_{i+1}}(t)-\ell^e_{W_i}(t)\bigr)&\text{if }W_i\text{ is a window at the node }b_i\text{, }c\in b_i^e,\\a_s(W_i)\bigl(\ell_{W_{i+1}}(t)-\ell_{W_i}(t)\bigr)&\text{otherwise}.\end{cases}\qquad(7.14)
```
In the second case $`b_{i+1}=b_i`$. For fixed c the function 𝐅<sub>s</sub>(·,c) is continuous: Y<sub>s</sub><sup>e</sup>(·,β) is continuous; $`\ell_{W_{i+1}}-\ell_{W_i}^e`$ and (in the second case) $`\ell_{W_{i+1}}-\ell_{W_i}`$ are continuous on I<sub>i</sub> and vanish at the end points of I<sub>i</sub>; and ℓ<sub>W<sub>0</sub></sub> is continuous, too. So 𝐅<sub>s</sub> is a function on [0,1]×C<sub>N</sub> which is affine on the atoms. By (7.11) $`𝔼Y_s^e(t,\beta)=\ell_W^e(t)-\ell_W(t)`$ on I, and 𝔼a<sub>s</sub>(W) = 1. Hence
```math
𝔼𝐅_s(t,c)=\ell_{W_K}(t)=f(t,c),\qquad\text{so}\qquad\delta\le y_l(f)=𝔼\,y_l(𝐅_s).\qquad(7.15)
```
The slope of 𝐅<sub>s</sub> at the final window w = W<sub>K</sub> is
```math
𝐅_s'(w)=x(W_0)+\sum_{i< K}a_s(W_i)(x(W_{i+1})-x(W_i))+\sum_{i:\,W_i\text{ at a node}}S_s^e(W_i)
```
(e such that c ∈ b<sub>i</sub><sup>e</sup>): in the first case of (7.14) the slope of Y<sub>s</sub><sup>e</sup> is $`S_s^e(W_i)+a_s(W_i)(x(I_i,b_i^e)-x(W_i))`$. By partial summation, with $`a_i=a_s(W_i)`$, x<sub>i</sub> = x(W<sub>i</sub>),
```math
𝐅_s'(w)=a_{K-1}f'(w)+(1-a_0)x_0-\sum_{0< i< K}(a_i-a_{i-1})x_i+\sum_iS_s^e(W_i).\qquad(7.16)
```
By Lemma 4.1 for J = J(s) we have $`y_l(𝐅_s)=\mathrm I_s+\mathrm{II}_s`$, where
```math
\mathrm I_s=\sum_{w}h\,𝐅_s'(w)\varphi_s(w),\qquad\mathrm{II}_s=\sum_t\sum_{\beta,e}h\,(𝐅_s(t,\beta^e)-𝐅_s(t,\beta))\,D_s(t,\beta^e),
```
with arbitrary node values 𝐅<sub>s</sub>(t,β).

**Lemma 7.2.**
```math
|𝔼\,\mathrm I_s|\le4\,𝔼\,\mathrm{val}_{J(s)}+4\,\mathrm{Ex}_1+C\Bigl(\kappa+\frac1\Lambda+\frac{(\varepsilon_1+\Lambda^{-1})^{1/2}}{\pi_{\min}}\Bigr)B_{𝐉}+|𝔇|,\qquad\mathrm{Ex}_1=𝔼\sum_{w=(𝐣,c)}^{*}1_{𝒳(W_1(𝐣,c))}(s)\,h|\varphi_s(w)|,
```
where the sum ∑<sup>\*</sup> is over the final windows at which l is busy (as k-windows).

*Proof.* For $`Y=(I,b)\in𝒲_\Lambda^+`$ let $`\varphi_s(Y)=\sum_{w\subset Y}h\varphi_s(w)`$ and $`v(Y)=\sum_{w\subset Y}hv(w)`$. Then $`\varphi_s(Y)=v(Y)-N_s(Y)`$, and v does not depend on s. So
```math
𝔼[\zeta_s\varphi_s(Y)]=-𝔼[\zeta_sN_s(Y)]\qquad\text{for all }\zeta:𝒮\toℝ\text{ with }𝔼\zeta_s=0.\qquad(7.17)
```
We insert (7.16).

*The last term* gives $`\sum_{W}\sum_e𝔼[S_s^e(W)\varphi_s(I,\beta^e)]=-𝔇`$.

*The second term* gives $`-\sum_{W_0}x(W_0)𝔼[(1-a_s(W_0))N_s(W_0)]=0`$, because $`T_s(\cdot,C_N)=0`$.

*The first term.* If l is quiet at (𝐣,c) (as a k-window), then |f′(w)| ≤ κ, and these w contribute at most $`4\kappa\,𝔼\sum h|\varphi_s|\le4\kappa B_{𝐉}`$. Let l be busy at (𝐣,c). The only k-window (K,c) with |K| = h that meets int 𝐣 is (𝐣,c), since τ ∈ hℤ. So the test window w is busy, $`P(w)=P(W_{K-1})`$, and by (7.7) $`W_1(𝐣,c)\inℰ(P(w))`$. If $`s\inℒ(W_1(𝐣,c))`$, then $`a_{K-1}=a_s(P(w))=0`$. Otherwise, either there is no conflict for J(s) at W<sub>1</sub>(𝐣,c), and then w ∈ Σ<sub>J(s)</sub>(k); or $`s\in𝒳(W_1(𝐣,c))`$. As $`|a_{K-1}f'|\le4`$, these w contribute at most $`4\,𝔼\,\mathrm{val}_{J(s)}+4\,\mathrm{Ex}_1`$, by (4.2).

*The third term.* $`a_i\ne a_{i-1}`$ only if W<sub>i</sub> is quiet, and then $`a_{i-1}=a_s(P^-)`$ for P = W<sub>i</sub>. So the third term gives, by (7.17),
```math
\Sigma_3=\sum_Px(P)\,𝔼\bigl[(a_s(P)-a_s(P^-))N_s(P)\bigr],
```
where P runs through the quiet windows which are neither final nor roots. Let 𝒫<sup>∘</sup> be the set of all quiet windows which are not final, including the roots. It is a finite forest; let succ(P) be the set of the children of P in 𝒫<sup>∘</sup> and $`\lambda_s(P)=N_s(P)-\sum_{P'\in\mathrm{succ}(P)}N_s(P')`$, a sum of values N<sub>s</sub>(w) at final windows. So $`\sum_{P\in𝒫^\circ}𝔼|\lambda_s(P)|\le\sum_w\rho(w)\le B_{𝐉}`$. Write $`b_P=b_{n(P)}`$, see (5.1). By Lemma 5.2 $`𝔼[a_s(P)N_s(P)]=\rho(P)\pi(n(P))=\pi(N(P))=𝔼[b_P(s)N_s(P)]`$. So
```math
\Sigma_3=\sum_{P}\sum_{P'\in\mathrm{succ}(P)}x(P')\bigl\{\pi(N(P'))-𝔼[b_PN_s(P')]\bigr\}-\sum_P\sum_{P'\in\mathrm{succ}(P)}x(P')\,𝔼[(a_s(P)-b_P)N_s(P')].
```
By (6.17) and (6.8) $`|x(P)|\le\kappa+\Lambda^{-1}\le2\Lambda^{-1}`$ for quiet P (for strands |x(P)| ≤ κ). So the first sum is at most 24Λ<sup>−1</sup>B<sub>𝐉</sub> by Lemma 5.1. In the second sum we write $`x(P')=(x(P')-x(P))+x(P)`$. Since $`𝔼[(a_s(P)-b_P)N_s(P)]=0`$,
```math
\sum_{P'\in\mathrm{succ}(P)}𝔼[(a_s(P)-b_P)N_s(P')]=-𝔼[(a_s(P)-b_P)\lambda_s(P)],
```
and the terms with x(P) give at most 8Λ<sup>−1</sup>B<sub>𝐉</sub>. Finally $`𝔼[(a_s(P)-b_P)N_s(P')]=\rho(P')\,𝔼[(a_s(P)-b_P)(n_s(P')-n_s(P))]`$, $`|a_s(P)-b_P|\le4`$, and by the Cauchy–Schwarz inequality, Lemma 6.4(ii) and Lemma 6.1 (for the skeleton 𝒫)
```math
\sum_P\sum_{P'}|x(P')-x(P)|\,4\rho(P')\,𝔼|n_s(P')-n_s(P)|\le4\bigl(C(\varepsilon_1+\Lambda^{-1})B_{𝐉}\bigr)^{1/2}\bigl(2\pi_{\min}^{-2}B_{𝐉}\bigr)^{1/2}.\qquad\square
```

### 7.6. The node values
For an atom 𝐣 ⊂ [0,1] and a node β which is not a strand let ℰ(𝐣,β) ⊂ ℰ be the set of all start windows W<sub>1</sub>(V), where V = (K,β) is a k-window at β with 𝐣 ⊂ K<sup>(2)</sup> at which l is busy, and of the unit (β,Θ) with 𝐣 ⊂ Θ, if there is one. It has at most 6 elements. If $`(𝐣,\beta)\notin𝒩_{J(s)}(k)\cup𝒞_{J(s)}(k)`$, then J(s) is bad for all e ∈ ℰ(𝐣,β), by the definitions in 2.3 and 2.4. So in this case
```math
s\inℒ(e)\ \text{ for all }e\inℰ(𝐣,\beta),\qquad\text{or}\qquad s\in𝒳(e)\ \text{ for some }e\inℰ(𝐣,\beta).\qquad(7.18)
```

**Lemma 7.3.** One can choose the node values such that for all t ∈ 𝕋, β, e
```math
|𝐅_s(t,\beta^e)-𝐅_s(t,\beta)|\le Cr(\beta),
```
and $`|𝐅_s(t,\beta^e)-𝐅_s(t,\beta)|\le C(\mu+\varepsilon_1)r(\beta)`$ if s ∈ ℒ(e′) for all e′ ∈ ℰ(𝐣<sub>t</sub>,β).

*Proof.* We fix a strand c<sub>β</sub> ∈ β for every node β. Let t ∈ 𝕋, 𝐣 = 𝐣<sub>t</sub>, and let β be a node which is not a strand. Let W = (I,β) be the window at β with 𝐣 ⊂ I. In (7.14), for c ∈ β, the terms $`\ell_{W_0}(t)`$ and 𝐟<sub>i</sub>(t) with $`W_i\supsetneq W`$ do not depend on c ∈ β. Let 𝐒(t,β) be their sum. For a window W′ = (I′,b′) with 𝐣 ⊂ I′ and a strand c′ ∈ b′ let $`g_{W',c'}(t)=f(t,c')-\ell_{W',c'}(t)`$, where ℓ<sub>W′,c′</sub> is affine on I′ and equal to f(·,c′) at the end points of I′. If W′ is quiet, then $`|g_{W',c'}(t)|\le\kappa|I'|`$ by (6.17). We define
```math
𝐅_s(t,\beta)=𝐒(t,\beta)+a_s(W)\,g_{W,c_\beta}(t).
```
For strands the value is given by (7.14). Let β<sup>e</sup> = {c} be a strand, and let $`W_i\supset W_{i+1}\supset\dots\supset W_K`$ be the windows at the strand c with 𝐣 ⊂ I<sub>i</sub>; so W<sub>i−1</sub> = W. Since $`\ell_{W_{i'+1}}-\ell_{W_{i'}}=g_{W_{i'},c}-g_{W_{i'+1},c}`$ and $`g_{W_K,c}=0`$, the terms 𝐟<sub>i′</sub>(t), i′ ≥ i, have the sum
```math
a_s(W_i)g_{W_i,c}(t)+\sum_{i< i'< K}(a_s(W_{i'})-a_s(W_{i'-1}))\,g_{W_{i'},c}(t).
```
Only quiet W<sub>i′</sub> contribute to the last sum, so it is at most $`4\kappa\sum_{i'>i}|I_{i'}|\le C\kappa|I_i|\le C\varepsilon_1r(\beta)`$. Hence in all cases, if $`W^e=(I^e,\beta^e)`$ is the child of W with 𝐣 ⊂ I<sup>e</sup>, and $`c'=c_{\beta^e}`$ (c′ = c if β<sup>e</sup> = {c}),
```math
𝐅_s(t,\beta^e)-𝐅_s(t,\beta)=Y_s^e(t,\beta)+a_s(W)\,𝐑+(a_s(W^e)-a_s(W))\,g_{W^e,c'}(t)+O(\varepsilon_1r(\beta)),
```
```math
𝐑=\ell_{W^e}(t)-\ell_W^e(t)+g_{W^e,c'}(t)-g_{W,c_\beta}(t).
```
If $`a_s(W^e)\ne a_s(W)`$, then W<sup>e</sup> is quiet and $`|g_{W^e,c'}(t)|\le\kappa|I^e|\le\varepsilon_1r(\beta)`$. For functions ϕ on hℤ let ⟨ϕ⟩<sub>I</sub>(t) be the value at t of the affine function on I which is equal to ϕ at the end points of I. Then
```math
𝐑=\bigl\langle P(\cdot,\beta^e)-f(\cdot,c')\bigr\rangle_{I^e}(t)-\bigl\langle P(\cdot,\beta^e)-f(\cdot,c_\beta)\bigr\rangle_I(t)+f(t,c')-f(t,c_\beta).\qquad(7.19)
```
Since P(t′,β<sup>e</sup>) is an average of the values f(t′,c), c ∈ β<sup>e</sup>, |𝐑| ≤ 3r(β). With (7.11) this gives the first estimate.

Now let s ∈ ℒ(e′) for all e′ ∈ ℰ(𝐣,β).

*(a) $`|a_s(W)𝐑|\le C(\mu+\varepsilon_1)r(\beta)`$.* Let (K,β) be the k-window at β with 𝐣 ⊂ K. If W is busy, then by (7.7) l is busy at (K,β), and $`W_1(K,\beta)\inℰ(P(W))\capℰ(𝐣,\beta)`$. So s ∈ ℒ(P(W)) and a<sub>s</sub>(W) = 0. Let W be quiet, so P(W) = W. If 𝐣 ⊂ Θ for a unit (β,Θ), then this unit belongs to ℰ(W)∩ℰ(𝐣,β), and again a<sub>s</sub>(W) = 0. If 𝐣 is contained in no unit at β, then l is not active at (K,β), so D<sub>f</sub>(t,β) ≤ μ. By (1.2) and (6.17) $`|f(t',c)-f(t',c'')|\le2\mu r(\beta)+2\kappa|I|=2(\mu+\varepsilon_1)r(\beta)`$ for all c, c″ ∈ β, t′ ∈ I. So all three terms in (7.19) are at most 2(μ+ε<sub>1</sub>)r(β).

*(b) $`|Y_s^e(t,\beta)|\le\mu r(\beta)`$.* We use the notation of 7.3; let W = W<sup>i</sup>, $`t\in I^i=[t_{i-1},t_i]`$. It suffices to show $`|Y_s^e(t_{i'})|\le\mu r(\beta)`$ for i′ ∈ {i−1,i}.

First let $`Y_s^e(t_{i'})=Z_s^e(t_{i'};W^*)`$ with $`W^*\in\{W^{i'},W^{i'+1}\}`$. If $`\mathrm{exc}(u(t_{i'}))=0`$, then $`|Y_s^e(t_{i'})|\le\mu r(\beta)`$. Otherwise let (β,Θ) be the unit in (7.8). We have $`ℒ^C(W^*)=ℒ((\beta,\Theta))`$. There is a k-window (K,β) with t<sub>i′</sub> ∈ K, int K∩(0,1) ≠ ∅, and K<sup>(2)</sup> ⊂ Θ (if t<sub>i′</sub> ∉ (0,1), replace t<sub>i′</sub> by 0 or 1). Since 𝐣 ⊂ I<sup>i</sup>, t<sub>i′</sub> ∈ I<sup>i</sup> and |I<sup>i</sup>| = |K|, we have 𝐣 ⊂ K<sup>(2)</sup> ⊂ Θ. So (β,Θ) ∈ ℰ(𝐣,β), s ∈ ℒ<sup>C</sup>(W<sup>\*</sup>), A<sub>s</sub>(W<sup>\*</sup>) = 0, and $`|Y_s^e(t_{i'})|\le\mu r(\beta)`$.

In the other case W<sup>i′</sup> is not correcting. Let j < i′ be as in (7.10) (for i′). The windows $`W^{j+1},\dots,W^{i'}`$ are busy. Let (K,β) be a k-window with $`\mathrm{int}\,K\cap\mathrm{int}\,I^{i'}\ne\emptyset`$ which contains the atom to the left of t<sub>i′</sub> if i′ = i−1, and which contains 𝐣 if i′ = i. Then 𝐣 ⊂ K<sup>(2)</sup>. By (7.7) l is busy at (K,β) and $`W_1(K,\beta)\inℰ(P(W^{i'}))\capℰ(𝐣,\beta)`$. So $`a_s(W^{i'})=0`$, and $`Y_s^e(t_{i'})=Z_s^e(t_j;W^{j+1})`$ by (7.10). If exc(u(t<sub>j</sub>)) ≠ 0, let (β,Θ) be the unit in (7.8) for t<sub>j</sub>. Since l is busy, hence active, at all k-windows (K<sub>1</sub>,β) for which int K<sub>1</sub> meets one of the intervals $`I^{j+1},\dots,I^{i'}`$, all these K<sub>1</sub><sup>(2)</sup> are contained in Θ. So 𝐣 ⊂ K<sup>(2)</sup> ⊂ Θ, and (β,Θ) ∈ ℰ(𝐣,β). Hence $`s\inℒ((\beta,\Theta))=ℒ^C(W^{j+1})`$ and $`A_s(W^{j+1})=0`$. So $`|Y_s^e(t_{i'})|\le\mu r(\beta)`$ in all cases. □

With these node values, (4.2), (7.18) and Lemma 7.3 give
```math
|𝔼\,\mathrm{II}_s|\le C\,𝔼\,\mathrm{val}_{J(s)}+C(\mu+\varepsilon_1)B_{𝐉}+C\,\mathrm{Ex}_2,\qquad\mathrm{Ex}_2=𝔼\sum_t\sum_{\beta,e}\sum_{e'\inℰ(𝐣_t,\beta)}1_{𝒳(e')}(s)\,h\,r(\beta)|D_s(t,\beta^e)| .\qquad(7.20)
```

## 8. End of the proof of Proposition 3.1

By (7.15), Lemma 7.2, (7.20) and Lemma 7.1 there is a constant $`C_3=C_3(m,R)`$ such that for every value of 𝐉
```math
\delta\le C_3\bigl(𝔼_s\mathrm{val}_{J(s)}+\mathrm{Ex}_1+\mathrm{Ex}_2+\mathrm{err}\cdot B_{𝐉}\bigr),\qquad(8.1)
```
```math
\mathrm{err}=\mu+\varepsilon_1+\frac{(k_0+1)^2}{\pi_{\min}^2\varepsilon_8^2\Lambda}+R^{-k_0/2}+(\mu+\varepsilon_8)\frac{\lambda^2}{A_2^2}+\frac1{\pi_{\min}}\Bigl(\varepsilon_1+A_2+\frac{\lambda^2}{A_2^2\Lambda}\Bigr)^{1/2}
```
(note κ ≤ ε<sub>1</sub> and $`\Lambda^{-1}\le(\lambda^2A_2^{-2}\Lambda^{-1})^{1/2}`$). The numbers $`k_0,A_2,\varepsilon_8`$ do not depend on 𝐉. Now we take the mean over 𝐉. We have $`𝔼_{𝐉}𝔼_s\mathrm{val}_{J(s)}=𝔼_J\mathrm{val}_J<c_0\delta`$ by (4.5), 𝔼<sub>𝐉</sub> B<sub>𝐉</sub> ≤ B by (4.9), and by (4.8), applied for every w and for every (t,β,e,e′),
```math
𝔼_{𝐉}(\mathrm{Ex}_1+\mathrm{Ex}_2)\le6m_2\gamma_>\,𝔼_Jm_J\le6m_2\gamma_>B .
```
Note that the events in ℰ and the sets ℰ(𝐣,β) depend only on l, not on 𝐉 and τ. So
```math
\delta\le C_3\bigl(c_0\delta+(6m_2\gamma_>+\mathrm{err})B\bigr).\qquad(8.2)
```
Let $`c_0=\min(1,1/(4C_3))`$. If
```math
C_3(6m_2\gamma_>+\mathrm{err})B\le\delta/4,\qquad(8.3)
```
then (8.2) is a contradiction, so (4.5) is false. This proves Proposition 3.1, if the parameters satisfy (8.3) for every k ≤ q. □

## 9. The choice of the parameters, and the end of the proof of Theorem 1

Let F and 0 < δ ≤ 1 be given. The constants c<sub>0</sub>, c<sub>1</sub> and C<sub>3</sub> depend only on m, R. Let ε<sub>0</sub> = c<sub>1</sub>δ and $`\eta_k=2^{-k}\varepsilon_0`$. Suppose that $`\lambda_j,\kappa_j,\mu_j,\gamma_j,I_j,\pi_j`$ are chosen for j < k. Then 𝒮 = 𝒮<sub>k</sub> and $`\pi_{\min}=\pi_{\min}(k)`$ are determined, and $`B=B_k=C/\eta_k`$. We choose successively, depending only on these data:

1. $`A_2\in(0,\frac18]`$ and k<sub>0</sub> ∈ ℕ such that $`\pi_{\min}^{-1}(3A_2)^{1/2}`$ and $`R^{-k_0/2}`$ are at most $`\delta/(100C_3B_k)`$;
2. ε<sub>1</sub> ∈ (0,1) with $`R^3\varepsilon_1\le A_2/4`$ and $`\varepsilon_1\le\delta/(100C_3B_k)`$;
3. $`\lambda_k\ge\max(1,\lambda_{k-1})`$ so large that for $`\Lambda_k=R^{\lambda_k}`$ and $`\varepsilon_8=\Lambda_k^{-1/4}`$

   $`\displaystyle \frac{(k_0+1)^2}{\pi_{\min}^2\Lambda_k^{1/2}}\le\frac\delta{100C_3B_k},\qquad\Lambda_k^{-1/4}\frac{\lambda_k^2}{A_2^2}\le\frac\delta{100C_3B_k},\qquad\frac{\lambda_k^2}{A_2^2\Lambda_k}\le A_2 ;`$

   and $`\kappa_k=\varepsilon_1/\Lambda_k`$;
4. $`\mu_k\in(0,\frac12]`$ with $`\mu_k(1+\lambda_k^2A_2^{-2})\le\delta/(100C_3B_k)`$;
5. $`\gamma_k\in(0,\frac12]`$ such that

   $`\displaystyle \gamma_k\le2^{-k}\varepsilon_0,\qquad\gamma_k'=22(\lambda_k+1)m^{\lambda_k+2}\gamma_k\le2^{-k}\min\Bigl\{\frac1{24n_3},\ \min_{j\le k}\frac{\delta}{100\,C_3\,m_2B_j}\Bigr\};`$
6. I<sub>k</sub> and π<sub>k</sub> with (2.1).

Since ε<sub>1</sub> ≤ A<sub>2</sub>, err is at most $`6\delta/(100C_3B_k)`$ for the label group k (it is at most the sum of the six quantities which are bounded by $`\delta/(100C_3B_k)`$ in the choices 1 to 4), and $`\gamma_>=\sum_{j>k}\gamma_j'\le\delta/(100C_3m_2B_k)`$. So (8.3) holds, and $`\sum_j\gamma'_j\le1/(24n_3)`$, as was required for (4.7). (3.4) holds, too.

*Existence of I<sub>k</sub>, π<sub>k</sub>.* Let V = (K,b) be a k-window and O<sub>f</sub>(V) ≥ κ<sub>k</sub>, ‖f‖ ≤ 1. Then $`|f(t,c)-f(t',c)|\ge\kappa_k|K|`$ for some c ∈ b, t, t′ ∈ K<sup>\*</sup>. Let Γ ⊂ K<sup>\*</sup> be a set of at most C/κ<sub>k</sub> points such that every point of K<sup>\*</sup> has a distance ≤ κ<sub>k</sub>|K|/8 from Γ, and let Γ′ ⊂ b contain one point of every nonempty intersection of b with a ball of radius κ<sub>k</sub>|K|/8 of the ultrametric space C<sub>N</sub>. Since $`\mathrm{diam}\,b\le|K|/\Lambda_k`$, Γ′ has at most C(m,R,κ<sub>k</sub>) points. There are c̄ ∈ Γ′, t<sub>0</sub>, t<sub>0</sub>′ ∈ Γ with $`|f(t_0,\bar c)-f(t'_0,\bar c)|\ge\kappa_k|K|/2`$. The functional $`f\mapsto(f(t_0,\bar c)-f(t_0',\bar c))/(3|K|)`$ has norm ≤ 1 on X, and its value is at least κ<sub>k</sub>/6 in modulus. In the same way, if β is not a strand, V = (K,β) is a k-window at β and $`D_f(t,\beta)>\mu_k`$ for some t ∈ K, then one of at most $`C(m,R,\Lambda_k,\mu_k)`$ functionals $`(f(t_0,c)-f(t_0,c'))/r(\beta)`$, $`c\in\beta^1,c'\in\beta^2`$, of norm ≤ 1 has a value of modulus at least μ<sub>k</sub>/2. So there are numbers 𝐧<sub>k</sub> ∈ ℕ and 𝐫<sub>k</sub> ∈ ℕ, which depend only on $`m,R,\Lambda_k,\kappa_k,\mu_k`$, such that for every k-window V there are 𝐧<sub>k</sub> functionals $`\xi\in B_{X^*}`$ with $`\max_\xi|\xi(f)|>1/𝐫_k`$ whenever ‖f‖ ≤ 1 and a label with the function f would be busy or active at V. By [T, Lemma 2.2] there are a finite set I<sub>k</sub> ⊂ ℕ, $`\min I_k>\max I_{k-1}`$, and a probability π<sub>k</sub> on I<sub>k</sub> with $`\pi_k(𝐀\cap I_k)\le\gamma_k/𝐧_k`$ for all $`𝐀\in𝔉_{𝐫_k}`$. Since (x<sub>i</sub>) is F-null, (2.1) follows. We omit the i with π<sub>k</sub>(i) = 0.

These data depend only on F, δ, m, R. Then q is defined by [T, Lemma 2.3] as in Section 3. It depends on G, too. Finally let N′ ≥ N+1 (this is all that is needed: the windows at the nodes have $`|I|\ge\Lambda_kR^{-N}\ge h`$), and let n<sub>\*</sub> be so large that $`R^{n_*}\ge\Lambda_q`$, $`4R^{-n_*}<\min_{k\le q}\min(\kappa_k,A_2(k))`$.

So we have proved: *for all moduli F, G and all δ > 0 there is a number $`𝐍=𝐍(F,G,\delta,m,R)`$ such that no space X<sub>N,N′</sub>, N′ > N, contains an (F,G,δ)-system of length 𝐍.*

## 10. Finite sums, and the infinite Cantor set

**(10.1)** *The finite ℓ<sub>∞</sub>-sums of spaces X<sub>N,N′</sub>, N′ > N, have property (L) uniformly.* Let $`X_{N_1,N_1'},\dots,X_{N_M,N_M'}`$ be given, N ≥ max N<sub>a</sub>, N′ ≥ max N<sub>a</sub>′, N′ > N.

(i) $`X_{N_a,N_a'}`$ is a 1-complemented subspace of X<sub>N,N′</sub>: for $`g\in X_{N_a,N_a'}`$ let $`𝖠g(t,c)=g(t,c|_{N_a})`$, where c|<sub>N<sub>a</sub></sub> consists of the first N<sub>a</sub> digits. For f ∈ X<sub>N,N′</sub> let 𝖡f be the function which is equal to f(t,(c,c<sub>\*</sub>′)) for $`t\in R^{-N_a'}ℤ`$, $`c\in C_{N_a}`$, and affine between these t; here c<sub>\*</sub>′ = (1,…,1) are the last digits of the base point. Clearly ‖𝖠‖, ‖𝖡‖ ≤ 1, 𝖡𝖠 = id.

(ii) Let j be so large that m<sup>j</sup> ≥ M. The ℓ<sub>∞</sub>-sum of M copies of X<sub>N,N′</sub> is 4-complemented in $`X_{N+j,N'+j}`$. Let b<sub>1</sub>, …, b<sub>M</sub> be different cells of rank j+1 in C<sub>N+j</sub> and let $`\iota_a:C_N\to b_a`$ put the prescribed first j digits in front of c. Then $`|\iota_a(c)-\iota_a(c')|=R^{-j}|c-c'|`$. For (g<sub>a</sub>) let $`𝖠(g_a)(t,\iota_a(c))=R^{-j}g_a(\min(R^jt,1),c)`$ and 𝖠(g<sub>a</sub>) = 0 on the other cells of rank j+1. Since $`|g_a|\le2\|g_a\|`$, the difference of the values at two points (t,c), (t,c′) in different cells is at most $`4R^{-j}\max\|g_a\|\le4|c-c'|\max\|g_a\|`$. So ‖𝖠‖ ≤ 4. For $`f\in X_{N+j,N'+j}`$ let $`(𝖡f)_a(t,c)=R^j(f(R^{-j}t,\iota_a(c))-f(0,\iota_a(c_*)))`$. Then ‖𝖡‖ ≤ 1, 𝖡𝖠 = id. (To have the functions in $`X_{N+j,N'+j}`$ vanish at the base point we subtract a constant from 𝖠(g<sub>a</sub>); this does not change 𝖡𝖠 and the norms.)

So (10.1) follows from the result of Section 9 and [T, Proposition 2.1(iii)].

**Proof of Theorem 1.** By (10.1) and [T, Proposition 2.1(iv)] the ℓ<sub>∞</sub>-sum E of all spaces X<sub>N,N′</sub>, 1 ≤ N < N′ < ∞, has property (L). Let c<sub>\*</sub> = (1,1,…) and let (0,c<sub>\*</sub>) be the base point of M<sub>∞</sub>. For the metric $`|t-t'|+|c-c'|`$ the Lipschitz constant of a function is the maximum of its two partial Lipschitz constants. For f ∈ Lip<sub>0</sub>(M<sub>∞</sub>) let $`𝖠_Nf\in X_{N,N+1}`$ be the function which is equal to $`f(t,(c,1,1,\dots))`$ for $`t\in R^{-N-1}ℤ\cap[0,1]`$, c ∈ C<sub>N</sub>, and affine between these t, and let 𝖠f ∈ E have the components 𝖠<sub>N</sub> f in X<sub>N,N+1</sub> and 0 in the other spaces. Then ‖𝖠‖ ≤ 1. Let 𝔘 be a free ultrafilter on ℕ. For $`g=(g_{N,N'})\in E`$ let
```math
(𝖡g)(t,c)=\lim_{N\to𝔘}g_{N,N+1}(t,c|_N).
```
The first digits in which c ≠ c′ differ are seen for all large N, so ‖𝖡g‖ ≤ ‖g‖. Since $`|𝖠_Nf(t,c|_N)-f(t,c)|\le(2R^{-N-1}+R^{-N-1})\|f\|`$, we have 𝖡𝖠 = id. By [T, Proposition 2.1(iii)] Lip<sub>0</sub>(M<sub>∞</sub>) has property (L). By [T, Proposition 2.1(i),(ii)] this space, which is the dual of ℱ(M<sub>∞</sub>), all its duals and ℱ(M<sub>∞</sub>) have the DPP. For the spaces Lip<sub>0</sub>(M<sub>N</sub>) we argue in the same way with the components in X<sub>N,N′</sub>, N′ → ∞, N fixed; the numbers in the definition of (L) for Lip<sub>0</sub>(M<sub>N</sub>) are those of E. □
