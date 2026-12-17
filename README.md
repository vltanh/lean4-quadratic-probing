# Quadratic probing

Does the next insertion take expected time proportional to the reciprocal free fraction, uniformly over the table size and load? This repository collects mathematical drafts and executable checks. The unrestricted sharp bound remains open in these drafts. There is no claim of Lean verification.

## Model and results

Start empty with independent uniform key homes, no deletion and no relocation. With `n` slots and `m` free, put `u = n/m`. Count every probe through the first hit on a free slot. The two cases are squares on a prime table (with a linear scan from home after n steps if necessary) and triangular numbers on a power-of-two table.

| Draft | Main claim | Scope |
| --- | --- | --- |
| [Expected insertion time for fixed quadratic probing](notes/large/quadratic_probing.pdf) | Sharp mean of order u | n ≥ u^(3+δ), for every fixed δ > 0 |
| [Quadratic probing at every load](notes/all-loads/quadratic_probing_all_loads.pdf) | Upper bound O(u log(2 min(m,u))^(5/2)) | Every load in both families |
| [Quadratic probing near capacity](notes/near-capacity/quadratic_probing_near_capacity.pdf) | Sharp mean of order u, also a moment above one | m ≤ n^a for any fixed a < 0.2503 |
| [Quadratic probing below the square-root scale](notes/sparse/quadratic_probing_sparse.pdf) | Sharp mean of order u, also conditional on a typical table | m ≤ √n / log(2n)^C for an absolute C, hence any fixed power below 1/2 |
| [Quadratic probing across probe lengths](notes/joint/quadratic_probing_joint.pdf) | Improved all-load bound O(u log²(2 min(m,u))) and O(n log³(2n)) total work | Every load in both families |

The proofs are unreviewed. The sparse draft proves the cumulative probability bound in Section 11 of the near-capacity draft for the new range. It uses total probability over a group of holes. The corresponding bound on each individual hole faces the obstruction in Section 10 of the near-capacity draft. Loads around m = √n and up to the large-table range still require a sharp bound. The two models should be distinguished from square probing at arbitrary composite sizes, for which a uniform sharp claim fails.

The joint draft also proves a moment of order greater than one for each fixed power below 1/2. Proposition 3 there controls every subset of an earlier table, including tables with M > √n holes. Proposition 4 is conditional. Inequality (10) would give sharp order at m ≍ √n, and the argument still needs control of the interval √n < k < m at larger m. None of these conditions enter the all-load log² bound.

## Reading and reproduction

Each paper is accompanied by LaTeX, a Python diagnostic and expected output. Run the following from the repository root with Python 3.10 or newer and assertions enabled.

```sh
python3 check.py
```

The checks cover finite state distributions, probe overlaps, character sum identities, inversion across scales and the survival bounds on small examples. They do not certify an asymptotic theorem. To reproduce a paper, run `pdflatex -halt-on-error` on its source twice using a standard TeX Live installation.

[Earlier locality experiments](experiments/locality/) include a separate randomized variant, C++ simulator and more extensive finite checks. Their README gives separate reproduction instructions. Those variants do not enter the fixed-offset claims.

## Literature

- Hu, Kuszmaul, Liang, Walzer, Yu and Zhou, [Quadratic Probing Insertions Are ε^{−(1+o(1))} Time](https://arxiv.org/abs/2608.28512), 2026.
- Guo, Pettie and Wan, [A Sharp Analysis of Fixed Offset Hash Tables](https://arxiv.org/abs/2610.31363), 2026.
- Xi, [Bilinear forms with trace functions over arbitrary sets, and applications to Sato–Tate](https://arxiv.org/abs/2211.14702), Theorem 1.2.
