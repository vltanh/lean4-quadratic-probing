"""Exact finite checks for Quadratic probing in the critical window."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def offsets(n):
    if n & (n - 1):
        return [i * i % n for i in range(n)] + list(range(n))
    return [i * (i + 1) // 2 % n for i in range(n)]


def rates_and_drift(n):
    order = offsets(n)
    d = list(dict.fromkeys(order))
    assert sorted(d) == list(range(n))
    assert d[:n // 4] == order[:n // 4]
    rates = []
    for mask in range(1 << n):
        # Integer rates multiplied by n, from the original probing order.
        counts = [0] * n
        for h in range(n):
            for off in order:
                x = (h + off) % n
                if mask >> x & 1:
                    counts[x] += 1
                    break
        for x in range(n):
            q = sum(all(not (mask >> ((x - off + a) % n) & 1)
                        for a in d[:i]) for i, off in enumerate(d))
            assert counts[x] == q * (mask >> x & 1)
        assert sum(counts) == n * bool(mask)
        rates.append(counts)
    strict = 0
    for y, b in product(range(1 << n), repeat=2):
        drift = sum((1 if (y & b) >> x & 1 else -1) *
                    abs(rates[y][x] - rates[b][x]) for x in range(n))
        assert drift <= 0
        strict += drift < 0
    print(f"n={n} drift pairs={4**n} strict={strict}")


def test_band(n):
    d = list(dict.fromkeys(offsets(n)))
    checked = 0
    for v in [[F((3*x+2) % 7, 6) for x in range(n)],
              [F((x+1) % 4, 3) for x in range(n)],
              [F(1, 3)] * n]:
        weights = [prod(v[x] if a >> x & 1 else 1-v[x] for x in range(n))
                   for a in range(1 << n)]
        assert sum(weights) == 1
        for x in range(n):
            for k in (1, 2, 4):
                rows = [[(x - d[i] + d[l]) % n for l in range(i)]
                        for i in range(k, min(n, 2*k))]
                assert all(x not in row and len(set(row)) == len(row)
                           for row in rows)
                a = [prod(1-v[y] for y in row) for row in rows]
                # f is scaled up by n here, as is the maximum change.
                f = [sum(all(not (m >> y & 1) for y in row) for row in rows)
                     for m in range(1 << n)]
                assert sum(w*z for w,z in zip(weights,f)) == sum(a)
                var = sum(w*z*z for w,z in zip(weights,f)) - sum(a)**2
                dmax = max(sum(y in row for row in rows) for y in range(n))
                grad = 0
                for y in range(n):
                    grad += v[y]*(1-v[y])*sum(w*(f[m] - f[m ^ (1<<y)])**2
                                                for m,w in enumerate(weights))
                rhs = dmax * sum(val * sum(v[y] for y in row)
                                 for val,row in zip(a,rows))
                assert 0 <= var <= grad <= rhs
                checked += 1
    print(f"n={n} exact band mean and variance checks={checked}")


def rational_tests():
    # Repeated factors at different prime-power levels must be retained.
    rationals = sorted({F(i, q) for q in range(1, 10) for i in range(q)})
    for h in (2, 3):
        sums = defaultdict(set)
        for terms in product(rationals, repeat=h):
            sums[sum(terms) % 1].add(tuple(sorted(x.denominator for x in terms)))
        count = 0
        for group in sums.values():
            for a, b in product(group, repeat=2):
                den = a + b
                ds = defaultdict(lambda: 1)
                for p in (2, 3, 5, 7):
                    t = p
                    while t <= max(den):
                        indices = tuple(i for i,q in enumerate(den) if q % t == 0)
                        assert len(indices) != 1
                        if indices:
                            ds[indices] *= p
                        t *= p
                for i, q in enumerate(den):
                    assert prod(v for s,v in ds.items() if i in s) == q
                count += 1
        print(f"h={h} rational coincidences by denominator and sum={count}")


def list_test(n):
    # Flat weights A_k=1/k on the prefix. Test every nonempty starting J.
    ks = [1, 2, 4, 8]
    order = offsets(n)
    assert len(set(order[:max(ks)])) == max(ks)
    masks = [[sum(1 << ((h+o) % n) for o in order[:k]) for h in range(n)]
             for k in ks]
    count = 0
    for j in range(1, 1 << n):
        uncovered = [[a for a in row if not a & j] for row in masks]
        # n W(J), and n C_J(x) for each x.
        w = sum(k*len(row) for k,row in zip(ks,uncovered))
        c = [sum(a >> x & 1 for row in uncovered for a in row) for x in range(n)]
        assert sum(c) == w
        if not w:
            continue
        v = sum(1 << x for x in range(n) if 2*n*c[x] < w)
        size = v.bit_count()
        if not size:
            continue
        # Compare n W(J) to 4 n sum_k k d_k(V), clearing denominators.
        rhs = sum((n*(a & v).bit_count() - k*size)**2 * (8//k)
                  for k,row in zip(ks,masks) for a in row)
        assert w*size**2 * 8 <= 4*rhs
        count += 1
    print(f"n={n} common-list inequalities={count}")


def continuation_check(n, M, m):
    # Count home sequences from each possible starting layout.
    order = offsets(n)
    def advance(law, steps):
        for _ in range(steps):
            nxt = defaultdict(int)
            for layout, w in law.items():
                for h in range(n):
                    x = next((h+a)%n for a in order
                             if (layout >> ((h+a)%n)) & 1)
                    nxt[layout ^ (1 << x)] += w
            law = nxt
        return law

    early = advance({(1 << n)-1: 1}, n-M)
    eta = F(0)
    k = min(4, (n+1)//2)
    sets = [sum(1 << ((h+o)%n) for o in order[:k]) for h in range(n)]
    for g, wg in early.items():
        final = advance({g: 1}, M-m)
        total = n**(M-m)
        assert sum(final.values()) == total
        p = [sum(w for u,w in final.items() if u >> x & 1) for x in range(n)]
        common = sum(a*b*(u & v).bit_count() for u,a in final.items()
                     for v,b in final.items())
        assert common == sum(b*b for b in p)
        assert common*M >= m*m*total**2 and common <= m*total**2
        eta += F(wg * common, n**(n-M)*total**2*m)
        # Raw second moment of the conditional expected probe count.
        moment = sum(sum(p[x] for x in range(n) if s >> x & 1)**2
                     for s in sets)
        offdiag = sum(a*b*sum((s & u).bit_count()*(s & v).bit_count()
                               - (s & u & v).bit_count() for s in sets)
                      for u,a in final.items() for v,b in final.items())
        assert moment == offdiag + k*common
    print(f"n={n} M={M} m={m} earlier layouts={len(early)} overlap={eta}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    for n in (5, 7, 8):
        rates_and_drift(n)
        test_band(n)
    rational_tests()
    for n in (8, 16, 17):
        list_test(n)
    for params in ((5, 4, 2), (7, 5, 3), (8, 6, 3)):
        continuation_check(*params)
