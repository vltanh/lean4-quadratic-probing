"""Finite diagnostics for the all-load note. Standard library, exact integers."""
from collections import Counter
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def P(i):
    return i*(i+1)//2


def check_bias(n,tri):
    # Exact path counts. No assumptions of independence between vacant slots.
    full = (1<<n)-1
    steps = [(P(i) if tri else i*i)%n for i in range(n)] + list(range(n))
    paths = [[1<<((x+d)%n) for d in steps] for x in range(n)]
    states = Counter({full:1})
    checks = 0
    for s in range(n):
        total = n**s
        m = n-s
        assert sum(states.values()) == total
        joint = [sum(c for F,c in states.items() if F&1 and F&(1<<j))
                 for j in range(n)]
        # joint[j] / total = E F_0 F_j. Scale Cov by total*n^2.
        cov = [c*n*n - m*m*total for c in joint]
        assert sum(cov)==0
        # Translation invariance. Exact first and second moments of weighted hits.
        z = {F:0 for F in states}
        r = Counter()
        W = 0
        for i,d in enumerate(steps[:n]):
            w = 1+(i*i+5*i)%13
            r[0] += w*w
            for j,e in enumerate(steps[:i]):
                v = 1+(j*j+5*j)%13
                r[(d-e)%n] += w*v
                r[(e-d)%n] += w*v
            W += w
            for F in z:
                if F&(1<<d):
                    z[F] += w
            A = sum(c*z[F] for F,c in states.items())
            B = sum(c*z[F]**2 for F,c in states.items())
            no_hit = sum(c for F,c in states.items() if z[F]==0)
            assert A*n == m*W*total
            centered = B*n*n - m*m*W*W*total
            assert centered==sum(r[d]*cov[d] for d in range(n))
            assert no_hit*m*m*W*W <= centered
            checks += 3
        nxt = Counter()
        for F,c in states.items():
            for path in paths:
                bit = next(b for b in path if F&b)
                nxt[F^bit] += c
        states = nxt
    return checks


def gauss():
    checks=0
    # Exact coefficients as formal sums of 8q-th roots. For a power of
    # two modulus the second half of the coefficient array negates the first.
    for q in (2,4,8,16,32,64):
        for b in range(1,8*q,2):
            v = pow(b,-1,8*q)
            for j in range(2*q):
                orig = Counter((4*(b*r*r+(b+j)*r))%(8*q) for r in range(2*q))
                if j%2==0:
                    assert all(orig[t]==orig[t+4*q] for t in range(4*q))
                else:
                    trans = Counter((4*b*r*r-b-2*j-v*j*j)%(8*q) for r in range(2*q))
                    assert orig==trans
                checks+=1
    return checks


def pairs():
    checks = 0
    for n in (4,8,16,32,64,128,256):
        for k in range(1,n//4+1):
            exact = Counter((P(j)-P(i))%n for i,j in product(range(k),repeat=2))
            for d in range(1,n):
                h = gcd(d,n)
                D, q, D0 = 2*h,n//h,d//h
                assert q*D==2*n and D0%2
                odd_count=zero=0
                for b in range(-(2*k-1)//D, (2*k-1)//D+1):
                    L=2*k-D*abs(b)
                    if b%2 and L>0:
                        a=D0*pow(b,-1,q)
                        odd_count += (L-1-a)//q - (-L-a)//q
                        zero+=2*L
                assert odd_count==2*exact[d]
                assert zero*n<=2*k*k*q
                checks+=2
    return checks


def strides():
    checks=0
    for r in (4,8,16,32):
        for H in (r,2*r):
            n=r*H
            for m in (1,r//4,r//2):
                first = [n]*n
                for i in range(n):
                    for a in range(m):
                        x=(a*H-P(i))%n
                        first[x]=min(first[x],i)
                assert max(first)<n
                for t in range(1,r//2+1):
                    missed = sum(i>=2*H*t for i in first)
                    phases = 0
                    for d in range(1,r,2):
                        hit = {(a-l*d)%r for a in range(m) for l in range(-t,t)}
                        phases += r-len(hit)
                    assert missed*r*r==2*n*phases
                    checks+=1
    return checks


def prime_triangles():
    checks=0
    # The analytic weight from section 6 has integer numerator and support
    # in the intended prefix. Test its powers against repeated visits.
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67):
        for k in range(1,(p+1)//2+1):
            s=(k+1)//2
            c=Counter(i+j for i,j in product(range(s),repeat=2))
            assert max(c)<k and max(c.values())<=s and sum(c.values())==s*s
            assert len({j*j%p for j in c})==len(c)
            checks+=2
    return checks


if __name__=="__main__":
    print("Fixed-count moment and miss identities:",sum(check_bias(n,False) for n in (2,3,5,7,11,13))+sum(check_bias(n,True) for n in (2,4,8)))
    print("Dyadic Gauss shift and vanishing checks:",gauss())
    print("Reflected pair counts and zero-mode bounds:",pairs())
    print("Stride miss identities:",strides())
    print("Prime-prefix weights and injectivity:",prime_triangles())
    print("Passed. These finite diagnostics do not prove the asymptotic bounds.")
