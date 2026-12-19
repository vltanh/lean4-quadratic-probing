"""Finite diagnostic checks for the fixed-offset proof, using exact arithmetic."""
from collections import Counter
from itertools import combinations
from math import gcd

if not __debug__:
    raise RuntimeError("Run without -O")

def offsets(k, tri):
    return [i*(i+1)//2 if tri else i*i for i in range(k)]

def check_states(n,tri):
    # State counts after s keys. Every list of s homes has weight 1/n^s.
    seq = offsets(n,tri)+list(range(n))
    paths = [[1<<((home+r)%n) for r in seq] for home in range(n)]
    states = {0:1}
    checks = 0
    old = {}
    for s in range(n+1):
        assert sum(states.values()) == n**s
        nxt = Counter()
        prefix = Counter()
        for mask,weight in states.items():
            assert mask.bit_count() == s
            if s==n:
                continue
            for path in paths:
                j,bit=next((j,b) for j,b in enumerate(path,1) if not mask&b)
                nxt[mask|bit] += weight
                prefix[j] += weight
        if s<n:
            # Fixed prefix union bound for the hitting time, no independence presumed.
            hits = 0
            for k in range(1,2*n+1):
                hits += prefix[k]
                assert hits*n <= k*(n-s)*n**(s+1)
                checks += 1
            assert hits == n**(s+1)
        for subset in range(1,1<<n,2): # contains zero, covers all cyclic translations
            m = subset.bit_count()
            hist = [0]*(m+1)
            for mask,count in states.items():
                hist[(subset&mask).bit_count()]+=count
            assert sum(x*h for x,h in enumerate(hist))*n==s*m*n**s
            if s:
                for r in range(m+1):
                    d = sum(hist[:r+1])
                    u = sum(hist[r:])
                    assert (s*m-r*n)*d <= s*n*(n*sum(old[subset][:r+1])-d)
                    assert (r*n-s*m)*u <= s*n*(u-n*sum(old[subset][r:]))
                    checks+=2
            old[subset]=hist
        states=nxt
    return checks

def gauss():
    checks = 0
    for q in range(1,161):
        for a in range(q):
            if gcd(a,q)!=1:
                continue
            # Orthogonality kills shifts with q not dividing 2h.
            terms=[(a*h*h)%q for h in range(q) if (2*h)%q==0]
            assert all(2*x%q==0 for x in terms)
            assert sum(1 if x==0 else -1 for x in terms)==(1 if q%2 else (0 if q%4 else 2))
            checks+=1
    return checks

def difference_checks():
    checks=0
    for k in range(2,101):
        for tri in [False,True]:
            m=2*k if tri else k
            # Integer weights stand in for the smooth weight only for this algebraic identity.
            w=[i%11+1 for i in range(m)]
            pos=offsets(k,tri)
            R=Counter()
            for i,j in combinations(range(m),2):
                R[j*j-i*i]+=w[i]*w[j]
            A=Counter()
            for i,j in combinations(range(k),2):
                A[pos[j]-pos[i]]+=w[2*i+1 if tri else i]*w[2*j+1 if tri else j]
            a=8 if tri else 1
            for d,val in A.items():
                assert val<=R[a*d]
                assert k*k*(val) <= (2*k*k-d)*R[a*d]
                checks+=1
            for n in {k,k+1,2*k+1,k*k//2+1,2*k*k}:
                counts=Counter(x%n for x in pos)
                duplicate_pairs=sum(c*(c-1) for c in counts.values())
                assert duplicate_pairs==2*sum(1 for x,y in combinations(pos,2) if (x-y)%n==0)
                assert k-len(counts)<=duplicate_pairs//2
                if n>=2*k*k:
                    assert len(counts)==k
                checks+=1
    return checks

if __name__=='__main__':
    print('Fixed-load recurrence and union-bound checks:',sum(check_states(n,t) for n in range(1,11) for t in [False,True]))
    print('Complete Gauss factor checks:',gauss())
    print('Difference and wraparound checks:',difference_checks())
    print('Passed. These tests do not verify the asymptotic argument.')
