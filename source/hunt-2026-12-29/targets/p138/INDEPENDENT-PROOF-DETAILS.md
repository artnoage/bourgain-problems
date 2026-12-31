*Two supplements to the second proof for P138, [`INDEPENDENT-PROOF.md`](INDEPENDENT-PROOF.md) and [`INDEPENDENT-PROOF-2.md`](INDEPENDENT-PROOF-2.md), by the same author. Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build); not refereed, and no human has checked it. They are not part of the proof: the proof does not use them. The three auditors of the proof had them as a help; one of them compared them with Sections 7 to 10 and found one misprint, which is corrected; another one read them and found that they agree with the proof. The formulas, which the author had written in plain text, are typeset here, and those of Part B, which were written in ASCII letters, are in the notation of the proof. sha256 of the author's final texts: a0d213a87334cf901f8c8f133ad76cd9a172be0316cb0ec427960695b109fb20 (A), 1f85ec96e99c4f12b2e0340c3161cb31881238726190683145c3690106d35fab (B).*

# Supplements to the second proof for P138

## A. Details for the delicate steps

Same notation as in the proof. Nothing here is used in the proof; it only writes out steps that are short there.

### D1. Why (2.1) holds: the case $`r=2,\ 3`$

$`r=2`$: $`(1/2\pi)\int|u|^4=2M^2-\sum I_n^2+(k\ne0\text{ part})`$. The $`k=0`$ part is $`\sum_nI_n^2+4\sum_{n<l}I_nI_l=2(\sum I_n)^2-\sum I_n^2`$.

$`r=3`$: the $`k=0`$ part is $`6M^3-9M\sum I_n^2+4\sum I_n^3`$. A term with $`|k|=4`$ of $`(1/2\pi)\int|u|^6`$, for instance $`u_au_b\bar u_c\bar u_d`$ with $`a,b,c,d`$ distinct, $`a+b=c+d`$, has the coefficient $`(3!)^2/(1\cdot1\cdot1\cdot1)=36`$ times $`\sum_{n\notin\{a,b,c,d\}}I_n`$ plus $`18(I_a+I_b+I_c+I_d)`$, that is $`36M-18(I_a+I_b+I_c+I_d)`$. So a factor $`I_n`$ without $`u_n`$ does not occur after $`M`$ is frozen. If one did not do this, the frequency $`\omega_l`$ would contain terms $`\sum I_n\cdot(\dots)`$ that do not decay in $`|l-n|`$, and the matrix $`\partial\omega/\partial I`$ would not be a small perturbation of $`-b\cdot\mathrm{Id}`$ on $`\ell^2`$, uniformly in $`N`$.

### D2. Lemma 5.1 for one inner mode

$`v=J^mu^{(\kappa)}`$, $`v'=J^{m'}u^{(\kappa')}`$, $`S=|\kappa|+2m`$, $`S'=|\kappa'|+2m'`$. With $`I=\xi+J`$ and $`\{J,u^{(\kappa)}\}=i\kappa u^{(\kappa)}`$:

```math
\{v,v'\}=i(m\kappa'-m'\kappa)J^{m+m'-1}u^{(\kappa)}u^{(\kappa')}+J^{m+m'}\{u^{(\kappa)},u^{(\kappa')}\} .
```

If $`\kappa\kappa'\ge0`$ the second term vanishes and $`u^{(\kappa)}u^{(\kappa')}=u^{(\kappa+\kappa')}`$. If $`\kappa\kappa'<0`$, $`c=\min(|\kappa|,|\kappa'|)`$: $`u^{(\kappa)}u^{(\kappa')}=I^cu^{(\kappa+\kappa')}`$ and $`\{u^{(\kappa)},u^{(\kappa')}\}=\pm i\kappa\kappa'I^{c-1}u^{(\kappa+\kappa')}`$, $`|\kappa+\kappa'|+2c=|\kappa|+|\kappa'|`$.

Majorants: the first term is $`\ll|m\kappa'-m'\kappa|e^{-2\tau(m+m'-1)}y^{2(m+m'-1)}(\xi+e^{-2\tau}y^2)^cy^{|\kappa+\kappa'|}\ll e^{2\tau}|m\kappa'-m'\kappa|e^{-2\tau(m+m')}y^{S+S'-2}`$, the second $`\ll|\kappa\kappa'|e^{-2\tau(m+m')}y^{S+S'-2}`$. Since $`e^{2\tau}\ge1`$ and $`|m\kappa'-m'\kappa|+|\kappa\kappa'|\le(|\kappa|+2m)(|\kappa'|+2m')`$, the sum is $`\ll e^{2\tau}\cdot(Sy^{S-1}e^{-2\tau m})(S'y^{S'-1}e^{-2\tau m'})`$.

Here $`(\xi+e^{-2\tau}y^2)\ll y^2`$ is used coefficientwise in $`z=y-\zeta`$. It is false coefficientwise in $`y`$ (the constant $`\xi`$); that is why $`\zeta_n`$ is part of the domain.

Weights: $`\langle\nu\rangle`$ has to be paid only if the product contains $`J_\nu`$ to the power one and no $`u_\nu`$. Either $`\kappa'=-\kappa\ne0`$, then the second factor $`F`$ carries $`\langle\nu\rangle`$ because of $`\tilde t_\nu`$; or $`\kappa=\kappa'=0`$ and one factor is $`J_\nu`$ itself.

### D3. The preliminary step (§7.3)

Scale: $`R_*=2e^{-0.8\lambda_0}`$. $`\|P_{-1}\|_{-1}\le CR_*^4`$, divisors $`\ge2`$, so $`\chi=R_*^{-2}\|F_{-1}\|^\sim\le Cp_0R_*^2=𝔭_0e^{-1.6\lambda_0}`$, and the new terms are of size $`𝔭_0R_*^6=𝔭_0e^{-4.8\lambda_0}`$, less than $`e^{-4.4\lambda_0}`$. The quartic terms with all four legs in $`\{\lambda_n\ge5.5\lambda_0\}`$ are not removed: for them $`\langle n_1\rangle/|k\cdot n^2|`$ is not bounded (for instance $`k=e_m+e_{m+3}-e_{m+1}-e_{m+2}`$, $`k\cdot n^2=4`$, $`m`$ large), so the norm with the weights $`\tilde t_\nu`$ would not be bounded uniformly in $`N`$. They need not be removed, since $`R_n^{(0)}=e^{-(1.1+11\sigma_*)\lambda_0}`$ for these modes and four such legs give $`e^{-4.4\lambda_0-44\sigma_*\lambda_0}`$. The factor $`e^{-44\sigma_*\lambda_0}`$ beats the constant $`C`$; this is one of the two reasons for the term $`\sigma_i\min(\lambda_n,5.5\ell_i)`$ in $`\eta_i`$ (the other is the loss $`\delta_i`$ of domain in each step).

### D4. The estimate (7.10) with the weights

Let $`D=D(k)`$, $`g=g_k`$, so $`|k\cdot\omega_i|\ge D-|g|`$ and $`1/(k\cdot\omega_i)=\sum_j(\mp g)^j/D^{j+1}`$ up to signs. Let $`A=P_{i,k}u^{(k)}`$.

Case $`k_\nu\ne0`$. Every monomial of $`A/(k\cdot\omega_i)`$ contains $`u_\nu`$ or $`\bar u_\nu`$, so its $`\tilde t_\nu`$ is $`\langle\nu\rangle`$, and $`\langle\nu\rangle\le\langle n_1(k)\rangle`$. Unweighted, $`[A/(k\cdot\omega_i)]\ll[A](D-[g])^{-1}`$, and $`[A]=[A]^\nu`$.

Case $`k_\nu=0`$. In $`A`$, $`g`$ and $`A/(k\cdot\omega_i)`$ the mode $`\nu`$ occurs only through $`J_\nu^{m_\nu}`$, so $`\tilde t_\nu=t_\nu`$. Lemma 5.1 gives $`[Ag^j]^\nu\ll[A]^\nu([g]^\nu)^j`$. For $`k_\nu=0`$ Lemma 6.2 bounds $`𝐃_i[g]^\nu`$ (this is where $`l\ne\nu`$ is needed).

In both cases $`𝐃_i\{[A]^\nu/(D-[g]^\bullet)\}\le2D^{-1}𝐃_i[A]^\nu+4D^{-2}[A]^\nu𝐃_i[g]^\bullet\le4D^{-1}𝐃_i[A]^\nu`$.

For $`\langle n_1(k)\rangle>p_i`$ one has $`\langle n_1(k)\rangle/D\le2\langle n_1\rangle/|n_1|\le4`$, otherwise $`\langle n_1(k)\rangle/D\le p_ie^{2.06\ell_i}`$. So the weight $`\langle\nu\rangle`$ in $`\tilde t_\nu`$ costs only $`p_i`$. No derivative is lost, uniformly in $`N`$.

### D5. Lemma 8.1 on a closed set

The two points $`\xi`$, $`\xi+te`$ belong to the closed set $`\Xi_i^-`$, the segment between them in general does not. For $`i'<i`$ the function $`\partial_{I_l}Z^{(i')}`$ is defined on $`𝒱_{i'}`$, a union of polydisc-like sets around the points of $`\Xi_{i'}`$.

(a) If $`|te_n|\le\varsigma_{i'}/4`$ for $`n\in\mathrm{In}_{i'}`$, then the whole segment $`\{(\xi+ste,0)\}`$ lies in $`𝒱_{i'}(\xi|_{\mathrm{In}_{i'}})`$: the inner actions differ from the centre by less than $`\varsigma_{i'}/2`$, and for the other modes $`\sum|u_n|/R_n^{(i')}\le\sum\zeta_n/R_n^{(i')}\le1/100<1/8`$. There $`Z^{(i')}`$ is given by one power series, and the mean value theorem with (6.2) applies. At $`s=1`$ the value agrees with the one computed from the centre $`(\xi+te)|_{\mathrm{In}_{i'}}`$, because $`Z^{(i')}`$ is one function on $`𝒱_{i'}`$.

(b) If not, $`|t||e|_2>\varsigma_{i'}/4=e^{-2.12\ell_{i'}}/(64\#_{i'}^4)`$, and each of the two values is $`\le e^{-2.32\ell_{i'}}/\langle l\rangle`$ by (7.4), so the difference is $`\le𝔭_{i'}e^{-0.2\ell_{i'}}|t||e|_2/\langle l\rangle`$.

Neither a Whitney extension nor a Lipschitz estimate on $`\Xi_i^-`$ as a whole is needed.

### D6. Why the measure loss is summable

For fixed $`k`$ the direction $`e`$ has all its modes in $`\{\lambda_n<\ell_{i+1}\}`$, where the actions are $`\ge e^{-2\ell_{i+1}}/𝔭_i`$ on $`𝒯`$. The bad set has length $`\le4e^{-2.06\ell_i}/|b|`$ on each segment, the density along the segment is $`\le𝔭_ie^{2\ell_{i+1}}=𝔭_ie^{2.02\ell_i}`$. The number of relevant $`k`$ is $`\le e^{0.006\ell_i}`$ (Lemma 4.2(d)): $`k`$ with $`\langle n_1(k)\rangle>p_i`$ need no condition at all, because $`|k\cdot n^2|\ge|n_1(k)|`$ for them.

### D7. Energy (Lemma 9.2), far part

$`E`$ weights the action of mode $`n`$ by $`e^{2\lambda_n}`$. A single monomial $`u^{(k)}`$ with far legs $`f_1,f_2`$ (opposite signs, $`|f_1-f_2|=r`$ small) changes $`E`$ by $`|1/a_{f_1}-1/a_{f_2}|\sim r|f_1|^{\theta-1}/a_{f_1}`$, not by $`1/a_{f_1}`$; and the divisor is $`\ge c\,r|f_1|`$. The quotient is $`|f_1|^{\theta-2}/a_{f_1}`$, summable over $`f_1`$ after multiplication by $`\lambda_{f_1}`$. With three far legs $`g_1+g_2=g_3+(\mathrm{near})`$ the same follows from the factorisation (4.1).

## B. Order of the constants and uniformity

*Order of choice.* (1) $`f`$, $`\theta`$ are given; $`b=f'(0)`$. (2) $`\delta_0(f)`$ (Section 1), $`\kappa_0(f)`$ (Section 2), the constants $`C`$ of Lemma 2.1 (they depend only on $`f`$). (3) $`\sigma_*=10^{-5}`$, $`\varphi`$, $`B_i=2200(i+1)(i+2)`$: numbers. (4) $`C_1(\theta)`$ in Lemma 4.2, $`p_i=\ell_i^{C_1}`$. (5) $`\lambda_0\ge\lambda_*(f,\theta)`$, last. $`N`$, $`T`$, $`\kappa\in(0,\kappa_0]`$, the step $`i`$ and the modes are arbitrary; $`J`$ depends on $`N`$, $`T`$, but no estimate gets worse with $`J`$ (all sums over the steps are geometric or faster, started at $`\lambda_0`$).

*Why $`C_1`$ is not circular.* Put $`q_i=B_i\ell_i/\lambda_0\le C(1+i)^2(1.01)^i\le C\ell_i^2`$ and $`Q_i=(5.5\ell_{i+1})^{1/\theta}`$. Lemma 4.2 needs $`p_i\ge q_i`$, $`\#_i`$, $`12q_i^2Q_i^2+1`$, $`C(q_i^2Q_i^2+1)`$, $`Cq_i`$. All of these are powers of $`\ell_i`$ with exponents that depend on $`\theta`$ only, so $`C_1=C_1(\theta)`$ exists. The only condition that links $`p_i`$ and $`\lambda_0`$ the other way is $`\exp((1-2^{-\theta})x^\theta)\ge x^3`$ for $`x\ge p_i/4`$, true for $`\lambda_0`$ large once $`\theta C_1\ge1`$.

*Conditions "$`\lambda_0`$ large"* (each holds for all $`i\ge0`$ as soon as it holds for $`\lambda_0`$, because $`x^C\exp(-\varepsilon x)`$ is decreasing for $`x\ge C/\varepsilon`$):

- Section 1: $`\sum(1+n^2)a_n\le\delta_0^2/8`$.
- (3.5): $`\sum\zeta_n/R_n`$ and $`\sum(\zeta_n/R_n)^{1/2}\le1/100`$; uses only $`\zeta_n/R_n\le(40\langle n\rangle\lambda_n)^{1/2}\exp(-0.1999\lambda_n)`$, which is summable in $`n`$ for every $`\theta>0`$, uniformly in $`i`$.
- Lemma 4.2(d): $`C(1+i)^C\le0.001\ell_i`$ and $`2p_i\exp(-0.0275\ell_i/B_i)\le1`$; $`\ell_i/B_i\ge c(\lambda_0\ell_i)^{1/2}`$.
- (7.2): $`\#_0\ge8`$, $`\exp(-0.0073\lambda_0)\le1/8`$, $`\exp(-0.0212\lambda_0)\le1/2`$.
- §7.3: $`Cp_0R_*^2\le1/16`$, $`Cp_0R_*^6\le\exp(-4.7\lambda_0)`$, $`C\exp(-44\sigma_*\lambda_0)+\ell_0^C\exp(-0.4\lambda_0)\le1/2`$.
- (7.4)–(7.6): exponents $`-4.53+2.2008<-2.32`$, $`-4.53+4.4016<-0.12`$, $`-4.7+1.6`$ $`(i'=-1)`$, and $`p_i\cdot C\cdot\exp(-2.08\ell_i)\le\exp(-2.07\ell_i)`$.
- (7.10): $`16p_i\exp((2.06-4.4)\ell_i)\le\exp(-2.339\ell_i)`$. §7.6: $`\exp((2.201-2.339)\ell_i)<1/8`$ and $`\exp(-2.339\ell_i)<\exp(-2.12\ell_i)/(32\#_i^4)`$.
- (7.12): $`32(i+2)^2\exp(-0.138\ell_i)\le\exp(-0.13\ell_i)`$. Next step: $`-4.53<-4.444-0.08`$, $`\sum\exp(-0.08\ell_i)\le1/2`$, $`\sigma_*\lambda_0\ge1`$.
- Lemma 8.1: $`C\sum\exp(-0.12\ell_i)\le|b|/4`$ (case (a)); $`\mathrm{poly}(\ell_i)\exp((2.12-2.32)\ell_i)`$ (case (b)).
- Lemma 8.2: $`\mathrm{poly}(\ell_i)\exp((2.02-2.06+0.006)\ell_i)\le\exp(-0.03\ell_i)`$.
- Lemma 9.2: $`\mathrm{poly}(\ell_i)\exp((2.12-2.34)\ell_i)\le\exp(-0.2\ell_i)`$, $`\mathrm{poly}(\ell_i)\exp((2.201-2.34)\ell_i)\le\exp(-0.1\ell_i)`$, same for the energy.
- Section 10: $`\sum_{i\ge-1}\exp(-0.1\ell_i)\le1/10`$, $`\sum\exp(-0.03\ell_i)\le1/8`$, $`\sum\exp(-10\lambda_n)`$ small, $`\sum10\lambda_na_n\le\kappa_0`$.

*Uniformity in $`N`$.* Sums over modes occur only as: $`\sum\zeta_n/R_n`$ (summable), $`𝐃_i`$-norms (one leg free, the others summed with $`\sum y_n/R_n\le1`$), Hardy's inequality on $`\ell^2(ℤ)`$ (Lemma 8.1), $`\sum\langle l\rangle^{-2}`$ (Lemma 8.1(b)), $`\sum_f\lambda_f\langle f\rangle^{\theta-2}`$ (Lemma 9.2, far part), and number of $`f`$ with $`\langle f\rangle\le p_i`$ (polynomial in $`\ell_i`$).

*Measurability.* $`\Xi_i`$ closed (continuity of $`\omega^{(i)}`$ on the closed set $`\Xi_i^-`$), $`K_\kappa`$ compact, the set in (★) closed, $`E^+`$ lower semicontinuous, $`C^\infty`$ a Borel subset of $`H^1`$ with the trace $`\sigma`$-algebra.
