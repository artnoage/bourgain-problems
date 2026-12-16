# Bourgain problems on Left to Solve

[Left to Solve](https://lefttosolve.com/) hosts mathematical statements and proof attempts in Lean 4. This index connects the problem sheets to that work. The collection's status disks follow its own review process.

## Proposals

Submitted by [@artnoage](https://github.com/artnoage) on 16 December 2026. A maintainer reviews each [proposal](https://lefttosolve.com/submit) before it appears on the [public list](https://lefttosolve.com/proposed).

| Sheet | Question sent for review | Status on 16 December 2026 |
| --- | --- | --- |
| [P232](problems/p232-cilleruelo-granville-lattice-points-short-arcs/problem.pdf) | Uniform bounds for lattice points on arcs of length $R^\delta$ for every $0<\delta<1$ | Sent, receipt unavailable |
| [P300](problems/p300-points-thin-strips-n-points-unit-square-o-every/problem.pdf) | Can $n$ points in the unit square meet every strip of half-width $1/n$ in at most a constant number of points? | P-0083, awaiting review |
| [P335](problems/p335-sum-free-multiplicative-subgroups-p-q/problem.pdf) | Prime-field upper bound only. Must every multiplicative subgroup of size at least $p^{2/3+\varepsilon}$ contain an additive triple for sufficiently large primes $p$? | P-0085, awaiting review |
| [P339](problems/p339-uniform-expansion-sl-p-cayley-graphs/problem.pdf) | Uniform expansion of Cayley graphs of $\mathrm{SL}_2(\mathbb F_p)$ for all primes and all generating sets of each fixed size | P-0086, awaiting review |
| [P376](problems/p376-markoff-mod-p-graphs-expanders/problem.pdf) | Uniform vertex expansion for the Markoff graphs modulo primes under the three Vieta involutions | P-0084, awaiting review |

## Lean drafts

The [eight Lean drafts](https://github.com/artnoage/open-math-agents/tree/f1d935cb34c32495c65c3f496a4cf6c2ae333283/drafts/bourgain) cover P300, P335, P339 and P376 above, plus the four questions below. They compile with Lean 4.33.1 and the Mathlib version used by Left to Solve. Each file leaves one theorem open for a proof.

| Sheet | Scope of draft |
| --- | --- |
| [P175](problems/p175-erdos-szemeredi-z-k-fold-version/problem.pdf) | The integer sum–product conjecture for every fixed $k\ge 2$ |
| [P269](problems/p269-mcmullen-s-trace-question-cf-semigroups/problem.pdf) | The determinant-one version for some digit alphabet $\{1,\ldots,H\}$. See also [Question 8.1](papers/p327-local-global-conjecture-traces.pdf). |
| [P288](problems/p288-minimal-spacing-lattice-points-s/problem.pdf) | Minimum chord distance on the unit sphere for $n\not\equiv 0,4,7\pmod 8$ |
| [P394](problems/p394-gaps-between-sums-two-squares-n-eps/problem.pdf) | Gaps between consecutive sums of two squares for every exponent $\varepsilon>0$ |

## Existing statements

These entries come from other sources. The links point to the precise statements on Left to Solve so readers can compare their scope with each sheet.

| Sheet | Lean statement | Scope |
| --- | --- | --- |
| [P061](problems/p061-mahler-conjecture-reverse-santalo-constant/problem.pdf) | [Mahler volume product](https://lefttosolve.com/p/wpc-mahler-conjecture) | Origin-symmetric convex bodies |
| [P116](problems/p116-rokhlin-s-multiple-mixing-problem/problem.pdf) | [Rokhlin multiple mixing](https://lefttosolve.com/p/arxiv-2411.07234) | All orders of mixing |
| [P117](problems/p117-falconer-distance-set-conjecture-n-threshold/problem.pdf) | [Falconer distance sets](https://lefttosolve.com/p/wp-falconer-s-conjecture) | Compact sets of Hausdorff dimension greater than half the ambient dimension |
| [P226](problems/p226-furstenberg-s-measure-conjecture-context-only/problem.pdf) | [Furstenberg ×2 and ×3](https://lefttosolve.com/p/wp-furstenberg) | Ergodic invariant probability measures |
| [P277](problems/p277-sarnak-s-moebius-disjointness-conjecture/problem.pdf) | [Sarnak Möbius disjointness](https://lefttosolve.com/p/wp-sarnak-conjecture) | Continuous observables on compact metric systems of zero topological entropy |
| [P341](problems/p341-selberg-s-eigenvalue-conjecture/problem.pdf) | [Selberg eigenvalue conjecture](https://lefttosolve.com/p/wp-selberg-s-1-4-conjecture) | Congruence subgroups, including principal congruence subgroups |
| [P378](problems/p378-frobenius-markov-uniqueness/problem.pdf) | [Markov number uniqueness](https://lefttosolve.com/p/wp-uniqueness-conjecture-for-markov-numbers) | Normalized Markoff triples with the same largest coordinate |
| [P415](problems/p415-refined-rudin-24n-maximizes-squares/problem.pdf) | [Refined Rudin conjecture](https://lefttosolve.com/p/RudinsConjecture.rudins_conjecture_strong) | The progression beginning at 1 with step 24 attains the maximum for $N\ge 6$ |
