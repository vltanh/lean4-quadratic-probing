"""Exact diagnostics for the joint proof. Python 3.10+, no third-party modules."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm


def a_star(t, c, n):
    # Increasing either positive coordinate by n worsens the score.
    best = None
    for q in range(1, n+1):
        r = min(q*c % n or n, (-q*c) % n or n)
        score = q + t*t*r/n
        if best is None or score < best:
            best = score
    return t/best


def inversions():
    pairs = reduced = 0
    for n in (7, 16, 31, 32, 37, 64, 97):
        for xi in range(1, n):
            c, N = xi//gcd(xi, n), n//gcd(xi, n)
            for j in range(n.bit_length()+1):
                t = F(2**j)
                assert a_star(t, c, N) == a_star(N/t, pow(c, -1, N), N)
                pairs += 1
                reduced += N < n
    print("Inversion pairs", pairs, "including", reduced, "with smaller denominator")


def center_check():
    tests = 0
    for q, r in product(range(1, 25), repeat=2):
        diffs = Counter((a*r-b*q) % (q*r) for a in range(q) for b in range(r))
        g = gcd(q, r)
        assert set(diffs) == set(range(0, q*r, g))
        assert set(diffs.values()) == {g}
        for den in (2, 3, 5, 8, 14, 21, 47, 200):
            count = sum(v for d, v in diffs.items() if d and min(d, q*r-d)*den <= q*r)
            assert count*den <= 2*q*r
            tests += 1
    print("Distinct-center bounds", tests)


def sequence(n):
    return [(i*i if n % 2 else i*(i+1)//2) % n for i in range(n)] + list(range(n))


def tail_check(n, cap):
    # Integer weights on prefixes suffice to test the variance identity.
    seq = sequence(n)
    scales = [1 << i for i in range(n.bit_length()) if 1 << i <= n//4]
    coeff = [0]*n
    denom = lcm(*(sum(range(1, t+1))**2 for t in scales))
    for t in scales:
        W = t*(t+1)//2
        pairs = Counter()
        for i, j in product(range(t), repeat=2):
            pairs[(seq[i]-seq[j]) % n] += (i+1)*(j+1)
        for d in range(n):
            coeff[d] += t*(n*pairs[d]-W*W)*(denom//(W*W))
    assert sum(coeff) == 0
    tests = 0
    # By translation invariance the first hole can be chosen at zero.
    for m in range(1, cap+1):
        for rest in combinations(range(1, n), m-1):
            holes = {0, *rest}
            costs = [next(i for i, d in enumerate(seq, 1) if (h+d) % n in holes)
                     for h in range(n)]
            form = sum(coeff[(x-y) % n] for x in holes for y in holes)
            miss = sum(t*sum(cost > t for cost in costs) for t in scales)
            assert miss*m*m*denom <= n*form
            assert sum(costs) <= n + 16*miss
            tests += 1
    print("n =", n, "weighted layout bounds", tests)


def paths(n):
    seq = sequence(n)

    @lru_cache(None)
    def law(Y):
        return Counter(next((h+d) % n for d in seq if (h+d) % n in Y)
                       for h in range(n))

    tests = 0
    for others in combinations(range(1, n), 4):
        G = frozenset((0, *others))
        for pair in combinations(sorted(G), 2):
            U = frozenset(pair)
            # Use the larger multiplier 1/(1-p) >= exp(p). Check its
            # exact mean including all histories, counting failed ones as zero.
            def expectation(Y):
                if Y == U:
                    return F(1)
                hits = law(Y)
                p = F(sum(hits[x] for x in U), n)
                return sum(F(hits[x], n)*expectation(Y-{x}) for x in Y-U)/(1-p)
            assert expectation(G) == 1
            tests += 1
    print("n =", n, "ordered survival trees", tests)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    inversions()
    center_check()
    for n, cap in ((8, 8), (11, 11), (16, 16), (17, 6), (32, 4)):
        tail_check(n, cap)
    for n in (8, 11):
        paths(n)
