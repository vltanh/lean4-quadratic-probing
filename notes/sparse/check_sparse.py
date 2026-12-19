"""Finite checks for the group exposure draft. Uses only integer arithmetic and Fractions."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod


def offset(n, i):
    return (i*i if n % 2 else i*(i+1)//2) % n


def energy(n, residues):
    return sum(c*c for c in Counter((x+y) % n for x in residues for y in residues).values())


def reciprocal():
    cases = lifts = factorizations = parity = 0
    for n in (17, 32, 61, 64, 101, 128, 251, 256, 509, 512):
        if n % 2 == 0:
            for q in (1 << i for i in range(1, n.bit_length())):
                for r in range(q):
                    assert (offset(n, r+q)-offset(n, r)) % q == q//2
                    parity += 1
        Q = max(q for q in range(1, n) if q**25 <= n**14)
        units = [x for x in range(1, Q+1) if gcd(x, n) == 1]
        inverses = {x: pow(x, -1, n) for x in units}
        for x, y in product(units, repeat=2):
            s = (inverses[x]+inverses[y]) % n
            if gcd(s, n)**4 > Q:
                assert (x+y) % gcd(s, n) == 0
                continue
            b = min(range(1, isqrt(n*Q)+1), key=lambda z: min(z*s % n, -z*s % n))
            a = (b*s+n//2) % n - n//2
            assert a and a*a*Q <= n
            h, r = divmod(a*x*y-b*(x+y), n)
            assert r == 0 and (a*x-b)*(a*y-b) == b*b+a*h*n != 0
            factorizations += 1
        for v in range(-8, 9):
            if not v:
                continue
            solutions = {}
            for q in range(1, Q+1):
                d = gcd(q, n)
                direct = {x for x in range(n) if (q*x-v) % n == 0}
                if v % d:
                    assert not direct
                    continue
                h = n//d
                N = h//gcd(v//d, h)
                z = pow(q//d, -1, N)
                image = (v//d)*z % h
                assert direct == {image+i*h for i in range(d)}
                solutions.setdefault(d, set()).update(direct)
                lifts += len(direct)
            for d, actual in solutions.items():
                h = n//d
                N = h//gcd(v//d, h)
                full = {pow(x, -1, N) for x in range(1, Q+1) if gcd(x, N) == 1}
                assert energy(n, actual) <= d**4 * energy(N, full)
                cases += 1
    print("Reciprocals", cases, "groups,", lifts, "lifts,", factorizations, "factorizations")
    print("Triangular half-period cancellations", parity)


def subgroups(Y, size):
    return map(frozenset, combinations(sorted(Y), size))


def states(n):
    # Check the group survival product using exact counts of *ordered* future homes.
    slots = frozenset(range(n))
    seq = [offset(n, i) for i in range(n)] + list(range(n))
    win, groups, finals = {}, 0, 0
    for j in range(2, 7):
        for Y in subgroups(slots, j):
            win[Y] = Counter(next((h+d) % n for d in seq if (h+d) % n in Y)
                             for h in range(n))
    for t in range(1, n//4+1):
        A = seq[:t]
        counts = Counter((i-j) % n for i, j in product(A, repeat=2))
        # K is represented in units of 1/W^2, and the correlation without 1/b^2.
        w = list(range(1, t+1))
        W = sum(w)
        K = [n*sum(w[i]*w[j] for i, j in product(range(t), repeat=2)
                   if (A[i]-A[j]) % n == d)-W*W for d in range(n)]
        corr = [sum(K[z]*K[(z+d) % n] for z in range(n)) for d in range(n)]
        assert sum(K) == sum(corr) == 0
        for Y, wins in win.items():
            if len(Y) <= 4:
                lhs = sum(sum(K[(z-x) % n] for x in Y)**2 for z in range(n))
                assert lhs == sum(corr[(x-y) % n] for x in Y for y in Y)
                hits = [sum(a for a, d in zip(w, A) if (h+d) % n in Y) for h in range(n)]
                assert n*sum(h*h for h in hits)-sum(hits)**2 == sum(
                    K[(x-y) % n] for x in Y for y in Y)
            for m in range(2, min(4, len(Y))+1):
                for U in subgroups(Y, m):
                    lo = m*t-sum(counts[(x-y) % n] for x in U for y in Y if x != y)
                    assert sum(wins[x] for x in U) >= lo
                    groups += 1
    for G in subgroups(slots, 6):
        dist = Counter({G: 1})
        for j in range(6, 2, -1):
            nxt = Counter()
            for Y, count in dist.items():
                for x, ways in win[Y].items():
                    nxt[Y-{x}] += count*ways
            assert sum(nxt.values()) == n**(7-j)
            dist = nxt
            m = j-1
            for U, count in dist.items():
                def loss(l):
                    return min(sum(win[U|V][x] for x in U)
                               for V in subgroups(G-U, l-m))
                bound = prod(n-loss(l) for l in range(m+1, 7))
                assert count <= bound
                finals += 1
    print("n =", n, "group inequalities", groups, "survival bounds", finals)


def greedy(n):
    # Enumerate all greedy choices, and check the variance bound on the candidate list.
    G = frozenset(range(n))
    tests = 0
    for k in range(2, n//4+1):
        C = [{(x-offset(n, i)) % n for i in range(k)} for x in range(n)]
        for m in (3, 4):
            for U in subgroups(G, m):
                def walk(J, H):
                    if not H:
                        return 0
                    D = {x for x in G if 2*n*len(C[x] & H) < k*len(H)}
                    if U <= J|D:
                        v = len(D)
                        z = [sum(h in C[x] for x in D) for h in G]
                        assert 4*sum((n*a-v*k)**2 for a in z) >= len(H)*(v*k)**2
                        assert len(H)*(2*n)**len(J) <= n*(2*n-k)**len(J)
                        return 1
                    return sum(walk(J|{x}, H-C[x]) for x in U-J-D)
                tests += walk(set(), G)
    print("n =", n, "greedy stopping paths", tests)


def exponents():
    assert F(52, 100)*(1+F(5, 10000)) < F(56, 100)*(1-F(52, 100)*F(5, 10000))
    assert F(3, 2)-1/(2*F(56, 100))+F(1, 20) < F(7, 10)
    assert 60+5*F(29, 10)-10000*F(1, 10) < -900
    assert 10000+1-F(2_000_000-2, 100) < -10
    assert (F(85, 100)-F(4, 100)-F(12, 100)-F(1, 1000))/2 > F(3, 10)
    print("Exponent inequalities passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    exponents()
    reciprocal()
    for n in (8, 11, 13):
        states(n)
    for n in (13, 16):
        greedy(n)
