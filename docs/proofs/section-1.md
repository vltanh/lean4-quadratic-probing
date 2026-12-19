# Section 1 in Lean

[Model](../paper/sections/introduction.tex#L31) · [Challenge](../../Palomar/Challenge.lean) · [Solution](../../Palomar/Solution.lean) · [Result map](../results.md) · [Verification](../verification.md)

The finite comparison concerns a table with $n>0$ slots, a free set $F$ of size $1\le m\le n$ and a fresh home $h$ independent of all earlier homes. The statements use sums of natural numbers. Each sum runs over the equally likely outcomes of the indicated uniform choices.

## Costs and coverage

[Defs](../../QuadraticProbing/Defs.lean) represents slots by `ZMod n`. The function `offset p` uses $p(i)$ at indices $0\le i<n$ and $i-n$ at indices $n\le i<2n$. The first hit is the least index at which $h+\mathrm{offset}(i)$ lies in $F$. Adding one counts the successful attempt. The sentinel index $2n$ gives cost $2n+1$ on a full table. The comparison excludes that case. The [auxiliary Poisson model in §5](../paper/sections/dense.tex#L16) uses $2n$ on a full table and lies outside this comparison.

If $x\in F$, index $n+((x-h)\bmod n)$ in the scan reaches $x$, using the representative of $x-h$ in $[0,n)$. Thus `completion` bounds cost by $2n$. Earlier repeats still consume probes.

[Coverage](../../QuadraticProbing/Coverage.lean) implements the factorization arguments of §1.2.

* For $n=2^k$, form $i(i+1)/2$ in the naturals before reduction. Equal offsets at $i<j<n$ would give $2n\mid(j-i)(i+j+1)$. The factors have opposite parity. The even factor would be divisible by $2n$, although it is positive and smaller than $2n$. Injectivity between finite sets of equal size gives bijectivity. Translating the permutation reaches every hole in at most $n$ probes. The scan is unreachable.
* For prime $p$, the factors of $j^2-i^2$ are both strictly between zero and $p$ for $0\le i<j\le\lfloor(p-1)/2\rfloor$. This proves the shorter distinct prefix used in §1.2. The prefix statement includes $p=2$. The image count $(p+1)/2$ assumes $p$ odd.

## Lower inequality of Theorem 1.1

The [paper's union bound](../paper/sections/introduction.tex#L81) uses the uniform marginal distribution at every probe. In [Cost](../../QuadraticProbing/Cost.lean), `fast_homes_image` counts possible homes by mapping an offset $s$ and hole $x$ to $x-s$. There are at most $km$ successful homes for the first $k\le n$ attempts. No independence between attempts is needed.

Set $k=\lfloor n/(2m)\rfloor$. At least half the homes cost at least $k+1$ probes. Counting those homes in `sum_of_misses` bounds all the complementary tail probabilities through $k$ at once. In particular the bound works for $k=0$. Since $k+1>n/(2m)$, `mean_lower` gives

$$
n^2\le 4m\sum_h T(F,h).
$$

[History](../../QuadraticProbing/History.lean) represents the sequence of earlier homes by $H$ of type `Fin (n - m) → ZMod n`. The function `fill` erases exactly the first hole hit. Folding it in index order from the full free set gives `remaining`. The invariant `remaining_card` leaves $m$ holes for every such history. Summing the fixed-layout inequality over $H$ gives `history_lower`,

$$
n^{n-m}n^2\le 4m\sum_H\sum_h T(F(H),h).
$$

Division by $4m n^{n-m}n$ gives $\mathbb E T_m\ge n/(4m)$. The weights count histories even when different histories lead to the same layout. A uniform distribution on layouts would change the problem. Both polynomial orders are instances of the general statement for fixed translated offsets with the scan.

## Composite obstruction

[Section 1.4](../paper/sections/introduction.tex#L109) concerns squares and a scan **after all $n$ square attempts**. The proof uses the following ingredients.

| Step | Proof in Lean |
| --- | --- |
| Count the image $N(p)$ | [Squares](../../QuadraticProbing/Squares.lean) partitions an odd prime field into fibers of squaring. Zero has a unique root. The roots of a nonzero square are $x,-x$, distinct by oddness. |
| Form products | `ZMod.chineseRemainder` maps a square to a pair of squares and lifts any pair of roots back. Thus $N(ab)=N(a)N(b)$ for coprime $a,b$. |
| Make $N(n)/n$ small | `sparse_squares` starts at $15$. At each step `Nat.exists_infinite_primes` gives $p>n$, so $N(p)/p\le 2/3$. The induction maintains $(k+2)N(n)\le 2n$ at step $k$. This is the integral form of the paper's density argument. |
| Force the scan | In [Cost](../../QuadraticProbing/Cost.lean), at most $mN(n)$ homes reach a hole using square offsets. If $2mN(n)\le n$, at least half the homes cost at least $n+1$, which implies the stated mean of at least $n/2$. |
| Prescribe a factor | Choose $m=2b+1$ before choosing $n$. Since $N(n)\ge1$, the density inequality guarantees $m\le n$. Then $m\,\mathbb E_h T/n\ge m/2>b$ for every layout. |

For example, $n=3\cdot5\cdot7\cdot11=1155$ gives $N(n)=2\cdot3\cdot4\cdot6=144$. With four holes at most $576$ homes succeed before the scan. At least $579$ homes take at least $1156$ probes, regardless of the positions of the holes. The mean exceeds twice $n/m$.

## Scope and dependencies

The proofs use finite counting, modular arithmetic and Mathlib's standard results on primes and coprime products. The probabilistic results surveyed in [prior work](../prior-work.md) supply context. The Lean lower bound uses no estimate on the distribution of the holes. The [related Lean proofs](../prior-work.md#related-lean-developments) cover triangular bijectivity or square counts independently.

The comparison omits failure probabilities for a search without completion, the upper inequality in Theorem 1.1 and its asymptotic consequences. For the open central range, [Theorem 9.1](../paper/sections/questions.tex) reduces a sufficient condition to bounding the expected overlap of independent continuations from the same earlier table. That overlap bound remains open. See the [conditional estimates](../results.md#window-estimates-and-sufficient-conditions).
