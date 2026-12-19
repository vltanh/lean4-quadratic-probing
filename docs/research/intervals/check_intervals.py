"""Small exact tests for Independent intervals for quadratic probing."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import lcm


@lru_cache(None)
def probes(n, h):
    return tuple((h + (i*i if n % 2 else i*(i+1)//2)) % n for i in range(n)) + tuple(
        (h + i) % n for i in range(n))


def place(n, occupied, h):
    for t, x in enumerate(probes(n, h), 1):
        if x not in occupied:
            occupied.add(x)
            return t, x
    raise AssertionError("insertion attempted at capacity")


def endpoint(n, steps):
    length = n//2
    # The home interval wraps past zero.
    start = n-2
    I = {(start+i) % n for i in range(length)}
    charge = common_loss = extra = tests = 0
    for v in range(1, 2*n+1):
        possible = [h for h in I if any(x not in I for x in probes(n, h)[:v])]
        assert len(possible) <= min(n, v*v)
    for stream in product(range(n), repeat=steps):
        full, common = set(), set()
        for h in stream:
            t, _ = place(n, full, h)
            charge += min(n, t*t)
            if h in I:
                v, x = place(n, common, h)
                assert v <= t
                if x not in I:
                    assert length - ((h-start) % n) <= t*t
                    common_loss += 1
            assert common <= full
            tests += 1
        extra += len((full-common) & I)
    # Average over all streams to use translation invariance.
    assert extra == common_loss and n*common_loss <= charge
    print("n =", n, "prefix comparisons", tests, "interval escapes", common_loss)


def coupled_streams(n):
    # A finite product of independent optional arrivals in distinct time cells.
    # Two blocks of homes. Each stream has independent bits for both homes
    # at both times. Each comparison run reuses one block and replaces the other.
    blocks = [set(range(n//2)), set(range(n//2, n))]
    bit_count = 2*n
    mask = sum(1 << j for j in range(bit_count) if j % n in blocks[0])
    other = (1 << bit_count)-1-mask
    all_masks = range(1 << bit_count)

    @lru_cache(None)
    def occupancy(code):
        slots = set()
        for j in range(bit_count):
            if code >> j & 1 and len(slots) < n:
                place(n, slots, j % n)
        return frozenset(slots)
    marginal = Counter(occupancy(i) for i in all_masks)
    joint = Counter()
    disagreements = [0, 0]
    for base, fresh in product(all_masks, repeat=2):
        F = occupancy(base)
        A = occupancy((base & mask) | (fresh & other))
        B = occupancy((base & other) | (fresh & mask))
        joint[A, B] += 1
        for i, (G, bitmask) in enumerate(((A, mask), (B, other))):
            C = occupancy(base & bitmask)
            assert C <= F & G
            diff = len((F ^ G) & blocks[i])
            assert diff <= len((F-C) & blocks[i]) + len((G-C) & blocks[i])
            disagreements[i] += diff
    assert all(joint[x, y] == marginal[x]*marginal[y]
               for x, y in product(marginal, repeat=2))
    print("Independent copies", len(all_masks)**2, "pairs, disagreement totals", disagreements)


def correlations(n):
    t_values = [1 << j for j in range(n.bit_length()) if (1 << j) <= n//4]
    weight_sum = {t: t*(t+1)//2 for t in t_values}
    scale = n*lcm(*weight_sum.values())
    tests = deficits = 0
    D = [0]*n
    centered = {}
    for t in t_values:
        g = [0]*n
        for i, x in enumerate(probes(n, 0)[:t]):
            g[x] += i+1
        W = weight_sum[t]
        z = [scale//W*w-scale//n for w in g]
        assert sum(z) == 0
        centered[t] = z
        for d in range(n):
            r = sum(z[x]*z[(x+d) % n] for x in range(n))
            assert r == (scale//W)**2*sum(g[x]*g[(x+d) % n] for x in range(n))-scale**2//n
            D[d] += t*r
    assert sum(D) == 0
    r = max(1, n//4)
    window = [max(0, r-min(x, n-x)) for x in range(n)]
    assert sum(window) == r*r
    for x in range(n):
        assert window[x] == sum((x+y) % n < r for y in range(r))
    support = [x for x in range(n) if window[x]]
    # Codes describe presence in neither, either, or both vacancy sets.
    for code in product(range(4), repeat=len(support)):
        X = {x: window[x] for x, v in zip(support, code) if v & 1}
        Y = {x: window[x] for x, v in zip(support, code) if v & 2}
        v = {x: X.get(x, 0)-Y.get(x, 0) for x in support}
        rhs = sum(v[x]*v[y]*D[(y-x) % n] for x, y in product(support, repeat=2))
        lhs = 0
        for t, z in centered.items():
            for h in range(n):
                zx = sum(a*z[(x-h) % n] for x, a in X.items())
                zy = sum(a*z[(x-h) % n] for x, a in Y.items())
                lhs += t*(zx-zy)**2
                mass = sum(X.values())*(scale//n)
                if mass and not any(x in X for x in probes(n, h)[:t]):
                    assert zx == -mass
                    assert 2*abs(zy) >= mass or 2*abs(zx-zy) >= mass
                    deficits += 1
        assert lhs == rhs >= 0
        tests += 1
    print("n =", n, "quadratic identities", tests, "deficit implications", deficits)


def exponent_checks():
    for j in range(1, 51):
        delta = Q(j, 100)
        eta = delta/(1+delta)/2
        assert 0 < eta < Q(1, 4) and (1+delta)*(2-eta) > 2
        sigma = 4*delta/(1+2*delta)
        assert sigma*(Q(1, 2)+delta) == 2*delta
    assert Q(3, 2)*16 + Q(7, 4)*(2-16) < 0
    print("Exponent checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    exponent_checks()
    for n, steps in ((5, 5), (7, 5), (8, 5), (11, 4), (16, 4)):
        endpoint(n, steps)
    coupled_streams(4)
    for n in (8, 11, 13, 16):
        correlations(n)
