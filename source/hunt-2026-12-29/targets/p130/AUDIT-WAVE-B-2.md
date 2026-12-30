*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. It is the second report of the author of `AUDIT-WAVE-B.md`. The objects are the changes from version 9 to version 10 of `NOTE-WAVE-RANDOM-POTENTIAL.md`. The fixes 1 and 2 are made in the published version. sha256 of the original report: bb1cd003e0d76daa66f6430a5bf64a34ab20b53a2eaa5d187b4d295839017a85.*

# Audit of `NOTE-WAVE-RANDOM-POTENTIAL.md`, second reading: the changes after version 9

30 December 2026. Objects: version 10 of the note (sha256 `52f210541052629a53b78764af4f890ef57d45284e941c8954bd12d0dbf61425`) and the author's list of changes (sha256 `d01ecdaf697b1f0153e6492cd41af209d0fb663e1eeb4f311bb5b83020439bd3`). Line numbers refer to version 10.

## 1. Result

**The new proofs are correct. I found no gap and no error in them.** Two sentences need a small change of wording (fixes 1 and 2 in part 2). They do not affect a proof.

| Item of the list | Subject | Verdict |
|---|---|---|
| Section 1, items 2 and 22 | 1.3 item 1, the basis of the cycles | VALID |
| item 3 | 1.3 item 3, first order formula | VALID |
| item 5 | 1.4, last sentence | VALID WITH MINOR FIXES (fix 2) |
| items 6, 7, 8, 20 | the new seminorm, Proposition 5.2(c) | VALID |
| item 9 | (6.3) | VALID |
| item 10 | Lemma 6.1 | VALID |
| items 11 and 17 | Lemma 7.1 | proofs of (a) and (b) VALID; hypotheses VALID WITH MINOR FIXES (fix 1) |
| items 12 and 21 | Corollary 2, measurability | VALID (optional wording in part 2) |
| item 13 | Corollary 2(b) | VALID |
| items 14, 15, 18, 19 | the same arguments for Theorems 3 and 4 and Corollary 3 | VALID |
| Section 3, item 1 | Theorem 5, last sentence | VALID |
| item 2 | C.4, (c) | VALID |
| item 3 | C.4, disjoint tori and corollaries | VALID WITH MINOR FIXES (fix 1) |
| item 4 | C.5, Remark 1 | VALID |

A program applied all replacements of Sections 1 and 3 of the list to version 9. The result is version 10, byte for byte. So the note contains no unlisted change.

## 2. Replacement texts

**Fix 1. Lemma 7.1, hypotheses (line 888).** C.4 applies the lemma to the tori of Theorem 5. These have the property (vi′), not (vi). The proof does not use (vi). It uses (i), (ii), (iii), (6.3) and that \(\mathcal K\) is a homeomorphism onto its image.

*Old:* they have the properties (i)–(vi) of Theorem 1 and satisfy (6.3).

*New:* they have the properties (i)–(v) of Theorem 1 and satisfy (6.3).

**Fix 2. Section 1.4, last sentence (line 111).** "All these tori" follows Corollary 2(b), where the amplitude \(A_i\) varies, too. Lemma 7.1(b) compares only tori for the same \(\mu\) and \(G\). For two different amplitudes the sequences \(A_iI_j\) and \(A_{i'}I'_j\) can coincide, and then it is not proved that the two tori are different.

*New:* In fact, for fixed \(v\) and \(\mu\) *all* the tori of Theorem 1 which belong to different sequences \((I_j)\) are disjoint: if \(|\mu|\) is small and \(v\) belongs to the sets \(\mathcal G\) of two such sequences, then the two tori have no common point (Lemma 7.1(b)).

*Optional addition after the paragraph "Scaling" in Section 7:* "Lemma 7.1(b) holds also for two tori of (1.2) with \(\mu=1\) which come from different small amplitudes \(A,A'\) and sequences \((I_j),(I'_j)\), where \(v\) belongs to both sets \(\mathcal G\): if they have a common point, they are equal, and \(AI_j=A'I'_j\) for all \(j\). The proof is the same, because the coordinates (1.3) are linear and (7.1) does not change if \(\check{\mathbf q}\) is multiplied by a positive number."

**Optional wording. Corollary 2, measurability (line 910).** The decisions at the level \(n\) presuppose those at the lower levels, and the coefficients are \(C^1\) on each single box. One may write: "so there are finitely many patterns of decisions at the levels \(0,\dots,n\) (which classes are bad for which box, which boxes belong to \(G_n\)); by induction on \(n\), each is given by inequalities for functions which are Borel in \(\mathfrak a\). On each box and on the set of one pattern all coefficients are \(C^1\) in \(v\) and, …"

## 3. The points of special care

Let \(S_j\) be the set of the finitely supported \(l\) with \(\operatorname{supp}l\not\subset\{1,\dots,j-1\}\).

**(7.1) from (6.3).** Let \(\delta=C|\mu|^{1/15}<1\), let \(a=|\mathbf q_{j,-\mathbf e_j}-I_j^{1/2}|\), and let \(b\) be the sum of \(|\mathbf q_{j,l}|\) over the \(l\in S_j\), \(l\ne-\mathbf e_j\). By (6.3) \(a+b\le\delta I_j^{1/2}\), so \(|\mathbf q_{j,-\mathbf e_j}|-b\ge(1-\delta)I_j^{1/2}>0\). The inequality is strict, and the condition on \(\mu\) does not depend on \(j\). The coefficient at \(-\mathbf e_j\) is even larger than the *sum* of the others. This is the property which 1.3 item 1 states.

**The automorphism of \(\mathbb T^{\mathbb N}\).** \(\{t\check\omega\}\) is dense, because it is the image of the dense set \(\mathsf w(0)+\{t\omega\}\) under the homeomorphism \(\mathsf w^{-1}\). We have \(\mathsf a(t\check\omega)=t\omega\) for all real \(t\). The function \(\mathsf a(\theta+\theta')-\mathsf a(\theta)-\mathsf a(\theta')\) is continuous on \(\mathbb T^{\mathbb N}\times\mathbb T^{\mathbb N}\) and vanishes on the dense set \(\{t\check\omega\}\times\{t\check\omega\}\), hence everywhere. \(\mathsf a\) is bijective because \(\mathsf w\) is.

**The dual group.** A continuous character of \(\mathbb T^{\mathbb N}\) is trivial on the subgroup \(\{\theta_1=\dots=\theta_n=0\}\) for some \(n\), because a small neighbourhood of \(1\) in the unit circle contains no nontrivial subgroup. So the characters are the functions \(e^{\mathrm im\cdot\theta}\) with finitely supported \(m\). The map \(l\mapsto l^{\ast}\) is additive, and \(\mathsf a^{-1}\) gives its inverse in the same way. So it is a bijection of the whole group. The formula for \(\check{\mathbf q}_{j,l^{\ast}}\) follows by inserting \(\mathsf w\) into the absolutely convergent series of \(\mathbf q_j\).

**The induction.** The complement is really mapped onto itself. If \(\mathbf e_i^{\ast}=\mathbf e_i\) for \(i<j\), then by additivity the map is the identity on \(H=\{l:\operatorname{supp}l\subset\{1,\dots,j-1\}\}\). A bijection of the whole group which maps \(H\) onto \(H\) maps the complement \(S_j\) onto \(S_j\). On \(S_j\) we have \(|\check{\mathbf q}_{j,l^{\ast}}|=|\mathbf q_{j,l}|\), so the only maximum point of the second function goes to the only maximum point of the first one, i.e. \((-\mathbf e_j)^{\ast}=-\mathbf e_j\). The case \(j=1\), \(H=\{0\}\), is included. With the old index set \(l_j\ne0\) this step would fail: \(\mathbf e_i^{\ast}=\mathbf e_i\) for \(i<j\) does not imply that the set \(\{l_j\ne0\}\) is mapped onto itself.

**From \(t\check\omega=t\omega\) to \(\check\omega=\omega\).** Equality in \(\mathbb T^{\mathbb N}\) means \(t(\check\omega_j-\omega_j)\in2\pi\mathbb Z\), and here it holds for *all* real \(t\). If \(d=\check\omega_j-\omega_j\ne0\), then \(t=\pi/d\) is a contradiction.

**(b): two tori with a common point are equal.** Let \(\mathcal K(\theta_1)=\check{\mathcal K}(\theta_2)\). By the uniqueness of bounded solutions \(\mathcal K(\theta_1+t\omega)=\check{\mathcal K}(\theta_2+t\check\omega)\) for all \(t\). By (ii) both frequency vectors are rationally independent, so the closure of this one orbit is \(\mathcal K(\mathbb T^{\mathbb N})\) and also \(\check{\mathcal K}(\mathbb T^{\mathbb N})\). After this (6.3) for \((\check I_j)\) gives (7.1) for \(\check{\mathcal K}\), (a) gives a translation, and (iii) gives \(\check I_j=I_j\), because (iii) holds for all values of the other angles.

## 4. The other items

**Seminorm and Proposition 5.2(c) (items 6, 7, 8, 20).** If \(l'+l''\in S_j\), then \(l'\in S_j\) or \(l''\in S_j\); this is the product rule. Also \(S_j=-S_j\), which is needed for \(\overline{\mathbf q'}\).

* For \(k\ge j\) the bound \(2\min\{I_k^{1/2},I_j^{1/2}\}\) holds as soon as \((1+C|\mu|^{1/15})\sqrt2\le2\).
* For \(k<j\) the vector \(-\mathbf e_k\) is not in \(S_j\). Every \(l\in S_j\) has an entry \(l_i\ne0\) with \(i\ge j>k\), and it is also an entry of \(l+\mathbf e_k\). So (5.9) applies as stated.
* From (5.11) on the proof uses only these bounds and the product rule. I checked both cases \(n_1(\gamma)\ge j\) and \(n_1(\gamma)<j\) again.

**(6.3) (item 9).** Fatou's lemma along the subsequence, for \(N\ge j\), with \(C\) independent of \(N\). All uses of (6.3) in the text remain covered. In (iv) the coefficients at \(-\mathbf e_j\) and \(\mathbf e_j\) are needed, and both vectors are in \(S_j\).

**First order formula (item 3).** I derived it again by hand and checked it in exact rational arithmetic. For odd \(j\ge5\) the term of order zero vanishes, only the four indices occur, and the error is at most \(16j^{-3}\max|v_i|\). The maximum over the four indices is right. The version which I proposed in the first audit, with the maximum over all \(i\), was too weak.

**Corollary 2(b) (item 13).** For \(\mathfrak a\ne\mathfrak a'\) the two sequences are different, so Lemma 7.1(b) applies with \(\tilde G\) and \(\mu=A_i\). The coefficients of \(\tilde G\) are bounded by \(1\) for all \(i\), so one threshold for \(A_i\) is sufficient. A set of positive measure is uncountable, because points have measure \(0\). The scaling is injective, so the scaled tori are disjoint, too.

**Theorem 3 (item 14).** In A.4 \(\rho=e^Ar_0\), so \(R=e^{-1}r_0\) is the same number as before, and the proof of 5.2(c) does not change. Lemma 7.1 uses of the potential only that it is bounded (Gronwall) and that \(\lambda_j>0\), which is (P). In Remark 3 of A.4 the constants depend on \(\eta\), but \(\eta\) is fixed when \(i\to\infty\); so the new proof of Corollary 2(b) works there, too.

**Theorem 4 (items 15, 19).** \(I_i\le2I_j\) for \(i\ge j\) follows from (B.1), because \(\mathsf h\) is increasing. I derived the passage with \(C_7\) again in both cases; the bound \(4(2C_7)^{|\gamma|}I_j^{1/2}j^{3/2}\Pi(\gamma)^{-3/2}\) is right.

**Corollary 3 (item 18).** \(V\ast\) has norm at most \(\tau\) on \(L^2\), so the energy estimate for the difference of two bounded solutions holds. Sections 3 to 5 do not change, and with them the new form of 5.2(c) and (6.3).

**Appendix C (Section 3, items 1 to 4).** For \(\lambda\in S_j\) one has \(\mathsf V_k(\lambda)\ge(I_k/(2I_j))^{1/2}\), and (C.11) for the index \(k\) (not \(j\)) gives the bound \(\sqrt2\,C|\mu|^{1/15}I_j^{1/2}\) for the sum of \(|\mathbf q'_{k,\lambda}-I_k^{1/2}\delta_{\lambda,-\mathbf e_k}|\) over \(S_j\). So \(|\mathbf q'_k|_{[j]}\le(\sqrt2+C|\mu|^{1/15})I_j^{1/2}\le2I_j^{1/2}\) for all \(k\). The display with \(C_6\) and (C.8) then give \(C|\mu|I_j^{1/2}\), because the factors \(j^{3/2}\) and \(j^{-3/2}\) cancel. Lemma 7.1 needs only (i)–(iii) and (6.3), and these are proved in C.4. Remark 1 in C.5 follows from (5.9) and Fatou's lemma.

**Measurability (items 12 and 21).**

* *Finiteness.* For fixed \(N\) all vectors \(l\) have \(N\) entries. A class with \(|c_{\rm low}|\le K_n\) contains finitely many admissible \(l\), and there are finitely many such classes and boxes.
* *Decisions.* Whether a class is bad is decided at the centre \(v_{\ast}\) of the box of generation \(n+1\). So this is a finite number of inequalities for functions of \(\mathfrak a\) alone. \(m_0\), the boxes, \(J_n\), \(n_i\) and \(\gamma_i\) do not depend on \(\mathfrak a\).
* *Coefficients.* By induction on the level they are convergent series of products and quotients of functions which are \(C^1\) in \(v\) and Borel in \(\mathfrak a\). The divisors satisfy \(|l\cdot\omega|\ge\frac{11}{12}\chi_n\) for the classes which are not bad. A function which is continuous in \(v\) and Borel in \(\mathfrak a\) is jointly Borel.
* *Conclusion.* The norms are countable sums and suprema, \(\omega\) is a limit, and (5.7) and the upper limit over \(N\) are countable operations. So \(\mathcal G_N\) and \(\mathcal S(\mu)\) are Borel sets.

## 5. Computations

The first two rows are exact. The others are floating point computations for truncated systems: evidence, not proof.

| Test | Outcome |
|---|---|
| All replacements of Sections 1 and 3 applied to version 9 | equal to version 10 |
| Item 3, rational arithmetic, all odd \(5\le j\le201\) and \(j=401,801,1601\) | only the four indices occur; error at most \(12.5\,j^{-3}\max\lvert v_i\rvert\) |
| Proposition 5.2(c), 4 modes, actions down to about \(10^{-12}\), \(\mu=10^{-3},10^{-4},10^{-5}\); 14 of 18 runs converged and are counted | left side at most about \(0.4\lvert\mu\rvert I_j^{1/2}\) for \(j=1,\dots,4\), while the sum over the excluded \(l\) reaches \(24I_j^{1/2}\) |
| Lemma 7.1(a), 3 modes, 12 runs, all 135408 matrices in \(GL(3,\mathbb Z)\) with entries between \(-2\) and \(2\) as changes of the angles | in every run only the identity has the property (7.1) |
| The same with the old index set \(l_j\ne0\) | in 6 of the 12 runs the exchange of \(\theta_1\) and \(\theta_2\) has the property as well |

The last row suggests that the larger index set of item 6 is really needed for Lemma 7.1(a), and not only convenient.

## 6. What this does not cover

I read Section 1, items 1, 4, 16, and Section 3, items 5 to 8, but did not check them. I did not check Section 2 of the list (on an addendum to [B]). Theorem 2, Lemma 5.1, Theorem 2′ and Lemmas C.1 to C.4 are used as stated.

The programs `check_changes_mechanical.py`, `check_v10_item3.py`, `check_v10_prop52c.py`, `check_v10_lemma71.py`, `check_v10_swap.py` (the last three need `check_torus.py` of the first audit) are in `checks/wave-audit-b`. The first one needs the author's list of changes, which is not published.
