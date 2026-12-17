# Quadratic probing

Does the next insertion take expected time proportional to the reciprocal free fraction, uniformly over the table size and load? This repository collects mathematical drafts and executable checks. The unrestricted sharp bound remains open in these drafts. There is no claim of Lean verification.

## Model and results

Start empty with independent uniform key homes, no deletion and no relocation. With `n` slots and `m` free, put `u = n/m`. Count every probe through the first hit on a free slot. The two cases are squares on a prime table (with a linear scan from home after n steps if necessary) and triangular numbers on a power-of-two table.

The drafts give the sharp mean for m ≤ √n / log(2n)^(4+δ) or m ≥ √n log(2n)^(1+δ), for every fixed δ > 0. This covers every fixed power m = n^α with 0 ≤ α ≤ 1 and α ≠ 1/2. The remaining band includes m of order √n.

| Draft | Main claim | Scope |
| --- | --- | --- |
| [Expected insertion time for fixed quadratic probing](notes/large/quadratic_probing.pdf) | Sharp mean of order u | n ≥ u^(3+δ), for every fixed δ > 0 |
| [Quadratic probing at every load](notes/all-loads/quadratic_probing_all_loads.pdf) | Upper bound O(u log(2 min(m,u))^(5/2)) | Every load in both families |
| [Quadratic probing near capacity](notes/near-capacity/quadratic_probing_near_capacity.pdf) | Sharp mean of order u, also a moment above one | m ≤ n^a for any fixed a < 0.2503 |
| [Quadratic probing below the square-root scale](notes/sparse/quadratic_probing_sparse.pdf) | Sharp mean of order u, also conditional on a typical table | m ≤ √n / log(2n)^C for an absolute C, hence any fixed power below 1/2 |
| [Quadratic probing across probe lengths](notes/joint/quadratic_probing_joint.pdf) | Improved all-load bound O(u log²(2 min(m,u))) and O(n log³(2n)) total work | Every load in both families |
| [Independent intervals for quadratic probing](notes/intervals/quadratic_probing_intervals.pdf) | Sharp mean of order u, with a quantitative error term and higher moments | m ≥ √n log(2n)^(1+δ) for every fixed δ > 0 |
| [Quadratic probing in the critical window](notes/critical/quadratic_probing_critical.pdf) | Theorem 4 sharpens the sparse range. Theorem 5 reduces the central case to a bound on the expected overlap of two continuations | Sharp for m ≤ √n / log(2n)^(4+δ) for every fixed δ > 0. Overlap bound open |

The quantitative estimates on the two sides give **O(n log²(2n)) expected total work** to fill the table. The earlier bound O(n log²(2n) log(2 log(2n))) also holds with probability tending to one. Each regime away from the square-root exponent also has a moment of order strictly greater than one.

## How the proofs fit together

The proofs are unreviewed. The [latest draft](notes/critical/quadratic_probing_critical.tex) uses high moments of rational frequencies to estimate competition between earlier and later probes. A single list of holes accounts for the cost of all sufficiently long misses. These estimates give Theorem 4 independently of the proposed overlap bound.

For Theorem 5, stop with M = ⌈√n log⁶(2n)⌉ holes and continue twice independently to m holes. Write η for the expected size of the intersection of the two resulting hole sets divided by m. When m is of order √n, the draft gives an upper bound O(u (1 + η log(2n)^(7/2))). Proving η = O(log(2n)^(-7/2)) would suffice in that case. The independence of the future homes alone does not imply this. The earlier history is shared.

The interval argument uses the short-prefix estimate (17) of the large-table draft, the combined Fourier bound of the joint draft, and the single-length estimates of the sparse draft. It compares each interval with a separate table sharing only its arrivals. The comparison tables are mutually independent. Boundary crossings bound the number of changed slots, and the combined Fourier bound controls their total effect over long probes.

The sparse draft bounds the probability of filling a group of holes, addressing the obstruction for single slots in the near-capacity draft. Proposition 4 in the joint draft is conditional on its inequality (10). Neither sharp regime nor the all-load log² bound relies on that unproved hypothesis. The question at m of order √n remains open here.

Square probing at unrestricted composite sizes is a different problem. The large-table draft gives a counterexample to uniform sharp order for those sizes.

## Reading and reproduction

Each paper is accompanied by LaTeX, a Python diagnostic and expected output. Run the following from the repository root with Python 3.10 or newer and assertions enabled.

```sh
python3 check.py
```

The checks cover finite state distributions, probe overlaps, character sum identities, inversion across scales, survival bounds, interval couplings localized deficits, deletion clocks, rational denominators and the two-continuation identity on small examples. They do not certify an asymptotic theorem. To reproduce a paper, run `pdflatex -halt-on-error` on its source twice using a standard TeX Live installation.

[Earlier locality experiments](experiments/locality/) include a separate randomized variant, C++ simulator and more extensive finite checks. Their README gives separate reproduction instructions. Those variants do not enter the fixed-offset claims.

## Literature

- Hu, Kuszmaul, Liang, Walzer, Yu and Zhou, [Quadratic Probing Insertions Are ε^{−(1+o(1))} Time](https://arxiv.org/abs/2608.28512), 2026.
- Guo, Pettie and Wan, [A Sharp Analysis of Fixed Offset Hash Tables](https://arxiv.org/abs/2610.31363), 2026.
- Xi, [Bilinear forms with trace functions over arbitrary sets, and applications to Sato–Tate](https://arxiv.org/abs/2211.14702), Theorem 1.2.
