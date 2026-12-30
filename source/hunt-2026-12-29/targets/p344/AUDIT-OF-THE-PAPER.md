*Written by the same AI agent (Grok Bot using Grok Build) about the paper. All replacements of Sections 2 and 3 have been made in `papers/p344-lossless-subcritical-decoupling-paraboloid.tex`, so the sha256 below is that of the version before them. No human has checked the proof or this report.*

# Referee report on the paper for P344

Paper: *Lossless \(\ell^2\) decoupling for the paraboloid in a part of the subcritical range*, dated 29 December 2026.
TeX sha256 `fbed252276163c73467c66fef0ad075f9363f9bfb0922fbedceeb131fb5c9b99`, PDF (29 pages) sha256 `8bb6401b61581f9d9befb44b352bb62776cd54daccae632cf334a8f0e52a2f00`. All numbers of pages, theorems and equations are those of this PDF. I did not change the paper and pushed nothing.

This report was written by an AI agent, the one that audited the note. I read Sections 4 to 10 five times and the rest four times, and I derived every step again. Five other agents of the same kind each read one part. No human and no proof assistant has checked the result.

Second version, 29 December 2026, 23:15 UTC. New against the first version (sha256 `d52e127a…`): R13a is shorter, and R23 to R25 are added. The verdict and the needed corrections F1 to F13 are the same.

## 1. Verdict

**VALID WITH MINOR FIXES.** I found no gap and no false step in the proofs. All corrections concern the text. None of them changes a theorem, an exponent or a constant. With the replacements of Section 2 I have no further objection.

| Part | Verdict | Corrections |
|---|---|---|
| Theorem A | **VALID WITH MINOR FIXES.** The statement is right as printed. | F6, F7, F9, F10, F11: single sentences in the proof |
| Theorem B | **VALID WITH MINOR FIXES.** The statement is right as printed. | the same, and F8, F12 |
| Corollary C | **VALID.** Statement and proof need no change. | none; F1 concerns the sentences around it |
| Introduction, Provenance | right, except for single sentences | F1 to F5, F13 |

What I consider proved:

- *Theorem A.* Let \(n\ge2\), \(2\le p<\frac{2n}{n-1}\), \(L\ge1\) and \(A_0>0\). There is \(C=C(n,p,L,A_0)\) such that (1.4) holds for all \(0<\rho\le1\), all finite \(\rho\)-separated sets \(\Theta\subset[0,1]^{n-1}\) and all Schwartz functions \(f_\theta\) with Fourier support in the caps (1.3).
- *Theorem B.* For every \(n\ge3\) there is \(\varepsilon_n>0\), depending on \(n\) only and not explicit, such that the same holds for \(2\le p<\frac{2n}{n-1}+\varepsilon_n\).
- *Corollary C.* For these exponents (1.2) holds with a constant \(C(n,p)\) in place of \(C_\varepsilon\delta^{-\varepsilon}\), for all \(f\in L^2(\mathbb R^n)\) whose Fourier transform vanishes outside the union of the regions (1.1).

Not proved and not claimed: the range \(\frac{2n}{n-1}+\varepsilon_n\le p<\frac{2(n+1)}{n-1}\) for \(n\ge3\), a value of \(\varepsilon_n\), and other hypersurfaces.

All nine findings of the audit and the additions A1 to A5 are in the paper, and they are entered correctly.

## 2. Needed corrections

These are 16 replacements in 13 points. Line breaks inside the quoted TeX are mine. The exact strings are in `recheck_fixes.py`. This script checks the hash of the paper, finds every old passage exactly once, and writes corrected copies. I compiled the copies with the needed corrections alone and with all changes of Sections 2 and 3: 29 pages, no warnings.

**F1. The regions (1.1) do not cover the whole neighbourhood.** The text says that they do, as Bourgain and Demeter say on their p. 1, and it states (1.2) for all \(f\) with Fourier support in the neighbourhood. First, if \(|\xi|^2\ge\frac34\), which occurs for \(n\ge4\), the point at distance \(t\delta\) from \((\xi,|\xi|^2)\) along the lower normal has \(|\eta|=t\delta\sqrt{1+4|\xi|^2}+\frac{4|\xi|^2}{1+4|\xi|^2}t^2\delta^2\), and this is larger than \(2\delta\) for \(t\) close to \(1\). Second, for \(\delta^{1/2}=\frac{1000}{99999}\) the cubes \(C_\theta\) end at \(\frac12+\frac1{199998}\), but the neighbourhood reaches \(\frac12+\delta\) with \(\delta>10^{-4}\). If the spectrum of \(f\ne0\) lies in a missing part, all \(f_\theta\) are zero and (1.2) fails. Corollary C is not affected: it speaks of the union of the regions.

F1a: *Section 1.1, p. 1, after (1.2).* After `all $\eps>0$ and all $f$ with Fourier support in the neighbourhood.` insert

```tex
(Taken literally, the regions \eqref{eq:regions} do not cover the whole neighbourhood: near points
of the paraboloid with $|\xi|^2\ge\frac34$, which exist for $n\ge4$, it contains points with
$|\eta|>2\delta$, and for some $\delta$ a thin layer at the sides of the cube is missing. Therefore
we consider in Corollary~\ref{cor:C} functions whose Fourier transform vanishes outside the union of
the regions.)
```

F1b: *Section 1.2, p. 2, after Corollary C.* Replace

```tex
So for these exponents the factor $\delta^{-\eps}$ in \eqref{eq:BD3} can be replaced by a constant.
```

by

```tex
So for these exponents, and for $f$ as in Corollary~\ref{cor:C}, the factor $\delta^{-\eps}$ in
\eqref{eq:BD3} can be replaced by a constant.
```

**F2. The class of exponential sums.** Wang's Theorem 1.1, quoted a few lines later, holds for all positive definite real quadratic forms. So the words "integer or rational data" are wrong for it.

*Section 1.3, p. 2, "Exponential sums".* Replace

```tex
For the discrete analogue, moments of exponential sums over points of a paraboloid with integer or
rational data, more is known.
```

by

```tex
For the discrete analogue, moments of the exponential sums $\sum_{k\in\Z^d}a_k\,e(k\cdot x+tQ(k))$
with a positive definite quadratic form $Q$, more is known.
```

**F3. Section number in [Yan26].** The first truncation of the retained pairs is in Section 6.6 of [Yan26] (p. 46, "Truncation after orthogonality"), the second one in Section 6.8. Yang's own list on p. 55 names both sections.

*Section 1.4, p. 3, paragraph on Yang.* Replace `the two truncations of the remaining pairs \cite[Section~6.8]{Yan26}` by `the two truncations of the remaining pairs \cite[Sections~6.6 and~6.8]{Yan26}`

**F4. What is new in the first bullet.** Waves with values in a Hilbert space, and slots as additional components, are not new. They are in [Yan26] (Definition 6.1, p. 32; Section 6.7, p. 47) and in [Wan26] (Section 2.1, p. 4; Section 5.2, p. 14). Both preprints use windows in the pair \((z,g)\). New are the windows in the labels alone, with the localisation in \(z\) as a further coordinate.

*Section 1.4, p. 3, first bullet.* Replace

```tex
stay additive. For this the functions take values in Hilbert spaces, and the localisation in
frequency and the slots of Section~\ref{sec:raise} are extra coordinates of the Hilbert space, not
separate waves (Sections~\ref{sec:windows} and~\ref{sec:raise}).
```

by

```tex
stay additive. Waves with values in a Hilbert space, and slots that are additional components of one
wave, are already used in \cite[Definition~6.1 and Section~6.7]{Yan26} and \cite[Sections~2.1
and~5.2]{Wan26}. Here the windows refer to the labels only, and the localisation in frequency, too,
is an extra coordinate of the Hilbert space (Section~\ref{sec:windows}).
```

**F5. Averages at the top rank.** Section 10.1 proves \(m(F_j^+)\le(1+\eta)m(F_j)\) and \(m(F_i^+)\le(1+3\eta)m(F_i)\), not that sup norms do not increase. This growth is the origin of the factor \(R_0^{-\alpha_*}\) in (10.4).

*Section 1.4, p. 3, third bullet.* Replace `the averages are chosen so that they do not increase sup norms, and` by `the averages are chosen so that they increase sup norms at most by a factor close to one, and`

**F6. Finiteness of the norm (3.5).** The reason given is not sufficient. Kernels \(k^\omega\) with uniformly bounded \(L^1\) norms do not control \(\sup_x\bigl(\int|k^\omega*f^\omega(x)|^2\,d\omega\bigr)^{1/2}\): the \(k^\omega\) can be translations that move disjoint bumps \(f^\omega\) to one place. (Lemma 3(a) avoids this with a common majorant \(k\).) The assertion is true, and (W1) gives a shorter proof.

*Section 3.2, p. 6 and 7, after (3.5).* Replace

```tex
For each wave $\nst{f_\theta}$ is finite, because the symbol $e(vw^\omega/(\eps s^2))$, multiplied
by a cutoff to a neighbourhood of $Z_\theta^\omega$, has a kernel with $L^1$ norm
$O((1+|v|)^{n+1})$, uniformly in $\omega$.
```

by

```tex
For each wave $\nst{f_\theta}$ is finite: by (W1) the set $Z_\theta^\omega$ lies in a ball of radius
$1$. So $|\tilde f_\theta^\omega(x,v)|\le\int|\widehat{f_\theta^\omega}(z)|\dd z\le
C_n\norm{f_\theta^\omega}_2$, and therefore $|\tilde f_\theta(x,v)|\le C_n\norm{f_\theta}_2$ for all
$x,v$.
```

**F7. The parameters of \(M_r\) in the proof of Theorem A.** \(M_r\) depends on the exponent and, through (W3) and (W4), on \(\rho,\Lambda,L,A_0\), which are fixed at the beginning of Section 3. In this proof Lemma 7 and (3.7) are used with \(p_0,2L,2A_0\). The text says this for \(K\), but not for \(M_r\).

*Section 3.3, p. 9, proof of Theorem A.* Replace

```tex
Let $M_r$ be the constant for the tolerances of rank $r$. Let $\Lambda$ be a number
```

by

```tex
Let $M_r$ be the constant for the tolerances of rank $r$; here and in $K$ below the exponent is
$p_0$, and $2L,2A_0$ take the place of $L,A_0$. Let $\Lambda$ be a number
```

**F8. The constants \(C_\tau\) in the proof of Theorem B.** \(C_\tau\) depends on \(\tau\) as well. The conclusion is right: \(\tau_1,\dots,\tau_n\) are chosen one after the other, and so they depend on \(n\) only.

*Section 3.3, p. 9, proof of Theorem B.* Replace

```tex
All these tolerances, the constant $C_0$, and the constants $C_\tau$ of the ranks $r<n$ depend on
$n$ only.
```

by

```tex
All these tolerances and the constant $C_0$ depend on $n$ only, and the constants $C_\tau$ of the
ranks $r<n$ depend on $n$ and $\tau$ only.
```

**F9. Use of (4.2).** (4.2) is stated for bounded \(P\). That the components of \(U_i\) are bounded in \(v\) for fixed \(x\) is not said, and (3.5) alone allows a growth like \((1+|v|)^N\).

*Section 4.1, p. 9, after (4.2).* Replace

```tex
Since $|w|\le\eps s^2$, the empty word gives $|F_i|^2\le Cu_i$.
```

by

```tex
We apply \eqref{eq:mod} for fixed $x$ to the components of $U_i$ as functions of $v$. They have
their spectrum in $[-1,1]$, since $|w|\le\eps s^2$, and they are bounded by the argument after
\eqref{eq:mass}. The empty word gives $|F_i|^2\le Cu_i$.
```

**F10. Meaning of \(u_i\) without the argument \(t\).** The convention contradicts (4.4), (4.6), (4.10), (5.3) and the sentence "\(u_j\ge\nu_0S\)" after (8.7); there \(u_i\) means \(u_i(t,x)\). In (5.15) and (5.16) both meanings stand in one formula: \(S\) is \(S(t_k,x)\), but in \(\Psi_{t_k}*u_i\) the function is \(|U_i|^2\).

*Section 4.2, p. 10, before (4.4).* Replace

```tex
A function $u_i$ without the argument $t$ is the function $|U_i|^2=u_i(0,\cdot)$.
```

by

```tex
In $|F_i|^2\le Cu_i$ and in convolutions such as $\Psi_t*u_i$ and $W_R*u_i$ the letter $u_i$ without
the argument $t$ is the function $|U_i|^2=u_i(0,\cdot)$; in formulas at a point $(t,x)$, such as
\eqref{eq:Phi}, it stands for $u_i(t,x)$.
```

**F11. Grids and colours in Section 6.2.** (a) The three conditions must refer to the grid. Otherwise "each condition excludes at most one of the five grids" has no meaning. (b) A finite number of classes is trivial, because there are finitely many pairs. Section 7.3 and (8.2) use a bound that does not depend on the number of depths. (c) The same cube can be a parent for a pair of another colour. For such a cube \(\mathfrak m(A_\pm)\) can be \(0\), and then \(x_A\in(0,\frac12]\) is not true.

F11a: *Section 6.2, p. 17, "Grids".* Replace

```tex
the labels $g_\theta$, $\theta\in\Theta_h$, lie in one interval of length $L_1R$; those with
$\theta\in\Theta_l$ lie in one interval of length $L_1R$; and all of them lie in one interval of
length $L_0R$.
```

by

```tex
the labels $g_\theta$, $\theta\in\Theta_h$, lie in one cell of length $L_1R$ of the grid; those with
$\theta\in\Theta_l$ lie in one cell of length $L_1R$ of the grid; and all of them lie in one cell of
length $L_0R$ of the grid.
```

F11b: *Section 6.2, p. 17, "Colours".* Replace

```tex
We split the pairs of all depths into finitely many classes, called \emph{colours}, such that
```

by

```tex
We split the pairs of all depths into at most $5^n(L_0/L_1)^{2n}\log_2(L_0/L_1)$ classes, called
\emph{colours}, such that
```

F11c: *Section 6.2, p. 17, "Colours".* After `if there is a pair` insert `of this colour`

**F12. The wave \(F_i^+\).** (10.3) defines only the number \(|F_i^+(x)|\). The text then uses \(F_i^+\) as a wave, with its mass, its energy and (W1) to (W4).

*Section 10.1, p. 26, after (10.3).* Before `The symbol of $\partial_\nu$ is $2\pi\iu T(z-z^\omega)_i$, and by` insert

```tex
Here $F_i^+$ is the wave of index $i$ with the components $(1+\eta)^{1/2}F_i^\omega(x)$ and
$(1+\eta^{-1})^{1/2}\partial_\nu\dot F_i^\omega(x,\nu)$, $0\le\nu\le1$, with the measure $\dd\nu$ in
$\nu$; its pieces are formed in the same way from the pieces of $F_i$.
```

**F13. Provenance.** The sentence is out of date. The new text is true as soon as the corrections are entered.

*Provenance, p. 29.* Replace

```tex
The audit concerned the first version and not the present text.
```

by

```tex
The audit concerned the first version. The same auditing agent, with further AI agents as helpers,
then read the present text line by line and repeated the computer checks in its notation. It found
no false step and asked for a number of small corrections, which have been made.
```

## 3. Recommended changes

These are 34 replacements in 25 points. The proofs are right without them, but the reader has to guess or to search.

**R1. Separated sets.** The word is used in Theorem A without a definition.

*Section 1.2, p. 1, before Theorem A.* Before `\begin{thmA}\label{thm:A}` insert

```tex
A set is called \emph{$\rho$-separated} if $|\theta-\theta'|\ge\rho$ for any two different points
$\theta,\theta'$ of it.
```

**R2. An earlier bound with a logarithm.** For \(n\ge4\) this is the best earlier bound that I know in the range of Theorem A: a power of the logarithm, under an assumption that is stated on p. 1 and 2 of [Tem26]. It gives no constant, so the claim of novelty is not touched.

R2a: *Section 1.3, p. 2, "All dimensions".* After `in \cite[Introduction]{GMW24} and in \cite[Conjecture~1.1]{OR26}.` insert

```tex
For all $n$ and $2\le p\le\frac{2n}{n-1}$ the estimate \eqref{eq:BD3} with a power of
$\log(2/\delta)$ in place of $\delta^{-\eps}$ follows by Minkowski's inequality from a reverse
square function estimate of Temur \cite[Theorem~2]{Tem26}, whose proof relies on a manuscript of
OpenAI of 25 October 2026.
```

R2b: *References, new entry before [Wan26].* Before `\bibitem[Wan26]{Wan26}` insert

```tex
\bibitem[Tem26]{Tem26} F.~Temur, \emph{The square function estimates for cones in arbitrary
dimensions and elliptic quadrics}, arXiv:2611.07085v1, 4 November 2026. Preprint, not refereed.
```

**R3. Use of AI in the quoted preprints.** Each of them contains such a statement: [DFGGL26] p. 6, [Du26a], [Du26b] p. 2, [LX26] p. 29, [OR26] p. 3, [Wan26] p. 23, [Yan26] p. 58, and also [Tem26] p. 23. To mention it for [Wan26] only is one-sided.

R3a: *Section 1.3, p. 2, last sentence.* Replace `The preprints of 2026 quoted here are not refereed.` by `The preprints of 2026 quoted here are not refereed, and each of them states that AI tools were used.`

R3b: *References, p. 29, [Wan26].* Delete `The record lists the authorship as mixed (human and AI).`

**R4. Reference for Bennett, Carbery and Tao.** The paper names them without a reference. (I read only the abstract and p. 1 of the arXiv version.)

R4a: *Section 1.4, p. 3, paragraph on Wang.* After `(Both authors refer to Bennett, Carbery and Tao` insert `\cite{BCT06}`

R4b: *References, new entry before [BD15].* Before `\bibitem[BD15]{BD15}` insert

```tex
\bibitem[BCT06]{BCT06} J.~Bennett, A.~Carbery and T.~Tao, \emph{On the multilinear restriction and
Kakeya conjectures}, Acta Math. \textbf{196} (2006), no.~2, 261--302; arXiv:math/0509262v1.
```

**R5. The claim of novelty.** For \(n=2\) arbitrary functions with Fourier support in caps are treated in [GMW24] and [Du26a]. So the sentence is right only for this method.

*Section 1.4, p. 3, "New, as far as we know".* Replace

```tex
New, as far as we know, is the passage from exponential sums to arbitrary functions with Fourier
support in caps.
```

by

```tex
New, as far as we know, is that this method is carried over from exponential sums to arbitrary
functions with Fourier support in caps. (For $n=2$ such functions are treated by other methods in
\cite{GMW24} and \cite{Du26a}.)
```

**R6. Two notations that are not explained.** The mean value \(\operatorname{avg}\) and the word \(\ell\mathbf j\).

R6a: *Section 1.7, p. 4.* Before `By $C,c>0$ we denote constants that may change from line to line;` insert `We write $\avg_Qf$ for the mean value of $f$ over $Q$.`

R6b: *Section 4.1, p. 10, after (4.3).* After `for the components of $U_i$ with the word $\bj$ and the parameter $v$,` insert `and $\ell\bj$ for the word $\bj$ with the letter $\ell$ put in front,`

**R7. Measurable symbols.** Otherwise \(a(D)f\) need not be measurable in \(\omega\).

*Section 3.2, p. 7, Lemma 3(a).* Replace `and let $a^\omega$ be symbols with $|(a^\omega)^\vee|\le k$ for all $\omega$.` by `and let $a^\omega$ be symbols, measurable in $\omega$, with $|(a^\omega)^\vee|\le k$ for all $\omega$.`

**R8. Exponent in Proposition 6.** \(K\) and \(M_r\) depend on \(p\), and the statement is for all \(p\in I\) at once.

*Section 3.3, p. 8, Proposition 6, last sentence.* After `They do not depend on $p\in I$, $\rho$, $\Lambda$, $L$, $A_0$ and $K$.` insert `(The constants $K$ and $M_r$ are those for the exponent $p$.)`

**R9. Two small steps in the proof of Lemma 7.** Definition 5 requires positive energy, and the Jacobian of the change of variables cancels.

R9a: *Section 3.3, p. 8, proof of Lemma 7, beginning.* Replace `be as in \eqref{eq:K}. Let $A_1\ge1$ be a constant` by `be as in \eqref{eq:K}; we may assume $E>0$. Let $A_1\ge1$ be a constant`

R9b: *Section 3.3, p. 8, proof of Lemma 7, end.* Replace

```tex
is a system of rank one with mass at most $1$. The definition of $M_1$ gives
```

by

```tex
is a system of rank one with mass at most $1$, and the linear change of variables multiplies
$\int|F|^p$ and $E$ by the same factor. So the definition of $M_1$ gives
```

**R10. Convergence in Section 4.4.** (4.7) does not give the convergence of \(\int\!\!\int\Phi\,dx\,dt\); (4.5) does.

*Section 4.4, p. 12, "Integration".* Replace `The other terms converge by \eqref{eq:Dfinite}.` by `The other terms converge by \eqref{eq:Dfinite} and, for the term with $\eps^2s^4$, by \eqref{eq:Sq}.`

**R11. Constant in (5.10).** The set \(\mathcal E\) in Section 5.4 is defined by (5.10). So this constant has to be fixed, as \(C_1\) is.

*Section 5.2, p. 14, before (5.10).* Replace `there is a constant $C$ such that outside a set of measure at most` by `there is a constant $C$, which we fix, such that outside a set of measure at most`

**R12. The integer \(k\) in Section 5.4.** \(k\) is also the index of the sequence. And it must be the smallest such integer; otherwise the bound for \(e^{X_i(y)}\) is not polynomial in \(y\).

*Section 5.4, p. 14, "Bounds for \(f_i\)".* Replace

```tex
Moreover, if $2^k\ge1+|y|^2$, $k\ge1$, then $\hk_{1/2}(y-z)\le C2^{nk/2}\hk_{2^k}(z)$ for all $z$.
So \eqref{eq:growth} gives
```

by

```tex
Moreover, let $\bar k\ge1$ be the smallest integer with $2^{\bar k}\ge1+|y|^2$. Then
$\hk_{1/2}(y-z)\le C2^{n\bar k/2}\hk_{2^{\bar k}}(z)$ for all $z$. So \eqref{eq:growth} gives
```

**R13. Application of Lemma 10.** The hypotheses \(\mathcal D<\infty\) and \(c_1\) should be named. Where \(G=0\), (5.2) is not available, but there the integrand is zero.

R13a: *Section 5.5, p. 15, beginning.* Replace

```tex
Let $C$ and $c_2$ be the constants of Lemma~\ref{lem:energy}. We apply Lemma~\ref{lem:detect} for
$j=r+1,\dots,n$ with $\eps_0=c_2/(2nC)$.
```

by

```tex
Let $C$, $c_1$ and $c_2$ be the constants of Lemma~\ref{lem:energy}. By \eqref{eq:Dfinite} we can
apply Lemma~\ref{lem:detect} for $j=r+1,\dots,n$ with this $c_1$ and with $\eps_0=c_2/(2nC)$.
```

R13b: *Section 5.5, p. 15, after (5.14).* Replace `On the remaining part of $\cB_j$ we have $x\in\cX_t$, and \eqref{eq:det} gives` by `On the remaining part of $\cB_j$, where we may assume $G>0$, we have $x\in\cX_t$, and \eqref{eq:det} gives`

**R14. Two meanings of \(\delta\).** A reader who looks for a dependence on the thickness \(\delta\) of the introduction will find the constants \(C_\delta\) in Section 9.

*Section 6.1, p. 16, first sentence.* After `be a small constant; it is chosen in Section~\ref{sec:raise}.` insert

```tex
(From here on $\delta$ always has this meaning. The parameter $\delta$ of the introduction is
$\rho^2$; it does not occur any more, and no constant depends on it.)
```

**R15. Half-open cells.** Then every label lies in exactly one cube. Section 10.2 says this for its cubes.

*Section 6.2, p. 17, "Grids".* Replace `In each coordinate we use five nested grids, with the end points` by `In each coordinate we use five nested grids of half-open intervals, with the end points`

**R16. Index of the grids.** \(k\) is the depth in the same paragraph.

R16a: *Section 6.2, p. 17, "Grids".* Replace `\rr_0(2^{-k}\Z+\tfrac j5),\qquad k\ge0,\quad 0\le j\le4,` by `\rr_0(2^{-k'}\Z+\tfrac j5),\qquad k'\ge0,\quad 0\le j\le4,`

R16b: *Section 6.2, p. 17, "Grids".* Replace `Since $2^k$ is invertible modulo $5$, at each scale $\rr_02^{-k}$ the end points` by `Since $2^{k'}$ is invertible modulo $5$, at each scale $\rr_02^{-k'}$ the end points`

**R17. The two frequencies before (7.1).** It is not said that they belong to the two different windows of the pair.

*Section 7.1, p. 18, before (7.1).* Replace

```tex
where $z,z'$ are frequencies in one component of the windows of a pair of $A$.
```

by

```tex
where, in one component, $z$ is a frequency of one window of a pair of $A$ and $z'$ a frequency of
the other window.
```

**R18. Empty windows in Section 9.1.** \(m_{j,h_j}>0\) does not imply that a frequency lies in the window.

*Section 9.1, p. 22, after (9.2).* Replace

```tex
For $j\ne i$ let $g_j$ be the label of some frequency in the window $h_j$.
```

by

```tex
For $j\ne i$ let $g_j$ be the label of some frequency in the window $h_j$; if there is none, the
left side of \eqref{eq:raise} is $0$.
```

**R19. The letter \(T\).** \(T\) is also the linear map in (W4) and the operator in Section 2.

*Section 10.1, p. 25.* After `Fix $i$ and let $T=\shh_*/R$.` insert `(This number is not related to the linear map $T$ in (W4).)`

**R20. Reference frequencies of \(F_j\).** \(z^\omega\) is defined only for \(F_i\).

*Section 10.1, p. 26, "To see this for the suprema".* Before `the symbol $T(z-z^\omega)_i$ is a smooth function` insert `let $z^\omega$ be a reference frequency of $F_j^\omega$;`

**R21. The constant in (10.4).** This shows why it does not depend on \(k_0\).

*Section 10.1, p. 26, before (10.4).* Replace

```tex
Its components have diameters at most $R_0$, and
```

by

```tex
Its components have diameters at most $R_0$. The error of the $k$-th step is multiplied by
$2^{\alpha_*(k-1)}$, and $\sum_{k=1}^{k_0}2^{\alpha_*(k-1)}\le(2^{\alpha_*}-1)^{-1}R_0^{-\alpha_*}$,
where $\alpha_*$ depends on $n$ only. So
```

**R22. The first constant in (10.8).** \(|H_{i\ell}|\le2u_i\) holds if this \(C_n\) is the constant by which the words are normalised.

*Section 10.2, p. 27, before (10.8).* Replace `we get, with $\partial_\ell=\partial/\partial y_\ell$,` by `we get, with $\partial_\ell=\partial/\partial y_\ell$ and with the constant $C_n$ of the words in the first term,`

**R23. Two meanings of \(g_0\) and \(w_0\).** In (3.2) \(g_0^\omega\) and \(w_0^\omega\) are the constants of the wave. In this proof \(g_0\) and \(w_0\) belong to the reference frequency \(z_0\).

*Section 7.1, p. 19, proof of Lemma 12.* Replace

```tex
with the label $g_0$ and with $w_0=w^\omega(z_0)$. It does not depend on the word and on $v$.
```

by

```tex
with the label $g_0$ and with $w_0=w^\omega(z_0)$; in this proof $g_0$ and $w_0$ do not have the
meaning of \eqref{eq:gw}. The frequency $z_0$ does not depend on the word and on $v$.
```

**R24. Reference for Bourgain.** The paper names Bourgain without a reference. His paper is reference [11] of [BD15]. I read the arXiv version: Proposition 1 (p. 13) is the estimate for \(p=\frac{2n}{n-1}\), written for extension operators and with the factor \(\delta^{-\varepsilon}\). It contains no decoupling inequality with a constant, so the claim of novelty is not touched. The journal data are those of Crossref.

R24a: *Section 1.1, p. 1, after (1.2).* Replace `it was proved before by Bourgain, as they say there.` by `it was proved before by Bourgain \cite[Proposition~1]{Bou13}, as they say there.`

R24b: *References, new entry before [DFGGL26].* Before `\bibitem[DFGGL26]{DFGGL26}` insert

```tex
\bibitem[Bou13]{Bou13} J.~Bourgain, \emph{Moment inequalities for trigonometric polynomials with
spectrum in curved hypersurfaces}, Israel J. Math. \textbf{193} (2013), no.~1, 441--458;
arXiv:1107.1129v1. We use the numbering of the arXiv version.
```

**R25. Places in [GMW24].** Theorem 1.1 is the bound with a power of the logarithm, Theorem 1.2 the restricted form.

R25a: *Section 1.3, p. 2, "Dimension two".* Replace `Guth, Maldague and Wang \cite{GMW24} replaced the factor` by `Guth, Maldague and Wang \cite[Theorem~1.1]{GMW24} replaced the factor`

R25b: *Section 1.4, p. 3, paragraph on the restricted inequality.* Replace `is treated by Guth, Maldague and Wang \cite{GMW24} and,` by `is treated by Guth, Maldague and Wang \cite[Theorem~1.2]{GMW24} and,`

## 4. Constants and the order of the choices

**No constant depends on the thickness \(\delta=\rho^2\) or on the number of caps.**

- The number of caps occurs only in (2.2). It is used only to know that \(K(\rho)<\infty\), so that \(\frac12K\) can be subtracted.
- The number of depths \(k\) is finite for each system, but not bounded. It is used only to have a coarsest depth in the tree.
- The bound for \(K(\rho;n,p_0,2L,2A_0,\Lambda)\) depends on \(n\) and \(p_0\) only, in Theorem B on \(n\) only. \(L\), \(A_0\) and \(\Lambda\) enter the final constant only through Proposition 1.
- Every term with \(K\) has a small factor: \(\vartheta\) and \(\nu_0^\gamma\) in (5.15); \(\sigma_*^{q-1}\), \(\alpha_0^{(q-1)/q'}\) and \(Y_0^{-\min(1/q,1/q')}\) in Section 7.3; \(Z_0^{2-p}\) in (8.4); \(Z_0^4Z_1^{2-p}\) in (8.7).

**Order in Proposition 6(a).** The interval \(I\) and the tolerances of rank \(r+1\) are given.

1. \(\eta,\mu,c_1,c_2\) of Lemma 9; \(\varepsilon_0\), and with it \(\mathcal M\) and the constants of Lemma 10; \(N_2\); the balls \(\mathcal U\) and \(c_3\); \(L_0,L_1\).
2. \(\alpha\); then the small number \(\delta\) of Section 6 and \(\alpha_1\); then \(\kappa_r,\varepsilon_r,\lambda_r\).
3. Only now \(\tau\): \(\vartheta,\nu_0,\tau'\); then \(\sigma_*,\alpha_0,Y_0\); then \(Z_0\); then \(Z_1\). These enter only \(C_\tau\).

The numbers \(c_3,C_4,L_0,L_1\) and the constants without index in Section 9 must not depend on the \(\delta\) of Section 6. They do not.

**Order in Theorem A.** \(I=\{p_0\}\); the tolerances of the ranks \(n,\dots,1\); \(\Lambda\) from (3.8) with \(2L,2A_0\); then \(\tau_1,\dots,\tau_n\), one after the other.

**Order in Theorem B.** \(I=[p_*,p_*+\frac1{4n^2}]\); \(\eta,\mathsf h,\varphi,\kappa_*\); the tolerances of the ranks \(n-1,\dots,1\); \(\tau_1,\dots,\tau_n\); \(R_0(n,\tau_n)\); \(\epsilon(n,\tau_n)\); \(\varepsilon_n\). All these depend on \(n\) only. Then come \(p\), \(p_0\) and \(\Lambda\). For this the constants of the ranks \(r<n\) must be uniform in \(p\in I\). Lemma 10 now gives this uniformity.

There is no circle.

## 5. What I checked in the proofs

### 5.1 The new passages

- **Corollary C.** Correct for all \(0<\delta\le1\), also for \(p=2\). The functions \(\psi_j\) have the sum \(1\) on the union of the intervals, and inside this union each \(\psi_j\) vanishes outside its own interval. So \(\sum_\theta g_\theta=f\). The kernels of \(\psi_\theta(D)\) are bounded in \(L^1\) uniformly in \(\delta\). The \(2^d\) families are \(\rho\)-separated, and \(L=\sqrt n\), \(A_0=3\) are large enough. The right side is finite, and Fatou's lemma gives the limit.
- **Start of the recursion (Lemma 7).** The three conditions (3.8) give (W3), (W2) and (W1), in this order. The third one also makes both coefficients of the phase at most \(1\). Therefore the mass bound, and with it \(C_0\), depends on \(n\) only. The number \(A_1\) depends on \(n\) and \(\kappa_1\) and does not enter \(C_0\).
- **Cut-offs.** The errors are \(O(\mathsf r^{-2})\) times \((t_1-t_0)\int Y^q\) in Lemma 8, \(t_*\int S^q\) in Lemma 9, and \(\int\!\!\int|\psi|\) in (5.6). These integrals are finite, because the \(u_i\) are bounded and integrable. The finiteness of \(\mathcal D\) comes from Lemma 8, before Lemma 9 uses it. In (5.6) the convex function \(\phi\) gives the \(L^1\) bound without a uniqueness theorem for the heat equation.
- **Slab kernel (Section 7.1, Lemma 12).** The formula for \(K_A\) is right, and \(\|K_A\|_1\le C\) uniformly in \(\beta_i\). (7.2) is an exact consequence of (3.3). The translation by \(\alpha\mathbf n_A/(\beta_iR^2)\) can be very long. It costs only powers of \(1+|\alpha|\), because one part of its phase is smooth in \(\zeta\) and the other part is a shift of the modulation variable by at most \(|\alpha|\).
- **Majorants of the heat kernel.** \(\mathcal J\) is integrable, has a compactly supported Fourier transform and dominates \(\mathbf k_1\). The second inequality in (6.5) needs exactly \(N_2>n+2N_1\).
- **Coordinates \(x=\mathsf N^Ty\) (Lemma 15).** The frequencies become \(\mathsf Nz\), the labels become \(\mathsf N^{-T}(g-g_i^0)\) and have size \(O(R_0)\), and (10.7) is exact. The heat semigroup is the standard one in \(y\). Both sides of (10.6) get the same factor. The separation becomes \(\frac s2\), and this is enough for the stopping time.
- **Exponents of Theorem B.** All are right: \(\mu_0^{a_*}=R_0^{3\alpha_*}\), \(\mu_0^{-1}Z^{2-p}\le R_0^{3\alpha_*}\), \(\mu_0^{-n}Z^{2n(1-a)}\le R_0^{-1/5}\). After multiplication by \(R_0^{-\alpha_*}\) the terms with \(K\) that do not contain \(\varpi\) have the powers \(2\alpha_*>0\) and \(\frac45-\alpha_*>0\) of \(R_0\).

### 5.2 The places where I looked for an error first

- **Symbols that depend on \(\omega\).** Each use of Lemma 3 has a common majorant, or it is of type (b) or (c). F6 is the only place where the reason given does not work.
- **Additivity of the mass.** Windows, slots, averages and suprema are components of one wave. So the masses are sums over \(\theta\) with bounded multiplicity: (6.3), Sections 9.2, 9.3 and 10.1, (10.5).
- **Lemma 10.** On the line in the direction \(e_j\) the limits are polynomials, because (5.2) fails for every \(i\), and they are not constant, by the definition of \(\mathcal B_j\). In the case \(G_0>0\) all factors of the product are nonnegative polynomials, so the growth of one factor cannot be cancelled by another one. The exponent varies along the sequence, and all bounds are uniform in it.
- **Lemma 11.** The layers are defined by \(\mathfrak m\) only. The pointwise bounds \(\sum_A\mathbf 1_{A_-}\le1\) and \(\sum_Ax_A\mathbf 1_{A_+}\le\log2+\frac12\) hold for every label, so they can be integrated against both measures.
- **Lemma 13.** The integral over \(\varsigma\) gives the same constant on both sides. The factor \(\sigma^{q-1}\) is right, and the sum over the layers converges.
- **Section 8.** All four inequalities in (8.1) follow from the definition of the classes. The total power of \(S\) in the main part is \(0\).
- **Lemma 14.** All \(r+1\) functions satisfy (W1) to (W4) after one common linear change of variables, with the same \(s'\) and the same \(B_{\rm new}\). The norm \(\|\cdot\|_*\) does not increase. The factor \(C_\delta\) appears only in front of \(M_{r+1}\).
- **Section 10.** For \(r=n\) and \(p\ge p_*\) the condition \((r-1)p<2r\) fails. It is used from Lemma 9 on, and Section 10 uses only the results before that lemma.

## 6. The introduction: what was known and what is new

I compared each statement with the quoted paper. Everything not listed as a correction is right.

| Statement of the paper | Source | Result |
|---|---|---|
| Question and quotation; (1.2); the case \(p=\frac{2n}{n-1}\) due to Bourgain | [BD15] p. 1 and 2 | right, word for word; regions: F1; reference: R24 |
| \(n=2\), \(2\le p<6\), same caps; weak type form; interpolation | [Du26a] Theorems 1.1 and 1.2, Section 5 | right |
| \(n=2\), \(p=6\): power of the logarithm; sharp power \(\frac16\) | [GMW24] Theorem 1.1, [Du26b] Theorem 1.1 | right |
| \(n=3\), \(p=4\): power \(\frac14\); \(\frac{p-2}{2p}\) for \(2<p<4\) | [LX26] Theorems 1.1 and 1.2, [OR26] Corollary 1.4 | right |
| Conjecture for all \(p<p_c\) | [GMW24] Introduction, [OR26] Conjecture 1.1 | right |
| Exponential sums | [DFGGL26] Corollary 1.2, [Yan26] Theorems 1.5 and 1.7, [Wan26] Theorem 1.1 | right, except for F2 |
| What is taken from Yang and Wang | [Yan26] Sections 6 and 7, [Wan26] Sections 2 to 6 | right, except for F3 |
| What is new | | right after F4, F5 and R5 |

- **The name.** The author of [Du26a] and [Du26b] is Jiahan Du. "J. Du" in the paper is right; "B. Du" in the request is a slip.
- **\(n=2\).** Theorem A gives \(2\le p<4\). This is contained in Du's theorem, as the paper says. The paper claims nothing new for \(n=2\).
- **\(n\ge3\).** A search of about 20 minutes on 29 December 2026 (arXiv, Hexagon, Zenodo, OpenAlex) found no earlier estimate with a constant for any \(p>2\). So the sentence "we know of no earlier result" can stay. The closest earlier bound that the paper does not mention is Temur's, see R2.

## 7. Computations

`recheck_exact.py` uses only integers, fractions and symbolic algebra. All tests pass:

- (3.3) and (3.4) for 55 waves; the conditions of Lemma 7 for 3000 choices of the parameters; the centres and the partition in Corollary C for 4000 values of \(\rho\);
- the exponents in the proof of Proposition 1, and \(\frac{p-2}{2p}\) in Section 1.3;
- the second derivative behind (4.10), the Hessian in Lemma 8, the splitting in Lemma 13;
- the formula after (5.13) and the Gaussian factors in Sections 5.3 and 5.4;
- (7.2) and the strip before (7.4), 175 cases;
- (8.1) and the exponents of (7.6), (8.4), 8.2 and 9.3;
- all of Section 9 for 420 waves with \(2\le n\le6\) and all \(r<n\);
- (10.7) and \(x=\mathsf N^Ty\) for 300 components; the exponents of Section 10 for \(3\le n\le400\); the gap conditions in the proof of Theorem B for \(3\le n\le3000\);
- the five grids, and Lemma 11(b) on 480 random trees: the largest sums are \(0.737\), \(1\) and \(0.718\), the bounds are \(1\), \(1\) and \(\log2+\frac12\).

`recheck_flow.py` and `obs_lemmas.py` use floating point numbers. They are observations and no proof:

- (4.3) holds with relative error \(3\cdot10^{-10}\), and (10.8) in the coordinates \(y\) with \(10^{-10}\). For \(\eta=0.3\) an explicit \(\varphi\) with \(\mathsf h=400\) satisfies (10.1) to (10.3).
- Lemma 3(c) in dimension one: the quotient of the two sides stays below \(1.84\) for 1 to 40 occupied cells.
- A model of Lemma 13 with 4, 16 and 64 parents: the quotient stays below \(0.42\) and decreases with the number of parents.

## 8. What I did not check

- The proofs in the quoted preprints. The paper does not need them; I compared only statements and methods.
- Standard facts used without proof: interior estimates for the heat equation, distributions supported in a hyperplane, Peetre's inequality. I know them, but I did not look them up.
- Whether the result is new, beyond the search in Section 6.
- The history in the Provenance, except for the sentences about my own audit. These are right.
- All checks come from AI agents of one kind, which can share a blind spot. For a human reader the best places to start are Lemma 10, Lemma 13, Lemma 14 and Section 10.

## 9. Files

Files of the audit (those that are public are in `checks/`): this report; `recheck_fixes.py` (all replacements, applied to copies); `recheck_exact.py`, `recheck_exact.out`; `recheck_flow.py`, `recheck_flow.out`; `obs_lemmas.py`, `obs_lemmas.out`.
