*Written by an independent AI agent (Grok Bot using Grok Build) about the version of the paper with the sha256 given below. The corrections of Findings 1 to 9 and the second item of Finding 10 are made in the present version of `papers/p308-anderson-strip-lyapunov-exponents.tex`. The programs of Section 8 are in the folder `paper-audit-checks`. No human has checked the proof or this report.*

# Audit of the paper "Polynomial lower bounds for the smallest Lyapunov exponent of the Anderson model on a periodic strip"

**Object.** `p308-anderson-strip-lyapunov-exponents.tex`, sha256 `64bccb8e248921543649f55a04badeb19548558a61a5952cbdf4f6012a09b8db` (checked), and the `.pdf` with 29 pages, sha256 `26fc3993fbb44166e6122315753798687b0d0aae1050d11a2d8ac6acc7fb0a78` (all pages viewed; it agrees with the `.tex`).

**Date.** 30 December 2026.

**Author of this report.** An AI system. No human has checked it.

**Method.** I read the source line by line six times and derived every lemma, proposition and theorem again. I read the two earlier reports and the note only after I had my own opinion on each section. Numbers of theorems, lemmas, equations and pages are those of the PDF. "l." means a line of the `.tex`.

## 1. Verdict

| Statement | Verdict |
|---|---|
| Theorem 1 (density bounded below near the energy, exponent \(3+180/\beta\)) | **VALID** |
| Theorem 2 (density at least \(c_0/(1+v^2)\), exponent \(1+90/\beta\)) | **VALID** |
| Theorem 3 (planar criterion in one box gives bounds uniform in \(W\)) | **VALID** |
| Theorem 4 (large disorder, large energy, outer edges) | **VALID** |
| Theorem 5 (laws with a Cauchy component, every finite cross-section) | **VALID** |
| The paper as a whole | **VALID WITH MINOR FIXES** |

I found no gap and no false step in the proofs. All fixes concern credits, wording and references. Findings 1 and 2 should be fixed before publication. The others are small or optional.

The critical step is Lemma 21. The proof in the paper is correct. Section 3 gives a second proof by a different route, with the better rate \(C\lambda^{-1/2}\) in place of \(C\lambda^{-1/7}\). This confirms the lemma and changes no exponent in the paper.

## 2. Findings

No finding affects a proof. The replacement texts use the macros and labels of the source. I inserted those of Findings 1–5 and 7 into a copy of the `.tex`. It compiles without errors and without undefined references.

### Finding 1. Credits for two ideas of Section 6 and for the cut-off function. Should be fixed.

*Place.* Section 1.3, p. 4, l. 197 and l. 199.

*Problem.* Among the points that are "new, as far as we know" the paper lists "the closing of the blocks in random order, where each block costs only a small part of its share of the energy". Both ideas in this sentence have counterparts in [OAI26], and the paper does not say so.

- *Random removal.* The proof of [OAI26, Theorem 7.3] (statement p. 42, proof pp. 44–45) keeps the ports independently with a parameter \(\theta\) that goes from 1 to 0. The derivative in \(\theta\) is "a sum of single-root kept-versus-removed differences"; "Equivalently, for θ > 0, sum over the roots currently retained and divide by θ." One closing costs at most \(2|\mu_a|\mathcal M_a\), and the sum of the shares is at most twice the energy, (7.10). Section 6.6 of the paper is the discrete version of this: a uniformly chosen block, the factor \(1/k\), and the same bound for the sum of the shares.
- *Error small relative to the share, for every environment.* This is the purpose of [OAI26, Proposition 6.1] (p. 30): (6.5) bounds the mean of the closing coefficient times the transmission by \(e^{-cL}\) times the mean transmission, "uniformly in the fixed exterior data". The introduction (p. 3) says: "It also gives a transmission lower bound strong enough to make the closing error small relative to the transmission itself."
- *Cut-off function.* The costs are in the statement of [OAI26, Proposition 8.2] (p. 49), not only in its proof. The proof also contains the bound for the resolvent on the good regions and a multiplier built from the cost distance whose commutator is "supported on good coordinates" (p. 50). These are the counterparts of Lemma 18 and of (4.3). The counterpart of Lemma 17 is [OAI26, Proposition 8.3], with a different proof. The removal of the last ports in Proposition 14 has a counterpart for two ports in [OAI26, Section 10.6].

What is new in the paper, as far as I can see: the energy \(O(W/N)\) of a cut-off function on the strip, Proposition 14 in this form, the blocks of four ports with Lemma 21, and an elementary closing argument without a hierarchy of scales.

*Corrected text.* In l. 197 replace the clause that begins with ", and the cost of a path" by a full stop and

```latex
The cost of a path, which is $1$ for each bond inside good regions, the bound for the resolvent on the good regions and a cut-off function that is built from the cost are in \cite[Proposition~8.2]{OAI26} and its proof. A lower bound for the cost of crossings is \cite[Proposition~8.3]{OAI26}. Two ideas of Section~\ref{sec:main} also have counterparts there: for a truncated law the closing error has to be small compared with the share of the port, for every environment \cite[Proposition~6.1]{OAI26}, and such relative errors can be summed if the ports are removed in a random way \cite[Theorem~7.3 and its proof]{OAI26}.
```

Replace l. 199 by

```latex
The following points are new, as far as we know: the use of this energy on the strip, where a cut-off function on the length scale $N$ has energy $O(W/N)$; Proposition~\ref{prop:absorb}, which turns such a bound into the criterion of Proposition~\ref{prop:criterion} (for two ports a similar step is in \cite[Section~10.6]{OAI26}); the blocks of four ports with the two-variable lemma (Lemma~\ref{lem:twovar}), an elementary substitute for the resonant cells of \cite[Sections~4--6]{OAI26} for densities that are bounded below on a long interval; and the elementary form of the random closing in Section~\ref{subsec:order}, which needs no hierarchy of scales and costs a factor of at most $2n^{1/2}$ for $n$ blocks.
```

### Finding 2. "The expected order is \(W^{-1}\)". Should be fixed.

*Place.* Section 1.1, p. 2, l. 107, and the heading "The true order \(W^{-1}\)" in Section 10, p. 28, l. 1132.

*Problem.* [BGV17] speaks of the lower bound. Its abstract says that the exponent "is conjectured to have a lower bound proportional to" \(W^{-1}\), and p. 3 has "the conjectured estimate" \(\gamma_W\gtrsim W^{-1}\). The sentence "it is expected that it should be of the order of" \(W^{-1}\) on p. 3 also refers to the lower bound. As a statement about the size of \(\gamma_W\) the sentence in the paper does not fit its own Section 8: if the planar model is localized at \(E\) in the sense of fractional moments, then \(\gamma_W(E)\) is bounded below uniformly in \(W\).

*Corrected text.* In l. 107:

```latex
It is conjectured that $\gamma_W(E)\ge cW^{-1}$, see the abstract and the introduction of \cite{BGV17}. If the fractional moments of the planar Green function decay exponentially at the energy $E$ on arbitrarily large tori, then $\gamma_W(E)$ does not even tend to $0$, see Theorem~\ref{thm:reduction}.
```

In l. 1132, instead of the heading and the first sentence ("Our exponents are not optimal" is plausible, but it is not proved):

```latex
\item \emph{The conjectured bound $cW^{-1}$.} We made no attempt to optimize our exponents.
```

### Finding 3. What \(C_*\) depends on. Small.

*Place.* Section 1.2, p. 2, l. 144: \(C_*\) "depends only on \(\|\rho\|_\infty\), \(\beta\), \(M_\beta\) and \(s\)".

*Problem.* \(C_*=D_s^2C_s\), and \(D_s\) is defined as the best constant for \(\rho\). So \(C_*\) depends on \(\rho\). Only its upper bound depends on the four numbers. All proofs use it correctly.

*Corrected text.*

```latex
where $C_*$ is the constant in \eqref{eq:Cstar}; it depends only on $\rho$ and $s$, and it is bounded by a number that depends only on $\rinf$, $\beta$, $M_\beta$ and $s$.
```

### Finding 4. The hypothesis in [BGV17] is missing. Small.

*Place.* Section 1.3, p. 3, l. 190.

*Problem.* [BGV17, Theorem 1.1] assumes \(\mathrm{Var}(\log|\det(H_N-E)|)\ge\beta_0NW\). The authors write that "we can only establish it for potentials with 'considerable tails'" (Theorem 1.2).

*Corrected text.*

```latex
In \cite{BGV17} they bound the sum $\gamma_1+\dots+\gamma_W$ from below by $c_\eps W^{-\eps}$ for every $\eps>0$, under a lower bound for the variance of $\log|\det(H_N-E)|$, which they prove for densities with considerable tails.
```

### Finding 5. The source behind two steps of Barez. Small.

*Place.* Section 1.3, p. 4, l. 201, "The planar criterion".

*Problem.* Barez writes (p. 2) that an anonymous preprint of 20 October 2026 "cuts a torus to obtain a strict box test, covers the energy interval", and "We use the October argument in Sections 5–6". So the credit for these steps belongs to that preprint too.

*Corrected text.* Add after the sentence on Barez:

```latex
By his own account the passage from tori to a box and the covering of the energy interval are taken from the anonymous preprint \emph{From fixed-energy decay to dynamical localization: A conditional weak-disorder argument for the square-lattice Anderson model}, 20~October 2026.
```

### Finding 6. The exponent \(s\) is not fixed in Proposition 11. Small.

*Place.* Proposition 11, pp. 8–9, l. 372–398. The proof uses \(\Theta_N\), (2.14) and "an exponent \(s'\in(s,1)\)", but neither the statement nor the proof says what \(s\) is.

*Corrected text.* Begin the proof with "In the proof let \(s=\beta/9\)."

### Finding 7. The formal proof that belongs to (B2). Small.

*Place.* Table in Section 8, p. 26, l. 1099: "it is not a proof of Proposition 6".

*Problem.* One can see from the public files only that the exported theorems are the localization theorems. A formal proof of a localization theorem may contain a proof of such a proposition inside.

*Corrected text.* "Its exported statements are the localization theorems, not Proposition 6."

### Finding 8. References. Cosmetic.

- l. 162: "[ASFH01, Theorem 4.3 and Remark 2 after it]". The remarks follow Theorem 4.4. Better: "Theorem 4.3 and Remark 2 after Theorem 4.4 (p. 32)".
- l. 377: "The corollary in the section on the simplicity of the Lyapunov spectrum in [MS22]" is Corollary 3.2 of the arXiv version.
- l. 1162: the journal's title of [GM89] is "Lyapunov indices of a product of random matrices". The title in the paper is the one used in [MS22]. Either is acceptable.

### Finding 9. Three phrases. Cosmetic.

- Section 5, p. 15, l. 657: \((\iota_x)\) and \((Y_x)\) are fixed, and then the matrices are "almost surely invertible". Clearer: "for almost every value of \((Y_x)\) they are invertible almost surely in the \(\xi_x\)" (Fubini).
- Section 7.1, p. 24, l. 1024: "We may assume \(A_0\ge1\)" is not used.
- Title: taken literally, the smallest exponent is \(-\gamma_1(E)\). The abstract and the text say "smallest non-negative". The title could say it too.

### Finding 10. Context that could be added. Optional.

- For random band matrices polynomial bounds are known, by Schenker. Both [Bo13, p. 1] and [BGV15, p. 1] mention this.
- R. Drogin, arXiv:2508.05802v2, p. 7, still lists a localization length polynomial in \(W\) as a conjecture for the strip, with Bourgain's bound as the best one. This supports the sentence "We have found no public proof" in Section 1.3.
- Theorem 5: there may be an earlier and stronger bound for Cauchy potentials that is not public. The sentence "No priority is claimed" in the paper already covers this case.

## 3. A second proof of Lemma 21

### 3.1 Statement and reductions

The situation is that of Lemma 21. So \(|E|\le1\). Every site of \(U\) carries exactly one port, of strength 1, and has the potential 0. The site \(x\in U\) has the neighbours \(x',x''\) in \(U\) and two other neighbours \(y_1,y_2\). These two carry no port and have the potentials \(t_1,t_2\in[-1,1]\). Everything else is arbitrary and fixed outside a null set. The data \(f\) are constant on \(U\) and do not depend on \(t=(t_1,t_2)\).

**Proposition.** There is an absolute constant \(C\) such that for all \(\lambda\ge1\)
\[
\int_{[-1,1]^2}\mathbf 1\{|Z_x|>\lambda\}\,\mathcal M_U\,dt\le C\lambda^{-1/2}\int_{[-1,1]^2}\mathcal M_U\,dt .
\]

Since \(\lambda^{-1/2}\le\lambda^{-1/7}\), this contains Lemma 21.

*Reductions.* All ports have strength 1. So \(\mathcal M_U=4\sum_{j\notin U}(f_j-f_U)^2\sum_{u\in U}|\mathcal G(u,x(j))|^2\), where \(j\) runs through the ports outside \(U\), and the weights do not depend on \(t\). So it is enough to prove the inequality for one port \(j\) outside \(U\) and with \(\mathcal M_U\) replaced by
\[
n(t)=\sum_{u\in U}|r(u)|^2,\qquad r=\mathcal G(\cdot,x(j)).
\]
The site \(x(j)\) is not in \(U\), and it is not \(y_1\) or \(y_2\). For \(\lambda<10^5\) the claim is trivial if \(C\ge317\). Let \(\lambda\ge10^5\) and
\[
\delta=(\lambda-1)^{-1/2}\le1/300 .
\]

*Conventions.* Let \(\mathcal D=A+v-E-i\Upsilon\Upsilon^T\). Let \(\Lambda'\) be one of the four sets \(\Lambda\), \(\Lambda\setminus\{y_1\}\), \(\Lambda\setminus\{y_2\}\), \(\Lambda\setminus\{y_1,y_2\}\), let \(\mathcal D'\) be the restriction of \(\mathcal D\) to \(\Lambda'\), and \(\mathcal G'=\mathcal D'^{-1}\). By Lemma 12(i) and Fubini's theorem these inverses exist for almost all values of the potentials at the sites without a port. We leave out the null set. All these matrices are symmetric.

### 3.2 One inequality on four domains

For every vector \(h\) on \(\Lambda'\) let \(g=\mathcal G'h\). Then
\[
\Bigl|\sum_{k:\,y_k\in\Lambda'}g(y_k)-h(x)\Bigr|\le2\Bigl(\sum_{u\in U}|g(u)|^2\Bigr)^{1/2}\le2\bigl(\mathrm{Im}\langle h,\mathcal G'h\rangle\bigr)^{1/2}.\qquad(\star)
\]
Indeed, the equation \(\mathcal D'g=h\) at the site \(x\) is \(\sum_kg(y_k)+g(x')+g(x'')-(E+i)g(x)=h(x)\). The first inequality is the Cauchy–Schwarz inequality with \(|E+i|^2+1+1\le4\). The second one is Lemma 12(ii), because every \(u\in U\) carries a port of strength 1.

*Notation.*

- On \(\Lambda\): \(q=\mathcal G(x,x)=-1/(Z_x+i)\), \(G_{kl}=\mathcal G(y_k,y_l)\), \(e_k=\mathcal G(y_k,x)\).
- On \(\Lambda\setminus\{y_1\}\): \(q_1=\mathcal G'(x,x)\), \(g_2=\mathcal G'(y_2,y_2)\), \(e_2'=\mathcal G'(y_2,x)\). These are functions of \(t_2\) alone.
- On \(\Lambda\setminus\{y_2\}\): \(q_2\), \(g_1\), \(e_1'\) in the same way. These are functions of \(t_1\) alone.
- On \(\Lambda\setminus\{y_1,y_2\}\): \(q_{12}=\mathcal G'(x,x)\), a constant.

*Consequences of (⋆).*

(1) \(|e_1+e_2-1|\le2|q|^{1/2}\). (Take \(h=\delta_x\) on \(\Lambda\).)

(2) \(|G_{1k}+G_{2k}|\le2|G_{kk}|^{1/2}\) and \(|e_k|^2\le|G_{kk}|\) for \(k=1,2\). (Take \(h=\delta_{y_k}\) on \(\Lambda\).)

(3) \(|r(y_1)+r(y_2)|^2\le4n\). (Take \(h=\delta_{x(j)}\) on \(\Lambda\) and the first inequality in (⋆).)

(4) \(|g_2|\le4\), \(|e_2'|^2\le|g_2|\) and \(|e_2'-1|\le2|q_1|^{1/2}\). (Take \(h=\delta_{y_2}\) and \(h=\delta_x\) on \(\Lambda\setminus\{y_1\}\).) The same holds with the indices exchanged.

(5) \(|q_{12}|\ge\frac14\). (Take \(h=\delta_x\) on \(\Lambda\setminus\{y_1,y_2\}\). The sum in (⋆) is empty, so \(1\le2(\mathrm{Im}\,q_{12})^{1/2}\).)

*Dependence on one variable.*

(6) The variable \(t_1\) enters \(\mathcal D\) only in the diagonal element at \(y_1\). By the Schur complement there are \(z_1\) and \(b\) that do not depend on \(t_1\), with \(\mathrm{Im}\,z_1\ge0\), such that
\[
G_{11}=\frac1{t_1-z_1},\qquad e_1=\frac b{t_1-z_1},\qquad q=q_1+\frac{b^2}{t_1-z_1}=q_1+\frac{e_1^2}{G_{11}},\qquad r(u)=\frac{\text{affine function of }t_1}{t_1-z_1}\quad(u\in U).
\]
On \(\Lambda\setminus\{y_1\}\) the variable \(t_2\) enters in the same way: \(q_1=q_{12}+b'^2/(t_2-z')\) and \(e_2'=b'/(t_2-z')\) with constants \(b',z'\). All this holds with the indices exchanged.

If \(|Z_x|>\lambda\), then \(|q|<1/(\lambda-1)=\delta^2\). So it is enough to bound the integral of \(n\) over the set \(\{|q|<\delta^2\}\). We divide this set into three parts:
\[
\mathcal T_1=\{|q|<\delta^2,\ |q_1|\ge\delta,\ |G_{11}|\ge\tfrac15\},\qquad\mathcal T_2=\{|q|<\delta^2,\ |q_2|\ge\delta,\ |G_{22}|\ge\tfrac15\},\qquad\mathcal X=\{|q|<\delta^2\}\setminus(\mathcal T_1\cup\mathcal T_2).
\]
On \(\mathcal T_1\) the resonance is caused by \(y_1\) alone, on \(\mathcal T_2\) by \(y_2\) alone, and on \(\mathcal X\) by both.

### 3.3 Step A: one neighbour causes the resonance

**Claim.** \(\int_{\mathcal T_k}n\,dt\le80\,\delta\int_{[-1,1]^2}n\,dt\) for \(k=1,2\).

Let \(k=1\). Fix \(t_2\) with \(|q_1|\ge\delta\), and let \(J=\{t_1:(t_1,t_2)\in\mathcal T_1\}\). Suppose that \(J\ne\emptyset\). By (6)
\[
q=q_1\,\frac{t_1-z_0}{t_1-z_1},\qquad z_0=z_1-\frac{b^2}{q_1}.
\]
Let \(D=|z_1-z_0|\). Then \(D>0\), because \(D=0\) means \(q=q_1\). For \(t_1\in J\) we have \(|t_1-z_0|\le\delta|t_1-z_1|\) and \(|t_1-z_1|=1/|G_{11}|\le5\). Hence
\[
0.99\,D\le|t_1-z_1|\le1.01\,D\quad(t_1\in J),\qquad D\le5.1,
\]
and \(J\) lies in an interval of length at most \(2.03\,\delta D\).

Fix a point \(t_*\in J\), and let \(J^*=\{t_1\in[-1,1]:|t_1-t_*|\le D/4\}\). Then \(J\subset J^*\), \(|J^*|\ge\min(D/4,1)\ge D/6\), and \(0.74\,D\le|t_1-z_1|\le1.26\,D\) on \(J^*\). By (6), \(n=p/|t_1-z_1|^2\), where \(p\) is a sum of squares \(|a(t_1)|^2\) of affine functions. For an affine function \(\sup_I|a|^2\le4|I|^{-1}\int_I|a|^2\) on every interval \(I\). So
\[
\int_Jn\,dt_1\le\frac{2.03\,\delta D}{(0.99\,D)^2}\,\sup_{J^*}p\le\frac{2.03\,\delta D}{(0.99\,D)^2}\cdot\frac{24}D\,(1.26\,D)^2\int_{J^*}n\,dt_1\le80\,\delta\int_{-1}^1n\,dt_1 .
\]
Integration over \(t_2\) gives the claim.

### 3.4 Step B: where both neighbours take part

Let \(S_2=\{t_2\in[-1,1]:|q_1(t_2)|<\delta\}\) and \(S_1=\{t_1\in[-1,1]:|q_2(t_1)|<\delta\}\).

**Claim.** \(\mathcal X\subset S_1\times S_2\). At every point of \(\mathcal X\) we have \(\max_k|G_{kk}|\ge1/(9\delta)\). Each \(S_k\) is an interval, or empty, of length at most \(4\delta\).

*The first two claims.* Let \(t\in\mathcal X\). By (1), \(|e_1+e_2|\ge1-2\delta\ge0.99\). So one of the two numbers has absolute value at least \(0.49\), say \(|e_1|\ge0.49\).

- By (2), \(|G_{11}|\ge0.24\ge\frac15\). Since \(t\notin\mathcal T_1\), we get \(|q_1|<\delta\), that is, \(t_2\in S_2\).
- By (6), \(|e_1|^2/|G_{11}|=|q-q_1|\le2\delta\). So \(|G_{11}|\ge0.12/\delta\ge36\), and \(0.12/\delta\ge1/(9\delta)\).
- By (2) with \(k=1\), \(|G_{12}|\ge|G_{11}|-2|G_{11}|^{1/2}\ge\frac12|G_{11}|\ge18\).
- By (2) with \(k=2\), \(|G_{22}|+2|G_{22}|^{1/2}\ge|G_{12}|\ge18\). So \(|G_{22}|\ge8\).
- Since \(t\notin\mathcal T_2\), we get \(|q_2|<\delta\), that is, \(t_1\in S_1\).

*The length of \(S_2\).* By (6), \(q_1=q_{12}(t_2-z'')/(t_2-z')\) with \(z''=z'-b'^2/q_{12}\). So \(|q_1|<\delta\) means \(|t_2-z''|<\kappa|t_2-z'|\) with \(\kappa=\delta/|q_{12}|\le4\delta<1\). This describes an open disc in the complex plane (a disc of Apollonius), or the empty set if \(b'=0\). So \(S_2\) is an interval. By (6), \(dq_1/dt_2=-e_2'^2\). On \(S_2\) we have \(|e_2'-1|\le2\delta^{1/2}\le0.12\) by (4). So \(\mathrm{Re}\,e_2'^2\ge0.74\) there. As \(q_1\) varies by at most \(2\delta\) on \(S_2\), \(|S_2|\le2\delta/0.74\le4\delta\). The same holds for \(S_1\).

### 3.5 Step C: the contribution of the small rectangle

**Claim.** If \(\mathcal X\ne\emptyset\), then \(\int_{S_1\times S_2}n\,dt\le C\delta\int_{[-1,1]^2}n\,dt\).

By Step B there is a point \(t^0\in\mathcal X\) with \(|G_{11}(t^0)|\ge1/(9\delta)\), or we exchange the indices. Let \(B(t)=(G_{kl})^{-1}\). This is the Schur complement of \(\mathcal D\) on \(\{y_1,y_2\}\). So \(B(t)=B(t^0)+\mathrm{diag}(t-t^0)\), and \(B_{12}\) is constant. We eliminate all sites except \(y_1,y_2\). This gives numbers \(a_u,b_{u,1},b_{u,2}\) \((u\in U)\) and a vector \(c\in\mathbb C^2\), which do not depend on \(t\), with

(7) \(r(u)=a_u+b_{u,1}r(y_1)+b_{u,2}r(y_2)\) for \(u\in U\), and \(B(t)\,(r(y_1),r(y_2))^T=c\);

(8) \(-\mathrm{Im}\langle v,B(t)v\rangle\ge\sum_{u\in U}|b_{u,1}v_1+b_{u,2}v_2|^2\) for \(v\in\mathbb C^2\).

For (8) let \(w\) be the vector on \(\Lambda\) with \(w=v\) on \(\{y_1,y_2\}\) and \(\mathcal Dw=0\) at all other sites. Then \(w(u)=b_{u,1}v_1+b_{u,2}v_2\), and \(\langle v,Bv\rangle=\langle w,\mathcal Dw\rangle\) has the imaginary part \(-\|\Upsilon^Tw\|^2\).

*Bounds for \(B\).* We have \(B_{22}=1/g_2\) and \(B_{11}=1/g_1\). So \(|B_{kk}|\ge\frac14\) for all \(t\), by (4). At \(t^0\) we have \(|q_1|,|q_2|<\delta\) by Step B. So \(|e_k'|\ge0.88\) and \(|g_k|\ge\frac12\) by (4), and \(|B_{kk}(t^0)|\le2\). Moreover \(|\det B(t^0)|=|B_{22}/G_{11}|\le18\delta\le0.06\). Hence \(|B_{12}|^2\le4.06\) and \(|B_{12}|\le3\). On all of \([-1,1]^2\) it follows that \(|B_{kk}|\le4\) and \(|\det B|\le25\). By (8), \(\sum_u|b_{u,k}|^2\le-\mathrm{Im}\,B_{kk}\le2\).

*Lower bound for the full integral.* By (7) \(\det B\cdot(r(y_1)+r(y_2))=t_2c_1+t_1c_2+\text{const}\). The functions \(1,t_1,t_2\) are orthogonal on the square. With (3) we get \(\frac43|c|^2\le625\cdot4\int n\), so \(|c|^2\le1875\int n\). In \(\det B\cdot r(u)\) the coefficient of \(t_1t_2\) is \(a_u\), and \(t_1t_2\) is orthogonal to \(1,t_1,t_2\). So \(\frac49|a_u|^2\le625\int|r(u)|^2\). With \(|a|^2=\sum_u|a_u|^2\) we get

(9) \(|a|^2+|c|^2\le C\int_{[-1,1]^2}n\,dt\).

*Upper bound on the rectangle.* Fix \(t_2\in S_2\) and eliminate \(r(y_2)\) from (7). The result is
\[
r(u)=a_u'+\frac{w_uC_1}{t_1-z_1},\qquad a_u'=a_u+\frac{b_{u,2}c_2}{B_{22}},\quad w_u=b_{u,1}-\frac{b_{u,2}B_{12}}{B_{22}},\quad C_1=c_1-\frac{B_{12}c_2}{B_{22}},\quad t_1-z_1=B_{11}-\frac{B_{12}^2}{B_{22}} .
\]
For \(v=(1,-B_{12}/B_{22})\) we have \(Bv=(t_1-z_1,0)\). So (8) gives \(\sum_u|w_u|^2\le\mathrm{Im}\,z_1\). If \(\mathrm{Im}\,z_1>0\), then \(\int_{\mathbb R}|t_1-z_1|^{-2}dt_1=\pi/\mathrm{Im}\,z_1\). If \(\mathrm{Im}\,z_1=0\), all \(w_u\) vanish. The bounds for \(B\) give \(|C_1|\le13|c|\) and \(\sum_u|a_u'|^2\le2|a|^2+64|c|^2\). Together
\[
\int_{S_1}n\,dt_1\le C\bigl(|a|^2+|c|^2\bigr)\qquad(t_2\in S_2).
\]
We integrate over \(S_2\), which has length at most \(4\delta\), and use (9). This proves the claim.

### 3.6 End of the proof

The integral of \(n\) over \(\{|q|<\delta^2\}\) is at most \((160+C)\,\delta\int n\), by the three steps. As \(\delta\le2\lambda^{-1/2}\), the proposition follows. ∎

### 3.7 Remarks

- *Why this is a different route.* The paper eliminates \(\Lambda\setminus\{x,y_1,y_2\}\) and distinguishes cases by the sizes of \(\vartheta_1,\vartheta_2,\varkappa\) and by \(T\le1\) or \(T>1\). The second proof does not use these quantities. It uses the single inequality (⋆) on four domains, and it asks whether one or both outer neighbours cause the resonance. The lower bound for \(\int n\) comes from the equation at \(x\), not from \(\mathsf b_x=\nu_0^{-1}\mathsf k\).
- *Consequence.* Theorem 1 needs only an absolute function \(\omega\) with \(\omega(\lambda)\to0\). So no exponent changes, and the paper can keep its own proof.
- *Constants.* The numerical inequalities in the proof were checked with exact rational arithmetic (`t11_constants.py`).
- *True rate.* The numerical search in Section 8 suggests \(C/\lambda\). This is an observation, not a result.

## 4. Check of the proofs

Points (a) to (i) are those of the task.

### 4.1 Section 2: fractional moments and the criterion

- **Lemma 6.** The event is \(|uv-a^2|<a/t\). The parts \(|v|\ge a\) and \(|u|\ge a\) have probability at most \(2\|\rho\|_\infty/t\) each. The rest has area at most \(4\delta^2\) after scaling, with \(\delta=1/(ta)\). The sum is at most \(\min(1,8\|\rho\|_\infty/t)\). The constant depends on \(\|\rho\|_\infty\) and \(s\) only, not on the energy, the graph or the other potentials. Correct.
- **Lemma 7 and \(D_s\), point (a).** Hölder's inequality with three exponents 3 needs \(9s\le\beta\) and \(3s<1\); both hold. The lower bounds cover \(\ell_2\equiv0\) and constant \(\ell_i\). The admissible constants form an intersection of closed half-lines that is not empty by the lemma. So the smallest one exists, and it is at least 1. For \(\lambda\ne0\) the substitution \(v\mapsto\lambda v+a\) permutes the triples of affine functions, and so \(D_s\) is invariant. The paper uses this for \(\lambda\ge1\) in Theorem 4(a) and for \(\lambda=-1\) at the lower edge. Correct. For the wording see Finding 3.
- **Lemma 8.** A polynomial \(q\not\equiv0\) that is affine in each variable vanishes identically in one variable for at most one value of the other. So Lemma 7 applies for almost every value. Parts (i) and (ii) are correct.
- **Lemma 9.** The signs in (2.4)–(2.6) are right. By Cramer's rule the numerator of \(G_\Omega(u',v)\) does not contain \(V_v\) and \(V_{u'}\). \(G_Q\) and \(G_{Q^c}\) are independent. The case \(v'=a'\) has one variable and gives \(D_sC_s\le C_*\). Correct.
- **Proposition 10, point (b).**
  - *Boundary.* The line \([-2n,3n]\times\{i\}\) passes through \(z\in Q\) and leaves \(Q\). So the boundary in \(\Omega_n\) is not empty, also if \(\mathcal X\) is not connected.
  - *Monotonicity.* The pairs in \(\Omega_n\) are pairs in \(\mathbb Z\times\mathcal X\). So both factors of \(\theta\) in \(\Omega_n\) are at most those in (2.9).
  - *Number of steps.* Step \(k+1\) is possible if and only if \((k+1)(R+1)<n\). This gives at least \(n/(R+1)-1\) steps.
  - *Exponent.* The map \(v\mapsto(u_1,u_0)\) is injective, and the max-min principle gives \(\mathfrak s_W(\mathcal T_n)\ge1/(N_nd_n)\). \(N_n\) grows subexponentially in probability by Lemma 6.
  - Correct for every finite \(\mathcal X\) with one cell per vertex.
- **Proposition 11.** Conditions (A), (B), (C) of [MS22] hold. The block formulas \(a^{-1}=-G_{1n}\), \(ca^{-1}=-G_{nn}\), \(G_{11}=a^{-1}b\), \(d-ca^{-1}b=-G_{n1}\) are right. The min-max principle is used on a space of dimension \(W+1\), as it should be. The cut between the slices \(-1\) and \(0\), the reflection for the slice \(-N\), the uniform integrability and the compactness argument are correct. As a cross-check: [MS22, p. 3] quotes from Furstenberg and Kifer that every \(\gamma_j(E)\) is continuous in \(E\). Together with Step 1 this gives the proposition at once. The paper's longer proof does not need it.

### 4.2 Section 3: ports

- **Lemmas 12 and 13.** At most one value of \(t\) is exceptional. \(\zeta\) is uniform on the unit circle, and so \(\mathbb E\,w=0\) and \(\mathbb E|w|^2=1/m\). For \(m=0\) nothing changes. Several ports at one site are allowed. Correct.
- **Proposition 14, point (f).** The block identity for \(\mathsf G_{01}\) and (3.9) are correct. Hölder's inequality has the exponents \(2/s\) and \(r=(1-s/2)^{-1}\le18/17\). The moments that occur have the order \(2\tau=4sr\le8/17<1\). The powers of \(W\) are \(W^2\) from the two moment factors, \(2W\) from the sum over \(u\), and \((1+2WC_*)^2\). So \(\Theta_N\le CW^5\delta^{s/2}\). \(C\) depends only on \(\|\rho\|_\infty,\beta,M_\beta,s\), because an upper bound for \(C_*\) is enough. Correct.

### 4.3 Section 4: observation and cut-off

- **Lemma 15.** The radius \(r\) exists by a growth argument. The points of \(\mathcal Z'\) give at least \(d/(25\mu^2)\) independent equations without \(\tau\), because \(u=0\) there. So \(\dim\mathcal L<n(r)\). The potentials at the \(n(r)\) points of the support are a smooth image of \(\mathcal L\), and this is a null set. There are finitely many patterns. Correct.
- **Lemma 16, point (d).** On \(O\) both \(v\) and \(\tau\) vanish, and so \((A+v-E)u=L_\tau u-E\mathbf 1_Ou\). This gives exactly the factor \(1+|E|\) in (4.2). The sets \(\{\mathsf K^0\le K\}\) are closed. The limit uses only the density bound \(b_0\) and the tail function \(q\). So potentials without compact support are covered. Correct.
- **Lemma 17, point (e).**
  - *Path of cells.* \(a_*\ge4\), all chosen cells are different and admissible, and there are at least \(a_*+1\) of them.
  - *Cost.* The first step out of the block \(U\) after the visit to \(x\) has both end points in \(z_i+[-2,\ell]^2\subset D_{z_i}\). It costs 1 and serves at most four good points.
  - *Independence.* Two boxes are disjoint if \(|a-a'|\ge7\) or if the cyclic distance of \(b,b'\) is at least 8. The number 8 takes care of the short last cell. So one box meets at most \(13\cdot15=195\) boxes, and \(\eta^{(n+1)/390}=32^{-(n+1)}\).
  - *Sum.* There are at most \(W4^n\) sequences and \(2^{n+1}\) sets. The cost is at least \((n+1)/8\ge N/(16\ell')\), as \(N\ge8\ell'\). The slice \(-N\) is treated in the same way.
  - Correct.
- **Lemma 18.** At most two ports sit at a site, so \(\|\mathcal Hu\|\le2\sqrt2\). A site lies in at most 56 of the boxes \(z+B_{3\ell}\). The bound \(32K_0\) and the Hilbert–Schmidt norm are right. Correct for both kinds of blocks.
- **Exceptional event.** If \(\varphi<1\) somewhere in the slices \(\pm N\), the paper uses \(4\mathsf T_N\le W\). This follows from the unitarity of \(S\) alone, for every realization. The event has probability at most \(CW4^{-N/\ell'}\). This treatment is correct in both polynomial theorems.

### 4.4 Section 5: Theorem 2

The mixture \(V=\iota\xi+(1-\iota)Y\) has the density \(\rho\), and \(\rho_1\le2\rho\). Given \((\iota_x)\), the density bound and the tail bound for \(v\) are right. Closing the soft ports uses only that \(\xi_x\) is independent of the system before the step. With \(s=\beta/9\) and \(N=\lceil C'W^{1+10/s}\rceil\) the exponent is \(1+10/s=1+90/\beta\). Correct.

### 4.5 Section 6: Theorem 1

- **Section 6.1, point (g).** The transfer matrices depend on \(E-V\) only. The shift keeps \(\|\rho\|_\infty\) and changes the moment by at most \(|E_1|^\beta\). Afterwards \(|E|\le1\). So the constants in Lemmas 19–21 are absolute, and \(\varepsilon\) and \(d\) are absolute. The density must be bounded below only on \([-2d,2d]\) after the shift. So \(d_1=2d\) is absolute. Correct.
- **(6.4), (6.5) and Lemma 19.** I derived the formulas again, among them the unitarity argument for \(-b\mathcal V_a\) and the bound \(|X|\le\mathcal V_a\). The functions \(h\) and \(h'\) are bounded in the upper half plane. Part (ii) gives \(\frac1d(1+8(1+|Z|)+16|Z|)\). Correct.
- **Lemma 20.** The expansion has 15 terms. Closing first a site \(x\in U'\) is allowed, because the final system does not depend on the order. The mean share of the open ports of \(U\) does not increase under exact closing. \(N_d\ge\frac12\) costs a factor 16. Correct.
- **Lemma 21, the paper's own proof, point (h).**
  - *(F1)–(F4) and (6.11)* are correct.
  - *Step 1.* The case \(|\varkappa|>2\max|\vartheta_i|\) gives \(|\varkappa|<16/\lambda\), and then both \(|\vartheta_i|<1/\varrho\). Correct.
  - *Step 2, \(T\le1\).* The set \(\mathsf J\) lies in an interval of length at most \(T\), the enlarged set contains an interval of length \(T\) inside \([-1,1]\), and \(T\le|t_1-Z^1|\le12\varrho^2T\) on it. This gives \(C\varrho^6/\lambda\). Correct.
  - *Step 2, \(T>1\).* The same upper bound holds on all of \([-1,1]\). (F2) with \(\mathsf v=(1,-\varkappa/\vartheta_2)\) gives \(|\hat{\mathsf k}|\le6\) and \(|\mathsf J|\le144/\lambda\). So this case gives \(C\varrho^4/\lambda\). Correct.
  - *Step 3.* \(|\varkappa|<4/\varrho\), the form (6.15), the change of variables \(\tau_\pm\), the half-plane integral with Fatou's lemma, and the lower bound by the coefficients of polynomials are correct.
  - *Conclusion.* \(\varrho^6/\lambda+1/\varrho\) with \(\varrho=\lambda^{1/7}\) gives \(C\lambda^{-1/7}\). Correct.
- **Section 6.5 and Lemma 22, point (i).**
  - *Minorization.* \(p=\min(\frac12,c_\rho^{12})\) is right, since \(q_d\le1\) and \(U^+\) has 12 sites. A block that is not active has a density of at most \(2\prod\rho\).
  - *Candidate blocks.* They stay away from the slices \(-N,0,N\). Near the slice 0 only the index \(j=0\) is lost. On the cycle one distance can be up to 9. So a ball of radius \(\mu\ge20\) contains at least \((\mu-10)^2/25\ge\mu^2/100\) candidate blocks. For admissible \(z\) the slices \(\pm N\) cause no further loss, because \(z+B_{3\ell+3}\subset\Lambda\).
  - *Conditional laws.* Given \(\mathfrak U\), the density of \(v\) and its tails have the stated bounds. (H3) holds with the boxes \(z+B_{3\ell+3}\).
  - *Separation.* Given \(\mathfrak U\), \(\varphi\) depends only on \(v\), and \(\varphi^U\) does not depend on the potentials on \(U^+\). (6.18) and (6.19) are right.
  - Correct.
- **Sections 6.6 and 6.7.** Given \(\mathfrak U\), the random set \(\mathcal A_k\) and the block \(U\) are independent of the potentials. The closing values are independent of the system before the step and of \(\varphi\). \(V_{y_1},V_{y_2}\) are uniform given everything else, so Lemma 21 applies to \(\mathcal M_U^\circ\). \(\mathbb E\,\mathcal M_U\le\frac2k\mathcal E_k\), four sites give \(16\,\omega\), and the recursion gives a factor of at most \(2n^{1/2}\) with \(n\le NW\). So \(\mathcal E_0\le C_\rho W^{3/2}N^{-1/2}\), uniformly in \(\mathfrak U\). With \(N=\lceil C'W^{3+20/s}\rceil\) the exponent is \(3+20/s=3+180/\beta\). The constants are chosen in the order \(\varepsilon,d\), then \(p,\ell,K_0,W_0\), then \(C'\). There is no circle. Correct.

### 4.6 Section 7: Theorems 3 and 4

- **Theorem 3.** In (1) the map of \(B_R\) into the strip is injective and induced for \(W\ge2R+2\). For \(W=2R+2\) two outer points coincide, but only pairs are counted. In (2) finitely many neighbourhoods and Proposition 11 for finitely many widths are enough. In (3) the Cauchy–Schwarz inequality needs \(2s\le s_1\), and \(\mathrm{dist}(0,w')=R+1\) for \(n\ge2R+2\). Correct.
- **Theorem 4, point (c).**
  - *(a)* \(C_s\) scales like \(\lambda^{-s}\), and \(D_s\) does not change. So \(\theta_0\le K\lambda^{-s}\), and \(\gamma_W\ge\log\lambda-s^{-1}\log K\) for all \(\lambda\ge1\).
  - *(b)* The Cauchy–Schwarz inequality is used with the exponent \(2s\le2/9\). The bound is uniform for \(|E|\ge E_0\).
  - *(c), beyond the edge.* The Combes–Thomas bound (7.2) with \(\nu=\varepsilon/16\) is right, and \(E-H_{B_R}\ge E-E_+\) for every realization.
  - *(c), at \(E=4+h_+\).* The cells have sides between \(L\) and \(2L\). The path Laplacian has the gap \(4\sin^2(\pi/2k)\ge4/k^2\). Hoeffding's inequality gives \(\exp(-2\delta_0^2|\square|)\). The constant \(\varepsilon_R=\delta_0/(16L^2)\) works in both cases of (7.3). \(\delta\) comes from the continuity of \(\theta_R\).
  - *(c), lower edge.* The sign change \((-1)^{x_1+x_2}\) is used only in the planar box. So \(W\) need not be even.
  - Correct.

### 4.7 Section 9: Theorem 5

The density of \(V\) is at most \(1/(\pi\kappa)\). \(\|\mathcal G\|\le1/\kappa\) and \(\|\Upsilon^T\mathcal G\|\le\kappa^{-1/2}\) follow from Lemma 12(ii). \(\|[A,\Phi]\|_{HS}^2=4W/N\), so \(\mathcal Q_S(f)\le8W/(\kappa^2N)\) and \(\mathbb E\,\mathsf T_N\le2W/(\kappa^2N)\). This holds for all \(W\ge1\), all finite graphs and all real energies. Positivity of \(\gamma_W\) at a fixed width is not used. Correct.

*Does the method prove too much?* I see no sign of it. Theorem 5 also covers the cross-sections \((\mathbb Z/L\mathbb Z)^2\) with \(W=L^2\). There one expects a metallic phase for weak disorder, with \(\gamma_W\) of the order \(1/W\). The bound \(\mathbb E\,\mathsf T_N\le CW/N\) says that the mean conductance is at most of the order that Ohm's law gives. This agrees with a metallic phase, and so does the exponent \(1+90/\beta>1\).

### 4.8 What the constants depend on

| Constant | Depends on |
|---|---|
| \(C_s\) | \(\lVert\rho\rVert_\infty\), \(s\) |
| \(D_s\), \(C_*\) | \(\rho\), \(s\); bounded in terms of \(\lVert\rho\rVert_\infty,\beta,M_\beta,s\) |
| \(C\) in Proposition 14 | \(\lVert\rho\rVert_\infty,\beta,M_\beta,s\) |
| \(\ell_0\), \(\eta=32^{-390}\) | nothing |
| \(K_0\) in Lemma 16 | \(\ell,\eta,E_0,b_0\) and the function \(q\); not effective |
| \(C_3\) | \(\ell\), \(K_0\) |
| \(C_5\), \(\omega\), \(\varepsilon\), \(d\), \(d_1\) | nothing |
| \(p,\ell,K_0,W_0\) in Section 6 | \(\rho\) after the shift |
| \(c\) in Theorem 1 | \(\rho,\beta,E_1\) |
| \(c\) in Theorem 2 | \(\rho,\beta,E_0\) |
| \(c\) in Theorem 5 | \(\kappa,\beta\), the law of \(Y_x\) |

## 5. Exceptional cases

| Case | Where it matters | Result |
|---|---|---|
| \(\mathcal G(x,x)=0\) | (6.3), Lemma 21 | \(Z_x=\infty\), \(b=1\), \(m=0\), share 0. Closing changes nothing. For Lemma 21 a null set. |
| \(m=0\) | Lemmas 13, 19, 20 | Treated separately and correctly. |
| \(a=0\) in Lemma 6 | \(G(x,y)=0\) | Trivial. |
| Widths 1 and 2 | Theorems 1–4 exclude them ("Let \(W\ge3\)") | Theorem 5 allows them. The proof covers them, and I tested them. |
| \(W=3\) | Four different neighbours | Correct. |
| Energies at the edges | Theorem 4(c) | \(E=4+h_+\) is included. Theorems 1 and 2 do not refer to the spectrum. |
| Unbounded potentials | Lemmas 7 and 16 | Covered by the moment \(M_\beta\) and the tail function \(q\). |
| Negative energies | Theorems 1, 2, 4(c) | Shift in Theorem 1, factor \(1+\lvert E\rvert\) in Lemma 16, the potential \(-V\) at the lower edge. |
| Reflection | Slices \(-N\) in Proposition 11 and Lemma 17 | Correct. |
| Odd and even lengths | Cells, blocks, sublattices | Short last cell and one longer gap are counted. The sign change is used in the planar box only. |
| Several ports at one site | Lemmas 13 and 18, Section 5 | Allowed and counted. |
| \(\mathcal X\) not connected | Proposition 10, Theorem 5 | Covered. |

## 6. Quoted theorems and their hypotheses

- **Furstenberg–Kesten.** Needs \(\mathbb E\log^+\|T_1\|<\infty\). This follows from (L). [FK60] is not openly available. I read the statement in [MS22].
- **Goldsheid–Margulis and Goldsheid, through [MS22, Corollary 3.2].** I read arXiv:2110.00097v2. Under (A), (B), (C) it states \(\gamma_1>\dots>\gamma_W>0\) for every real energy. (A) follows from (L), because the hopping is 1. (B) holds, because the support of the hopping contains 1. (C) holds, because the support of \(\rho\) has two points and the cycle is connected. [GM89] and [G95] are not openly available.
- **[MS22, Theorem 1]** (decay of eigenfunctions). Used only for motivation in Section 1.1, and its hypotheses are stated there.
- **Aizenman–Schenker–Friedrich–Hundertmark.** I read the arXiv version. The paper proves its own version of the criterion and uses no theorem from there. The attributions of Theorem 1.2 and p. 7 are right. For Theorem 4.3 see Finding 8.
- **Hoeffding's inequality** (Section 7.2). The variables \(\widetilde U_x\) are independent with values in \([0,1]\). Right.
- **Schlag–Shubin–Wolff** is not quoted in the paper.
- **[OAI26] and [Ho26].** The paper proves what it takes from them. No proof rests on them.
- **The inputs (B1)–(B5).** They are used only in the conditional statements of Section 8. I compared the statements, dates, versions and quotations with the sources. They are right, up to Finding 7. The moments and the tori in (B1), (B2), (B3), (B5) fit the hypothesis of Theorem 3(3). (B4) is a statement about boxes and gives \(\theta_R\to0\) directly.

## 7. Abstract, introduction and literature

*Abstract.* I compared it with the theorems sentence by sentence. No sentence is stronger than what is proved. "Locally uniformly in \(E\)" is right, since finitely many \(E_1\) cover a compact set. "In a single box" is Theorem 3(1).

*Introduction.* The following statements are right: the energies for the uniform law, \(|E|\le h-d_1\), and for the exponential law, \(E\ge d_1\); "necessarily \(\beta<1\)" in Theorem 2; the paragraph "Outside theorems"; the deduction after Theorem 4; "always larger than 91" for Theorem 5. The remark on \(V=0\) in Section 10 is a remark without proof. It agrees with my numerical test.

*Literature.*

- [Bo13]: the quotation, Corollary 6 and the remark on Bernoulli laws are exact.
- [BGV15]: Theorem 1.2 and the remark after it are quoted correctly.
- [BGV17]: see Findings 2 and 4.
- [SB04, Theorem 1] and [Dr26, Theorem 1.2] are quoted correctly.
- [Ba26]: the four counterparts are there. See Finding 5.
- [OAI26]: Lemmas 3.1–3.4 and 8.1 are credited correctly. See Finding 1 for the rest.
- [Ho26]: Proposition 2.3, Corollary 2.4 and Theorem 1.3 are quoted correctly.
- The announcement of Shmalo and Sodin: the public record page says what the paper reports.
- I found no public proof of a polynomial bound for independent site potentials at a fixed disorder strength. I searched arXiv, Crossref, OpenAlex, Zenodo and Hexagon, looked into the cited repositories, and made one general web search (Section 10.2). This is not exhaustive.

## 8. Numerical tests

These tests support the formulas. They prove nothing. The programs and outputs are in the folder `num`.

| Object | Test | Result |
|---|---|---|
| Lemmas 12, 13; (3.3)–(3.6); (6.4), (6.5) | 400 random graphs with ports | errors at most \(2\cdot10^{-14}\) |
| (3.8), (3.9), identity in Proposition 14 | 200 random cylinders | errors at most \(2\cdot10^{-15}\); (3.9) holds with ratio at most 0.654 |
| Proposition 11, Step 2 | same cylinders | relative error \(2\cdot10^{-14}\); singular value over bracket at most 0.620 |
| Lemma 6 | 20,000 cases | ratio at most 1.000 |
| Lemma 15 for \(\ell=3,4,5\) | kernels | values on \(B_\ell\) at most \(2\cdot10^{-14}\) |
| Lemma 17, Step 2 | paths of least cost | cost per good point at least 8.8 (0.25 needed) |
| Overlap numbers in Lemmas 17, 18 | direct count | 130 (paper: at most 195) and 56 (paper: at most 56) |
| Lemma 19 | direct integrals | \(\sup\lvert\mathbb E[\chi_dw]\rvert\approx0.64\); constant in (ii) about 1.6 |
| Lemma 20 | 240 random systems, \(d=2,10,50\) | left side over right side without \(C_5\) at most 0.021 |
| Lemma 21, facts and Steps 1–3 of the paper | about \(10^5\) and \(9\cdot10^5\) points, near resonances | no violation |
| Lemma 21, second proof: (1)–(5), Steps A and B, bounds for \(B\), (9) | 1500 lattice systems, \(9\cdot10^6\) points; about \(8\cdot10^6\) tests in \(\mathcal T_1\) and \(\mathcal X\) for \(\lambda=10^5,10^6,10^7\) | no violation, see the note below |
| Lemma 21, second proof: Step C with the inner integral in closed form | about 6800 cases for each \(\lambda=10^4,\dots,10^8\) | \(\int_{S_1\times S_2}n\le1.78\,\delta\int n\) |
| Lemma 22 | direct count | at least 4.08 times \(\mu^2/100\); the sets \(U^+\) are disjoint for \(W=8,\dots,59\) |
| (7.2), (7.3), symmetry at the lower edge | random boxes | ratio at most 0.364; eigenvalue at least \(9\,\varepsilon_R\); exact |
| Theorem 5, (9.1) | \(W=1\), \(W=2\) with and without a bond, cycle 4, complete graph 5 | all bounds hold |
| Section 6.6, the chain \(\mathcal E_k\) | random order; \(W=10\), \(N=12\), six active blocks, \(q_d\) with \(d=1,3,10,50\) and the exact Cauchy law, 6000 samples each; \(W=15\), \(N=17\), 15 active blocks, \(d=10,50\), 2500 samples each | \(2k(\mathcal E_{k-1}/\mathcal E_k-1)\) is at most \(0.057\pm0.005\) (allowed by (6.22): 1); for \(d\ge3\) the mean energy decreases in every step |

*Programs.* `t1` (Lemmas 12, 13, Propositions 11, 14), `t2` (Lemmas 19, 20), `t4` (Lemma 6, Section 7.2, Theorem 5), `t5` (Lemmas 15, 17, 22 and the overlap numbers), `t6` and `t7` (Lemma 21, the proof of the paper), `t8`, `t10` and `t10b` (second proof), `t11` (its constants), `t9` (Section 6.6), `t3`, `t3b` and `t3c` (rate in Lemma 21), `t10c` (rounding). The programs `t6`, `t7` and `t8` use an earlier notation for the second proof. The first search `t3` stops with a print error when it finds no resonance. The values below come from `t3b` and `t3c`.

*Rate in Lemma 21.* I searched for environments that make the ratio \(R(\lambda)\) of the two integrals large. Largest values found: 0.88 at \(\lambda=10\), 0.53 at 40, 0.21 at 160, 0.075 at 640, 0.017 at 2560, 0.0039 at 10240, 0.00093 at 40960, 0.00022 at 163840. For \(\lambda\ge160\) the product \(\lambda R\) stays between 33 and 52. This is consistent with both proofs and suggests the rate \(C/\lambda\).

*A rounding effect.* In the test of the second proof 2 of \(9\cdot10^6\) points seemed to violate inequality (1), with ratios 1.33 and 1.09. There \(|q|\) is about \(10^{-12}\) and the largest potentials are about \(10^6\). I computed these points again from the full matrix with 60 digits. The ratios are 0.24 and 0.28. So these were rounding errors in double precision. The value 15.75 for Step C in `t10.out` comes from a grid that does not resolve the resonance. The closed form in `t10b` gives the value 1.78 in the table.

## 9. Comparison with the note and with the two earlier reports

*Changes from the note to the paper.* I checked each of them. All are correct:

- \(s=\beta/9\), and \(D_s\) as a best constant;
- the criterion for general cross-sections with one cell per vertex;
- one common cut-off lemma and open-system lemma for Theorems 1 and 2;
- Lemma 16 with a density bound and a tail function in place of a compactness argument;
- the exceptional event treated by \(4\mathsf T_N\le W\);
- the explicit count of candidate blocks;
- Lemma 21 for \(|E|\le1\), with \(|\mathsf J|\le144/\lambda\) in the case \(T>1\);
- the shift to \(E_1=0\), which makes \(d_1\) absolute;
- Theorem 4(c) with a full proof.

*The two earlier reports.* Both gave VALID WITH MINOR FIXES for the theorems of the note, AUDIT-1 for A, B, C and AUDIT-2 for D, E. The paper carries out all fixes they required, and the paragraph "Provenance" describes them fairly. AUDIT-2 says that "a second independent derivation" of the two-variable lemma would be useful. Section 3 supplies it. On one point I am stricter than AUDIT-2. It counts "the random order with a constant relative loss" as new. The new point, as far as I can see, is only that a constant loss is enough, at the price of a factor \(2n^{1/2}\). The random removal and the relative error have counterparts in [OAI26]. See Finding 1.

## 10. Limits of this report

### 10.1 Not checked

- The proofs of (B1)–(B5), of [OAI26] and of [Ho26], and the formal proofs. I read the statements and the places that are cited.
- [FK60], [GM89], [G95] and [AM93]. They are not openly available, and I relied on [MS22] and [ASFH01] for their statements.
- Whether the constants or exponents can be improved. This was not part of the task.

### 10.2 One incident

During an ordinary web search for competing results the search tool returned, without my asking, an excerpt from a cached copy of the withdrawn manuscript of Shmalo and Sodin. It also stored a copy of the full text on my machine. I deleted this file without opening it. I did not search for the text again. Nothing in this report uses its mathematics. (The rest of this paragraph is left out in this copy, because it repeated a statement from that excerpt.)
