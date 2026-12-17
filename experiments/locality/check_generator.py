"""Exact checks for the jittered probe generator. No third party dependencies."""
from collections import Counter
if not __debug__:
    raise RuntimeError("Run without -O to keep assertions enabled")
pairs=0
# Evaluate exact joint histograms of every pair, over all low seed bits.
for k in [2,4,8,16]:
    q=2*k
    m=q*k
    # Use a histogram over b for fixed a and column difference, since b+a*i is uniform.
    for d in range(1,k):
        counts = Counter((b//k,((b+a*d)%m)//k) for a in range(m) for b in range(m))
        assert len(counts)==q*q and set(counts.values())=={k*k}
        pairs+=k-d
    print(f'k={k}: all {m*m} reduced seed pairs checked per difference')
print('Total unordered probe pairs covered:',pairs)
for k in [1<<s for s in range(10)]:
    for i in range(k,2*k):
        assert {u*(i+1)//(2*k) for u in range(2*k)}==set(range(i+1))
    for n in [1<<s for s in range(1,13) if (1<<s)>k]:
        begin=k*(k+1)//2
        end=2*k*(2*k+1)//2
        L=end-begin
        count=Counter(i%n for i in range(begin,end))
        if L<n:
            assert len(count)==L and max(count.values())==1
        else:
            assert len(count)==n and min(count.values())*2*n>=L
print('Jitter support and modular coverage checks passed.')
