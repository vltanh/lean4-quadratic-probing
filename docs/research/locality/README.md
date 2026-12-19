# Concentration and locality in open addressing

The research note is in `probing.tex`. The PDF is also distributed separately. It gives two threshold recurrences, their implications for Zamir's expanding windows, a randomized triangular probe rule and estimates for ordinary square and triangular offsets. The classical exact mean-cost conjecture for unchanged quadratic probing remains open. The note is a research draft.

## Reproduce the checks

Use Python 3.10 or newer, without optimization. Only the standard library is needed.

```sh
python3 check.py > check.new
diff -u check.txt check.new
python3 check_generator.py > generator.new
diff -u generator.txt generator.new
```

The first program uses integer state weights and no floating-point comparisons. It checks both recurrences, including the intermediate truncated-moment inequalities, for every load, every integer threshold and every nonempty set up to translation in each selected model. It covers each home-first offset permutation through seven single-slot groups, selected random mixtures and grouped cases. The 3,536,040 count refers to threshold checks. The program also tests the earlier stripe sampler and verifies the triangular permutation property through 262,144 groups. The exhaustive stripe test can take several minutes.

The second program checks the triangular gap sampler in Section 3. At a fixed phase size and difference between two indices, translating the intercept by the first index times the slope is a bijection. Thus enumerating all reduced slopes and intercepts at each difference covers every unordered pair. It also checks the image of the rounding map and coverage after reducing offsets modulo the group count. Neither program serves as a proof for arbitrary sizes.

## Reproduce the experiment

```sh
g++ -std=c++17 -O3 -Wall -Wextra -Wpedantic probe.cpp -o probe
./probe > observed.csv
diff -u results.csv observed.csv
```

The program uses 32 matched trials with seed 918273645 plus the trial index and 32,768 groups. It fills incrementally, taking 4,096 fresh unsuccessful lookups at each checkpoint. Each method receives the same random input words within a group capacity and trial. Percentiles are nearest ranks pooled over all lookups at that setting. Queries on one table share its history. These are descriptive measurements. Timing, confidence intervals and a claim of improvement over the runtime of a production map are outside this experiment.

- `linear` visits consecutive groups.
- `triangular` uses the ordinary triangular permutation.
- `jitter16` implements Section 3, with one probe per gap after the initial 16. This is the main experimental algorithm.
- `window`, `hybrid16` and `annuli16` preserve earlier exploratory alternatives. The first two try three rounds of random rows, one sample per column of a power-of-two window. The latter of those two starts with a triangular prefix. The last variant uses a single round per phase on a sequence of disjoint ranges until the window reaches table size. None of these three implements Zamir's independently sampled Algorithm 1.

The C++ reference enumerates probes and stores group counts. It is not a complete hash map. Each key must regenerate the same independent record on lookup. The proof assumes uniform independent records between keys. The simulation uses the reproducible pseudorandom words of std::mt19937_64. It uses powers of two up to 2^31 groups and unsigned 64-bit operations. Unsigned wraparound in the affine generator preserves every required low bit. The square variant in the note is a theoretical extension. There are no deletions or resizes.

## Typeset

With a standard TeX Live installation, run `pdflatex probing.tex` twice. The note cites the articles and runtime source used in the comparison. The mathematical arguments do not depend on any computation.
