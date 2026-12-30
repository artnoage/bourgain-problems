*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-EVERY-DIMENSION.md` (hash below); the present version contains the corrections. sha256 of the original report: f6ae1a2eebc1fb4e29c7af93d875deb46417c7842f06e3afe6633a8444bc670c.*

# Referee report on RESULT.md, Sections 7–11

30 December 2026. Audited file: the first version of `NOTE-EVERY-DIMENSION.md`, sha256 `8a20ead892438a1f2b13441626defc2bb7c8a0d0f9bd98185b08ecaff75c149a`.

- **P402** is the older text `P402-BASE.md`, sha256 `954a65854a0a8216b58a3468391040f32f5478b03ca36cc5c330f1df26db4e2c`.
- **CLWY** is Coulon–Louvaris–Wise–Yehuda, arXiv:2607.02147v1 (2 July 2026).
- **Bowen 2009** is *Free groups in lattices*, arXiv:0802.0185v5 (4 Nov 2008), Geom. Topol. 13 (2009), 3021–3054.
- **Bowen 2015** is *Cheeger constants and L²-Betti numbers*, arXiv:1303.5963v4 (16 May 2013), Duke Math. J. 164 (2015), 569–615.
- I checked Sections 7–11, and what they use of Section 1 and of P402. Theorem A belongs to the other referee; I take it as given.

## 1. Result

**The part as a whole: VALID WITH MINOR FIXES.**

I re-derived Sections 7, 8 and 9 line by line and found no gap and no mathematical error. Theorems B, C and D(b),(c) hold as stated. Theorem D(a) holds if Theorem A(a) does. What has to be changed:

- one false sentence in §10, item 3 (free groups);
- the credits for Theorem C: the endpoint n−1, and the cases n=2 and n=3, were already known;
- one missing line in the proof of D(a), one wrong theorem label, and some wording.

As far as I could find, Theorem C for n ≥ 4, Lemma U, Theorem B and Theorem D(b),(c) in the new range of δ are new.

## 2. Verdicts and dependence of constants

| Statement | Verdict | What the constants depend on |
|---|---|---|
| §1, (Q2), (Q4), (Q5) | VALID | quoted correctly |
| §1, (Q3), (Q6) | VALID WITH MINOR FIXES | findings 5 and 11 |
| §7 Step 1 (bounded cells) | VALID | v_i and r depend only on n (choice of F and P) |
| §7 Step 2, (7.1) | VALID | C₅ depends on n and the v_i, not on N, v, g |
| §7 Step 3, G_C convex cocompact | VALID | none |
| (7.2) | VALID | step ≤ π/L_N with L_N=log N−C₅; the number of steps depends on N, which does no harm |
| (7.5) and **Theorem C** | VALID | qualitative; N depends on n, δ, ϵ |
| §7, remark "The lower half" | VALID WITH MINOR FIXES | wrong label, finding 4 |
| (8.1), (8.2) | VALID | C_A depends on G and A |
| **Lemma R** | VALID | qualitative; constants depend on G and the balls |
| **Lemma U** | VALID | c₀=c₁c₂, c₁=(1+e^{dD_B})^{-1}, D_B=d(o,ι_Bo), c₂=e^{−4dD₀}/(2D₀+1). Only d, B, D₀ enter, **not G** |
| **Lemma E** | VALID | c₀ is fixed before G |
| **Proposition 9** | VALID | order of choices: a_i, B, c₀, then G |
| **Theorem B** | VALID | κ(Γ) ≤ δ−δ_G < η |
| **Corollary** (dichotomy at d−1) | VALID WITH MINOR FIXES | finding 6; the half κ_*>0 rests on Theorem A |
| Both remarks in 8.5 | VALID | — |
| **Theorem D(a)** (§9.1) | VALID WITH MINOR FIXES | ε=κ′/2 depends on d and α₀; C depends on Γ and χ, not on v₁, v₂. Finding 5; rests on Theorem A(a) |
| **Lemma 10** | VALID | order: a_i, B, c₀, G, ε, C_ε (depends on ε and Γ₀, not on N), σ, N |
| **Theorem D(b)** | VALID | c in (9.6) depends on Γ, χ, c₀′ |
| **Theorem D(c)** | VALID | c in (9.7) depends on Γ, b, c₀′ |
| §10 | VALID WITH MINOR FIXES | findings 1 and 7 |
| §11 | VALID WITH MINOR FIXES | findings 2, 3, 8–10, 12, 13 |

## 3. Findings

There is no gap. Findings 1–3 concern sentences and credits, not proofs. Finding 5 is one missing line in a proof; the repair given there is complete. The others are wording or credits.

### Must be corrected

**1. §10, item 3: false sentence. No proof is affected.** The text says that in the new range of δ the groups may not be taken free. Let p=d−1 in Theorem B, p=⌊(d−1)/2⌋ in D(b), p=⌊d/2⌋ in D(c). If the group G taken from (7.5) is free, then Γ is a free product of a free group and groups of order 2. So Γ has a free subgroup of finite index with the same limit set, exponent and measure. Free convex cocompact groups G ⊂ Γ₀ with the exponents needed in (7.5) exist in these cases:

- p=2, all δ∈(1,2]: Bowen 2009, Theorem 1.4 and Remark 1.
- p ≥ 3, p/2<δ ≤ ω for some ω>p/2: CLWY, Theorem B. The inequality ω>p/2 is strict because a cocompact lattice acts divergently.

In these cases the sentence is false. If p+1 ≥ 4 is even and δ is close to p, then G is never virtually free (Bowen 2015, Corollary 1.4). For odd p+1 ≥ 5 and δ close to p, I know of no answer (compare his Question 2).

*Corrected text:* "In Theorems B and D(b),(c) the groups may be taken torsion-free and orientation preserving (remark in 8.5). They may be taken free whenever (7.5) can be satisfied by free groups G. For p=2 this is always possible (Bowen, Geom. Topol. 13 (2009), Theorem 1.4). For p ≥ 3 it is possible for δ up to some ω>p/2 (CLWY, Theorem B). If p+1 ≥ 4 is even and δ is close to p, the group G of our construction, hence Γ, is never virtually free (Bowen, Duke Math. J. 164 (2015), Corollary 1.4). For odd p+1 ≥ 5 and δ close to p we do not know."

**2. §11, "Critical exponents": wrong credit for the endpoint n−1.** The text ascribes it to Li–Wise. Their theorem concerns the action on the 1-skeleton of the universal cover of a compact special cube complex, not the metric of H^n (quoted from Brody–Reyes, p. 6), so the passage to H^n needs an extra argument. In the hyperbolic metric the statement was known, for these very lattices:

- C. McMullen's construction, described in M. Magee, arXiv:1112.2004v3, §6, pp. 33–36: cut along a totally geodesic hypersurface, glue k pieces in a row, and the Rayleigh quotient is O(1/k). For the prime 2, Magee's form is q(x,z)=x₁²+⋯+x_n²−√2z². Since √2·q(x,z)=Q(x,√2z), his lattice is commensurable with Γ₀. This is the direct predecessor of the cutting in §7.
- N. Brody and E. Reyes, arXiv:2404.01511v1, Corollary 1.10: all torsion-free cocompact lattices of simplest type for n ≥ 3, and all torsion-free cocompact lattices for n=3.

*Corrected text:* "That n−1 is a limit of exponents of convex cocompact subgroups of infinite index was known for these lattices: C. McMullen's construction, described in Magee, arXiv:1112.2004v3 (10 Oct 2013), §6, and Brody–Reyes, arXiv:2404.01511v1 (1 Apr 2024), Corollary 1.10, by means of the theorem of Li–Wise on compact special cube complexes. New in Theorem C is the density in between."

**3. §7 (end) and §11: missing credit for n=2 and n=3.** The claim "Theorem C is new for n ≥ 4" is right, but the reader is not told that more is known for n=2, 3:

- Bowen 2009, Theorem 1.4 and Remark 1. For every lattice in Isom⁺(H^n), cocompact or not, the dimensions of the limit sets of the free convex cocompact subgroups are dense in [0,1] for n=2 and in [0,2] for n=3. For n ≥ 4 he says that this is not known.
- Rao, arXiv:2302.01995v2, Theorem 1.2: for every cocompact Kleinian group and every α∈[1,2) there are surface subgroups whose limit sets have dimension arbitrarily close to α.

*Text to add in §11:* "For n=2 and n=3 more than Theorem C is known: Bowen, arXiv:0802.0185v5, Geom. Topol. 13 (2009), 3021–3054, Theorem 1.4 and Remark 1 (free subgroups of every lattice), and Rao, arXiv:2302.01995v2, Geom. Topol. 29 (2025), 495–548, Theorem 1.2 (surface subgroups of cocompact Kleinian groups)." The last sentence of "Search" should read: "No paper containing Theorem A, B or D, or Theorem C for n ≥ 4, was found."

### Small corrections

**4. §7, "The lower half": wrong label.** CLWY has no Theorem 1.2. Write "Theorem B".

**5. §9.1, end, and (Q3): one line missing.** [DZ, Theorem 3] is stated for orientation preserving groups, while D(a) allows all torsion-free Γ. *Add:* "If Γ contains orientation reversing elements, apply this to Γ⁺. Functions on Γ\H^{d+1} are the functions on the double cover Γ⁺\H^{d+1} that are invariant under the deck involution, which commutes with the Laplacian. So the poles of the resolvent of Γ\H^{d+1} are among those of the double cover, and Λ_Γ=Λ_{Γ⁺}."

**6. Corollary in §0.** It is not shown that every δ∈(d−1,d) is an exponent. *Add:* "(with inf∅=+∞)".

**7. §10, item 1: says slightly too much.** "For d=2 it is comparable to α (P402, Theorem 3)": the constant there depends on a lower bound δ₀ of δ. *Write:* "For d=2 it is comparable to α, with constants that depend only on a lower bound of δ (P402, Theorem 3)."

**8. §11, Khalil and Baker–Khalil–Sahlsten: says slightly too much.** "By Theorems B and D(b) the dependence on α cannot be removed": this is proved for the decay and for the uncertainty principle, not for the gap. *Add:* "for the decay resp. for the uncertainty principle; for the gap itself this is open (§10, item 2)".

**9. §11, CLWY: understated.** "Lattices in Isom(H^n), n ≥ 4, are not covered by their full density theorem": cocompact lattices with n=3 are not covered either, since their Theorem A is for free groups and closed surface groups. *Write:* "n ≥ 3 (for n=3 see Bowen and Rao)". Two remarks the authors may add:

- Theorem C and CLWY Theorem B together answer CLWY Problem 1.3 ("Does growth density hold for π₁Mⁿ for any classical hyperbolic n-manifold with n ≥ 3?") positively for every manifold whose group is commensurable with Γ₀.
- With CLWY Remark 4.18 and Corollary 4.20, every number in [0,n−1] is the exponent of some subgroup of Γ₀, in general not finitely generated.

**10. §11, Peng–Wu: incomplete.** *Write:* "for every non-elementary convex cocompact hyperbolic manifold with 0<δ<d (and d ≥ 2) an explicit lower bound for the improvement over the pressure line, in terms of an Ahlfors constant and a constant of directional spread; no improvement depends on the dimension only". Their bound depends on constants of μ and Λ, so it does not contain D(a).

**11. (Q6).** Theorem 1 and (6.1) of P402 are used in §8.5 but are not listed. Add them.

**12. §11, P402 and "mechanisms": credits lost.** P402 itself names the predecessors, and the new text drops them: Fraser, arXiv:2606.13170v1 (mass near hyperplanes); Backus–Leng–Tao, arXiv:2302.11708v3, Example 1.9 (orthogonal pieces); Li–Zhang, arXiv:2612.01951v1 (the discrete analogue); Naud and Stoyanov for the first gaps beyond d/2−δ. Restore them.

**13. (7.1), Millson 1976.** The paper is not openly available, and the text quotes it from memory. Magee's account of it (§6) uses an involution, not this estimate. *Write:* "in the spirit of Millson; compare Belolipetsky–Thomson, arXiv:1008.2646v4, Lemma 3.1". The proof in the text is complete without a source.

### Optional credits

- Lemma R(ii) also follows from (i) and McMullen, J. Differential Geom. 51 (1999), 471–515, Theorem 7.1 (continuity of the exponent under algebraic convergence to a convex cocompact group), applied to a torsion-free subgroup of finite index. Part (iii) is not covered by it, because the reflections degenerate.
- That a free factor strictly increases the exponent of a group of divergence type is classical: Furusawa, Tohoku Math. J. 43 (1991), 1–7, Theorem 1. New in Lemma U is a lower bound for the increment that does not depend on G.
- (9.2) is the Lenz configuration: Swanepoel, arXiv:0707.0213v1, p. 1.
- The decomposition into bounded cells by translates of finitely many hyperplanes is that of Bergeron–Haglund–Wise, as described in Bergeron–Wise, arXiv:0908.3609v3, §4.
- Changing a covering at one place at a time, with little effect on the bottom of the spectrum: Magee, arXiv:2403.00928v2, Theorem 1.1, and Hide–Petri–Roig-Sanchis–Thomas, arXiv:2512.13139v1, Theorem 1.3 and §7, for finite coverings.

## 4. The points of special care

**(a) Theorem C.**

- (Q2) needs torsion-free, orientation preserving groups. All subgroups of Γ(N), N ≥ 3, are such, including trivial and cyclic ones.
- (Q5) applies to −Q: a_j=√2>0 has the negative conjugate −√2.
- The steps are ≤ π/L_N. The maxima δ_t are attained, since there are finitely many Γ(N)-classes of components. The chosen t is <m because δ_m=n−1 ≥ δ.
- No separability theorem is used. The separation of the hyperplanes comes from (7.1) alone.
- G_C acts cocompactly on a closed convex set, so it is convex cocompact. It is not a lattice, since δ_G<n−1.

**(b) CLWY.** Interval, freeness and generality are quoted correctly. Only the label is wrong. Their full density theorem covers no lattice in Isom(H^n), n ≥ 3.

**(c) Section 8.**

- Disjoint translates of the balls follow from trivial stabilisers and proper discontinuity.
- "Dense" becomes "exact" by the intermediate value theorem: r↦δ(Γ_r) is continuous on (0,1], tends to δ(G_*)<δ as r→0, and is ≥ δ_G+c₀>δ at r=1.
- Λ_Γ is in no sphere, because each of the d+2 balls b_i contains limit points and no non-zero f vanishes at points of all of them.
- The point u for the normalisation exists by Baire's theorem, because δ_G<p.
- κ(Γ) ≤ δ−δ_G follows from P402, Theorem 1, and also from (6.1), as the text says.

**(d) Section 9(b),(c).**

- p=⌊(d−1)/2⌋ is the largest p with 2(p+1) ≤ d+1, and p=⌊d/2⌋ is the largest with 2p ≤ d. So the floor functions are right for these constructions.
- At thickness c₀′h the phase varies by at most 1, and the sets lie in Λ_Γ(C₁h^ρ) for every ρ<1.
- In 9.1 the loss h^{−2d(1−ρ)} is absorbed by ε₁.

**(e) P402.** I re-read Theorem 1 with (6.1), Lemmas 14–16 and §9.6: they are correct, and are used only for δ ≤ 1 or δ ≤ p/2. The value δ=p/2 is reached through δ̃. Lemma 16 needs δ ≤ 1 or δ<d/2, which holds since p<d.

**(f) Sections 10 and 11.** The sentences that say more than is proved are those in findings 1, 2, 7 and 8. The rest of §10 is correct. In particular, density in (d−1,d) follows from Theorem C with n=d+1, and the open range for d=3 is 1<δ ≤ 3/2.

## 5. Attempts to break the results

- **n=2, 3.** For n=2 the hyperplanes are geodesics and the cells are compact polygons. The results agree with Bowen and Rao.
- **Even n ≥ 4.** Bowen 2015 keeps the exponents of free groups away from n−1. There is no conflict: the groups G_C are not claimed to be free.
- **Lattices in Sp(m,1) and F₄^{−20}** have a growth gap (Corlette). The proof does not prove too much: it needs separating totally geodesic hypersurfaces, which do not exist there.
- **Trivial or cyclic G_C.** The exponent is 0, and (Q2) gives (n−1)²/4, as it should.
- **gv=−v in (7.1).** Then |a|=2m, which is excluded for large N.
- **Endpoints.** δ=n−1 is covered since t<m. δ=(n−1)/2=p/2 is covered by δ̃ in Case 1.
- **δ=d−1 in Theorem B** agrees with (0.1). For δ>d−1 the construction gives only κ ≤ δ−δ_G with δ−δ_G ≥ δ−(d−1), so there is no conflict with Theorem A.
- **Lemma U with G=Γ₀** gives an exponent ≥ n−1+c₀. As c₀ ≤ 1/2 and n ≤ d, this stays below d.
- **Groups preserving a totally geodesic subspace** have α=0 and κ=0. This is why "not contained in a sphere" is needed, and Lemma E(b) provides it.
- **Small d.** For d=2, D(b) is empty (p=0), and there are no linked circles in S². For d=3 it uses two great circles of S³ at distance √2. For d=2, 3, D(c) has p=1 and adds nothing to P402. The new range is non-empty for d ≥ 3 in B, d ≥ 5 in D(b), and d ≥ 4 in D(c).
- **Exact test of (7.1)** over Z[√2], for n=2, 3, 4 and N=3, 4, 5, 7, 8: 5796 tests, no violation. This is evidence only; the proof does not need it.

## 6. Second derivations of the critical steps

**Lemma U by a Perron–Frobenius argument.** Let ρ_j=ι_{g_jB} and let σ∈(δ_G,d].

1. By Lemma R(i) the words γ=h₀ρ_{j₁}h₁ρ_{j₂}⋯ρ_{j_k}h_k, with h_i∈G and h_i≠1 if 1 ≤ i<k and j_i=j_{i+1}, are pairwise different.
2. Since ρ_jg_jo=g_jι_Bo, the triangle inequality gives d(o,γo) ≤ d(o,h₀g_{j₁}o)+kD_B+Σ_{i<k}d(g_{j_i}o,h_ig_{j_{i+1}}o)+d(g_{j_k}o,h_ko).
3. Let M_{jk}=Σe^{−σd(g_jo,hg_ko)}, summed over h∈G with (h,k)≠(1,j), and q=e^{−σD_B}. Then Σ_γe^{−σd(o,γo)} ≥ Σ_{k≥1}q^k⟨a,M^{k−1}b⟩ with positive vectors a, b.
4. By (8.5), Mφ ≥ (c₂/(σ−δ_G)−1)φ for the positive vector φ_j=φ(g_jo).
5. So the series diverges if σ−δ_G ≤ c₂/(1+e^{σD_B}), in particular if σ−δ_G ≤ c₁c₂. Hence δ(Ĝ) ≥ δ_G+c₁c₂, the same constant as in the text.

**A weaker form of (7.2) by the pigeonhole principle.** Let ∫f²=1. The shells {t ≤ r<t+1}, 0 ≤ t<⌊L⌋, are disjoint, so one of them carries mass ≤ 1/⌊L⌋ of f². Localise with θ_t=(π/2)min(1,max(0,t+1−r)), whose gradient is ≤ π/2 and lives on that shell. This gives λ(G_C) ≥ λ_*−π²/(4⌊L⌋), so y_{G_C} ≤ max y_{G_{C′}}+(π/2)⌊L⌋^{−1/2}. The steps still tend to 0, which is enough for (7.5) and Theorem C.

**The second half of (9.3), shorter.** Use |gx−gy|=(|g′(x)||g′(y)|)^{1/2}|x−y| with a point y∈K₁ away from the direction of g^{−1}o.

## 7. Sources compared with the text

I opened each source in the version named. "Correct" means that statement, hypotheses and conventions agree with the quotation.

**Quoted correctly:**

- Anker–Zhang, arXiv:2006.06473v2 (22 July 2021), Theorem 1.1.
- Witte Morris, arXiv:math/0106063v6 (7 May 2015), §6.4.
- Bourgain–Dyatlov, arXiv:1704.02909v2 (17 May 2017), Theorems 1 and 2.
- Li–Naud–Pan, arXiv:1902.01103v1 (4 Feb 2019), Remark 1.2(1).
- Khalil, arXiv:2404.09424v2 (25 July 2024), Theorem 1.1 and Remark 1.2.
- Baker–Khalil–Sahlsten, arXiv:2407.16699v3 (20 Dec 2024), Corollary 1.22 and Remark 1.23.
- Backus–Leng–Tao, arXiv:2302.11708v3 (9 Oct 2023), Theorem 1.6.
- Lequen–Sahlsten, arXiv:2607.18010v1 (20 July 2026), abstract only.

**Quoted correctly up to a finding:**

- Dyatlov–Zahl, arXiv:1504.06589v3 (11 May 2016), Definition 1.1 and Theorem 3: finding 5.
- CLWY, Theorems A and B: findings 4 and 9.
- Peng–Wu, doi:10.5281/zenodo.25736469, v1.0.1 (29 Dec 2026): finding 10.

**Dates of the other sources used in the findings:** Magee, arXiv:1112.2004v3 (10 Oct 2013). Brody–Reyes, arXiv:2404.01511v1 (1 Apr 2024). Rao, arXiv:2302.01995v2 (21 Mar 2023). Fraser, arXiv:2606.13170v1 (11 June 2026). Li–Zhang, arXiv:2612.01951v1 (1 Dec 2026), abstract only. Belolipetsky–Thomson, arXiv:1008.2646v4 (17 Mar 2011). Swanepoel, arXiv:0707.0213v1 (2 July 2007). Bergeron–Wise, arXiv:0908.3609v3 (17 Feb 2010). Magee, arXiv:2403.00928v2 (2 Apr 2024). Hide–Petri–Roig-Sanchis–Thomas, arXiv:2512.13139v1 (15 Dec 2025). McMullen 1999: author's version of 3 October 1997. Furusawa 1991: journal version (J-STAGE).

## 8. Earlier or simultaneous results

I searched arXiv (by relevance and by date), zbMATH Open and Crossref, and the citation lists of ten papers: Bowen 2009 and 2015, Magee, Li–Wise, CLWY, Baker–Khalil–Sahlsten, Backus–Leng–Tao, Li–Naud–Pan, Dyatlov–Zahl, Brody–Reyes.

- **Theorem B, Theorem D(b),(c), Lemma U:** nothing found that contains them.
- **Theorem C, n ≥ 4:** nothing found that contains it. Known were the lower half [0,(n−1)/2] (CLWY, Theorem B) and the endpoint n−1 (finding 2). The density in between does not follow formally from these: the "growth controlled" classes of CLWY §4 turn density into attained values, not an endpoint into density.
- **Theorem C, n=2, 3:** known in a stronger form (finding 3).
- **Related, no overlap:** Skenderi–Yehuda, arXiv:2608.19101v1 (19 Aug 2026), Theorem 4.1: for hyperbolic groups the existence of a growth gap does not depend on the metric. Skenderi, arXiv:2608.04966v1 (5 Aug 2026). Kwon, arXiv:2607.21294v2 (22 Aug 2026). Oh, arXiv:2612.40056v1 (23 Dec 2026).

## 9. What I could not check

- Theorem A and Sections 0–6 are with the other referee. D(a) and the half κ_*>0 of the Corollary depend on them.
- Millson 1976, Bergeron–Haglund–Wise 2011 and the full text of Li–Wise 2020 are not openly available. I quote them only through Magee, Bergeron–Wise and Brody–Reyes.
- P402, Theorems 3, 5 and 6, quoted in §§0 and 10: I compared the statements but did not re-prove them.
