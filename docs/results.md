# Result index

[Manuscript](paper/main.pdf) · [Lean statements](../Palomar/Challenge.lean) · [Prior work](prior-work.md)

A table starts empty. Each key has an independent uniform home. There are no deletions or relocations. A probe counts even when it repeats a location or succeeds. With $1\le m\le n$ holes among $n$ slots, write $u=n/m$, $a=m/\sqrt n$ and $\ell=\log(2n)$. The default orders are $i^2$ modulo an odd prime with a scan after $n$ attempts, and $i(i+1)/2$ modulo a power of two. The scan starts at home. $T_m$ counts probes through insertion, $R_m$ is the largest cyclic distance reached, and $\mathbb E_h$ averages over the fresh home for a fixed layout.

**Scope.** The Lean table below identifies the machine-checked claims. The [proof guide](proofs/section-1.md) explains the finite expectations and the choice of composite modulus. The other tables describe the manuscript and companion arguments. Links on result names lead to their exact statements, including local notation and parameter restrictions.

## Lean proofs in Section 1

| Source | Claim | Compared declarations |
| --- | --- | --- |
| [§1.2](paper/sections/introduction.tex#L31) | Triangular offsets cover the table bijectively and a hole is reached within $n$ probes. | [triangular_bijective](../QuadraticProbing/Coverage.lean), [triangular_completion](../QuadraticProbing/History.lean) |
| §1.2 | Prime square offsets are distinct through index $\lfloor(p-1)/2\rfloor$. For odd $p$, there are $(p+1)/2$ square residues including zero. | [square_prefix](../QuadraticProbing/Coverage.lean), [prime_squares](../QuadraticProbing/Squares.lean) |
| §1.2 | A scan guarantees success within $2n$ probes. Every history of $t\le n$ keys leaves $n-t$ holes. | [completion](../QuadraticProbing/Cost.lean), [remaining_card](../QuadraticProbing/History.lean) |
| [Theorem 1.1][thm:main], lower bound | At most $km$ homes hit in $k\le n$ probes. Thus $\mathbb E_h T_m\ge u/4$ for every layout, and $\mathbb E T_m\ge u/4$ over histories. | [fast_homes, mean_lower](../QuadraticProbing/Cost.lean), [history_lower](../QuadraticProbing/History.lean) |
| [§1.4](paper/sections/introduction.tex#L109) | The number $N$ of square residues is multiplicative on coprime moduli. If $2mN\le n$, then $\mathbb E_h T_m\ge n/2$. | [squareImage_mul](../QuadraticProbing/Squares.lean), [square_lower](../QuadraticProbing/Cost.lean) |
| §1.4 | For every natural $b$, some composite $n$ and feasible $m$ give $\mathbb E_h T_m>b u$ for every layout. | [composite_obstruction](../QuadraticProbing/Cost.lean) |

## Insertion, lookup and total work

Section 1.4 also describes what happens without completion. With at least $(p+1)/2$ keys already inserted, all positions accessible from a given home can be occupied with positive probability. A pure square sequence can then miss forever. Lean models the completed search.

The logarithmic window separates the ranges $m\le\sqrt n/\ell^{4+\delta}$ and $m\ge\sqrt n\,\ell^{1+\delta}$ for fixed $\delta>0$. All expectations here include the random history unless explicitly conditioned.

| Source | Range | Conclusion |
| --- | --- | --- |
| [Theorem 1.1][thm:main], upper bound | All loads, $0<\kappa<1/2$, $0<\rho<1/4$ | $\mathbb E T_m\ll_{\rho,\kappa}u(1+\ell^2\min\{a^\kappa,a^{-2+\rho}\})$ |
| [Corollary 1.2][cor:main] | Outside the window | $\mathbb E T_m=\Theta_\delta(u)$, including fixed powers $m\asymp n^\alpha$ with $\alpha\ne1/2$ |
| Corollary 1.2 | All loads and filling through capacity | $\mathbb E T_m\ll u\log^2(2\min\{m,u\})$. Expected work is $O(n\ell^2)$ and the mean full-table successful lookup costs $O(\ell^2)$. |
| [§7][sec:consequences] | Nonfull table | A fresh miss has the insertion law. A uniform stored key costs $\sum_{j=m+1}^n\mathbb E T_j/(n-m)$ when $m<n$, hence $\Theta_\delta(1+\log u)$ above the window. |
| [Theorem 7.1][thm:moments] | $0<\delta<1/2$ and $m\le n^{1/2-\delta}$ or $m\ge n^{1/2+\delta}$ | $\mathbb E T_m^{1+\sigma}\ll u^{1+\sigma}$ for some $\sigma>0$. On the upper side any $0<\sigma<4\delta/(1+2\delta)$ works. |
| Theorem 7.1 | All loads | $\mathbb E R_m^{r/2}\ll_r u^r$ for $0<r<2$. The endpoint $r=2$ is open in general. |
| [Theorem 7.2][thm:history] | A single history, with probability $1-o(1)$ | Conditional means are $O_\delta(u)$ simultaneously outside the window. Realized total work is $O(n\ell^2\log(2\ell))$. |

## How the upper bound is obtained

For $m\ge\sqrt n$, compare each interval to a run sharing only its arrivals. For $m\le\sqrt n$, count sets of possible survivors and bound the probability that earlier insertions spared them. Both arguments use the same variance estimate across lengths.

| Source | Estimate and use |
| --- | --- |
| [Lemma 3.1][lem:disc] | For a fixed set of $b$ slots, the hole count deviates from $mb/n$ by at least $z>0$ with probability at most $2\exp(1-z^2/(4b))$. |
| [Proposition 4.1][prop:fourier] | At $\sqrt n\le t\le n/4$, nonzero Fourier coefficients are $O(\sqrt n/t)$ and the centered correlation has counting norm $O(\sqrt\ell/t)$. Combining dyadic kernels gives $\lVert D\rVert_2^2\ll\ell^2$. |
| [Corollary 4.2][cor:layout] | Except with probability $n^{-B}$, $\mathbb E_h T_m\ll_B u\ell^2$ simultaneously at all loads. The variance bounds extend to every nonempty subset of an earlier free set. |
| [Proposition 5.1][prop:short] | For $1\le k\le\lfloor\sqrt{n/2}\rfloor$, $\Pr(T_m>k)\ll_\rho\min\{1,(u/k)^{2-\rho}\}$ at every load. |
| [Lemma 5.2][lem:boundary] | The expected number of disagreements in a shared interval is $O_\rho(u a^\rho)$. |
| [Lemma 5.3][lem:deficit] | A large deficit in a comparison run of admissible size has probability $O(\ell^{3/2}u/t)$ for sufficiently long dyadic prefixes. The weighted cost of discrepancies is $O_\rho(u\ell^2a^{-2+\rho})$. |
| [Lemma 6.1][lem:list] | Write $R=M/m$ and $\mathcal E_m$ for cumulative hit probability on the final survivors. For $M\le\sqrt n$ under the lemma's size conditions, the error terms in the bound divided by $u$ are $O(\ell^2(R^{-\beta}+\Pr(\mathcal E_m<\gamma m\log R)))$. |
| [Proposition 6.2][prop:incidence] | For $2\le Y\le\ell^{C_*}$ and $\sqrt n\le t\le n/4$, off-diagonal averages on subsets of size at least $\sqrt n/Y$ differ from one by $O(Y^\varepsilon n/t^2+Y^{-B})$ with failure probability $O(Y^{-B})$ and the same error bound in expected supremum. The parent sets may be dependent with marginal laws $F_j$ for $j\le C\sqrt n$. |
| [Proposition 6.3][prop:far] | For $n^{0.24}\le m\le\sqrt n/\ell^{C_*}$, every $m$-subset of each eligible earlier $j$-set has total first-hit probability at least $\gamma_0 m/j$, except on an event of probability at most $n^{-6}$. |

## Window estimates and sufficient conditions

Write $L=t/u$. Here $m$ lies between $\sqrt n/\ell^A$ and $\sqrt n\,\ell^A$ for fixed $A>0$. The estimates below isolate sufficient conditions. The main insertion bound uses none of the open conditions.

| Source | Estimate | Scope or additional condition |
| --- | --- | --- |
| [Proposition 8.1][prop:verylong] | With high probability the conditional miss fraction is $O_B(n/t^2+m\ell^2/L^3)$ for $\sqrt n\le t\le n/4$ at all loads. | In the window the expected tail beyond $\lceil u\sqrt m\,\ell^2\rceil$ is $O_A(u/\ell^2)$ without an extra hypothesis. |
| [Lemma 8.2][lem:compress] | On the earlier free set $F_M$, the variance operator for a deterministic family of dyadic lengths $\sqrt n\le T\le t\le n/4$ has bound $O_B(M/T+\ell^{7/2})$. | The single-length bound is $O_B(M/t+\ell^3)$, including nondyadic lengths. Both hold with high probability. |
| [Proposition 8.3][prop:exposure] | For $n^{1/8}\le m\le n^{3/4}$ the expected tail from $\lceil\max(m,u)\rceil$ is $O_C(u)$ under the exposure condition. This gives the full sharp mean for $m\le\sqrt n$ in that range. | With $M=\lfloor m\ell^5\rfloor$ one needs $\Pr(\mathcal E_m<m(\log(M/m)-C))\ll_C\ell^{-2}$. |
| [§8.2](paper/sections/criteria.tex#L99) | When $j=o(n)$ and $j/\sqrt n\to\infty$, a $j$-set of holes can contain $x$ with $jq_x(Y)=o(1)$. | A uniform single-hole lower bound over hypothetical subsets is stronger than control along the realized process. |
| [Theorem 8.4][lem:couple] | For $m\le M\le\lceil n^{0.51}\rceil$ in the window, couple $F_m$ to conditionally independent indicators with expected symmetric difference at most $mn^{-0.14}$. | The construction works for conditional survival probabilities or the differential equation in [Appendix D][app:overlap]. |
| [Equation (8.3)][eq:prodtest] | A product formula approximates the short tail up to $o(u)$. The remaining error is bounded by a weighted sum of deficit probabilities. | A bounded dyadic sum of $L\Pr(Y_t<L^{4/5})$ on the stated grid would imply the sharp order. |
| [Theorem 9.1][thm:overlap] | For $\sqrt n/\ell^A\le m\le C\sqrt n$, run continuations independently given the same $F_M$ with $M=\lceil\sqrt n\,\ell^6\rceil$ holes to sets $U,V$. Then $\mathbb E T_m\ll_{A,C} u(1+\ell^{7/2}\eta)$ for $\eta=\mathbb E\lvert U\cap V\rvert/m$. | The bound on cost holds unconditionally. The estimate $\eta=O(\ell^{-7/2})$ needed for this route to $O(u)$ is open. |

## Analytic estimates

| Source | Role |
| --- | --- |
| [Lemma A.1][lem:transfer] | Upper concentration on deterministic sets transfers a bounded kernel's norm $\rho$ to an expected bilinear supremum of order at most $\rho^{1/40}$ over submeasures. |
| [Lemma A.2][lem:truncate] | Under the concentration hypothesis of Lemma A.1, an operator norm $O(1/D)$ and polylogarithmic moment bounds give $O(D^{-1/500})$ after truncation, with a separate estimate for entries above a cutoff. |
| [Lemma B.1][lem:gauss] | For a reduced rational approximation $b/q+\alpha$ with $1\le q\le t$ and $\lvert\alpha\rvert\le1/(qt)$, the smooth correlation equals $c(q)\Phi(t^2\alpha)/q+O(t^{-1/2})$. The parity factor distinguishes squares and triangles. |
| [Lemma B.2][lem:bands] | Away from the diagonal, successive denominator cutoffs decompose the kernel into a base and bands satisfying Lemma A.2. The base at $Q=2$ is bounded. |
| [Lemma B.3][lem:labels] | For normalized coefficients, distinct reduced labels $b/q$ within $P/n$ of $\xi/n$ with $q\le Q$, $P,Q\le Y^{O(1)}$ and at most $C_1z$ rational labels per denominator, the $2h$-th moment is at most $Y^{o(1)}(C_1z)^{h-1}$ for fixed $h\ge2$. |
| [Lemma C.1][lem:recip] | For a prime or power-of-two modulus $N$ and $2\le Q\le N^{0.56}$, inverses of units from $[1,Q]$ have additive energy $O(Q^{2.9})$. |
| [Appendix D][app:overlap] | Coupling, restriction to the earlier holes and the identity $m\eta=\mathbb E\sum_x p_x^2$ connect the conditional probabilities to Theorem 9.1. |

## Prescribed layouts and variants

In Appendix F, $n$ counts groups of capacity $b$, $s$ counts inserted keys and $u=(1-s/(bn))^{-1}$. A group inspection costs one probe.

| Source | Model | Conclusion |
| --- | --- | --- |
| [Theorem E.1][thm:layouts] | Prime squares, arbitrary holes | $\mathbb E_h T\ll n^{3/4}+u(1+\log_+(m/n^{1/8}))$. Every layout has sharp order for $m\le n^{1/8}$. |
| Theorem E.1 | Triangles, arbitrary holes | $\mathbb E_h T\ll u\log(2m)+n^{3/4}\ell$. For infinitely many $m$ and all sufficiently large powers of two depending on $m$, some layouts cost $\Omega(u\log m)$. |
| [Proposition F.1][prop:groups] | Symmetric greedy probing | In $d$ fixed groups the deviation tail is at most $2\exp(1-z^2/(4bd))$. The probability of at least $bd-bd/(2u)$ occupied slots is at most $\exp(1-bd/(8u^2))$. Centered absolute moments of order $r$ are $O_r((bd)^{r/2})$. |
| [Theorem F.2][thm:general] | Either polynomial, arbitrary size, scan and fixed $b$ | For $0<r<2$, $\mathbb E R^{r/2}\ll u^r$ at all loads and $\mathbb E T^r\ll u^r$ for $n\ge u^{2+r+\delta}$. The mean is $\Theta_{b,\delta}(u)$ for $n\ge u^{3+\delta}$. |
| [Theorem F.3][thm:windows] | Zamir's randomized expanding windows | $\mathbb E T^r$ and $\mathbb E R^{r/2}$ are $O_r(u^r)$ for every fixed $r>0$. This gives simultaneous $O(u)$ mean cost and $O(u^2)$ mean radius. |
| [Proposition F.4][prop:jitter] | $n=2^w$, one sample per triangular or square gap | A home and six independent $2w$-bit words suffice for $\mathbb E T^2=O(u^2)$ and $\mathbb E R=O(u^2)$. |

## Open questions

| Source | Question | Boundary of the argument |
| --- | --- | --- |
| [Question 1][q:uniform] | Is the mean $O(u)$ uniformly? | Even $m=\lfloor\sqrt n\rfloor$ is unsettled. |
| [Question 2][q:persistence] | Is $\eta=O(\ell^{-7/2})$ at the center? | Conditional independence of runs allows nonuniform survival probabilities. The illustration at $n=5$, $M=4$, $m=3$ gives $19/25>3/4$. |
| [Question 3][q:total] | Can expected fill cost be $O(n\log n)$? | Summing the lower bound gives $\Omega(n\log n)$. The upper bound is $O(n\ell^2)$. |
| [Question 4][q:locality] | Is $\mathbb E R_m=O(u^2)$ for the fixed polynomials? | $R_m\le n$ settles $m\le\sqrt n$. The endpoint above this scale remains open. |
| [Question 5][q:layouts] | How far can the prime layout bound extend? | Theorem E.1 reaches $n^{1/8}$. Consecutive holes rule out a uniform extension up to sizes growing faster than $\sqrt n$. |
| [Question 6][q:limit] | Does $\mathbb E T_m/u$ converge at $m=\lfloor\lambda\sqrt n\rfloor$ for fixed $\lambda>0$? | Existence and equality of the limits for the two orders are separate issues. |

## Companion results

These notes give separate arguments, some with different ranges or failure probabilities. The citations in this table refer to the local numbering of each note. The letter $v$ denotes $\min(m,u)$.

| Note | Statements | Relation to the manuscript |
| --- | --- | --- |
| [Large tables](research/large/quadratic_probing.pdf) | Theorem 1 gives $\Theta_\delta(u)$ at arbitrary sizes for $n\ge u^{3+\delta}$. Lemma 2 transfers the bounded kernel estimate. Sections 10 and 10a give fractional moments, the composite obstruction, $\Theta_\delta(1+\log u)$ successful search and the fixed-capacity extension. | §1.4 and Appendices A, B and F |
| [All loads](research/all-loads/quadratic_probing_all_loads.pdf) | Theorems 1 and 2 give $O(u\sqrt{\log(2u)}\log^2(2v))$ and a prescribed prime bound $O(u+n^{7/8})$. Lemmas 1, 2 and 3 treat concentration, conditional vacancy bias and joint square-root moments. Sections 8 to 11 give triangular examples, $O(u\log^{5/2}(2v))$, simultaneous conditional bounds and fill cost $O(n\ell^{7/2})$ with high probability. | §§3, 4 and Appendix E |
| [Near capacity](research/near-capacity/quadratic_probing_near_capacity.pdf) | Theorem 1 gives sharp means and simultaneous conditional upper bounds for $m\le n^c$, $c<0.2503$. Lemma 1 controls single-hole exposure and subset variance. Section 9 gives a moment above one. Proposition 2 limits single-hole estimates, and §11 gives a conditional criterion using cumulative exposure. | §§6 to 8 |
| [Sparse tables of holes](research/sparse/quadratic_probing_sparse.pdf) | The opening theorem gives sharp means through $\sqrt n/\ell^C$ for an absolute $C$ and simultaneous conditional bounds with failure probability at most $n^{-B}$ for any fixed $B>0$. Proposition 1 controls groups of survivors. Lemma 2 bounds reciprocal energy. | §6 and Appendix C |
| [Joint variance](research/joint/quadratic_probing_joint.pdf) | Theorem 1 gives $O(u\log^2(2v))$ and simultaneous $O_B(u\ell^2)$ conditional means. Propositions 2 and 3 control the combined kernel and restricted variance. Proposition 4 assumes exposure. Section 8 gives a sparse moment gain and $O_B(n\ell^3)$ total work with high probability. | §§4, 7 and 8 |
| [Independent intervals](research/intervals/quadratic_probing_intervals.pdf) | Theorem 1 gives the $a\ge1$ term of Theorem 1.1. Lemmas 2 and 3 bound interval disagreements and deficits. Corollary 4 gives the explicit dense-side moment range, and §9 gives simultaneous conditional means above the window and $O(n\ell^2\log(2\ell))$ fill cost in expectation and with probability tending to one. | §§5 and 7 |
| [Critical window](research/critical/quadratic_probing_critical.pdf) | Theorems 1 and 2 control long misses and product coupling. Corollary 3 gives a weighted deficit test. Theorem 4 gives the $a\le1$ bound and, with the interval bound, the $O(n\ell^2)$ expected total. Theorem 5 bounds cost in terms of overlap. | §§6, 8, 9 and Appendix D |
| [Locality](research/locality/probing_locality.pdf) | Sections 1 to 3 give occupancy recurrences, deviation bound $(1+e)\exp(-z^2/(4bd))$, expanding windows and the gap sampler. Sections 4 and 5 bound full prefixes, $\mathbb E T^q=O_\eta(u^{q+\eta})$ for $q\in\{1,2\}$ and $n\ge u^{q+2}$, and $\mathbb E R=O_\eta(u^{2+\eta})$ at every load, uniformly in capacity. | Appendix F |

## Finite evidence

[Table 2][tab:diagnostics] reports mean group probes for fresh unsuccessful lookups. The [full CSV](research/locality/results.csv) includes the 99th percentile and mean radius by group capacity, inverse slack and method. The [experiment protocol](research/locality/README.md) explains matched trials, random records and the distinction between the simulated window rules and Zamir's algorithm. The [finite checks](../scripts/check.py) compare the note diagnostics with their saved transcripts. These computations test finite cases and carry no asymptotic guarantees.

[thm:main]: paper/sections/introduction.tex#L57
[cor:main]: paper/sections/introduction.tex#L69
[lem:disc]: paper/sections/discrepancy.tex#L9
[prop:fourier]: paper/sections/variance.tex#L29
[cor:layout]: paper/sections/variance.tex#L110
[prop:short]: paper/sections/dense.tex#L5
[lem:boundary]: paper/sections/dense.tex#L37
[lem:deficit]: paper/sections/dense.tex#L87
[lem:list]: paper/sections/sparse.tex#L13
[prop:incidence]: paper/sections/sparse.tex#L121
[prop:far]: paper/sections/sparse.tex#L184
[sec:consequences]: paper/sections/moments.tex#L1
[thm:moments]: paper/sections/moments.tex#L14
[thm:history]: paper/sections/moments.tex#L64
[prop:verylong]: paper/sections/criteria.tex#L9
[lem:compress]: paper/sections/criteria.tex#L50
[prop:exposure]: paper/sections/criteria.tex#L63
[lem:couple]: paper/sections/criteria.tex#L122
[eq:prodtest]: paper/sections/criteria.tex#L137
[q:uniform]: paper/sections/questions.tex#L9
[q:persistence]: paper/sections/questions.tex#L17
[thm:overlap]: paper/sections/questions.tex#L24
[q:total]: paper/sections/questions.tex#L46
[q:locality]: paper/sections/questions.tex#L56
[q:layouts]: paper/sections/questions.tex#L65
[q:limit]: paper/sections/questions.tex#L77
[lem:transfer]: paper/appendices/transfer.tex#L12
[lem:truncate]: paper/appendices/transfer.tex#L90
[lem:gauss]: paper/appendices/correlations.tex#L16
[lem:bands]: paper/appendices/correlations.tex#L92
[lem:labels]: paper/appendices/correlations.tex#L244
[lem:recip]: paper/appendices/exposure.tex#L8
[app:overlap]: paper/appendices/overlap.tex#L1
[thm:layouts]: paper/appendices/layouts.tex#L4
[prop:groups]: paper/appendices/variants.tex#L16
[thm:general]: paper/appendices/variants.tex#L37
[thm:windows]: paper/appendices/variants.tex#L89
[prop:jitter]: paper/appendices/variants.tex#L124
[tab:diagnostics]: paper/appendices/variants.tex#L169
