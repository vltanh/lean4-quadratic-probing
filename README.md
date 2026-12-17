# Quadratic Probing Outside the Square-Root Window

[Read the manuscript (PDF)](paper/quadratic_probing_manuscript.pdf) · [Standalone LaTeX source](paper/quadratic_probing_manuscript.tex)

How many probes does the next insertion need when only $m$ of $n$ slots remain empty? Independent random probes would cost $n/m$ on average. In quadratic probing, one random home address determines the entire sequence, and the earlier keys used the same offsets.

## Main contribution

Theorem 1 gives a single bound for all loads. Write $u=n/m$, $a=m/\sqrt n$ and $\ell=\log(2n)$. For fixed $0<\kappa<1/2$ and $0<\rho<1/4$,

$$
\frac{u}{4}\leq \mathbb E T_m \leq C_{\rho,\kappa}\,u\bigl(1+\ell^2\min\{a^\kappa,a^{-2+\rho}\}\bigr).
$$

In particular, the expected cost is **within a constant factor of $n/m$** for every fixed $\delta>0$ in either range

$$
m\leq \frac{\sqrt n}{\ell^{4+\delta}}
\qquad\text{or}\qquad
m\geq \sqrt n\,\ell^{1+\delta}.
$$

This covers every fixed power $m\asymp n^\alpha$ with $0\leq\alpha\leq1$ except $\alpha=1/2$. Summing the decaying error on both sides gives **$O(n\log^2(2n))$ expected probes to fill the table** and $O(\log^2(2n))$ expected probes to find a uniformly chosen key at capacity.

The table starts empty. Distinct keys have independent uniform home addresses, with no deletions or relocations. All probes count, including repeats and the final success.

| Table size | Offsets starting at index zero | Completion |
| --- | --- | --- |
| Odd prime | $i^2$ | If all $n$ probes fail, scan linearly from the home |
| Power of two | $i(i+1)/2$ | The first $n$ offsets form a permutation |

Section 1 gives a counterexample to extending the square-offset claim to every composite size with the same completion rule.

## Reading the proof

Sections 2–3 bound fluctuations in the free slots and combine the variance over probe lengths. Section 4 couples intervals to independent tables when at least $\sqrt n$ slots are free. Section 5 bounds the probability of retaining a prescribed group of slots and counts the possible groups when at most $\sqrt n$ are free. Appendices A–C supply the technical estimates. The main theorem is independent of Appendix D.

## Open questions

1. Can one obtain $O(n/m)$ for every load, including $m\asymp\sqrt n$?
2. Run two independent continuations from the same table with $M=\lceil\sqrt n\,\ell^6\rceil$ free slots until each has $m\asymp\sqrt n$ left. Is their expected intersection at most $O(m/\ell^{7/2})$? Section 6 and Appendix D show why this would suffice at the center. The estimate remains unproved.
3. Can the total expected cost of filling the table be reduced to the lower bound of order $n\log n$?

## Reproduction and review

This is an unsigned research draft awaiting independent review. There is no Lean verification. To build it with TeX Live, start in the repository root and run

```sh
cd paper
pdflatex -halt-on-error quadratic_probing_manuscript.tex
pdflatex -halt-on-error quadratic_probing_manuscript.tex
```

Separately, run `python3 check.py` from the repository root with Python 3.10 or newer. It compares all seven finite diagnostic suites with their saved outputs. They test identities and examples used during proof development. The asymptotic results require the mathematical arguments in the manuscript.

## Earlier work

The seven notes retain the development of the proofs, including separate moment estimates and conditional results. The manuscript supersedes them for the main expected-cost claims.

| Note | Focus |
| --- | --- |
| [Large tables](notes/large/quadratic_probing.pdf) | Short prefixes and the composite-size obstruction |
| [Every load](notes/all-loads/quadratic_probing_all_loads.pdf) | Initial all-load upper bound |
| [Near capacity](notes/near-capacity/quadratic_probing_near_capacity.pdf) | Individual survival probabilities and higher moments |
| [Below the square root](notes/sparse/quadratic_probing_sparse.pdf) | Groups of surviving holes |
| [Across probe lengths](notes/joint/quadratic_probing_joint.pdf) | Combined variance estimate |
| [Independent intervals](notes/intervals/quadratic_probing_intervals.pdf) | Interval coupling and higher moments |
| [Critical window](notes/critical/quadratic_probing_critical.pdf) | Rational frequencies and the two-continuation criterion |

The [locality experiments](experiments/locality/) concern a separate randomized variant.
