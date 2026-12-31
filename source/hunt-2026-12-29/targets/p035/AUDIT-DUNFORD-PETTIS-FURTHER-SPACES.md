*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-DUNFORD-PETTIS-FURTHER-SPACES.md` and of `NOTE-DUNFORD-PETTIS-FURTHER-SPACES-2.md`, and a list of two corrections of the author (V1 and V2). The corrections V1 and V2 of the author and the findings F1 to F6 are carried out in the published text; F6 is Remark 5 of Section 5 there. After the report was finished it was noticed that Theorem 9.2 for the spaces $`W^{k,\infty}`$ is Theorem 4 of `NOTE-NUMBER-OF-SCALES.md`; so the last sentence of the text that is proposed in F2 is published with this exception. sha256 of the original report: a90632c4bb83ad6e70bc0e345128bd0a335c39c219a366d261d11310cebe4648.*

# Audit of `NOTE-DUNFORD-PETTIS-FURTHER-SPACES.md`, of its appendix (now `NOTE-DUNFORD-PETTIS-FURTHER-SPACES-2.md`), and of two corrections of the author

(31 December 2026. Object: `NOTE-DUNFORD-PETTIS-FURTHER-SPACES.md`, audited version, 23034 bytes, sha256 `eaa9ef77…`; its appendix, `3845683e…`; the list of the corrections V1 and V2 of the author, `867faf0d…`; [Q] = `NOTE-DUNFORD-PETTIS-PLANE.md`, audited version, `f7fb7551…`. All four hashes were checked. Theorem Q′ is taken as given. $`Y=\mathrm{Lip}_0(ℝ^2)`$. The auditor is an AI system. I have not looked for earlier reports on the text.)

## 1. Result

**The text as a whole: VALID WITH MINOR FIXES.** Every proof is complete and right as it stands. There is no gap and no false theorem. All fixes concern wording and credits; no proof changes. The author's two corrections V1, V2 are right and should be carried out. I add six findings: F1 and F2 (credits, should be done), F3 and F4 (a few words), F5 (new literature on a question called "Not decided", optional), F6 (all spaces of Theorem 9.1 except $`C^{(1)}(S;E)`$ are complemented subspaces of $`Y`$; optional, but a reader should be told).

| Place | Verdict |
|---|---|
| (Q1), (Q2), (Q3), (Q4), as quotations from [Q] | VALID |
| Theorem 9.1(a), (b), (c), given Theorem Q′ | VALID |
| Lemma 9.4 | VALID |
| $`Z_d\cong W^{1,\infty}(𝕋^2;L^\infty(𝕋^{d-2}))`$ | VALID |
| Theorem 9.2, with the consequence for the biduals | VALID |
| The statement on $`G_k`$ (closed; isomorphic to the functions with mean 0) | VALID |
| Proposition 9.3 (a known theorem): quotation, form with $`P`$, biduals | VALID |
| Section 0, the text around the statements | VALID WITH MINOR FIXES (F3; F5 optional) |
| Section 5, Remarks 1 and 3 | VALID |
| Section 5, Remark 2 | VALID WITH MINOR FIXES (V1, F1; F6 optional) |
| Section 5, Remark 4 | VALID WITH MINOR FIXES (F2) |
| Appendix, Steps 1 to 4 | VALID |
| The author's corrections V1 and V2 | VALID |
| **Whole text with appendix** | **VALID WITH MINOR FIXES** |

## 2. Findings

**V1, V2 (known to the author): right.** V1 is needed: the old sentence speaks only of $`𝖤`$, not of the extension to the closure. With the new text $`\delta_x\circ a_j`$ and $`\delta_x\circ b_j`$ are finite combinations of point evaluations. So $`a_j=\alpha_j^*`$, $`b_j=\beta_j^*`$ with operators $`\alpha_j,\beta_j`$ between the free spaces, $`\sum_j\alpha_j\beta_j=\mathrm{id}`$, and $`ℱ(M)`$ is complemented in a finite sum of copies of $`ℱ(ℝ^n)`$.

**F1. Section 5, Remark 2. Credit; minor, should be done.** The Remark says that (a) gives no new spaces *for surfaces*. Kaufmann's Theorem 3.7 says more. Its first part (arXiv:1403.6605v2, p. 8) is: if every point of the compact metric space $`M`$ has a neighbourhood which is bi-Lipschitz embeddable in $`ℝ^n`$, "then there is a complemented copy of $`ℱ(M)`$ in $`ℱ(ℝ^n)`$". For $`n=2`$ this says in dual form that $`\mathrm{Lip}_0(M)`$ is isomorphic to a complemented subspace of $`Y`$ for **all** $`M`$ in 9.1(a). So, given Theorem Q′, 9.1(a) follows at once from his theorem (with the repair of its proof in V1). *Corrected text:*

> 2\. *(Theorem 9.1(a) and Kaufmann's theorem.)* For all $`M`$ in (a) it is known that $`ℱ(M)`$ is isomorphic to a complemented subspace of $`ℱ(ℝ^2)`$ (P. L. Kaufmann, quoted above, Theorem 3.7, first part, for $`ℝ^n`$). If $`M`$ contains a bi-Lipschitz copy of a disc, for example if $`M`$ is a surface, then $`ℱ(M)\congℱ(ℝ^2)`$ (second part), so $`\mathrm{Lip}_0(M)\cong Y`$ is not a new space. The proof there quotes an embedding of all of $`M`$ into the same $`ℝ^n`$ (Theorem 3.6). This does not exist, for instance, for a sphere; U. Lang and C. Plaut (Geom. Dedicata 87 (2001), 285–307, Corollary 3.3) state an embedding into *some* Euclidean space. The result of Kaufmann is nevertheless correct: *[continue with the text of V1]*. For spheres the isomorphism is also proved in F. Albiac, J. L. Ansorena, M. Cúth, M. Doucha, arXiv:2005.06555v2, Theorem 4.21.

**F2. Section 5, Remark 4. Credit; minor, should be done.** Theorem 9.2 follows directly from Whitney's extension theorem for jets on the hyperplane (4.1 below). This should be said. *Corrected text:*

> Theorem 9.2 is a direct consequence of Whitney's extension theorem for jets, applied on $`ℝ^{d-1}\times\{0\}`$ to the jet $`f_{(\gamma,j)}=\partial^\gamma g`$, $`f_\alpha=0`$ for $`\alpha_d\ne j`$; Section 3 gives an explicit operator. We know no place where Theorem 9.2 is stated.

**F3. Section 0, after Theorem 9.2. Wording.** "for one pair $`(k,d)`$ with $`d\ge3`$" → "for one pair $`(k,d)`$ with $`k\ge1`$ and $`d\ge3`$".

**F4. Header. Wording.** "which is being audited" → the present state (six positive outside audits by AI agents).

**F5. Section 0, last paragraph, "Not decided". Literature; optional.** The two questions about $`W^{k,\infty}(𝕋^2)`$ are correctly called undecided. But for the spaces $`C^{(k)}`$ the second question has a negative answer, even for quotients. This strengthens the message of the text. *Proposed addition:*

> For the spaces $`C^{(k)}`$ the answer to the second question is negative, even for quotients: if $`k\ge1`$, $`d\ge2`$, $`(k,d)\ne(1,2)`$, then no bounded linear operator maps $`C^{(1)}(𝕋^2)^m`$ onto $`C^{(k)}(𝕋^d)`$. For $`m=1`$ this is due to A. Skvortsov (Hexagon 2612.00965v1, 9 December 2026, Theorem 1, for cubes; Zenodo 25092722, 11 December 2026, Theorem 3.1, Corollary 3.4 and Section 3.5.3, for tori); the proof works for every $`m`$. For $`W^{k,\infty}`$ the corresponding statement is known for weak* continuous surjections only (Zenodo 25092722, Proposition 2.5).

Both notes are declared as AI-generated or AI-assisted, and the second one calls itself a draft. I therefore give a complete proof for all $`m`$ in 4.4. It says nothing about biduals and nothing about arbitrary bounded operators on $`W^{1,\infty}(𝕋^2)^m`$.

**F6. Theorem 9.1 and Section 5, Remark 2. Presentation; optional.** Lemma 9.4 gives more than the text says: *every space in Theorem 9.1 except $`C^{(1)}(S;E)`$ is isomorphic to a complemented subspace of $`Y`$ itself.* So these are further function spaces with the DPP, but as Banach spaces they are all complemented subspaces of the one space $`Y`$. A reader should be told this. *Proposed addition to Remark 2:*

> The same holds for (b) and (c), with the exception of $`C^{(1)}(S;E)`$. If $`\sum_{j\le m}b_ja_j=\mathrm{id}_X`$ with $`a_j:X\to Y`$, $`b_j:Y\to X`$, then $`X`$ is complemented in $`Y^m`$, hence in $`\ell_\infty(Y)`$, hence by Lemma 9.4 in $`Y`$; in the same way $`\ell_\infty(X)`$ is complemented in $`\ell_\infty(Y^m)\cong\ell_\infty(Y)`$, hence in $`Y`$. Those of these spaces which contain a complemented copy of $`Y`$, for example $`W^{1,\infty}(S)`$, $`W^{1,\infty}(S;\ell_\infty)`$ and $`Z_d`$, are isomorphic to $`Y`$, by $`Y\cong\ell_\infty(Y)`$ and Pełczyński's decomposition method.

(For the last sentence: restriction to a disc $`D\subset S`$ has a bounded linear right inverse, and $`\mathrm{Lip}_0(D)\cong Y`$ by Kaufmann, Corollary 3.3. $`W^{1,\infty}(𝕋^2)`$ is complemented in $`Z_d`$ by the mean over $`x''`$.) This also shortens the proof of 9.1: with Lemma 9.4 first, everything except $`C^{(1)}(S;E)`$ needs (Q2) only for complemented subspaces. And as $`W^{1,\infty}(𝕋^2)^m\cong Y`$, the second question under "Not decided" is simply whether $`W^{k,\infty}(𝕋^2)`$ is isomorphic to a complemented subspace of $`Y`$.

## 3. Answers to single points

**(a) Quotations from [Q]: all four are proved there in this generality.**
- (Q1): Lemmas 0.1 and 0.2(a) give all duals of even order. For odd order [Q] uses "DPP of $`X^*`$ implies DPP of $`X`$", applied to the next even dual.
- (Q2): Lemma 0.2(c) is stated and proved for arbitrary Banach spaces. Given $`\delta`$, let $`(𝜼',\varepsilon_0')`$ belong to $`X_1`$ and $`\delta/(m\Gamma^2)`$, and take $`𝜼=𝜼'/m`$, $`\varepsilon_0=\varepsilon_0'/m`$. The order of the quantifiers is right.
- (Q3): contained in the proof of Corollary Q, with the operators $`a_j,b_j`$ for $`\mathrm{Lip}_0(N)`$, $`N`$ arbitrary with at least two points, and for $`W^{1,\infty}(S)`$. $`C^{(1)}(S)`$ goes there through Lemma 0.2(b), and (Q3) rightly claims no operators for it.
- (Q4): the operator $`𝖤`$ there is for every closed $`N`$ with $`0\in N`$. None of (Q1), (Q2), (Q4) uses Theorem Q′.

**(b) 9.1(a): right.**
- For $`x,y\in U_j`$: $`|\chi_jf(x)-\chi_jf(y)|\le2\|f\|d(x,y)\le C\|f\||\iota_j(x)-\iota_j(y)|`$. Against the point $`0`$: $`|\chi_jf(x)|\le\|f\|\le\|f\||\iota_j(x)|`$.
- A Lipschitz function extends to the closure uniquely, linearly and with the same constant. If $`\iota_j(x_n)`$ tends to a new point, a subsequence of $`(x_n)`$ tends to a point outside of $`U_j`$ (inside $`U_j`$ the limit would not be new). So $`\chi_j(x_n)\to0`$, and the value at the new point is $`0`$. The proof needs only $`(a_jf)\circ\iota_j=\chi_jf`$ on $`U_j`$.
- $`\chi\ge c>0`$ by compactness; $`b_jg`$ is Lipschitz across $`\partial U_j`$ because $`\chi_j(x)\le d(x,x')`$. Finite $`M`$, isolated points and $`U_j=M`$ make no difference.
- $`\mathrm{Lip}_0(M)`$ is $`\{f\in\mathrm{Lip}(M):f(p_0)=0\}`$ with an equivalent norm ($`M`$ is bounded), and $`f\mapsto f-f(p_0)`$ is a projection onto it.
- The examples are right. Cones over circles of any length are bi-Lipschitz to discs, so compact polyhedral surfaces are covered.

**(c) Lemma 9.4: right, with constants which do not depend on $`n`$, $`m`$.**
- (1) $`\mathrm{Lip}(\bar h)\le\mathrm{Lip}(h)+\sup_{𝐃}|h|\le3\|h\|`$. The supports lie in the discs $`B(p_n,2)`$, whose centres have distance $`\ge10`$; the segment argument gives the constant $`3`$ for the sum. $`p_n+3e_1`$ lies in none of these discs, so $`𝖡𝖠=\mathrm{id}`$.
- (2) $`\frac14\le2^{-m}|x|\le\frac34`$ holds for at most two $`m`$, since $`\log_23<2`$. In a difference at most four terms are not $`0`$. Each has a constant $`C\|h_m\|`$, by scaling. $`\theta`$ exists because the quotient $`3`$ of the radii is larger than $`2`$.
- The last step is complete: $`\ell_\infty(Y)`$ is complemented in $`\ell_\infty(\ell_\infty(\Lambda))`$ by the operators of (2) in every coordinate, this space is isometric to $`\ell_\infty(\Lambda)`$, and (1) applies.

**(d) $`Z_d`$: right.**
- For almost every $`x''`$ the slices have the right weak derivatives (countably many $`\varphi`$, then density in $`C^1`$). $`\tilde f(x',\cdot)`$ is measurable for *every* $`x'`$, as the a.e. limit of means over discs.
- For $`F\mapsto f`$ the exceptional null set comes from countably many pairs of points. $`f`$ is a Carathéodory function, so it is measurable, and $`f(x',\cdot)=F(x')`$ for every $`x'`$ by continuity in $`L`$. The two maps are inverse to each other.
- $`W^{1,\infty}(𝕋^2;L)`$ is used only as the space of Lipschitz maps; no Radon–Nikodým property is needed. $`\iota`$ comes from a dense sequence in the ball of $`L^1`$, $`\varrho`$ from the injectivity of $`L^\infty`$.
- Cross-check: $`Z_d`$ is, up to equivalent norms, the dual of $`L^1(𝕋^{d-2};𝒫)`$, where $`𝒫`$ is the natural predual of $`W^{1,\infty}(𝕋^2)`$. This dual is the space of the operators $`𝒫\to L^\infty(𝕋^{d-2})`$, that is, of the Lipschitz maps $`𝕋^2\to L^\infty(𝕋^{d-2})`$.

**(e) Theorem 9.2: right.**
- Both formulas for $`\partial H`$ hold for both signs of $`t`$. (3.1) follows with the recursion $`\partial_{x_i'}:\psi\to\partial_i\psi`$ and $`\partial_t:\psi\to(n-l)\psi-\mathrm{div}(y\psi)`$.
- $`l=k`$: the powers of $`t`$ cancel, $`t^{j-i}\cdot t^{n-(l-i)}=t^0`$.
- $`l<k`$: the term $`i=j`$ contains a derivative of $`G`$ of order $`l-j<n`$, which is continuous. The terms $`i<j`$ are $`O(|t|^{j-i})`$ or $`O(|t|^{k-l})`$, uniformly in $`x'`$.
- So the derivatives of order $`<k`$ match across $`\{t=0\}`$, and those of order $`k`$ are bounded off $`\{t=0\}`$. This gives $`W^{k,\infty}`$ by the usual gluing argument, order by order.
- For $`C^{(k)}`$ the limits from $`t>0`$ and $`t<0`$ agree because the $`\psi_\gamma`$ do not depend on the sign of $`t`$.
- Left inverse: only $`i=j`$ survives at $`t=0`$, and it gives $`G(x',0)=g(x')`$.
- Computer algebra (exact): correct for $`d=2`$ and all $`0\le j<k\le5`$; (3.1) also for $`d=3`$. See Section 5.

**(f)** Right for all $`k\ge1`$, $`d\ge3`$: one step with $`j=k-1`$, then $`d-3`$ steps with $`k=1`$, $`j=0`$, then second adjoints; the DPP passes to complemented subspaces. Only "$`k\ge1`$" should be added (F3).

**(g) Proposition 9.3: right.**
- *Quotation.* Theorem 36 of arXiv:2604.23161v1 (PDF p. 25) reads: "Suppose $`d\ge2`$. Let $`Y(𝕋^d)`$ be one of the space $`C(𝕋^d)`$, $`L^\infty(𝕋^d)`$ or $`L^1(𝕋^d)`$. For any nonnegative integers $`l,s,j`$ with $`j<s`$, the space $`G_s(Y^{(l)}(𝕋^d))`$ is noncomplemented in $`(G_j(Y^{(l)}(𝕋^d)))^{d^{s-j}}`$." The text quotes it correctly. The case $`d=2`$, $`l=1`$, $`j=0`$, $`s=k-1\ge1`$ is allowed and says what is claimed. I also followed its reduction to Theorem 2 there.
- *Repeated components.* With "select" $`S`$, "repeat" $`R`$, $`SR=\mathrm{id}`$, the operator $`RP_0S`$ is a projection onto $`R(G_k)=\{\nabla^{k-1}f\}`$. A real projection complexifies.
- *Form with $`P`$.* $`G_k`$ is described by $`\int u=0`$ and $`\xi^\beta\hat u_\alpha(\xi)=\xi^\alpha\hat u_\beta(\xi)`$; these are weak* closed conditions. $`\tilde P`$ has values in $`G_k`$ and is the identity on $`G_k`$.
- *Biduals.* If $`W=(W_*)^*`$ and $`J:X\to W`$ is the inclusion, then $`\varrho=(J^*|_{W_*})^*`$ is well defined, weak* continuous and extends $`J`$. So it maps the weak* closure $`(G_k^0)^{\perp\perp}`$ of $`G_k^0`$ into the weak* closed space $`G_k`$.
- *Credits.* Theorem 1 of the same paper attributes to Henkin the case of first gradients for $`C^l(𝕋^d)`$, $`d\ge2`$, $`l\ge0`$; for $`l=1`$, $`d=2`$ this is $`k=2`$ here. Their bibliography has the same reference (Mat. Sb. 74 (1967), 595–607).
- *A remark in favour of the text.* The form with $`P`$ also excludes the weaker hypothesis of Lemma 0.2(b) of [Q]: operators $`\sigma_m:X\to G_k^0`$ with $`\sup\|\sigma_m\|<\infty`$ and $`\sigma_mz\to z`$ on $`G_k^0`$ would give such a $`P`$ as a weak* limit. So "cannot be reduced by taking derivatives" is justified for both transfer lemmas.

**(h) Section 5.**
- Remark 1 is right.
- Remark 2 is right with V1; the credit should be extended (F1). Kaufmann's Theorem 3.1 is $`ℱ(X)\cong(\sum_nℱ(X))_{\ell_1}`$ for Banach spaces $`X`$; its dual form is $`Y\cong\ell_\infty(Y)`$, as the text says after Lemma 9.4. His Theorem 3.6 is printed with the same $`ℝ^n`$ and is false in this form ($`S^2`$, $`n=2`$). The quotation of Mityagin after Bourgain (Section 4, p. 251) is right.
- Remark 3 is right (constants, and evaluation at a point).
- Remark 4: a short search (arXiv, Hexagon, web) gave no reference for Theorem 9.2. The sentence is acceptable with F2.
- Consistency: Theorem 9.2 agrees with Skvortsov's necessary condition for surjections, because $`\binom{d+k-1}k\ge\binom{d+k-j-2}{k-j}`$. It also does not contradict S. Hamad (Hexagon 2612.00947v1, Theorem 1.1), who treats $`p=1`$: there the analogue of Theorem 9.2 fails for $`d\ge3`$, $`0<j<k`$.

**(i) Public sheet, three lines:**

> Supplement (AI-written, one outside AI audit, 31 Dec 2026): by Theorem Q′ all complemented subspaces of $`\mathrm{Lip}_0(ℝ^2)`$, with all their duals, have the DPP; for example $`\mathrm{Lip}_0(M;\ell_\infty)`$ for $`M`$ compact and locally bi-Lipschitz embeddable in $`ℝ^2`$.
>
> $`C^{(1)}(𝕋^2)^{**}`$ is complemented in $`C^{(k)}(𝕋^d)^{**}`$ for all $`k\ge1`$, $`d\ge3`$. For $`k\ge2`$ taking derivatives does not reduce $`(k,2)`$ to $`(1,2)`$ (known: Henkin; Curcă–Wojciechowski).
>
> Still open: all cases with $`d\ge3`$, and $`(k,2)`$ with $`k\ge2`$.

**General points.** No constant is used before it is chosen. In 9.1(a) the constants depend on $`M`$, the cover and the maps; in Lemma 9.4 they are absolute; in 9.2 they depend on $`k,d,\chi,𝗆`$. I found no hidden smallness or genericity assumption, and, apart from the points V1 and F3, no sentence that is stronger than what is proved.

**Appendix.** Right, and not used by the main text. I checked: the scalings in Step 1; the representation property, $`T_h\pi(h_0)=\pi'(h_0)T_{hh_0}`$ and the *right* invariance of the mean in Step 2 (the group is solvable); $`\hat\kappa(\lambda\xi)=\lambda\hat\kappa(\xi)`$, the equivariance, the smoothness off $`0`$ and the absence of a part supported at $`0`$ in Step 3; the Fourier transform of $`\mathrm{p.v.}\,r^{-2}e^{\mathrm in\vartheta}`$, both brackets, and the logarithm in Step 4. Step 4 can be replaced by a few lines (4.3).

## 4. Second derivations

### 4.1. Theorem 9.2 from Whitney's theorem for jets

Let $`n=k-j`$, $`N=ℝ^{d-1}\times\{0\}`$, and $`g\in W^{n,\infty}(𝕋^{d-1})`$. Take $`\zeta\in C_c^\infty(ℝ^{d-1})`$ with $`\sum_{m\inℤ^{d-1}}\zeta(\cdot-m)=1`$, and put $`g_\zeta=\zeta g`$. Define a jet on $`N`$ for $`|\alpha|\le k-1`$ by $`f_{(\gamma,j)}(x',0)=\partial^\gamma g_\zeta(x')`$, $`|\gamma|\le n-1`$, and $`f_\alpha=0`$ if $`\alpha_d\ne j`$.

For $`x,y\in N`$ the last coordinate of $`x-y`$ is $`0`$. So in $`R_\alpha(x,y)=f_\alpha(x)-\sum_{|\beta|\le k-1-|\alpha|}f_{\alpha+\beta}(y)(x-y)^\beta/\beta!`$ only $`\beta=(\beta',0)`$ occur. For $`\alpha_d\ne j`$ this gives $`R_\alpha=0`$. For $`\alpha=(\gamma,j)`$ it is the Taylor remainder of order $`n-1-|\gamma|`$ of $`\partial^\gamma g_\zeta`$, so $`|R_\alpha|\le C\|g\||x-y|^{n-|\gamma|}=C\|g\||x-y|^{k-|\alpha|}`$. This is Whitney's condition for $`C^{k-1,1}`$.

Whitney's linear bounded extension operator $`E`$ gives $`E_\zeta g\in C^{k-1,1}(ℝ^d)`$ with $`\partial_t^jE_\zeta g(\cdot,0)=g_\zeta`$. Let $`\zeta_1\in C_c^\infty(ℝ^{d-1})`$, $`\zeta_1=1`$ on $`\mathrm{supp}\,\zeta`$, and $`F_1g(x',t)=\chi(t)\sum_m(\zeta_1E_\zeta g)(x'-m,t)`$. This is periodic, bounded in $`W^{k,\infty}(𝕋^d)`$, and $`\partial_t^jF_1g(\cdot,0)=\sum_m\zeta(\cdot-m)\,g=g`$. For $`C^{(k)}`$ use jets of order $`k`$ with $`R_\alpha=o(|x-y|^{k-|\alpha|})`$, uniformly on compact sets. $`\square`$

### 4.2. Proposition 9.3 with Wiener's lemma

This is the method of Curcă and Wojciechowski, written for the form with $`P`$. It uses neither their Theorem 36 nor the appendix: no blow-up, no amenability, no singular integrals.

*Average.* Extend $`P`$ to complex functions. For $`\xi\in2\piℤ^2`$ let $`e_\xi(x)=e^{\mathrm i\xi\cdot x}`$, $`w(\xi)=(\xi^\alpha)_{|\alpha|=k-1}`$, $`M(\xi)v=\int P(e_\xi v)e^{-\mathrm i\xi\cdot x}dx`$, and $`P_1(\sum e_\xi v_\xi)=\sum e_\xi M(\xi)v_\xi`$ on trigonometric polynomials. As $`P_1=\int_{𝕋^2}\tau_{-a}P\tau_a\,da`$, we have $`\|P_1u\|_{W^{1,\infty}}\le\|P\|\|u\|_{C^{(1)}}`$. For $`\xi\ne0`$
```math
M(\xi)v\inℂ\,w(\xi),\qquad M(\xi)w(\xi)=w(\xi),\qquad\|M(\xi)\|\le C.
```

*Measures.* Fix $`v`$ and a component $`\beta`$, and let $`q(\xi)=(M(\xi)v)_\beta`$. The functional $`\varphi\mapsto\partial_1(P_1(\varphi v))_\beta(0)`$ is at most $`C(\|\varphi\|_\infty+\|\nabla\varphi\|_\infty)`$. By Hahn–Banach and Riesz there are finite measures $`\nu_i`$ on $`𝕋^2`$ with
```math
\mathrm i\xi_1q(\xi)=\check\nu_0(\xi)+\mathrm i\xi_1\check\nu_1(\xi)+\mathrm i\xi_2\check\nu_2(\xi),\qquad\check\nu(\xi)=\int e_\xi\,d\nu .
```

*Wiener.* The mean of $`\check\nu`$ over $`\xi_0+2\pi\{0,\dots,N-1\}^2`$ tends to $`\nu(\{0\})`$ for $`N\to\infty`$, uniformly in $`\xi_0\in2\piℤ^2`$.

*End.* Let $`|\omega|=1`$, $`\omega_1\ne0`$, and let $`\xi_0\in2\piℤ^2`$ be next to $`N^2\omega`$. On the square $`\xi/|\xi_0|=\omega+O(1/N)`$. Divide by $`\mathrm i|\xi_0|`$ and take means: the means of $`q`$ tend to $`\nu_1(\{0\})+\frac{\omega_2}{\omega_1}\nu_2(\{0\})`$. They are bounded for $`\omega_1\to0`$, so $`\nu_2(\{0\})=0`$, and the limit does not depend on $`\omega`$. So the means of $`M`$ tend to one matrix $`\bar M`$, the same for all these $`\omega`$. By the three properties above $`\bar Mw(\omega)=w(\omega)`$, and the range of $`\bar M`$ is $`ℂ\,w(\omega)`$. For $`\omega=(1,0)`$ and $`\omega=(1,1)/\sqrt2`$ these lines are different, because $`k\ge2`$. Contradiction. $`\square`$

### 4.3. A short replacement for Step 4 of the appendix

By (4.2) at the point $`0`$, Hahn–Banach on $`\{\nabla\varphi\}\subset C_0(ℝ^2;ℂ^2)`$ and Riesz there are finite measures with $`q(\xi)\xi_j=\xi_1\check\nu_1(\xi)+\xi_2\check\nu_2(\xi)`$ for $`\xi\ne0`$. Replace $`\xi`$ by $`\lambda\xi`$, divide by $`\lambda`$, and let $`\lambda\to0`$: $`q(\xi)\xi_j=\xi_1\nu_1(ℝ^2)+\xi_2\nu_2(ℝ^2)`$. With $`j=1`$: $`q=\nu_1(ℝ^2)+\frac{\xi_2}{\xi_1}\nu_2(ℝ^2)`$ for $`\xi_1\ne0`$. As $`q`$ is bounded and continuous off $`0`$, it is constant, a contradiction. $`\square`$

### 4.4. Proof of the statement in F5

Let $`k\ge1`$, $`d\ge2`$, $`(k,d)\ne(1,2)`$, $`m\ge1`$. *There is no bounded linear operator $`T`$ from $`C^{(1)}(𝕋^2)^m`$ onto $`C^{(k)}(𝕋^d)`$.* (Method of S. Hamad, Hexagon 2611.01083v1, in the form used by Skvortsov.)

Suppose that $`T`$ exists, and complexify. Let $`K=𝕋^2\times\{1,\dots,m\}`$, so $`C^{(1)}(𝕋^2)^m=C^{(1)}(K)`$. Let $`b`$ be the number of the $`\alpha\inℕ_0^d`$ with $`|\alpha|=k`$; so $`b\ge3`$. Let $`w(\xi)=(\xi^\alpha)_{|\alpha|=k}`$ and $`Sf=(\partial^\alpha Tf)_{|\alpha|=k}\in C(𝕋^d;ℂ^b)`$.

1. *Kernel.* For $`H=\sum_\nu a_\nu\otimes f_\nu`$ we have $`|\int\sum_\nu a_\nu Sf_\nu\,dx|\le C\int\sup_z(|H|+|\nabla_zH|)(x,z)\,dx`$. Hahn–Banach and Riesz give a finite measure $`\lambda\ge0`$ on $`𝕋^d\times K`$, whose first marginal is $`\le C\,dx`$, and bounded Borel functions $`B_0`$, $`B_1`$ with
```math
\int a\,Sf\,dx=\int a(x)\bigl[B_0(x,z)f(z)+B_1(x,z)\nabla f(z)\bigr]d\lambda ,\qquad B_1(x,z)\in\mathrm{Hom}(ℂ^2,ℂ^b).
```
2. *Direction.* $`\mathrm{rank}\,B_1\le2<b`$. So for fixed $`(x,z)`$ the set of all $`\omega\in S^{d-1}`$ with $`w(\omega)\in\mathrm{ran}\,B_1(x,z)`$ lies in the zero set of a homogeneous polynomial $`\ne0`$, and is a null set. By Fubini there is $`\omega`$ with $`w(\omega)\notin\mathrm{ran}\,B_1`$ $`\lambda`$-almost everywhere.
3. *Waves.* Let $`\xi_r\in2\piℤ^d`$, $`|\xi_r|\to\infty`$, $`\xi_r/|\xi_r|\to\omega`$, and $`g_r=|\xi_r|^{-k}e^{\mathrm i\xi_r\cdot x}`$. By the open mapping theorem there are $`f_r`$, bounded in $`C^{(1)}(K)`$, with $`Tf_r=g_r`$. For a subsequence $`f_r\to f`$ uniformly, and $`e^{-\mathrm i\xi_r\cdot x}\nabla f_r(z)\to h`$ weak* in $`L^\infty(\lambda;ℂ^2)`$.
4. *Localisation.* Let $`a`$ be a trigonometric polynomial and $`\beta\in C^\infty(K)`$. Then $`\int a\,e^{-\mathrm i\xi_r\cdot x}S(\beta f_r)\,dx\to\int a\beta B_1h\,d\lambda`$, because the terms without $`\nabla f_r`$ tend to $`0`$ (uniform convergence, first marginal, Riemann–Lebesgue). Let $`\ell`$ be a linear functional on $`ℂ^b`$ with $`\ell(w(\omega))=0`$. The functions $`u_r=T(\beta f_r)`$ are bounded in $`C^{(k)}`$, and the Fourier coefficients of $`\ell(S(\beta f_r))`$ at $`\zeta=\xi_r+O(1)`$ are $`\mathrm i^k\ell(w(\zeta))\hat u_r(\zeta)`$, with $`|\hat u_r(\zeta)|\le C|\zeta|^{-k}`$. They tend to $`0`$, because $`\ell(w(\zeta))|\zeta|^{-k}\to\ell(w(\omega))=0`$. So $`\int a\beta\,\ell(B_1h)\,d\lambda=0`$ for all $`a,\beta`$, and $`\ell(B_1h)=0`$ almost everywhere. Hence $`B_1h\inℂ\,w(\omega)\cap\mathrm{ran}\,B_1=\{0\}`$ $`\lambda`$-almost everywhere.
5. *End.* For $`a=\beta=1`$ the integrals are $`\mathrm i^kw(\xi_r/|\xi_r|)\to\mathrm i^kw(\omega)\ne0`$, and they tend to $`\int B_1h\,d\lambda=0`$. Contradiction. $`\square`$

## 5. Tests (no proofs; scripts and logs in `checks/further-spaces/`)

- **Theorem 9.2, exact (sympy), $`d=2`$, all 15 pairs $`0\le j<k\le5`$.** (3.1) with its recursion: 280 derivatives. For $`g=x_+^n`$ (a jump of $`g^{(n)}`$) and an asymmetric $`𝗆`$: $`Fg`$ is $`C^{(k-1)}`$ across $`t=0`$, the derivatives of order $`k`$ are bounded, each term with $`i<j`$, $`l<k`$ is $`t^{k-l}`$ times a bounded function of $`x/t`$, and $`\partial_t^jFg(\cdot,0)=g`$. All correct.
- **$`d=3`$, exact:** (3.1) with $`\mathrm{div}(y\psi)`$, 50 derivatives. Correct.
- **Periodic $`g_N=N^{-n}\cos2\pi Nx`$ with cut-off, $`N\le4096`$, $`k\le4`$:** $`\|Fg_N\|/\|g_N\|`$ stays bounded. For $`g^{(n)}`$ continuous the $`k`$-th derivatives at $`t=\pm2^{-e}`$ approach each other.
- **Lemma 9.4:** the measured constants of (1) stay below the bound $`3`$ of the text; those of (2) do not grow with the number of scales (3, 14, 40); $`𝖡𝖠=\mathrm{id}`$, $`𝖻𝖺=\mathrm{id}`$ to rounding accuracy.
- **9.1(a):** samples of $`S^2`$, and the graph $`K_5`$, which is locally embeddable in the plane but not planar. $`\sum b_ja_j=\mathrm{id}`$; bounded norms.
- **Appendix, Step 4:** the constant in the Fourier transform of $`\mathrm{p.v.}\,r^{-2}e^{\mathrm in\vartheta}`$, and the coefficient $`a`$ of $`\log\frac1{|x|}`$ for three multipliers $`q`$. Correct.
- Two first runs showed false alarms from my own test code (quadrature; test points outside of the range of scales). Both are explained in `checks/further-spaces/RUN.txt`.

## 6. Literature opened

- E. Curcă, M. Wojciechowski, arXiv:2604.23161v1 (25 April 2026): introduction, Theorem 36 and its proof.
- P. L. Kaufmann, arXiv:1403.6605v2 (12 November 2014): Theorems 3.1, 3.6, 3.7 and Corollary 3.3 with proofs. I have not compared the journal version.
- U. Lang, C. Plaut, Geom. Dedicata 87 (2001), 285–307: Theorem 3.2, Corollary 3.3.
- F. Albiac, J. L. Ansorena, M. Cúth, M. Doucha, arXiv:2005.06555v2 (16 June 2020): Theorems 4.15, 4.21. R. J. Aliaga, arXiv:2612.39652v1 (23 December 2026, a survey), p. 18, remarks that for spheres local equivalence, compactness and Kaufmann's results suffice.
- A. Skvortsov, Hexagon 2612.00965v1 and Zenodo 25092722: the places quoted in F5. S. Hamad, Hexagon 2611.01083v1 (26 November 2026) and 2612.00947v1 (9 December 2026): the statements and the kernel method, not all proofs.
- J. Bourgain, Studia Math. 77 (1984), Section 4, for the quotation of Mityagin.

*Not opened:* the paper of Henkin (its content is known to me only through Curcă and Wojciechowski); Mityagin's paper; Whitney's paper and Stein's book for the theorem on jets, for which I used C. Fefferman's survey "Whitney's extension problems and interpolation of data"; the chapter of A. Pełczyński and M. Wojciechowski in the Handbook of the Geometry of Banach Spaces, which is not openly available. If someone has access to that chapter, it is the most likely place for a statement like Theorem 9.2 and should be checked before "We know no place" is printed.

## 7. Limits

Theorem Q′ is taken as given, so 9.1 is confirmed only conditionally. The numerical tests are no proofs. The literature search for Theorem 9.2 was short. Nothing here decides the DPP for $`d\ge3`$ or for $`(k,2)`$, $`k\ge2`$.
