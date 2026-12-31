# P256 · Width of regular nodal arcs on the flat torus

[Paper (PDF)](paper/bourgain-rudnick-nodal-width.pdf) · [Zenodo](https://doi.org/10.5281/zenodo.25675733) · [Lean source](https://github.com/artnoage/bourgain-rudnick-nodal-width-lean/tree/47cc2b9783deb6d3b80eb4d3f2772421a129d1c1) · [Mechanical check](https://github.com/artnoage/bourgain-rudnick-nodal-width-lean/actions/runs/52055970713)

**Claimed, audit pending.** (Added on 31 December 2026 by the maintainers: the check was made on 28 December. The manuscript was compared line by line with the sheet and the Lean development was rebuilt; no fatal gap was found, and P256 has a green disk.) This is a proposed solution to
[P256](https://github.com/paatai/bourgain-problems/blob/8769f2da105912f082b8c2f320897a86ef81c0b0/problems/p256-width-regular-nodal-arcs-t/problem.pdf),
[Bourgain and Rudnick's Conjecture 1, (1.7)](https://arxiv.org/pdf/1012.3843v2#page=3).

For every $\varepsilon>0$ there is a $c_\varepsilon>0$ such that every
regular arc $C$ in the zero set of a nonzero real toral eigenfunction of
frequency $\lambda>0$ satisfies

$$
w(C)<c_\varepsilon\lambda^{-1+\varepsilon}.
$$

The constant is uniform in the eigenfunction, the frequency and the arc.
The estimate applies to each arc, including one through a crossing.

## From the sheet to Lean

The [definitions](https://github.com/artnoage/bourgain-rudnick-nodal-width-lean/blob/47cc2b9783deb6d3b80eb4d3f2772421a129d1c1/P256/Challenge.lean#L35-L83)
use the finite Fourier expansion on the unit torus, so the eigenvalue
of $-\Delta$ is $4\pi^2\lambda^2$. Width is the infimum of the widths of
strips containing a lift of the arc. Translating the lift preserves width.

As in Definition 1, the lift has unit speed on $[0,\ell]$, with
$0<\ell<1$, $\kappa<\lVert\gamma''(s)\rVert<2\kappa$ and $2\kappa\ell<1$.
Lean takes a $C^2$ extension to the real line, obtained by using the
quadratic Taylor polynomial at each endpoint. The real constant $c$ in
`P256.Conjecture1` can be replaced by $\max(c,1)$ for explicit positivity.

The [two theorems in Solution.lean](https://github.com/artnoage/bourgain-rudnick-nodal-width-lean/blob/47cc2b9783deb6d3b80eb4d3f2772421a129d1c1/Solution.lean#L12-L18)
separate the steps.

1. `P256.cg_implies_conjecture1` proves the analytic implication. If the arc
   were too wide, a Gaussian estimate would isolate a sum of waves with
   frequencies in a short circular arc. The normalized sum would be
   exponentially small on a complex continuation of the nodal arc. The
   short-arc estimate bounds the number of waves. For such a bounded
   family, curvature forces an inverse-power lower bound somewhere on the
   same continuation. See §§2–6.
2. `P256.conjecture1` applies this implication to
   [`ShortArc.conjecture_12_1`](https://github.com/artnoage/bourgain-rudnick-nodal-width-lean/blob/47cc2b9783deb6d3b80eb4d3f2772421a129d1c1/AllRadii.lean#L26).
   This is the short-arc bound from [P232](https://github.com/paatai/bourgain-problems/pull/6).
   The archive includes its proof and the required OpenAI and CRX sources.
   Section 7 compares the arithmetic argument with
   [Radomskii, Corollary 1.2](https://arxiv.org/abs/2612.26799).
   Section 8 maps the paper to Lean declarations.

## Replay

Run the following from this directory on Linux with Bash, curl, unzip,
GNU coreutils, Git and elan. Choose a new destination for the download.
[The script](fetch-lean.sh) checks the SHA-256 digest of the Zenodo archive
before unpacking it, then checks the source manifest. The project pins
Lean and Mathlib v4.35.0.

```bash
(
set -e
bash fetch-lean.sh "$HOME/p256-check"
cd "$HOME/p256-check/bourgain-rudnick-nodal-width-lean-47cc2b9"
lake exe cache get
lake build Solution
lake env lean --stdin <<'LEAN'
import Solution
#print axioms P256.conjecture1
#print axioms P256.cg_implies_conjecture1
#print axioms ShortArc.conjecture_12_1
LEAN
lake env leanchecker --fresh Solution
)
```

Each query should report only `propext`, `Classical.choice` and `Quot.sound`.
The two `sorry` placeholders in the separate top-level `Challenge.lean`
specify Comparator targets. `Solution` imports the definitions from
`P256/Challenge.lean` and supplies both proofs independently of those placeholders.

Vaios Laschos directed the project. AI agents found the argument and
formalized it in Lean. The [preprint](https://doi.org/10.5281/zenodo.25675733)
is distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The [source notices](https://github.com/artnoage/bourgain-rudnick-nodal-width-lean/blob/47cc2b9783deb6d3b80eb4d3f2772421a129d1c1/NOTICE) give the licenses and attribution for the Lean development.
