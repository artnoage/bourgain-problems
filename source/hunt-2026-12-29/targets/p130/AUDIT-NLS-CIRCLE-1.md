*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (one file at that time), Sections 2 and 3; the other sections are the subject of the reports `AUDIT-NLS-CIRCLE-2.md`, `AUDIT-NLS-CIRCLE-3.md`, `AUDIT-NLS-CIRCLE-4.md`, `AUDIT-NLS-CIRCLE-5.md`, `AUDIT-NLS-CIRCLE-6.md`. The findings F1 to F5 are carried out in the published version. In this report v1 is the audited version, and v0 is an earlier version of the same day; v0 and the author's list of the 18 small changes from v0 to v1 ("items") are not published. The programs are in `checks/nls-circle-audit-1`. sha256 of the original report: 7720288a49a5af140b58954ca0f72c22a3633feb88433d9b8ed08881f4c134e0.*

# Audit 1 of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`: Sections 2 and 3

**Object.** The audited version (v1), 209,266 bytes, sha256 `f50d5e5fe0cbe084bdd659a85e4d55eff4eced12f33b489ac20935b8ba968c0a` (checked). I first read v0 (an earlier version, sha256 `48f451ed...b553`) and formed my verdict, then I read v1 twice, line by line. The 18 replacements in the author's list of changes turn v0 into v1 byte by byte (checked by a program), so the list is complete. In Sections 2 and 3 only Section 3.7 was changed. I have not read reports of other readers; I know only what this list says about their remarks.

"Section" always means a section of the text, "Part" a part of this report.

## Part 1. Verdict

**Sections 2 and 3 as a whole (v1): VALID WITH MINOR FIXES.** I found no gap and no error. The fixes are a few half-sentences in the proof of Proposition 3.5. No statement, estimate or constant changes. The verdict for v0 is the same.

| Item | Verdict |
|---|---|
| 2.1: signs, brackets, letters, (2.1), (2.2), $`\{𝒩,X^\lambda\}=-\mathrm iD(\lambda)X^\lambda`$ | VALID |
| Lemma 2.1 | VALID |
| (2.3), Lemma 2.2 | VALID |
| Last paragraph of 2.2 (transformations of the extended phase space) | VALID |
| (3.1) and the description of the trees | VALID |
| Lemma 3.1 | VALID (one sentence should be added for its later use, F1) |
| (3.2) and the injective choice of the leaves | VALID |
| Lemma 3.2(a), (b) and the remark after its proof | VALID |
| Lemma 3.3 | VALID |
| Lemma 3.4(a), (b) | VALID (second proof of (b) in Part 5) |
| Proposition 3.5 | VALID WITH MINOR FIXES (F1, F2, F3: wording of the proof; the statement does not change) |
| Lemma 3.6 | VALID (F4: one half-sentence is missing) |
| (3.7) and the statements after it | VALID |
| 3.7: (a′), (b′), $`\lvert k\rvert\ge6`$, "$`n^2`$ is used only in two ways" | VALID |

## Part 2. Findings

All findings are editorial. None of them affects a statement or a later use.

**F1. Proof of Prop. 3.5, (3) and (4): Lemma 3.1 is used in a form which is not literally its statement.** Severity: wording.

- (i) In (3) and (4) the lemma is applied to the sum over those trees which satisfy one alternative of Lemma 3.4. It is stated only for the sum over all trees in $`\mathrm{ad}_F^nG`$.
- (ii) In (4) it is applied with $`𝔴=1`$, $`𝔴_0=𝔴_1=V_1`$. Literally this bounds only the coefficient. What is needed is a bound for the sum over the trees of $`|\text{contribution}|\cdot V_1(\lambda_v)`$, where $`v`$ depends on the tree.

Both follow from the first step of the proof of Lemma 3.1. *Corrected text, to be added at the end of Lemma 3.1:* "More precisely, for every $`\lambda`$ the sum over all trees $`T`$ with $`\lambda(T)=\lambda`$ of the absolute values of the contributions, each multiplied by $`𝔴_0(\lambda_{\rm root})\prod_v𝔴_1(\lambda_v)`$, is at most $`a_n(|\lambda|)`$, with the numbers $`a_n`$ of the proof. So the estimates remain true for the partial sum over any set of trees, if the assumption holds for the trees of this set." *In (4):* "by the last remark in Lemma 3.1 with $`𝔴_0=𝔴_1=V_1`$". *Alternative for (ii):* in (4) take $`𝔴(\lambda)=\max\{1,V_2(\lambda)/(2\langle i_2(\lambda)\rangle)\}`$ in place of $`𝔴=1`$; for the trees with the third alternative $`𝔴(\lambda(T))\le V_1(\lambda_v)`$.

**F2. Proof of Prop. 3.5, Step 0: the weight $`𝔴_1=|D|`$.** Weights must be $`\ge1`$, but $`D(\lambda)=0`$ is possible. Only the $`\lambda`$ in the support of $`F_{(1)}`$ matter, and there $`|D|\ge2`$. *Corrected text:* $`𝔴_1=\max(1,|D|)`$. Severity: cosmetic.

**F3. Proof of Prop. 3.5, (3) and (4): the factor $`|\lambda|^3`$.** The second assertion of Lemma 3.1 has the factor $`C_1(r+2)^{C_1}`$ with $`C_1\ge1`$, so it gives $`|\lambda|^4`$. The power 3 follows directly from (3.1). Both are sufficient, because only $`\sum_rr^4e^{-(r-2)/2}<\infty`$ is needed. *Corrected text:* 4 in place of 3, or a reference to (3.1). Severity: cosmetic.

**F4. Section 3.4 and Lemma 3.6: domain of the identity $`(𝒩+P)\circ\Xi=𝒩+P'`$.** In 3.4 it is derived near $`u=0`$ for fixed $`N`$; later it is used on $`𝔻_{M',2\varpi}`$. *Text to be added at the end of the proof of Lemma 3.6:* "For small $`c'`$ both sides of $`(𝒩+P)\circ\Xi=𝒩+P'`$ are holomorphic on the polydisc $`𝔻_{M',2\varpi}`$, so the identity holds there." Severity: cosmetic.

**F5. Introduction of Section 3: "for all $`u`$".** This means "without exclusion of a set of small measure"; the maps are defined for small $`u`$ (Lemma 3.6). Severity: cosmetic.

## Part 3. Answers to nine groups of questions, (a) to (i)

**(a) Section 2.** *Lemma 2.1.* The coefficient of $`u^\alpha\bar u^\beta`$ depends only on the part $`\varkappa`$ without simple pairs. The sum over $`S`$ is an elementary symmetric polynomial of the $`I_h`$, $`h\notin\,\mathrm{supp}\,\varkappa`$. The factors $`I_h^a`$, $`a\ge2`$, and the powers of $`I_h`$, $`h\in\,\mathrm{supp}\,\varkappa`$, never create a simple pair. The number of ways in which a given monomial arises is bounded in terms of $`p`$, so the bound of the coefficients does not depend on $`N`$. In degree 4 with index 0 only $`|u_n|^4`$ occurs (two different modes would be simple pairs), with $`-\frac b2`$ for $`p=1`$ and a multiple of $`m^{p-1}`$ for $`p\ge2`$. So $`\beta(m)=b+O(m)`$.

*Lemma 2.2* uses $`\partial_{\bar u_n}H=\partial_{\bar u_n}K+u_n\partial_mK`$ at $`m=𝐦(u)`$ and gauge covariance; correct. *Last paragraph:* the flow of $`F(u;m)`$ with (2.2) in the space of the points $`(u,m,\theta_*)`$ is canonical. It does not change $`m`$, because $`\theta_*`$ does not occur in $`F`$, nor $`𝐦(u)`$, by the first condition in (2.2), and $`\dot\theta_*=\partial_mF`$. The return to the original equation is made in 9.3. I recomputed it: with (9.2), $`𝖺_1(\theta+\varphi𝟏)=𝖺_1(\theta)`$ and $`\theta_*(0)=0`$ the solution of the Galerkin system is $`𝒦(\theta+t\widehat\omega)`$, $`\widehat\omega=\omega+\omega_*𝟏`$. Also $`\det D\Theta=1`$ in 10.1 is correct.

**(b) Brackets and trees.** The factor $`r_1r_2`$, the sign and Sym in (3.1) are right. When a vertex of $`F`$ is attached, the letter of the new edge is determined by the other letters of this vertex. Two or more edges at a vertex do no harm: every edge divides the tree into two parts, and (2.2), summed over one part, determines the letter of the edge by the leaves of this part. So for given leaves there is never an inner sum. For $`n!`$ against the number of trees: every bracket costs at most $`3n/\delta`$, and $`n^n\le e^nn!`$. The three losses $`\delta`$ (for $`f'`$, for the $`n`$ brackets, for the polynomial factor) are right.

**(c) (3.2).** Correct: a branch has at most $`R`$ leaves, and their momenta add up to the momentum of the letter. The injectivity is used only for the letters of one vertex at a time, nowhere for letters of different vertices.

**(d) Lemma 3.2.** I recomputed all sign cases.

- $`(+,+,+)`$: $`D'\ge w_1^2`$.
- $`(+,-,+)`$: $`D'=-2(n_1+s)(n_3+s)+s^2`$. $`(+,+,-)`$: the same with $`n_2`$ in place of $`n_3`$.
- $`(+,-,-)`$: $`D'=2(n_2-s)(n_3-s)-s^2`$.

The factors do not vanish, because there is no conjugate pair. $`2|s|+s^2`$ and $`3|s|+s^2`$ are at most $`w_1/4`$, because $`w_1\ge(8r)^2\ge1024`$. The remark ($`D=0`$, $`k\ne0`$ imply $`|k|\ge6`$ and $`w_4>w_1^{1/2}/(8|\lambda|)`$) follows.

**(e) Lemmas 3.3, 3.4.** The case distinction is complete and correct, also if the root is neither good nor bad, if $`i=-j`$, if inner letters have the modes $`i`$ or $`j`$, and for multiplicities larger than one. In situation (E) every vertex which contains the mode $`i`$ contains it exactly twice, once with each sign. The claim inside the proof of (b) compares only letters of one vertex. Details are in Parts 4 and 5.

**(f) Proposition 3.5.** The number of steps of a sweep grows with $`N`$, but every sum over the shells converges: $`\sum_j\delta_j^{-C}N_j^{-1}`$ in (1) and $`\sum_l(2N_l)^{1/2}\delta_l^{-C}N_l^{-1}`$ in (2). In (3) and (4) the sum over $`l`$ is taken for fixed $`\lambda`$, before the supremum, and it is geometric; so there is no factor $`\log N`$. (3.5) is right: the sets $`𝒮_j`$ are disjoint, a monomial of $`𝒮_j`$ is removed in step $`j`$, and only the $`\Delta_l`$ with $`l\ge j`$ put it back. The terms with $`n\ge2`$ have a factor $`N_l^{-n}`$, against a weight of at most $`2N_l`$ in (3) and $`8N_lV_1(\lambda_v)`$ in (4). Order of the choices: $`p=4q`$, $`C_2`$, $`N_0(p)`$, $`C(p)`$ and $`c(p)`$, $`\varepsilon_1(p)`$, then $`\rho_0(f)`$, $`C_0(f)`$, then $`c'(p,M')`$, $`C'(p,M')`$, then $`A`$. No constant is used before it is chosen, and $`\varepsilon_1`$ depends only on $`p`$.

**(g) Reality, (3.7), degree 4.** $`D(\bar\lambda)=-D(\lambda)`$ and $`𝒮=\bar{𝒮}`$, so $`F`$ is real for real $`m`$. (3.7) follows with $`\rho=\rho_0(f)`$, $`C(f)\rho_0^2\le\varepsilon_1(4q)`$. After Step 0 only $`-\frac12\beta\sum|u_n|^4`$ is left in degree 4. The sweeps remove only terms of degree $`\ge6`$ and produce only terms of degree $`\ge8`$.

**(h) Lemma 3.6.** The domains, the order of the flows and of the inverse flows, and the gain $`\langle n\rangle^{-1}`$ are correct, in (A) and in all three subcases of (B). The estimate for $`\theta_*`$ follows from Cauchy's estimate in $`m`$ and $`\sum_F\sup|F|\le C'\varpi^4\rho^{-2}`$.

**(i) Section 3.7.** I recomputed (a′) and (b′), all sign cases; correct. I searched all later sections for the dispersion. It occurs

- in 5.5, 6.1, 6.3(c), 8.1, only through "$`D(k)`$ is an integer" and "$`D(k)=0`$, $`k\ne0`$ imply $`|k|\ge6`$";
- as the main part $`j^2`$ of the frequencies ((1.5), Lemma 5.4, (6.6), (9.1));
- in the equation for one Fourier coefficient in 10.3.

So the claim of 3.7 is right.

## Part 4. What I recomputed (main points)

- *2.1, (3.4).* $`u=I^{1/2}e^{-\mathrm i\theta}`$ gives $`\dot\theta=\partial_IF`$, $`\dot I=-\partial_\theta F`$. $`\{𝒩,\sum_{𝒮}\frac{P_\lambda}{\mathrm iD}X^\lambda\}=-P_{𝒮}`$. $`\Delta=\sum_{n\ge1}\frac1{n!}\mathrm{ad}_F^nP-\sum_{n\ge1}\frac1{(n+1)!}\mathrm{ad}_F^nP_{𝒮}`$.
- *Lemma 3.1.* $`re^{-(\delta/n)(r-2)}\le\frac n{e\delta}+2\le\frac{3n}\delta`$, $`r+2n\le3nr`$; the radii are $`\rho,e^{-\delta}\rho,e^{-2\delta}\rho,e^{-3\delta}\rho`$.
- *Lemma 3.3.* As $`k(\lambda)=\sum_vk(\lambda_v)`$, some vertex has $`w_1(k(\lambda_v))\ge w_1(k(\lambda))`$. Four different leaves give $`w_4(\lambda)\ge w_4(\lambda_v)/R`$.
- *Lemma 3.4, preparation.* Two components with one leaf of mode $`i`$ each would both contain a vertex with $`k_i\ne0`$. A component with $`t`$ vertices has $`2(t-1)`$ edge letters of mode $`i`$ and needs at least $`2t`$ letters of mode $`i`$. So only the component with both leaves exists, with exactly two such letters per vertex.
- *Lemma 3.4(a).* A bad vertex would give four leaves $`\ge\langle i\rangle/(2R)>v_1`$, but there are only two.
- *Lemma 3.4(b).* If $`\langle j\rangle\le4R^2v_2`$, then $`V_2\le4R^2V_1`$, and (a) applies. Claim: at the first change $`𝔠_s\ne𝔠`$ the vertex $`v_s`$ contains $`\bar{𝔠}`$, not $`𝔠`$, and at most two large letters. Case 1: the four letters of a bad vertex are mapped onto the four large leaves, and at least three of them have branches without the root (or are leaves). Either one of these differs from its leaf (claim), or two of them are conjugate, which is impossible in a bad vertex. Case 2: with 0 or 1 large letters besides the pair $`i`$, $`V_1(\lambda_v)\ge V_2(\lambda)/R^2`$. With 2 of them $`|\langle𝔠\rangle-\langle j\rangle|\le Rv_2`$. Conjugate letters give $`V_2(\lambda_v)\ge\langle i\rangle/(Rv_2)`$. Other letters give the third alternative, with $`v'=v`$, or with $`v'`$ from the claim if $`v`$ is the root.
- *Proposition 3.5.* Step 0: $`V_l\le8R^4`$, or $`\le16|D|`$, or $`\le32|D|`$. (1): $`|F_j|\le4a/N_j`$, $`3\sum\delta_j=\pi^2/40<\frac12`$. (3): the sum of $`\langle i_1\rangle/N_l`$ over $`2N_l>\langle i_1\rangle`$ is $`<4`$. (4): the sum of $`\langle i_2\rangle/N_l`$ over $`4N_l>\langle i_2\rangle`$ is $`<8`$. Every sweep multiplies the radius by $`e^{-5/2}`$, so $`c=e^{-1-5p/2}`$.
- *Lemma 3.6.* (A): a letter with $`\langle𝔠\rangle\ge\langle n\rangle/r`$ is determined by the others, and $`F_j`$ has the factor $`N_j^{-1}`$ with $`2N_j>\langle n\rangle`$. (B): $`V_1^{-1}\le\langle n\rangle^{-1}\sum\langle𝔠\rangle`$ if $`n=i_1`$; two more letters $`\ge\langle n\rangle`$ if $`n`$ is another simple pair; one more letter of mode $`n`$ otherwise. The displacement is at most $`\frac12\varpi\langle n\rangle^{-M'/2}`$.

## Part 5. Second derivation of Lemma 3.4(b)

This proof follows the paths between the leaves, instead of the components of the mode $`i`$ (situation (E)). From the text I use only the claim inside the proof of (b), and part (a) for the reduction in the next paragraph.

*Setting.* Let $`R=R(T)`$, $`i=i_1(\lambda)`$, $`j=i_2(\lambda)`$, $`v_2=v_2(\lambda)`$, $`L=Rv_2`$. As in the text we may assume that $`j`$ exists, $`\langle i\rangle>8R^4v_2`$ and $`\langle j\rangle>4R^2v_2=4RL`$. The large leaves are $`x_\pm=(i,\pm)`$, $`y_\pm=(j,\pm)`$; all other leaves are $`\le v_2`$. For a letter $`𝔠`$ of a vertex let $`B(𝔠)`$ be the set of the large leaves in its branch (if $`𝔠`$ is a leaf: $`\{𝔠\}`$ or $`\emptyset`$). At every vertex the sets $`B(𝔠)`$ form a partition of $`\{x_+,x_-,y_+,y_-\}`$. The signed mode of $`𝔠`$ ($`n`$ for $`(n,+)`$, $`-n`$ for $`(n,-)`$) is the sum of the signed modes of the leaves in its branch. Hence:

1. If $`B(𝔠)`$ is $`\emptyset`$, $`\{x_+,x_-\}`$, $`\{y_+,y_-\}`$ or everything, then $`\langle𝔠\rangle\le L`$. We call $`𝔠`$ small.
2. If $`B(𝔠)=\{x_+\}`$ or $`\{x_+,y_+,y_-\}`$, the signed mode of $`𝔠`$ is $`i+s`$ with $`|s|\le L`$; similarly for $`x_-,y_+,y_-`$.
3. If $`B(𝔠)`$ contains exactly one of $`x_\pm`$ and exactly one of $`y_\pm`$, the signed mode is $`\pm i\pm j+s`$, $`|s|\le L`$. So the mode is not $`\pm i`$, because $`L<\langle j\rangle\le\langle i\rangle`$.
4. (Claim of the text.) If $`\langle𝔠\rangle>2L`$, $`B(𝔠)=\{z\}`$ and $`𝔠\ne z`$, then the branch of $`𝔠`$ contains a vertex $`v'`$ with $`w_1(k(\lambda_{v'}))\ge\langle𝔠\rangle`$, which is good if it is not the root.
5. A vertex with $`w_1>2L`$ and at most three letters $`>L`$ is not bad; so it is good if it is not the root.

Let $`\pi_i`$ be the path in $`T`$ between the vertices of $`x_+`$ and $`x_-`$, and $`\pi_j`$ the path between the vertices of $`y_+`$ and $`y_-`$. A vertex lies on $`\pi_i`$ if and only if $`x_+`$ and $`x_-`$ lie in different sets $`B(𝔠)`$ at this vertex.

**Case I: a vertex $`v`$ lies on $`\pi_i`$, but not on $`\pi_j`$.** Exactly two letters $`𝔠_+,𝔠_-`$ of $`\lambda_v`$ are not small, with the signed modes $`\pm i+s`$, $`|s|\le L`$.

- If $`𝔠_-=\bar{𝔠}_+`$, their mode is a simple pair of $`\lambda_v`$, and $`V_2(\lambda_v)\ge V_1(\lambda_v)\ge(\langle i\rangle-L)/L\ge V_2(\lambda)/(2R)`$. First alternative.
- If $`𝔠_-\ne\bar{𝔠}_+`$, the mode of $`𝔠_+`$ belongs to $`\mathrm{supp}\,k(\lambda_v)`$, so $`w_1(k(\lambda_v))\ge\langle i\rangle-L\ge\frac12\langle i\rangle`$. If $`v`$ is not the root, it is good by 5. Second alternative.

There remain two cases: (A) $`\pi_i\subset\pi_j`$; (B) the root is the only vertex of $`\pi_i`$ outside $`\pi_j`$, and there $`𝔠_-\ne\bar{𝔠}_+`$.

**Case A1: $`\pi_i\subset\pi_j`$, and $`x_+,x_-`$ belong to the same vertex $`x`$.** $`\lambda_x`$ consists of $`x_+`$, $`x_-`$, two letters $`𝔠,𝔠'`$ with $`B(𝔠)=\{y_+\}`$, $`B(𝔠')=\{y_-\}`$, and small letters. $`\langle𝔠\rangle`$ and $`\langle𝔠'\rangle`$ differ from $`\langle j\rangle`$ by at most $`L`$.

- $`𝔠'=\bar{𝔠}`$, and their mode is not $`i`$: there are two simple pairs, and all other letters are $`\le L`$; so $`V_2(\lambda_x)\ge\langle i\rangle/L=V_2(\lambda)/R`$. First alternative.
- $`𝔠'=\bar{𝔠}`$, and their mode is $`i`$: both differ from their leaves, and one of the two branches does not contain the root. By 4 there is a good vertex with $`w_1\ge\langle i\rangle`$. Second alternative.
- $`𝔠'\ne\bar{𝔠}`$: all letters except $`x_\pm`$ are $`\le2\langle j\rangle`$, so $`\langle i\rangle\le2\langle j\rangle V_1(\lambda_x)`$. The mode of $`𝔠`$ belongs to $`\mathrm{supp}\,k(\lambda_x)`$, and $`\langle𝔠\rangle\ge\frac12\langle j\rangle`$. If $`x`$ is not the root, $`x`$ is good, because a bad vertex contains no conjugate pair, and we take $`v'=x`$. If $`x`$ is the root, $`𝔠`$ or $`𝔠'`$ differs from its leaf, and 4 gives $`v'`$. Third alternative.

**Case A2: $`\pi_i\subset\pi_j`$, $`x_+`$ belongs to $`x`$, and $`x_-`$ belongs to $`y\ne x`$.** $`\pi_j`$ passes through $`x`$ and $`y`$. So $`\lambda_x`$ consists of $`x_+`$, the letter $`𝔢`$ in the direction of $`y`$ with $`B(𝔢)=\{x_-,\text{one of }y_\pm\}`$, a letter $`𝔠`$ with $`B(𝔠)=\{\text{the other one of }y_\pm\}`$, and small letters. The same is true at $`y`$, with exchanged roles. Let $`x`$ not be the root.

- If $`k_i(\lambda_x)\ne0`$, then $`x`$ is good by 5, and $`w_1\ge\langle i\rangle`$.
- If $`k_i(\lambda_x)=0`$, then $`(i,-)`$ is a letter of $`\lambda_x`$. It is not small, and it is not $`𝔢`$ by 3. So it is $`𝔠`$, and it differs from its leaf, because $`i\ne j`$. If the branch of $`𝔠`$ does not contain the root, 4 gives a good vertex with $`w_1\ge\langle i\rangle`$.

If the branch of $`𝔠`$ contains the root, or if $`x`$ is the root, we argue at $`y`$ instead of $`x`$. Then $`y`$ is not the root, and the root lies in the direction of $`x`$, so not in the branch of the letter of $`\lambda_y`$ which corresponds to $`𝔠`$. In all cases the second alternative holds.

**Case B.** $`\pi_i\cap\pi_j`$ is connected. It is not empty: if $`x_+`$ and $`x_-`$ both belonged to the root, then $`𝔠_-=\bar{𝔠}_+`$. So the root is an end point of $`\pi_i`$ and carries, say, $`x_+=𝔠_+`$. Let $`x_1`$ be the next vertex of $`\pi_i`$, and $`𝔢=\bar{𝔠}_-`$ its letter on the edge to the root. $`\pi_j`$ does not contain the root, so $`B(𝔢)=\{x_+\}`$; and $`𝔢\ne x_+`$, because $`𝔠_-\ne\bar{𝔠}_+`$. Let $`y`$ be the other end point of $`\pi_i`$.

- $`y\ne x_1`$: we argue at $`y`$ as in A2; the root lies in the direction of $`x_1`$. Second alternative.
- $`y=x_1`$: $`\lambda_y`$ consists of $`x_-`$, $`𝔢`$, two letters $`𝔠_1,𝔠_2`$ with $`B(𝔠_1)=\{y_+\}`$, $`B(𝔠_2)=\{y_-\}`$, whose branches do not contain the root, and small letters. If $`k_i(\lambda_y)=0`$, then $`(i,+)`$ is $`𝔠_1`$ or $`𝔠_2`$ (it is not $`𝔢`$); it differs from its leaf, and 4 applies. If $`k_i(\lambda_y)\ne0`$ and $`y`$ is good, we are done. If $`y`$ is bad, then $`\lambda_y=\{x_-,𝔢,𝔠_1,𝔠_2\}`$, and all letters are $`\ge\frac12\langle i\rangle`$. $`𝔠_1=y_+`$, $`𝔠_2=y_-`$ is impossible, because a bad vertex contains no conjugate pair. So 4 gives a good vertex with $`w_1\ge\frac12\langle i\rangle`$. Second alternative. ∎

*Consequence:* the third alternative is needed only if both leaves $`(i,\pm)`$ belong to the same vertex, and this vertex lies on the path between $`(j,+)`$ and $`(j,-)`$. The enumeration in Part 7 agrees with this.

## Part 6. Second derivation of (3) and (4) in the proof of Proposition 3.5

*Terms with $`n=1`$.* A tree $`T`$ consists of the root $`\mu`$ and one vertex $`\nu`$ of $`F_l`$, and it contributes to $`\Delta_l`$ only if $`\nu\in𝒮_l`$. The sets $`𝒮_l`$ are disjoint, so $`T`$ occurs in only one step $`l`$. Let $`\gamma(T)`$ be its combinatorial factor, $`g(r)=\sup_l\sup_{|\lambda|=r}|\widetilde P^{(l)}(\lambda)|`$, and $`g_1(r)`$ the same with the additional weight $`V_1`$. We have $`|\widetilde F_l(\nu)|\le\frac2{N_l}|\widetilde P^{(l)}(\nu)|`$.

- Second alternative, $`V=V_1`$ or $`V_2`$: $`V(\lambda)\le\langle i_1\rangle\le2w_1(k(\nu))<4N_l`$. So $`V(\lambda)\cdot|\text{contribution}|\le8\gamma(T)g(|\mu|)g(|\nu|)`$.
- Third alternative: $`V_2(\lambda)\le2\langle i_2\rangle V_1(\lambda_v)\le4w_1(k(\nu))V_1(\lambda_v)<8N_lV_1(\lambda_v)`$. So $`V_2(\lambda)\cdot|\text{contribution}|\le16\gamma(T)g_1(|\mu|)g_1(|\nu|)`$, where $`g_1`$ is controlled by (3).

Every tree is counted once. So the sum over $`l`$ and over the trees is at most $`16\sum_{r_1+r_2=r+2}r_1r_2g_1(r_1)g_1(r_2)`$. No sum over the shells is needed, and a factor $`\log N`$ cannot appear.

*Terms with $`n\ge2`$.* The $`n`$ vertices of $`F_l`$ give $`N_l^{-n}`$, against one factor $`\le8N_l`$. What remains is $`\delta_l^{-C}N_l^{1-n}`$, which is summable over $`l`$. *First alternative:* Lemma 3.1 with the factor $`N_l^{-1}`$, also summable. Together $`A_j\le a+Ca^2+\sum_{l<j}C\delta_l^{-C}N_l^{-1}A_l^2`$, as in the text.

## Part 7. Numerical tests (no proof)

Modes and divisors are exact integers, coefficients exact rational numbers (C++, Python `Fraction`). Floating point numbers occur only in the comparison of the weights $`V_l`$, $`W`$, in the numerical flow used for (3.4), and in `gain36.cpp`. The programs are in `checks/nls-circle-audit-1`.

- **Lemma 2.1** (`test_lemma21.py`): $`P(u)=P_{\rm red}(u;𝐦(u))`$ as an identity of polynomials for $`p=1`$ ($`N=1,2,3,4,6`$), $`p=2`$ ($`N\le4`$), $`p=3`$ ($`N\le3`$), $`p=4`$ ($`N\le2`$). No simple pairs, no degree 2, degree 4 with index 0 as claimed, no growth of the coefficients with $`N`$.
- **Lemma 3.2** (`lemma32.cpp`): (a) for all 23,502,180 quadruples with modes up to 260, (b) for $`2.26\cdot10^8`$ configurations with $`r=4,6,8`$: no violation. The smallest $`|D|/w_1`$ in (b) is 1.991 (claimed: $`\frac12`$). (a′) for $`𝖾=2,3,4`$ and (b′) for $`𝖾=2,3`$: no violation.
- **Random trees** (`trees.cpp`): $`4\cdot10^8`$ trees with 2 to 9 vertices; $`2\cdot10^8`$ satisfy the hypotheses, $`1.1\cdot10^8`$ of them have $`V_2>8R^4`$. No violation of Lemmas 3.3 and 3.4.
- **All small trees** (`trees_all.cpp`, `trees_all2.cpp`): all trees with 2 to 5 vertices of degree 4 (up to 4 vertices also with a root of degree 6), all distributions of the leaves $`(i,\pm)`$, $`(j,\pm)`$ and of the small letters, $`i=10^{12}`$, eight choices of $`j`$ (among them $`-i`$, $`i-1`$, $`i/2`$, $`10^6`$). These are 7,222,911,136 configurations; 408,617,140 satisfy the hypotheses. No violation of Lemmas 3.3 and 3.4, even with 64 in place of $`2R^2`$ and $`8R^4`$ in Lemma 3.4. Each of the three alternatives in (b) is the only true one for some trees. In the 150,400 cases in which only the third one is true the leaves $`(i,\pm)`$ belong to the same vertex.
- **(3.1), (3.4)** (`nf.py`): (3.1) agrees exactly with the definition of the bracket on 109 monomials. (3.4) agrees with a numerical flow up to $`O(\epsilon^{12})`$, as it must. $`F`$ is real.
- **Step 0 and one true sweep** (`sweep.py`, `deg6.py`, `check_sweep.py`, `sweep_lit.py`): exact coefficients for $`f(y)=y`$, $`m=0`$, modes up to $`10^9`$, the true sets $`𝒮_j`$ with $`N_0=1`$; 20,000, 20,000 and 4,000 random monomials of degree 6, 8, 10.
  - (3.5): the recursion $`P^{(j+1)}=P^{(j)}-P^{(j)}_{𝒮_j}+\Delta_j`$, carried out step by step, gives exactly the coefficients of (3.5) for 2,096 monomials of degree 8 and 10. 393 of them lie in some $`𝒮_j`$, and 148 of these have a nonzero coefficient again at the end of the sweep.
  - $`V_2|\widetilde P|`$ stays bounded for $`V_2`$ up to $`10^9`$: at most 0.006, 0.0007, 0.00002 in degree 6, 8, 10, before and after the sweep. In degree 10 its maximum is about $`10^{-6}`$ in every decade of $`V_2`$ from 10 on before the sweep. So the decay $`V_2^{-1}`$ seems to be the true order for $`P^0`$ (an observation, not proved).
  - $`W^2|\widetilde P|`$ is up to 1100 before the sweep and at most 0.006 after it.
- **Lemma 3.6** (`gain36.cpp`): for $`F_{(1)}`$ and $`M'=8`$ the gain $`\langle n\rangle^{-1}`$ is uniform for $`N=25,\dots,800`$.

## Part 8. Changes from v0 to v1

- Item 4 (1.2, comment 2) follows from (1.4) if $`5A^{1/2}\le\frac13`$. Correct.
- Item 5 (3.7): the addition "and the remark after its proof" is needed and correct.
- Item 6 (3.7): $`|k|\ge6`$, the constants $`2/c_{𝖾}`$, $`4/c_{𝖾}`$, $`1/(c_{𝖾}\langle n\rangle)`$, and the sentence on Duhamel's formula are correct. The new wording "the notion of a bad vertex is not needed" is also better, since a vertex can be good and bad.
- Item 7 (a′): $`|x^2-y^2|=4|a-c||a-d|\ge4`$, so $`|D|\ge2^{1-2𝖾}\cdot4\cdot w_1^{2𝖾-2}`$. Correct with $`c_{𝖾}=\min(\frac18,2^{3-2𝖾})`$.
- Item 8 (b′): $`|s|\le\frac18w_1^{1/2}\le w_1/256`$ and $`1+|s|\le\frac5{32}w_1^{1/2}\le\frac14w_1^{1/2}`$. Correct.
- Items 1 to 3 and 9 to 18 are outside my part. I checked items 12, 13 and 16: correct. I read the others and saw nothing wrong.

## Part 9. Outside my part

I read (5.9), (5.10), Lemmas 5.4 and 5.5, 6.1, 9.2, 9.3, Lemma 10.1 and 13.2, because they use Sections 2 and 3. The uses of (3.7), Lemma 2.2 and Lemma 3.6 (with $`M'=M`$, $`M/2`$, $`M-0.1`$) are correct there. I found no error outside my part, but I did not audit these sections.

## Part 10. Limits

I did not check Section 4, Sections 6.2 to 8, 10.2 to 12, and the parts of Section 13 not named above. I made no literature search; Sections 2 and 3 quote no external theorem. The numerical tests are finite and prove nothing.
