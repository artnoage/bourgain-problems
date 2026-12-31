# P416 · Polynomial preimages of arithmetic progressions

[Paper](paper/polynomial-preimages.pdf) · [Zenodo](https://doi.org/10.5281/zenodo.25710245) · [Lean 4.35.0 source](https://github.com/artnoage/polynomial-preimages-lean/tree/f8bf1de19087027091c6304d17ee5b1893d661fc)

**Proposed solution, pending audit.** (Added on 31 December 2026 by the maintainers: the check was made on 28 December. The manuscript was compared with the sheet and the Lean development was rebuilt; no fatal gap was found, and P416 and P414 have green disks.) The [P416 sheet](../problem.pdf) already records a bound with an additive cost for the number of distinct prime factors of the step. This contribution addresses the remaining uniform estimate.

For each integer $k\ge2$ there is a positive $C_k$ such that, for every $P\in\mathbb Z[X]$ of degree $k$, all integers $a,q$ with $q\ne0$, and every integer $N\ge1$,

$$
\#\{t\in\mathbb Z : P(t)\in\{a+q,a+2q,\ldots,a+Nq\}\}\le C_kN^{1/k}.
$$

The estimate counts every integer input. The constant depends only on the degree. For $P=X^k$, this bounds the number of distinct integer $k$th powers in the progression, giving [P414](../../p414-rudin-s-conjecture-k-th-power-analogue/problem.pdf) without a logarithmic loss. The paper discusses earlier results on power maxima and on the residue theorem. It makes no claim to determine the maximizing progressions.

## What to check

1. [Challenge.lean](https://github.com/artnoage/polynomial-preimages-lean/blob/f8bf1de19087027091c6304d17ee5b1893d661fc/Challenge.lean) lists four statements. The quantifier for the constant in the first one precedes the choice of polynomial, step and progression.
2. Theorem 2 of the paper proves the local estimate identified in [the project note, §3.8](https://github.com/paatai/bourgain-problems/blob/8769f2da105912f082b8c2f320897a86ef81c0b0/source/targets/kth-powers-ap/STATUS.md#L514-L520). Fix $k\ge 2$. For any positive integer $q$, let $F$ be an integral polynomial of degree at most $k$ such that no prime dividing $q$ divides every coefficient. Each closed interval of length $q^{1/k}$ contains at most $B_k$ integers $t$ satisfying $q\mid F(t)$. The constant depends only on $k$. Pages 4–5 treat repeated roots by using the common spacing of the actual solutions.
3. Theorem 3 gives the residue bound in Cilleruelo and Granville's Conjecture 10. Our proof uses OpenAI's formal logarithmic Jacobian theorem via M. Guillabert's interface. Its dependencies are in the archive. Page 2 describes another route through an earlier conditional result and OpenAI's Theorem A.

## Reproduce the checks

From the directory containing this guide, choose a new destination and run

```bash
bash fetch-lean.sh "$HOME/p416-check"
cd "$HOME/p416-check/polynomial-preimages-lean-f8bf1de"
lake exe cache get
lake build Challenge Solution
lake env lean --stdin <<'LEAN'
import Solution
#print axioms BourgainP416.p416_integer_progression_bound
#print axioms BourgainP416.critical_interval_congruence_bound
#print axioms BourgainP416.uniform_residue_bound
#print axioms BourgainP416.p414_kth_powers_bound
LEAN
```

The four deliberate placeholders belong to the independent challenge. The proofs in Solution import no challenge code. The comparison configuration is `comparator-p416.json`. The axiom list for each theorem contains only `propext`, `Classical.choice` and `Quot.sound`.

The paper is licensed under CC BY 4.0. The Lean source archive is licensed under Apache 2.0 and includes third-party notices. Vaios Laschos directed the project. AI agents developed the argument. Gemini wrote the Lean proofs and Codex prepared the manuscript and audited the proofs.
