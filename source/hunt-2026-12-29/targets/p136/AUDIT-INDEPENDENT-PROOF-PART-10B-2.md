*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of the independent proof (now `INDEPENDENT-PROOF-PART-10B.md` and `INDEPENDENT-PROOF-PART-10B-2.md`), Section 2 and Section 3.4 with Remarks 3.2 and 3.3. All six remarks are carried out in the published version. sha256 of the original report: d03c35d6e95243e50a5fa8f83656f46a638cbc0448e82675268151993b56e6c8.*

# Audit 2 of `INDEPENDENT-PROOF-PART-10B.md` (v1): Section 2 and Section 3.4 with Remarks 3.2, 3.3

Auditor 2, an AI agent, 31 December 2026.
Object: 72036 bytes, sha256 `6c5587a14833d03066db8c660a9c16b3a456381179fe378769a17af5932a5260` (checked before reading).

## 1. Verdict

**My part as a whole (Section 2, Section 3.4, Remarks 3.2 and 3.3): VALID.**

I re-derived every line and found no error and no gap. The six remarks in Section 3 concern wording only; no proof depends on them. For the step that I consider the most critical (Proposition 2.6, the energies for Benjamin–Ono) I give in Section 4 a complete second proof by a different method. It is shorter, does not use the count (a)–(g), and does not use the Birkhoff map.

| Statement | Verdict |
|---|---|
| Lemma 2.1 (a), (b), (c) | VALID |
| Lemma 2.2 (i), (ii) | VALID |
| Lemma 2.3 (local solution, blow-up in $`H^2`$) | VALID |
| 2.2 (definition of energy), Lemma 2.4 | VALID |
| Proposition 2.5 (KdV) | VALID |
| Proposition 2.6 (Benjamin–Ono) | VALID |
| 3.4: constants, (3.2), (3.3), continuity argument, (3.4) | VALID |
| Application of Lemma 3.1 and of Theorem 1 in 3.4 | VALID |
| Theorems 2 and 3, given Theorem 1, Lemma 3.1, (Φ1)–(Φ3) and 3.3 | VALID |
| Remark 3.2 | VALID |
| Remark 3.3 | VALID |

Taken as given: Theorem 1, Lemma 3.1, (Φ1)–(Φ3), 3.3. I read them once and saw no error, but I give no verdict on them.

I did not read the other proof of the same statements, the reports of its auditors, or any other report on this text. I do not know the text on strict concavity from an earlier audit (my earlier audits were on Parts 4 and 5).

## 2. Line-by-line check, in the order of the special points

**(a) Lemma 2.1.**
- *Part (a).* $`j=r`$ is trivial. For $`1\le j\le r-1`$ we have $`q_j=2r/j>2`$, so $`s\mapsto s|s|^{q_j-2}`$ is $`C^1`$ and the integration by parts is legitimate. The three Hölder exponents add up to 1; for $`j=1`$ the factor $`N_0`$ is the sup norm.
- All $`N_j>0`$: if $`\partial^jv=0`$, the periodic function $`v`$ is a polynomial, hence constant, and this case is excluded.
- With $`a_j=j(r-j)/2`$ one has $`a_{j-1}+a_{j+1}-2a_j=-1`$. So $`\log N_j-a_j\log C_*`$, $`C_*=2r-1`$, is convex on $`0\le j\le r`$, and $`a_0=a_r=0`$. This gives (a) with $`C_r=\max_jC_*^{a_j}`$. Complex $`v`$: real and imaginary part.
- *Part (b).* A factor of order 0 costs one power of $`\|v\|_\infty`$. For the others the Hölder exponents satisfy $`\sum\beta_i/2r\le1`$, which suffices for a normalized measure, and every $`1-\beta_i/r\ge0`$. Correct also if all orders are 0.
- *Part (c).* Correct. The terms $`j=0`$, $`j=k`$ are immediate, and the lower derivatives are the same statement with smaller $`k`$.

**(b) Lemma 2.2.** The only term that Lemma 2.1(b) does not cover is $`f_u\partial^{m+1}u`$, and it is integrated by parts.
- $`\alpha\ge1`$: all $`\alpha_i\le m`$, total order with $`\partial^mu`$ at most $`2m`$.
- $`\alpha=0`$, $`b\ge2`$: in $`v=u_x`$ the orders are $`\alpha_i-1`$ and $`m-1`$, all $`\le m-1`$, with sum $`2m-b\le2(m-1)`$.
- $`m=2`$: $`(\alpha_i)=(2,1)`$ gives orders $`1,0,1`$, sum $`2\le2`$; $`(1,1,1)`$ gives sum $`1`$.
- $`m=3`$: $`(3,1)`$ gives $`2,0,2`$, sum $`4\le4`$; $`(2,2)`$ gives $`1,1,2`$, sum $`4\le4`$; $`(2,1,1)`$ gives sum 3; $`(1,1,1,1)`$ gives sum 2.
- I enumerated all 1256 terms for $`2\le m\le12`$ by program: no violation.

**(c) Lemma 2.3.**
- $`\Pi_N`$ commutes with $`P`$ and $`\partial`$ and is self-adjoint, so the energy identity is exact. $`u^N`$ is real with mean value 0.
- For $`m=2`$ the inequality is $`y'\le G(y)`$ with $`y=\|\partial^2u^N\|^2`$ and $`G`$ continuous, non-decreasing, independent of $`N`$ and of $`\varepsilon\in[0,1]`$. So $`T_1`$ depends only on $`\|u_0\|_{H^2}`$ and $`f`$.
- For $`m\ge3`$ the coefficient depends only on the bound already obtained and the inequality is linear in $`\|u^N\|_{H^m}^2`$. So all norms are bounded on the *same* interval $`[0,T_1]`$; this gives persistence of smoothness up to $`T_{\max}`$.
- Uniqueness: $`2\langle\partial(cw),w\rangle=\langle c_xw,w\rangle`$ is correct.
- Blow-up: if $`\liminf_{t\to T_{\max}}\|u(t)\|_{H^2}<\infty`$, one restarts at a time close to $`T_{\max}`$ with a uniform $`T_1`$ and extends the solution. So the limit, not only the upper limit, is $`\infty`$.

**(d) 2.2 and Lemma 2.4.** By linearity of $`dℰ(u)`$ and (P1), $`\frac d{dt}ℰ(u)=\varepsilon\,dℰ(u)[\partial(f(x,u))]`$. One gets $`\|u(t)\|_{H^m}^2\le C(1+y(0))e^{C_1T_0}`$. Here $`C,C_1`$ depend on $`m,M,f`$, and $`y(0)`$ is bounded in terms of $`R`$ and $`M`$; neither $`\varepsilon`$ nor $`T`$ enters.

**(e) Proposition 2.5 (KdV).** Checked by hand and by exact computation in the ring of differential polynomials with integer coefficients (`kdv_exact.py`):
- (2.2) is a polynomial identity in $`\eta`$ and the jets of $`v`$ and $`v_t`$. $`1+\eta\partial+2\eta^2v`$ is injective on formal power series (lowest coefficient).
- $`v_j`$ has weight $`j+2`$ and linear part $`(-1)^j\partial^ju`$ ($`j\le12`$).
- For $`m=2,3,4,5`$: $`\int v_{2m+2}=-\sum_{i+k=2m}\int v_iv_k`$. The quadratic part of $`ℰ`$ is $`\int(\partial^mu)^2`$. In $`Q_m`$ one has $`\sum\alpha_i=2m+4-2d\le2m-2`$. The integrations by parts of the text lead to orders $`\le m-1`$ without changing the functional, and (P1) holds exactly.
- As a sample, $`ℰ_3=\int(u_{xxx}^2+14uu_{xx}^2+70u^2u_x^2+14u^5)`$.
- (P3): Lemma 2.1(b) with $`r=m-1`$ needs $`\sum\alpha_i\le2(m-1)`$: true. Then $`\|\partial^{m-1}u\|\le C(M)\|\partial^mu\|^{(m-3)/(m-2)}`$, exponent $`<1`$.
- (P2): the orders are $`\alpha_i+1\le m`$ and $`\alpha_l\le m-1`$, the total is at most $`2m-1`$. Correct.

**(f) Proposition 2.6 (Benjamin–Ono).**
- *(P1).* $`L_u1=-\Pi u`$ for mean value 0, so $`ℰ(u)=\|L_u^{m+1}1\|^2=\sum\lambda_n^{2m+2}|\langle1,f_n\rangle|^2`$. I read [GK] at the places cited. Equation (1.1) and the sign of $`ℋ`$ agree with 2.1; the eigenvalues are simple (Proposition 2.1). (3.13) reads $`\lambda_n=n-\langle u|1\rangle-\sum_{k>n}\gamma_k`$, and Corollary 3.1 gives $`|\langle1|f_n\rangle|^2`$ as a function of the $`\lambda_p`$ and $`\gamma_p`$. So for mean value 0 the energy is a function of the $`\gamma_k`$ alone. (8.5) gives the conservation of $`\gamma_k`$. The quotations are correct.
- *(2.3).* True in all sign cases.
- *Counts (a)–(g).* I recomputed every exponent and every range condition ($`j+k\le m`$ in (b), $`\le m-1`$ in (d), $`\le i`$ in (e)), by hand and by program for all $`3\le m\le30`$ (366149 checks, no violation). In particular:
  - $`\varrho=-1`$ ($`i=m-1`$): in (e), $`x=k-1\le k+\varrho`$ holds with equality.
  - $`i=0`$ in the $`L^2`$ part of (2.5): (2.3) with $`z=m-3`$ would fail because $`y=m-2>z`$. The text treats $`i=0`$ separately, and this is needed. The separate estimate $`\|u\|_\infty\|w_{m-1}\|\preceq m-3`$ is correct.
  - Small $`k`$: all exponents enter as $`\max(\sigma,0)`$, and (2.3) covers this.
  - (2.4): $`i+\varrho=m-2`$ gives exactly $`CA`$.
- *(P3), $`m=3`$.* The exponent is 0, i.e. $`\|r\|\le C`$: from $`i=0`$: $`\|u\|_\infty\|w_2\|\le C`$; from $`i=1,2`$: $`z=0`$. Then $`ℰ^{1/2}\ge\|D^m\Pi u\|-CA^\theta`$ with $`\theta<1`$ gives the lower bound in (P3).
- *(P2).* The derivative $`dL_u^m=-\sum_{i+j=m-1}L_u^iT_vL_u^j`$ and the sign in the display are correct. Moving one $`D`$ from $`\Pi v`$ to $`r`$ is legitimate and uses $`\|v\|_{H^{m-1}}\preceq m-2`$, $`\|r\|_{H^1}\le CA`$. $`2\,\mathrm{Re}\langle D^m\Pi v,D^m\Pi u\rangle=\langle\partial^{m+1}[f(x,u)],\partial^mu\rangle`$ is correct.

**(g) Section 3.4.** The constants are chosen in this order; each depends only on earlier ones:

| Constant | depends on |
|---|---|
| $`𝒞=T^\infty\cdot\Phi(ℬ_R)`$, then $`M,\delta_0`$ | $`p,R`$ |
| $`R'`$ (Lemma 2.4 with $`m=p`$, $`R`$, $`T_0`$, $`M+1`$) | $`p,f,R,T_0`$ |
| $`B=T^\infty\cdot\Phi(ℬ_{R'})`$, $`K=I(B)`$ | $`p,R'`$ |
| $`\delta_1`$ from (3.3) | $`K,\delta,\delta_0`$ |
| $`\varepsilon_0`$ (Theorem 1 for $`B,T_0,\delta_1`$) | $`p,f,R,T_0,\delta`$ |

- *No circularity.* $`M`$ is defined by the small set $`𝒞`$ (radius $`R`$), not by $`B`$. $`R'`$ does not depend on $`\delta`$, as Theorem 2 claims.
- *(3.2)* is correct: $`𝒞`$ is compact in $`h_{5/2}`$ because $`p-\frac12\ge\frac52`$, and $`\Phi^{-1}:h_{5/2}\to H_0^2`$ is continuous by (Φ1) with $`m=2`$.
- *(3.3)* is correct: $`K`$ is compact in $`E_{2p-1}`$, and the inclusion into $`E`$ is continuous and injective ($`2p-1\ge5\ge2s'`$).
- *Lemma 3.1* needs $`B`$ compact in $`h_{5/2}`$ and rotation invariant: true. *Theorem 1* needs $`B\subset h_{s'}`$ compact, invariant, with (H1)–(H3), and a solution on $`[0,T]`$, $`T\le T_0/\varepsilon`$, with values in $`B`$. All this holds for every $`T<T^\sharp`$.
- $`\theta\cdot z(0)\in𝒞`$, because $`u_0\inℬ_R`$. $`(|z_n(t)|-|z_n(0)|)^2\le\big||z_n(t)|^2-|z_n(0)|^2\big|`$ holds because $`|a-b|\le a+b`$ for $`a,b\ge0`$; it is true also when one of the numbers is 0. $`5\le2p-1`$.
- $`T^\sharp>0`$: $`\|u_0\|_{H^2}\le M<M+1`$ and continuity. If $`T_{\max}\le T_0/\varepsilon`$, then $`T^\sharp<T_{\max}`$ by Lemma 2.3. The improved bound $`M`$ holds up to and including $`T^\sharp`$ by continuity, so the interval can be enlarged: a contradiction. The same argument gives $`T^\sharp=T_0/\varepsilon`$.
- *Smooth data.* This is said in Theorem 2, in Theorem 3 ("the same statement"), in 3.4 and in Section 5 ("Data are smooth and bounded in $`H^p`$"). No sentence claims more.

**(h) Remarks 3.2 and 3.3.**
- Remark 3.2: $`z(t)`$ and $`\theta\cdot z(0)`$ both lie in $`B`$ (since $`R'\ge R`$), their distance in $`h_{p-1/2}`$ is at most $`\min(\delta,\delta_0^2)^{1/2}`$, and $`\Phi^{-1}`$ is uniformly continuous on $`B`$.
- Remark 3.3: $`\sigma=\frac{\beta-1}2<p`$ is exactly what compactness of $`ℬ_\varrho`$ in $`H_0^\sigma`$ needs, and $`5\le2p-1\le\beta`$. The quoted theorems do cover *real* exponents: [KMMT, Theorem 2.2(ii)] says "for any $`s\ge-1`$" with $`s`$ real, and [GKT, Theorem 1.1] "for any $`s>-1/2`$". For KdV I found a second open source: [KST, Theorem 1.3 (BC1)], "for any $`s\inℝ_{\ge0}`$" (there with another normalization of the coordinates). The only new fact that the remark needs is the continuity of $`\Phi:H_0^\sigma\to h_{\sigma+1/2}`$.

**(i) Tests.** See Section 5.

## 3. Remarks on the wording (optional)

None of these is an error in a proof. The change in no. 1 is the one I would certainly make.

1. **Theorems 2 and 3, Section 0.** "$`\varepsilon\,\partial_xf(x,u)`$" can be read as the partial derivative of $`f`$ in its first argument; the equation would then not be Hamiltonian. 2.1 says that the total derivative is meant. Suggested: write $`\varepsilon\,\partial_x\big(f(x,u)\big)`$ in Theorem 2 and Theorem 3, or add "(total derivative)".
2. **Lemma 2.3, last sentence of the proof.** Suggested: "$`T_1`$ may be chosen as a non-increasing function of $`\|u_0\|_{H^2}`$. If $`\|u(t_k)\|_{H^2}`$ were bounded for some $`t_k\to T_{\max}<\infty`$, the solution could be continued beyond $`T_{\max}`$ from a time $`t_k`$."
3. **Proposition 2.6, (P1).** [GK, (8.5)] speaks of the $`L^2`$ solutions of Molinet and Molinet–Pilod. The text says that for smooth data these are the solutions of Lemma 2.3; this is standard, but no reason is given. Suggested: add the reason (the $`L^2`$ solution is the limit of smooth ones, with a reference; I did not open those two papers), or use the algebraic proof in 4.1 below, which needs no flow and no quotation.
4. **Remark 3.2.** The quantifiers could be stated: "for every $`\kappa>0`$ there is $`\varepsilon_0(\kappa)>0`$ such that for $`\varepsilon\le\varepsilon_0(\kappa)`$ the distance in $`H^{p-1}`$ is at most $`\kappa`$".
5. **Remark 3.3.** Give the places: [KMMT, Theorem 2.2(ii)] (real $`s\ge-1`$) and [GKT, Theorem 1.1] (real $`s>-\frac12`$).
6. **2.1.** $`C_0^\infty`$ usually means compact support. The definition is given, so this is only a matter of taste.

## 4. Second derivation of the critical step (Proposition 2.6)

Notation as in 2.1 and Proposition 2.6; $`A=1+\|u\|_{H^m}`$, $`\|u\|_{H^2}\le M`$. Since $`L_u1=-\Pi u`$ and $`L_u`$ is symmetric on smooth functions,
```math
ℰ(u)=\|L_u^m\Pi u\|^2=\langle L_u^{2m+2}1,1\rangle .\qquad(S1)
```

### 4.1. (P1) from the Lax pair, without the Birkhoff map

Let $`B_u=i(T_{|D|u}-T_u^2)`$ (this operator is in [GK, Remark 2.1]). It is skew-adjoint on $`L^2_+`$ and preserves smoothness. For $`v=ℋ\partial^2u-\partial(u^2)`$
```math
[B_u,L_u]=-T_v,\qquad B_u1=-iL_u^21.\qquad(S2)
```
*Proof.* Use $`[T_a,D]=-T_{Da}`$ and $`ℋ\partial^2u=iD|D|u`$. Then
```math
[B_u,L_u]=-T_{ℋ\partial^2u}+i\big(T_{Du}T_u+T_uT_{Du}-T_{|D|u}T_u+T_uT_{|D|u}\big).
```
Let $`a=\Pi u`$, so $`u=a+\bar a`$, $`Du-|D|u=2D\bar a`$, $`Du+|D|u=2Da`$. The bracket equals $`2(T_{D\bar a}T_u+T_uT_{Da})`$. As $`D\bar a`$ has only negative frequencies, $`T_{D\bar a}T_u=T_{uD\bar a}`$; as $`Da`$ has only positive ones, $`T_uT_{Da}=T_{uDa}`$. So the second term is $`2iT_{uDu}=T_{\partial(u^2)}`$. Finally $`B_u1=i(D\Pi u-T_u\Pi u)=iL_u\Pi u=-iL_u^21`$. ∎

Since $`L_{u+\tau v}=L_u-\tau T_v`$, (S1) and (S2) give
```math
dℰ(u)[v]=\langle[B_u,L_u^{2m+2}]1,1\rangle=-2\,\mathrm{Re}\langle B_u1,L_u^{2m+2}1\rangle=2\,\mathrm{Re}\big(i\|L_u^{m+2}1\|^2\big)=0 .
```
This is (P1), as an algebraic identity for every $`u\in C_0^\infty`$.

### 4.2. (P2) and (P3) by one frequency count

Expand $`(D-T_u)^{2m+2}`$ in (S1). Because $`D1=0`$ and $`\langle Da,1\rangle=0`$, only the words that begin and end with $`T_u`$ remain. With $`s_j=n_1+\dots+n_j`$,
```math
ℰ(u)=\sum_{d=2}^{2m+2}(-1)^d\sum_{a_1+\dots+a_{d-1}=2m+2-d}\ \sum_{\substack{n_1+\dots+n_d=0\\ s_1,\dots,s_{d-1}\ge0}}\ \prod_{j=1}^{d-1}s_j^{a_j}\prod_{i=1}^d\hat u(n_i).\qquad(S3)
```
The term $`d=2`$ is $`\|D^m\Pi u\|^2=\frac12\|\partial^mu\|^2`$.

Let $`n^{(1)}\ge n^{(2)}`$ be the two largest of the numbers $`|n_1|,\dots,|n_d|`$. Since $`s_j=\sum_{i\le j}n_i=-\sum_{i>j}n_i`$, and one of these two sums does not contain the largest frequency,
```math
0\le s_j\le(d-1)\,n^{(2)}.\qquad(S4)
```
For functions $`u_1,\dots,u_d`$ with mean value 0 and $`\sigma\ge0`$, Cauchy–Schwarz in one variable and $`\sum_n|\hat u_l(n)|\le C\|u_l\|_{H^1}`$ give
```math
\sum_{n_1+\dots+n_d=0}(n^{(1)}n^{(2)})^\sigma\prod_i|\hat u_i(n_i)|\le C\sum_{i\ne k}\|u_i\|_{H^\sigma}\|u_k\|_{H^\sigma}\prod_{l\ne i,k}\|u_l\|_{H^1}.\qquad(S5)
```

*(P3).* For $`d\ge3`$ all $`|n_i|\ge1`$ and $`\prod s_j^{a_j}\le C(n^{(2)})^{2m+2-d}\le C(n^{(2)})^{2m-1}\le C(n^{(1)}n^{(2)})^{m-1/2}`$. By (S5) and interpolation between $`H^2`$ and $`H^m`$,
```math
\big|ℰ(u)-\tfrac12\|\partial^mu\|^2\big|\le C(M)\|u\|_{H^{m-1/2}}^2\le C(M)A^{(2m-5)/(m-2)},
```
and the exponent is smaller than 2.

*(P2).* Let $`v=\partial G`$, $`G=f(x,u)`$. The derivative of (S3) replaces one factor $`\hat u(n_i)`$ by $`\hat v(n_i)=in_i\hat G(n_i)`$.
- $`d=2`$: the contribution is $`\langle\partial^{m+1}G,\partial^mu\rangle`$, at most $`CA^2`$ by Lemma 2.2(i).
- $`d\ge3`$: $`(n^{(2)})^{2m+2-d}|n_i|\le(n^{(2)})^{2m-1}n^{(1)}\le(n^{(1)}n^{(2)})^m`$. By (S5) with $`\sigma=m`$ (the mean value of $`G`$ does not occur) the contribution is at most
```math
C\big(\|u\|_{H^m}+\|G\|_{H^m}\big)^2\big(\|u\|_{H^1}+\|G\|_{H^1}\big)^{d-2}\le C(m,M,f)A^2
```
by Lemma 2.2(ii). ∎

This proves Proposition 2.6 again, independently of (2.3), of (a)–(g) and of [GK]. If the author likes, it can replace the present proof; the present proof is correct as it stands. I checked (S1)–(S4) and the derivative of (S3) with exact rational arithmetic on random trigonometric polynomials.

## 5. Tests

Numerical evidence is not proof. The programs and their outputs are in the folder `checks/part-10B-second-audit-2`.

| Program | What it does | Result |
|---|---|---|
| `kdv_exact.py` (exact) | (2.2), recursion, weights, quadratic part, integrations by parts, (P1), orders in (P2) for KdV | all true, $`m=2,\dots,5`$ |
| `bo_exact.py` (exact, Gaussian rationals) | $`dℰ(u)[ℋ\partial^2u-\partial(u^2)]=0`$ for BO; (S1), (S2) | exactly 0 for $`m=0,\dots,6`$; generic directions give non-zero values, the wrong sign of $`\partial(u^2)`$ too for $`m\ge1`$ |
| `second_derivation.py` (exact) | (S3), its derivative, (S4) | true, $`m=1,2,3`$ |
| `orders_check.py` (integers) | all uses of (2.3) and all range conditions; all terms in Lemma 2.2(i) | no violation |
| `bo_p2_limit.py` (extended precision) | second-order part in $`h`$ of $`dℰ(u_0+h)[\partial f]`$, frequencies of $`h`$ in $`[N-8,N+8]`$, $`N\le512`$, $`m=3,4,5`$ | the whole spectrum converges like $`1/N`$ to that of $`\big((m+\frac12)\hat c(n-k)\big)`$, $`c=\frac d{dx}f_u(x,u_0)`$ |
| `bo_p2_stress.py` | same form on all frequencies $`N/2..N`$, $`N\le128`$; search for large values of $`\lvert dℰ\rvert/A^2`$, (2.4), (2.5), (g), (P3) over $`\lVert u\rVert_{H^2}\le M`$, $`M=2,6`$, $`N\le64`$ | no growth with $`N`$ |
| `kdv_p2_and_lemmas.py` | Lemma 2.1(a) with the constant of the proof; Lemma 2.2(i); (P2), (P3) for KdV, $`m=3,4`$, $`N\le128`$ | no violation, no growth with $`N`$ |
| `kdv_flow.py` | perturbed KdV up to $`T_0/\varepsilon`$, $`T_0=0.1`$; drift of the squared gap lengths (approximate actions) with weight $`n^5`$ | 0.0164, 0.0088, 0.0052, 0.0026 for $`\varepsilon=0.4,0.2,0.1,0.05`$ |

- *`bo_p2_limit.py`* is the sharpest test of (P2) for Benjamin–Ono. The predicted matrix comes from $`\langle\partial^{m+1}[f(x,u)],\partial^mu\rangle`$ alone. The text and 4.2 bound all other terms by $`CA^2`$; in the test they are even of lower order at high frequencies.
- *Controls.* The imaginary part of the same pairing, which the text does not claim to be bounded, grows like $`N`$ with the predicted factor $`\hat f_u(n-k)`$. For KdV the direction $`\partial^2f`$ instead of $`\partial f`$ gives growth. In the flow test a friction term of size $`\varepsilon`$ gives a drift that does not decrease with $`\varepsilon`$.
- *Limit of the search.* In `bo_p2_stress.py` the search is less complete for larger $`N`$ (it returns smaller values than for small $`N`$), so this search alone would be weak evidence.
- *Author's programs.* I ran and read `check_conserved.py`, `check_gardner_bo.py`, `check_bo_flow.py`. They test what Section 8 says, and the outputs agree with the numbers given there.

## 6. Literature opened

- [GK] P. Gérard, T. Kappeler, arXiv:1905.01849v2 (4 November 2019): (1.1), Theorem 1, (2.1), (2.2), Remark 2.1, Proposition 2.1, (3.13), Corollary 3.1, Proposition 8.1 with (8.3)–(8.5), Appendix A.
- [GKT] P. Gérard, T. Kappeler, P. Topalov, arXiv:2109.08988v1 (18 September 2021): equation (1), Theorem 1.1.
- [KMMT] T. Kappeler, A. Maspero, J.-C. Molnar, P. Topalov, arXiv:1502.05857v1 (20 February 2015): Introduction, Theorems 2.2 and 2.3.
- [KST] T. Kappeler, B. Schaad, P. Topalov, *Qualitative features of periodic solutions of KdV*, arXiv:1110.0455v4 (14 June 2013): Theorem 1.3.

Not opened: Kappeler–Möhr–Topalov, Selecta Math. 11 (2005) (the source of [KMMT, Theorem 2.2]; the author says that it was not opened for the text either), Molinet (2008), Molinet–Pilod (2012).
