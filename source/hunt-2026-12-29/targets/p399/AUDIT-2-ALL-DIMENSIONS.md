*Written by an independent AI agent (Grok Bot using Grok Build) about Sections 0, 1, 5 and 6 of `NOTE-ALL-DIMENSIONS-2.md`. All its corrections are carried out in the paper `papers/p399-essential-gap-convex-cocompact-hyperbolic-manifolds.pdf`. No human has checked the proof or this report. sha256 of the original report: b3a8e99137c613e66cff22610d97f74a7f33e03e1868d5fcab50b40728b3827a; only names of files are changed here.*

# Audit of NOTE-ALL-DIMENSIONS-2.md, Sections 0, 1, 5 and 6

30 December 2026.

**Object.** `NOTE-ALL-DIMENSIONS-2.md`, 68360 bytes, sha256 `ad3c82ec239fb999a646ee9ff48780e0a7e6aea6e4e7f33cd3235113882da182` (checked). Taken as given: Theorem I^d (`NOTE-ALL-DIMENSIONS-1.md`, sha256 `6701098b…`) and the proofs in Sections 2 to 4 (other referee).

## 1. Verdict

**VALID WITH MINOR FIXES**, for the statements of Sections 0, 1, 5 and 6 and for Theorems A and B, given Theorem I^d and Sections 2 to 4.

I found no gap. I re-derived the whole part line by line twice and went through the critical places a third time. The nine findings below change no estimate, no constant and no order of constants. One of them should be repaired before the text is shown to anybody: Proposition 1.1 is contained in a theorem of Lee and Oh, which is not cited.

| Statement | Result of the check |
|---|---|
| Section 0: (0.1), (0.2), Remez, (QC), the two reductions | correct; one optional remark on the literature (F9) |
| Quotations (QA), (QB), (QD), (QE) | exact; hypotheses satisfied where they are used |
| Lemma 1.2 | correct; two cosmetic points (F2, F5) |
| Lemma 1.3 | correct |
| Proposition 1.1 | correct, but known (F1) |
| Lemma 1.4 | correct; one wrong sign in the proof of (G0) (F3) |
| Lemma 1.5 | correct; one missing sentence (F4) |
| Theorem 4.1 from Proposition 4.3 and Theorem I^d; Theorems A and B | correct; a definition is stated too late (F6) |
| Corollary C | correct; trivial case missing (F7) |
| Section 6 | correct except for one wrongly worded sentence (F8) |

## 2. Findings

The author's `CORRECTIONS.md` (04:57 UTC) already contains corrected texts K1 to K7 for F1 to F7. I checked each of them; they are correct and sufficient, and the corrected texts below agree with them in substance. F8 and F9 are not in that file.

**F1. Missing credit for Proposition 1.1.** *Place:* Proposition 1.1; Section 0, "What is used from others" ("Everything else is proved here"); Section 6, "Credits". *Seriousness:* no effect on the proof, but the credit must be given. M. Lee, H. Oh, [arXiv:2511.09377v3](https://arxiv.org/abs/2511.09377) (10 October 2026; v1 12 November 2025), Theorem 1.7: for a geometrically finite, non-lattice subgroup \(\Gamma\) of a connected simple group of rank one, "the collection \(\{S\in\mathcal S_X: S\subset\Lambda \text{ maximal}\}\) consists of finitely many closed \(\Gamma\)-orbits in \(\mathcal S_X\)". Their Theorem 7.5 treats bounded submanifolds for every discrete \(\Gamma\) with non-compact quotient. For convex cocompact \(\Gamma\) this is Proposition 1.1: Selberg's lemma removes their standing assumption that \(\Gamma\) is torsion-free; a closed \(\Gamma\)-orbit of spheres is discrete by Baire's theorem, and this gives the local finiteness; part (ii) is trivial for the family of all maximal round spheres. Their Remark 1.5 attributes the case \(d=2\) to McMullen–Mohammadi–Oh (convex cocompact) and Benoist–Oh. *Corrected text:* K1. The proof in the second note can stay as a self-contained proof for convex cocompact groups.

**F2. Measurability in Lemma 1.2.** *Place:* "Consequently for ν-almost every x…" and "We have shown \(\nu(\bigcup\mathcal A_\Sigma)=1\)". *Seriousness:* cosmetic. The set of all \(x\) for which a group \(L\) exists is not shown to be measurable. *Corrected text (see K3):* "For almost every \(\omega\), steps (1) to (5) apply to every point of the closed orbit that carries \(\nu_\omega\). So this orbit is contained in the Borel set \(\bigcup_{\Sigma\in\mathcal O}\mathcal A_\Sigma\), hence \(\nu_\omega(\bigcup\mathcal A_\Sigma)=1\), and \(\nu(\bigcup\mathcal A_\Sigma)=1\)."

**F3. Sign in the proof of (G0), Lemma 1.4.** *Seriousness:* cosmetic. The map \(-m_{x_0}\) does not extend to the half-space as \(p\mapsto-(p-x_0)/|p-x_0|^2\), since this has negative height. *Corrected text (see K2):* the extension of \(\pm m_{x_0}\) is \((x,y)\mapsto(\pm(x-x_0),y)/(|x-x_0|^2+y^2)\). The estimate that follows is unchanged.

**F4. "This is a finite union by (G1)", Lemma 1.5, step (2).** *Seriousness:* cosmetic. (G1) counts spheres near one point at one scale, so a sentence is missing. *Corrected text (see K4):* "The spheres in question have radius \(\ge L_2H\) and meet the 1-neighbourhood of \(I\). Cover this neighbourhood by finitely many balls of radius \(H\) and apply (G1) with \(\varrho=H\), \(D=2\) at a point of such a sphere in each ball."

**F5. "By Bieberbach's theorem", Lemma 1.2, step (1).** *Seriousness:* cosmetic. The group \(\Delta_0\) is discrete in \(\mathrm{Isom}(\mathbf R^d)\), but not known to be cocompact, and Bieberbach's theorem is usually stated for cocompact groups. The assertion that is used (an infinite discrete group of isometries of \(\mathbf R^d\) has an element of infinite order) is true. *Corrected text (see K6), without Bieberbach:* "\(\Gamma\) is finitely generated and linear, so it has a torsion-free subgroup \(\Gamma'\) of finite index (Selberg). A subgroup of \(\Gamma\) in which all elements have finite order meets \(\Gamma'\) trivially, so it is finite. As \(\Delta_0\) is infinite and conjugate to a subgroup of \(\Gamma\), it has an element of infinite order."

**F6. Definition of "convex cocompact".** *Seriousness:* cosmetic. The definition (cocompact action on hull(Λ), Λ not one point) appears only in (QC). It belongs before Theorem A (K5).

**F7. Corollary C, bound for \(\mu(B(x,r))\).** *Seriousness:* cosmetic. The passage to a ball \(B(z,2r)\), \(z\in\Lambda\), uses (G0) at radius \(2r\), so it needs \(2r\le1\). For \(r>1/2\) the bound is trivial (K7).

**F8. Section 6, "What this does not settle", item (1).** *Seriousness:* a wrong sentence in a remark; nothing depends on it. The text says that \(\beta\) is not claimed to be a function of \(\delta\) and \(d\), and "for the uncertainty principle itself this is false for \(d\ge3\) and small \(\delta\)". For \(\delta<d/2\) the standard exponent \(d/2-\delta\) is admissible, and it is a function of \(\delta\) and \(d\). What Theorem 5 of `../p402/NOTE.md` excludes is an improvement of it. *Corrected text:* "For \(d\ge3\) and \(0<\delta\le1\) the exponent \(d/2-\delta\) in the uncertainty principle cannot be improved by an amount that depends only on \(\delta\) and \(d\), see `../p402/NOTE.md`, Theorem 5."

**F9. Section 0, "Range of δ" (optional).** The text says that Theorem B improves the standard gap for \(d/2\le\delta<d\). This is right, but at \(\delta=d/2\), and slightly above, gaps were known before, also for limit sets with round circles; see Section 9. For limit sets with a round circle the new range is \(\delta\ge d/2+\varepsilon_0(\Gamma)\), with \(\varepsilon_0(\Gamma)>0\) from those theorems.

## 3. The quoted theorems

I compared each quotation with the source.

- **(QA)** S. Dyatlov, J. Zahl, [arXiv:1504.06589v3](https://arxiv.org/abs/1504.06589), Definition 1.1 and Theorem 3. Quoted exactly, for all \(n\ge2\) and \(\Gamma\subset\mathrm{PSO}(1,n)\). The order of quantifiers (\(\rho\) after \(\varepsilon\), \(C\) after \(C_1,\chi_0\)) is as stated.
- **(QB)** V. Badalucco, L. Franchi, [arXiv:2612.35433v1](https://arxiv.org/abs/2612.35433), Section 3, theorem with label `thm:thick`. Identical.
- **(QD)** D. W. Morris, [arXiv:math/0310402v5](https://arxiv.org/abs/math/0310402), first theorem of Chapter 5 and the remark after it (the orbit is closed, the measure is the Haar measure). \(\Gamma\) is only assumed to be discrete; the sentence quoted from the Notes is there. The hypotheses hold: \(G=\mathrm{SO}^\circ(d+1,1)\) is a closed connected subgroup of \(\mathrm{SL}(d+2,\mathbf R)\), \(\Gamma^+\) is discrete, and the measures are probability measures on the compact set \(X\).
- **(QE)** agrees word by word with the statement in Section 0 of NOTE-ALL-DIMENSIONS-1.md. RESULT-v3.md (sha256 `1e11d9c6…`) has the same statement with \(c_0=10^{-4}\).
- **Tao**, [arXiv:2403.19550v2](https://arxiv.org/abs/2403.19550), Theorem A.1 and the sentence after it ("It is an open problem whether such manifolds have an essential spectral gap"). Quoted correctly.

## 4. What I re-derived

**4.1 Section 0.** The functions in \(\mathcal N_S\) are \(\cos\varphi\, g_1+2\sin\varphi\,\langle\xi-z_S,\nu\rangle\), because \(|b|^2-e_2e_0\) is invariant under translations. Hence \(g_S^2=g_1^2+4|\xi_N|^2\), which is (0.2). The upper bound in (0.1) follows from \(|\nabla g|=2\) on \(S\) and \(|e_2|\le1/\rho_S\). The lower bound holds outside the sphere (\(g_S^2\ge4D^2\)) and inside (\(g_S^2\ge4D^2(1-y/2\rho)^2\ge D^2\), since \(y\le D\) and \(y\le\rho\)), also for \(p=d-1\), where there is no normal direction. Remez' inequality in the stated form follows from \(T_k(x)\le(2x)^k\) for \(x\ge1\). The bracket in (QC) is a complete proof.

**4.2 Lemma 1.2 (point (a)).**
- *The group \(L\).* Almost every ergodic component is a probability measure on \(X\), so (QD) applies. Replacing \(L\) by the identity component of the invariance group is correct, because the support \(x_0L\) is invariant under it; so one may assume \(U\subset L\). The orbit is closed and contained in \(X\), hence compact, and \(\Delta\) is cocompact in \(L\).
- *No fixed point at infinity.* The only fixed point of \(U\) is ∞, so \(L\) would consist of similarities. Then \(s(\delta_t)=-s(c_t)\) is bounded, \(s(\Delta)\) is discrete because translation lengths are \(\ge\varepsilon_\Gamma\), and \(\Delta\cap\ker s\) is infinite. An element of infinite order in it has no fixed point in \(\mathbf R^d\), so it is parabolic, contrary to (QC).
- *Structure of \(L\).* In step (2), \([E,\bar cF]=\bar cH\) and \([\bar cH,E]=2\bar cE\) give all of \(\mathfrak{sl}_2(\mathbf C)\) when \(c\notin\mathbf Re_1\). In step (3) the isotypic decomposition is used correctly, although \(\wedge^2W_1\cong W_1\) as modules, because \(\wedge^2W_1\subset\mathfrak l_0\). The inclusion \(\mathfrak kF\subset F\) gives \(\mathfrak l_0=\mathfrak{so}(E)\oplus\mathfrak k_1\) with \(\mathfrak k_1\subset\mathfrak{so}(E^\perp)\). A compact factor on \(E^\perp\) is therefore allowed, and it acts trivially on the sphere \(V\cup\{\infty\}\).
- *The sphere.* \(xL\subset X\) means \(glS_1\subset\Lambda\) for all \(l\in L\), so \(\Sigma=gL\infty\subset\Lambda\). \(L\) is transitive on the hull of \(L\infty\) and \(\Delta\) is cocompact in \(L\); so \(g\Delta g^{-1}\subset\Gamma_\Sigma\) is cocompact on hull(Σ). Torsion does no harm, and orientation-reversing elements only enlarge \(\Gamma_\Sigma\).
- *Approach and limit.* \(ga_s=(gn_{b_0}a_s)\,n_{-e^{-s}b_0}\) is correct, and the distance comes from a left invariant metric. \(\mathcal A_\Sigma\) is a Borel set since \(s\mapsto\mathrm{dist}(xa_s,O_\Sigma)\) is continuous. By the invariance under \(A\), \(\nu(\mathcal A_\Sigma)\le\nu(\mathcal V_\varepsilon)\to\nu(O_\Sigma)\), since \(O_\Sigma\) is closed. \(\mathcal O\) is countable, because each \(\Gamma_\Sigma\) is finitely generated. With F2 this is complete.

**4.3 Lemma 1.3 (point (b)).** \(u_t\) is quadratic in \(t\) on \(\mathbf R^{d+1,1}\), so \(F_{\Sigma',s}\) has degree \(\le4\). It tends to infinity uniformly in \(s\in[0,n]\), and only finitely many \(\Sigma'\) have \(F_{\Sigma',s}(0)<1\) for some \(s\in[0,n]\); so \(T_0\) is uniform in \(s\). A component that is cut at 0 has its right end point, with \(F=1\), at most at \(T_0\le T\). A component that is cut at \(T\) has its left end point in \([0,T]\). So no component is cut on both sides, and Remez' inequality gives \(|J'_\delta|\le4\delta^{1/2}|J'|\). \(F<1\) means distance \(<0.89\) from the hull, so at most \(N_\Sigma\) of the functions are \(<1\) at the same time.

**4.4 Proposition 1.1 (point (c)).**
- Every element of \(\mathcal O\) lies in an element of \(\mathcal S\), since dimensions are at most \(d-1\).
- In (i) one passes to a subsequence of constant dimension \(p\). The spheres \(\Sigma'\) against which it is tested may have any dimension: by maximality \(\Sigma_i\cap\Sigma'\) is a proper subsphere of \(\Sigma_i\), a point or empty, hence a null set.
- The limits are probability measures because \(X\) is compact. \(\lambda_i(\mathcal U_\delta)\) is bounded by the reverse Fatou lemma, and \(\nu(\mathcal U_\delta)\le\liminf\lambda_i(\mathcal U_\delta)\) because \(\mathcal U_\delta\) is open in \(X\).
- In (ii) a circle that lies in no element of \(\mathcal S\) meets each of them in at most two points, and \(\mathcal S\) is countable; so \(g\infty\) can be chosen as claimed. The error in the invariance is \(2|r|/n\) for \(a_r\) and \(2|r|e^n/T_n\le2|r|e^{-n}\) for \(u_r\), times \(\sup|\varphi|\). Lemma 1.3 is applied with length \(e^{-s}T_n\ge T_0\). The case \(\mathcal S=\emptyset\) is included.
- The remark that \(\mathcal S\) is the family of all maximal round spheres in Λ is also correct.

**4.5 Lemma 1.4 (point (d)).** (G0) reduces all model sets, all \(\varrho\le1\) and all centres in \(K_\chi\) to the sets \(g\Lambda\) with \(g\) in a compact set; for \(\pm m_{x_0}\) this uses \(c_\chi/4\le|z_0-x_0|\le2R_0+1\). (G1) follows from Proposition 1.1(i), because the hull of a sphere of radius \(\ge\varrho\) has a point at height \(\varrho\) within horizontal distance \(\varrho\) of any of its boundary points. (G2) can fail only if Λ has interior points. In (G3) the limit of the segments is a line \(\ell\) with \(\ell\cup\{\infty\}\subset g\Lambda\); Proposition 1.1(ii) gives a plane \(gS\supset\ell\), and nearby spheres \(g_iS\) give the contradiction. All constants depend only on Γ, \(c_\chi\) and \(D\) or \(L_2\).

**4.6 Lemma 1.5 (point (d)).** Radii near the threshold cause no loss: (G3) produces a sphere of radius \(\ge L_2H\); if the radius is \(\ge\varrho\), the sphere has been removed, and if it lies in \([L_2H,\varrho)\), the point goes to \(B_2\). I recomputed \(|J|\le2(2C_0H\rho_S)^{1/2}\le\ell/4\), \(|J_1|\le4(3C_0)^{-1/2}|J|\) and \(4N_1/\sqrt{258N_1^2}<1/4\). The overlap of spheres of all radii together is handled correctly: if \(\rho_0\ge2C_0H\) is the smallest radius among the spheres that count at \(\xi\), all of them have radius \(\ge\rho_0\) and meet one ball \(B(z,\rho_0)\) with \(z\in\Lambda'\), so there are at most \(N_1\). The covering argument in step (4) is correct.

**4.7 Section 5.1 (point (e)).**
- *Classes.* \(X_c\), \(X_f\) and \(X_I\) are disjoint Borel sets with union \(X\). For \(x\in X_I\) at most \(\alpha n\) of the scales with \(j_0\le i\le j_1\) are non-spherical.
- *Definitions.* If \(\mathrm{dist}(x,S)<\kappa_2s\) and \(\rho_S\ge s\), then \(x\) is \((\varepsilon_1,1)\)-spherical at \(s\) in the sense of Theorem I^d, because \(\kappa_2=\varepsilon_1\).
- *Count.* The exceptional scales are at most \(\alpha n+2j_0\le\varepsilon_2n/2+\varepsilon_2n/4+2+2C_{50}\le\varepsilon_2n\) for large \(n\). The \(j_0\) scales at each end, which Section 4 does not use, are included.
- *Order of constants.* \(\Gamma\to\mathcal S\to(\varepsilon_1,\varepsilon_2)\to(\kappa_2,\alpha)\to\beta_{\rm II}\to(\rho_0,\beta)\). There is no circle; \(C_{50}\) depends only on Γ and affects only how small \(h\) must be.
- *Definition of Dyatlov and Zahl.* The exponent \(\beta\) is the same for all \(\rho\in[\rho_0,1)\). So one can take a \(\rho\) that does not depend on ε, and \(C_1h^{\rho'}\le h^\rho\) for \(\rho'>\rho\) absorbs \(C_1\) and the constants \(C_\gamma\) from Section 4.1. The reduction in Section 4.1 (rotation, stereographic projection, partition of unity, finitely many γ) is correct.
- *Theorem B.* It follows with \(\beta=\beta_A/2\), if \(\beta_A\) is the exponent of Theorem A; for the resolvent bound one uses (QA) with \(\min(\varepsilon,\beta_A/2)\).

**4.8 Point (f).** *Torsion:* it could matter only in (QC), in step (1) of Lemma 1.2 and for the cocompactness of \(\Gamma_\Sigma\), and these are correct with torsion; in Theorem B there is none. *Orientation-reversing elements:* the dynamics uses \(\Gamma^+\), of index at most 2, and \(\Gamma_\Sigma\cap\Gamma^+\) is still cocompact; poles for Γ are poles for \(\Gamma^+\). *Elementary groups:* the Hilbert–Schmidt bound gives the exponent \(d/2\) (take \(\rho=1-\varepsilon/d\)). *\(\delta<d/2\):* the proof does not use δ, and the text says correctly that no improvement of \(d/2-\delta\) is claimed.

**4.9 Corollary C and Section 6.** I re-derived Corollary C: the frequency cut-off \(\psi_h\) costs \(O(h^N)\), Schur's test gives \(\|E\|\le Ch^{(\sigma-d)/2}\), and the product is \(h^{d/2}h^{\sigma-d}h^\beta=h^{\sigma-d/2+\beta}\). Apart from F8 and F9 the remarks in Section 6 are correct. In particular the claim in (a) on \(d=2\) is justified: I read and re-derived the elementary proof of local finiteness in GAP-H3.md, Section 1.

## 5. How Theorem I^d and Sections 2 to 4 are used

All are used exactly in the form in which they are stated.
- Theorem I^d is applied with \(\mathcal M=\mathcal S\), \(W=\varepsilon_1\), \(\nu=1\), \(\alpha=\varepsilon_2\). Its hypotheses (non-elementary, \(\Lambda\ne S^d\), \(\infty\notin\Lambda\), invariance and local finiteness of \(\mathcal M\)) hold.
- Proposition 4.3 is applied to \(X=\Lambda(h^\rho)\) with \(7/8\le\rho<1\); its exponent depends only on Γ, \(\kappa_2\), α and not on ρ. The four operators cover both mixed terms in Section 5.1.
- Lemma 1.5 is used in the proof of Lemma 2.4 for \(\lambda^{-1}I\), \(H/\lambda\), \(\varrho/\lambda\), with \(\mathsf Y_{\rm rem}\subset\lambda\Lambda^*\); its hypotheses are satisfied there. (G1) is used there with \(D\le D_*+4\).
- (G2) is used in Proposition 4.3 for Λ and for \(-m_{y_0}(\Lambda)\) with \(|y_0|\le R_0+1\), inside \(B(0,3/c_\chi)\), as Lemma 1.4 allows.

## 6. Attempts to break the statements

- **Cocompact lattices of \(\mathrm{SO}(k,1)\) in \(\mathrm{SO}(d+1,1)\), \(2\le k\le d\), with or without a compact twist.** Λ is one round sphere of dimension \(p=k-1\). Separation of variables gives the resonances \(\lambda=\pm\mu-i\bigl(l+\tfrac{d-k}2+\tfrac12+2j\bigr)\), \(l,j\ge0\), where \(\mu^2+(k-1)^2/4\) are the eigenvalues of the Laplacian on \(\Gamma\backslash\mathbf H^k\) (or of flat bundles over it). The essential gap is \((d-p)/2\ge1/2\), which is consistent with Theorem B. For \(d=2\) it is the value 1/2 of [arXiv:2601.19663](https://arxiv.org/abs/2601.19663), Proposition 3.14.
- **Cantor set in a circle.** \(\mathcal S=\emptyset\), all scales are non-spherical, \(X_I=\emptyset\) for small \(h\), and Proposition 4.3 alone gives the result.
- **Free products of such groups.** Λ contains infinitely many spheres of several dimensions, in finitely many orbits. Lemma 1.5 counts spheres of all dimensions together, so nothing changes.
- **Bent closed hyperbolic 3-manifolds** (\(d=3\)). Even if the unbent manifold has infinitely many closed totally geodesic surfaces, only the bending surface itself and those disjoint from it remain totally geodesic. That there are finitely many of these agrees with Proposition 1.1 and with the equidistribution theorem of Mozes and Shah.
- **Two spheres with constant phase.** If hull(\(S_1\)) and hull(\(S_2\)) meet orthogonally in one point, \(|x-y|\) is constant on \(S_1\times S_2\) in the ball model centred there, so there is no oscillation. The volumes of the neighbourhoods still give the exponent \((d-p_1-p_2)/2\ge1/2\), since \(p_1+p_2\le d-1\). This does not contradict Theorem A.
- **Cases outside the theorem.** For \(\Lambda=S^d\) (closed manifolds, where the conclusion is false) the proof stops at (G2). For groups with cusps it stops at (QC) and (G0). So the proof does not give too much.

## 7. Second derivations

I regard Lemma 1.2 as the most critical step. (A) replaces its steps (1) to (4), (B) deduces Proposition 1.1 from (A) in another way, and (C) is a second proof of step (3) of Lemma 1.5. I found (B), (C) and a longer form of (A) before I opened two other proofs of Proposition 1.1 by AI agents of this project (not published; below: "the first other proof" and "the second other proof"); the short form of (A) was written afterwards.

**(A)** *Let \(x=\Gamma^+g\in X\), and let \(L\supset U\) be a connected Lie subgroup of \(G\) such that \(xL\subset X\) is compact and \(\Delta=L\cap g^{-1}\Gamma^+g\) is cocompact in \(L\). Then there are \(b_0\perp e_1\) and \(\Sigma\in\mathcal O\) with \(gn_{b_0}S_1\subset\Sigma\).* (Step (5) of Lemma 1.2 then applies unchanged.)

*Proof.* By A. J. Di Scala, C. Olmos, Math. Z. 237 (2001), 199–209, Theorem 1.3, a connected Lie group \(L\) of isometries of \(\mathbf H^N\) (i) has a fixed point in \(\mathbf H^N\), or (ii) has a unique non-trivial totally geodesic orbit, or (iii) has all its orbits in horospheres centred at one point at infinity.
Case (i) is impossible, since \(L\supset U\) is unbounded.
In case (iii) \(L\) contains no loxodromic element, because a geodesic meets a horosphere in at most two points. By (QC) \(g\Delta g^{-1}\subset\Gamma\) contains no parabolic element either. So all its elements have finite order, and it is finite by Selberg's lemma. But \(\Delta\) is infinite, since \(L\) is not relatively compact and \(\Delta\) is cocompact in \(L\). So case (iii) is impossible.
Let \(Y\) be the orbit in case (ii) and \(S=\partial Y\), an \(L\)-invariant sphere (two points if \(\dim Y=1\)). For \(p\in Y\) we have \(u_tp\to\infty\) as \(|t|\to\infty\), so \(\infty\in S\). Also \(\dim Y\ge2\); otherwise \(U\) would fix the second end point of the geodesic \(Y\). The affine space \(S\setminus\{\infty\}\) is invariant under translation by \(te_1\), so it is \(b_0+V\) with a linear space \(V\ni e_1\) and \(b_0\perp V\). \(L\) is transitive on \(Y=\mathrm{hull}(S)\), so \(\Delta\) is cocompact on \(Y\). Put \(\Sigma=gS\). The group \(g\Delta g^{-1}\subset\Gamma_\Sigma\) is cocompact on hull(Σ), so Σ is its limit set and \(\Sigma\subset\Lambda\). Since \(\Lambda\ne S^d\), \(\dim\Sigma\le d-1\). Hence \(\Sigma\in\mathcal O\), and \(gn_{b_0}S_1\subset g(b_0+V)\cup\{g\infty\}=\Sigma\). ∎

This needs neither the computation in \(\mathfrak{sl}_2(\mathbf C)\) nor the structure of \(L\); a compact factor of \(L\) plays no role.

**(B)** *Proposition 1.1(ii).* Let \(c=gS_1\subset\Lambda\) and \(x=\Gamma^+g\). The orbit \(xH_1\) lies in the compact set \(X\). By Lee–Oh, Theorem 5.13 (stated for every discrete Γ and bounded orbits; it rests on theorems of Ratner and of Dani and Margulis), its closure is \(xL\) with a connected Lie group \(L\supset H_1\), and the stabiliser of \(x\) in \(L\) is a lattice in \(L\); since \(xL\) is compact, it is cocompact. By (A) \(\Sigma=gS\in\mathcal O\). The group \(H_1\subset L\) preserves \(Y\), so its limit set \(S_1\) lies in \(S\), and \(c\subset\Sigma\).

*Proposition 1.1(i).* Suppose that \(\Sigma_i\in\mathcal S\), \(i\in\mathbf N\), are pairwise Γ-inequivalent, all of dimension \(p\). Let \(S^0=\mathrm{span}(e_1,\dots,e_p)\cup\{\infty\}\), \(Q\) its stabiliser in \(G\), \(H=\mathrm{SO}^\circ(E_{S^0})\), \(\Sigma_i=h_iS^0\), and let \(\mu_i\) be an \(H\)-ergodic component of the invariant probability measure on the compact orbit \(\Gamma^+h_iQ\subset X\). It is \(U\)-ergodic (Mautner). Pass to a subsequence with \(\mu_i\to\mu\), a probability measure since \(X\) is compact. Let \(x=\Gamma^+g\in\mathrm{supp}\,\mu\), let \(M\supset H\) be the invariance group of μ, and \(L=M^\circ\). By S. Mozes, N. Shah, Ergodic Theory Dynam. Systems 15 (1995), 149–159, Theorem 1.1 (every discrete Γ), \(\mathrm{supp}\,\mu=xM\), and there are \(g_i\to e\) with \(xg_i\in\mathrm{supp}\,\mu_i\subset xMg_i\) for all large \(i\). The set \(xL\) is open and closed in \(xM\), so it is compact and (A) applies to \(L\); let \(Y\), \(S\) be as in its proof, \(\Sigma=gS\in\mathcal O\). Since \(\mathrm{supp}\,\mu_i\) is \(H\)-invariant, \(xg_iHg_i^{-1}\) is a connected subset of \(xM\) that contains \(x\); so it lies in \(xL\). As the stabiliser of \(x\) is discrete, lifting of paths gives \(g_iHg_i^{-1}\subset L\). This group preserves \(Y\), so its limit set \(g_iS^0\) lies in \(S\), and \(gg_iS^0\subset\Sigma\). But \(xg_i\in\Gamma^+h_iQ\), so \(gg_iS^0\in\Gamma\Sigma_i\subset\mathcal S\). By maximality \(\Sigma=gg_iS^0\in\Gamma\Sigma_i\) for all large \(i\), a contradiction. Local finiteness of one orbit is preparation (b) of the text. ∎

**(C)** *\(|B_2|\le\ell/4\) without Remez' inequality and without the overlap argument.* On a line \(g_S\ge|s^2+e|/\rho_S\) by (0.2), where \(s\) is the arc length from a suitable point; so \(\{g_S\le H/3\}\) has measure at most \(2(2H\rho_S/3)^{1/2}\). Let \(\rho_k=2^kL_2H<\varrho\). Cover \(I\) by at most \(\ell/\rho_k+1\) intervals of length \(\le\rho_k\). By (G1) with \(D=2\) at the scale \(\rho_k\), at most \(N(2)\) spheres with radius in \([\rho_k,2\rho_k)\) contribute on each interval, because they all meet the ball of radius \(2\rho_k\) around a point of one of them. Summation over \(k\) gives \(|B_2|\le8N(2)\bigl(L_2^{-1/2}+C_{18}^{-1}\bigr)\ell\), which is \(\le\ell/4\) for \(L_2\ge(64N(2))^2\) and \(C_{18}\ge\max(2L_1,64N(2))\). The order of constants (\(L_2\), then \(L_1\), then \(C_{18}\)) is the same as in the text.

## 8. Comparison with the other proofs of Proposition 1.1

I read the first other proof only after my own check, and then checked it line by line. It is correct, and the two results agree: its family \(\mathcal M\) of all maximal round spheres equals \(\mathcal S\) by the remark after Proposition 1.1. The proofs are different. The first other proof quotes the theorem of Dani and Margulis on bounded unipotent orbits, Ratner's countability theorem, Mozes–Shah and Mautner; it starts from groups that contain \(\mathrm{SO}^\circ(E)\) for the sphere in question, so that the structure of \(L\) is simple linear algebra. the second note quotes only the classification of invariant measures; so it knows only \(U\subset L\), has to exclude a fixed point at infinity, and replaces the other theorems by the polynomial estimate in Lemma 1.3. My derivation (B) is closer to the first other proof and to Lee–Oh. The second other proof follows the scheme of the second note, with Di Scala–Olmos in place of step (3); it agrees as well.

## 9. Earlier and simultaneous results

**Proposition 1.1** is known, see F1.

**Theorem B.** I know no paper that proves it for a limit set that contains a round circle when \(\delta\ge d/2+\varepsilon_0(\Gamma)\), apart from the explicitly computable case of one sphere (Section 6). This rests on several searches on 30 December 2026 (arXiv, and general web search, which also returned entries of Zenodo and Hexagon). Neighbouring results that I read:

- **Tao**, arXiv:2403.19550v2, Theorem A.1: no round circle in Λ, all δ, all \(d\).
- **Jin, Zhang, Zhang**, arXiv:2601.19663v1, Theorem 1.3 and Remark 1.4: quasi-Fuchsian 3-manifolds; the Fuchsian case is computed explicitly.
- **Backus, Leng, Tao**, [arXiv:2302.11708v3](https://arxiv.org/abs/2302.11708), Theorem 1.6 (Analysis & PDE 18 (2025), 1769–1804): Γ Zariski dense, finitely many poles in \(\mathrm{Im}\,\lambda>\delta-d/2-\varepsilon_0+\varepsilon\), round circles allowed. The journal version notes after the theorem that this improves the gap from unitarity exactly when \(\delta<d/2+\varepsilon_0\).
- **Peng, Wu**, [Zenodo 25736469](https://doi.org/10.5281/zenodo.25736469), version 1.0.1 (29 December 2026), Theorem 1.1: the same kind of strip, \(\mathrm{Re}\,s\ge\delta-\varepsilon_M\), for all non-elementary convex cocompact manifolds. The authors write that for \(\delta>n/2\) (their \(n\) is our \(d\)) "the theorem leaves open in general how far one can go below" the real axis. So it overlaps with Theorem B only for \(\delta<d/2+\varepsilon_M\).
- **Cunningham**, [arXiv:2609.28853v1](https://arxiv.org/abs/2609.28853): complex hyperbolic manifolds, limit set without complex circles. A different setting.
- **Kelmer, Khalil, Sarkar**, [arXiv:2603.20552v1](https://arxiv.org/abs/2603.20552) (abstract only): strong spectral gap of \(L^2(\Gamma\backslash G)\) for \(\delta>d/2\). As described there, it concerns the \(L^2\) spectrum and not resonances below the real axis.

## 10. What I did not check

- The proof of Theorem I^d and the proofs in Sections 2 to 4 (only the statements and their use).
- Lemmas 15 and 16 of `p402/RESULT.md`, on which Theorem 5 there rests; it is used only in a remark (F8).
- RESULT-SPHERICAL.md, the second proof of the spherical class. Nothing in the second note depends on it.

I ran the program of the author. It reproduces the numbers claimed in the second note. I do not count this as evidence for any statement. Nothing was committed, pushed or posted.
