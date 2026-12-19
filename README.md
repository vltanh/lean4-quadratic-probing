# Quadratic probing outside the square-root window, in Lean 4

[![Lean Action CI](https://github.com/vltanh/lean4-quadratic-probing/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/vltanh/lean4-quadratic-probing/actions/workflows/lean.yml?query=branch%3Amain)

How long does the next insertion take when only $m$ of $n$ slots remain empty? Independent random probes would take $n/m$ attempts on average. In quadratic probing a single random home determines the entire search. The manuscript gives order $n/m$ outside a logarithmic window around $m=\sqrt n$. The sharp order at $m=\lfloor\sqrt n\rfloor$ remains open.

**Lean proves the lower bound in Theorem 1.1, the coverage facts and the composite counterexample.** The upper estimates rely on the arguments in the paper.

[Manuscript (PDF)](docs/paper/main.pdf) · [Manuscript source](docs/paper/) · [Result and proof map](docs/results.md)

![The slot visited on each probe from home zero. Squares modulo seven find the vacancy on probe eleven. Triangular offsets modulo eight find it on probe three.](docs/figures/probes.svg)

*The only free slot is $3$. Modulo $7$, no square reaches it from home $0$. Repeated probes count, and the linear scan starts back at home. Modulo $8$, the triangular offsets begin $0,1,3$. [Figure and generator](docs/figures/)*

## Definitions

Distinct keys arrive at independent uniform homes in an initially empty table. Each takes the first free slot, without deletions or relocations. From home $h$, probe $h+p_i$ modulo $n$ starting at $i=0$. The cost $T_m$ includes the successful probe.

| Table size | Offset $p_i$ | Completion |
| --- | --- | --- |
| Odd prime | $i^2$ | After $n$ failures, scan from $h$ through $h+n-1$ |
| Power of two | $i(i+1)/2$ | The first $n$ offsets form a permutation |

[Probe cost and table history](QuadraticProbing/Defs.lean) · [Formal model and assumptions](docs/proofs/section-1.md)

## Results

The [Challenge](Palomar/Challenge.lean) states the finite claims in `QuadraticProbingChallenge`. The [Solution](Palomar/Solution.lean) proves them from the library.

| Declaration | Statement |
| --- | --- |
| `triangular_bijective`, `triangular_completion` | On a power of two, every slot occurs once and every nonfull table admits insertion within $n$ probes. |
| `square_prefix`, `prime_squares` | The initial square offsets through index $\lfloor(p-1)/2\rfloor$ are distinct for prime $p$. For odd $p$, the image has size $(p+1)/2$. |
| `completion`, `remaining_card` | With the scan, any nonempty free set is reached within $2n$ probes. After $t\le n$ arrivals there are $n-t$ holes. |
| `fast_homes`, `mean_lower` | At most $km$ homes hit a hole within $k\le n$ probes. For every layout the mean cost is at least $n/(4m)$. |
| `history_lower` | The lower bound holds over the random insertion history and fresh home for every fixed offset sequence. |
| `squareImage_mul`, `square_lower` | The square count $N$ is multiplicative on coprime moduli. If $2mN\le n$, every layout has mean cost at least $n/2$. |
| `composite_obstruction` | For each natural $b$, some composite $n$ and feasible $m$ force mean square-probe cost greater than $b n/m$ for every layout. |

Write $u=n/m$, $a=m/\sqrt n$ and $\ell=\log(2n)$. For fixed $0<\rho<1/4$ and $0<\kappa<1/2$, [Theorem 1.1](docs/paper/sections/introduction.tex#L57) states

$$
\frac{u}{4}\le \mathbb E T_m
\le C_{\rho,\kappa}u\left(1+\ell^2\min\{a^\kappa,a^{-2+\rho}\}\right).
$$

For each fixed $\delta>0$ the manuscript obtains order $u$ when $m\le\sqrt n/\ell^{4+\delta}$ or $m\ge\sqrt n\,\ell^{1+\delta}$. Summing over loads gives $O(n\ell^2)$ expected probes to fill the table. The [result index](docs/results.md) covers the upper estimates, conditional bounds, open questions, companion notes and experiments.

## Proof outline

For each hole $x$ and offset $s$, only the home $x-s$ can hit that hole with that offset. At most half the homes can succeed in the first $\lfloor n/(2m)\rfloor$ probes. Averaging the cost of those that miss proves the lower bound, even after conditioning on the history.

For square offsets the same argument works over the entire square image. Each new odd prime factor multiplies the reachable fraction by at most $2/3$. Fix $m=2b+1$ and take enough factors to force at least half the homes into the scan. This gives the obstruction for composite sizes.

| Stage | Lean |
| --- | --- |
| Distinct offsets and square counts | [Coverage](QuadraticProbing/Coverage.lean), [Squares](QuadraticProbing/Squares.lean) |
| First hit, fixed layouts and composite sizes | [Cost](QuadraticProbing/Cost.lean) |
| Sequential insertion and finite expectations | [History](QuadraticProbing/History.lean) |

## Prior work

[Hu et al.](https://arxiv.org/abs/2608.28512v2) obtain $u^{1+o(1)}$ for prime squares when $1<u<\sqrt{\log n}$. [Guo, Pettie and Wan](https://arxiv.org/abs/2610.31363) bound the mean by $1+2u^2$ for translated permutations at all loads. Square probing with repeats needs a separate comparison to a permutation. [Literature and formal precedents](docs/prior-work.md)

## Verification

Lean and Mathlib are pinned at `v4.37.0-rc2`. Run from the repository root. [Verification guide](docs/verification.md)

```sh
lake exe cache get
lake build
lake env lean scripts/Audit.lean
lake env lake comparator --config=Palomar/comparator.json
```

[Comparator configuration](Palomar/comparator.json) · [Palomar metadata](Palomar/formalization.yaml)

## Layout

```text
QuadraticProbing/  definitions, coverage, square counts, cost and insertion history
Palomar/           Challenge, Solution, Comparator configuration and metadata
docs/              manuscript, result map, prior work, proof notes and experiments
scripts/           axiom audit, package checks and finite diagnostics
```

[Library entry point](QuadraticProbing.lean) · [Repository guide](docs/layout.md)

## Credits

The-Anh Vu-Le is the formalization author and maintainer. The paper is unsigned. [Credits and review scope](docs/CREDITS.md)

## License

[Apache-2.0](LICENSE).
