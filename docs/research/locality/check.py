#!/usr/bin/env python3
"""Exact checks by dynamic programming. Standard library only. See README."""
from itertools import permutations, combinations
from collections import Counter
from math import factorial


def transitions(n, b, shifts):
    """Uniform random home group, then uniform choice of an offset list (with multiplicity)."""
    return [[(h+s) % n for s in seq] for h in range(n) for seq in shifts]


def check(n, b, shifts):
    choices = transitions(n, b, shifts)
    D = len(choices)
    size = b*n
    # All group subsets, up to cyclic translation. First element at position 0.
    subsets = [(0,) + tuple(j+1 for j in range(n-1) if mask >> j & 1)
               for mask in range(1 << (n-1))]
    previous = {}
    dp = {(0,)*n: 1}
    inequalities = 0
    for t in range(size+1):
        assert sum(dp.values()) == D**t
        assert all(sum(state) == t for state in dp)
        for I in subsets:
            k = b*len(I)
            counts = [0]*(k+1)
            for state, weight in dp.items():
                counts[sum(state[j] for j in I)] += weight
            assert size*sum(x*q for x,q in enumerate(counts)) == t*k*D**t
            if t:
                old = previous[I]
                for upper in (True, False):
                    now = last = centered = 0
                    order = range(k,-1,-1) if upper else range(k+1)
                    sign = 1 if upper else -1
                    for x in order:
                        now += counts[x]
                        last += old[x]*D
                        centered += (size*x-k*t)*counts[x]
                        assert sign*(now-last) >= 0
                        # Check even the conditional-moment version of both recurrences.
                        assert sign*(size*x-k*t)*now <= sign*centered <= sign*t*size*(now-last)
                        inequalities += 1
            previous[I] = counts
        if t == size:
            break
        nxt = Counter()
        for state, weight in dp.items():
            for order in choices:
                j = next(j for j in order if state[j] < b)
                nxt[state[:j]+(state[j]+1,)+state[j+1:]] += weight
        dp = nxt
    return inequalities


def check_stripes():
    cases = pairs = 0
    for j in range(1, 9):
        n = 1 << j
        for h in range(1,j+1):
            k = 1 << h
            W = min(k*k,n)
            if W == k:
                continue
            # Exhaust every low-word choice. Counts are joint counts of stripe rows.
            rows = [[((a*i+offset) & (W-1))//k for i in range(k)]
                    for a in range(W) for offset in range(W)]
            for i,l in combinations(range(k),2):
                hist = Counter((r[i],r[l]) for r in rows)
                assert len(hist) == (W//k)**2 and set(hist.values()) == {k*k}
                pairs += 1
            cases += 1
    return cases,pairs


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O to keep assertions enabled")
    total = 0
    for n in range(1,8):
        count = sum(check(n,1,[(0,)+seq]) for seq in permutations(range(1,n)))
        print(f'n={n} b=1 all {factorial(n-1)} fixed orders: {count} checks')
        total += count
    for n,b in [(4,1),(5,1),(6,1),(7,1),(8,1),(4,2),(4,3),(4,8),(5,3),(6,2)]:
        base = tuple(range(n))
        other = (0,)+tuple(reversed(base[1:]))
        jump = tuple(sorted(base,key=lambda i: (i%2,i)))
        count = check(n,b,[base,base,other,jump])
        total += count
        print(f'n={n} b={b} random mix: {count} checks')
    for n,b in [(4,4),(8,2)]:
        seq = tuple(i*(i+1)//2 % n for i in range(n))
        count = check(n,b,[seq])
        print(f'n={n} b={b} triangular: {count} checks')
        total += count
    print('Total exact threshold checks:',total)
    print('Stripe windows and column pairs:',*check_stripes())
    for j in range(1,19):
        n = 1 << j
        assert len({(i*(i+1)//2)%n for i in range(n)}) == n
    print('Triangular permutations checked through 2^18. All checks passed.')
