"""Finite checks for Quadratic probing near capacity, using exact integers."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def tri(x):
    return x*(x+1)//2


def oriented():
    c = 0
    for n in (4,8,16,32,64,128,256):
        for k in range(1,n//4+1):
            count=Counter((tri(j)-tri(i))%n for i,j in combinations(range(k),2))
            for d in range(1,n):
                r=gcd(n,d)
                q=n//r
                D=2*r
                total=zero=0
                for b in range(1,(2*k-1)//D+1,2):
                    L=2*k-D*b
                    a=(d//r*pow(b,-1,q))%q
                    assert a%2
                    total+=(L-1-a)//q+1
                    zero+=L
                assert total==count[d] and zero*2*n<=q*k*k
                c+=1
    return c


def reduce_phase(hist,Q):
    # The cyclotomic relation for a power of two is X^(Q/2) = -1.
    c=Counter()
    for x,v in hist.items():
        c[x%(Q//2)]+=v if x%Q<Q//2 else -v
    return +c,-c


def stationary():
    c=0
    rng=Random(124)
    for s in range(2,15):
        Q=1<<s
        l=s//2
        shift=1<<(s-l)
        inv=[(i,pow(i,-1,Q)) for i in range(1,Q,2)]
        for it in range(24):
            a=2*rng.randrange(Q//2)+1
            z=2*rng.randrange(Q//2)+1
            b=(a*pow(z,-2,Q))%Q if it%2 else rng.randrange(Q)
            raw=Counter((a*u+b*i)%Q for i,u in inv)
            reduced=Counter()
            for i in range(1,shift,2):
                if (b*i*i-a)%(1<<l)==0:
                    reduced[(a*pow(i,-1,Q)+b*i)%Q]+=1<<l
            assert reduce_phase(raw,Q)==reduce_phase(reduced,Q)
            c+=1
            if s>=10 and it%2:
                short=Counter()
                for v in (z,-z):
                    for t in range(1<<(s-2*l+1)):
                        phase=(2*b*v+b*pow(v,-1,Q)*(t<<(l-1))**2)%Q
                        short[phase]+=1<<l
                assert reduce_phase(raw,Q)==reduce_phase(short,Q)
                c+=1
    return c


def expansion():
    # Verify both the truncated 2-adic square root and exact leading denominator.
    rng=Random(1234)
    count=0
    for s in (144,181,212,257,345,401,512,997):
        q=1<<s
        t=(s+5)//6+4
        for _ in range(100):
            w0=2*rng.randrange(q//2)+1
            b0=2*rng.randrange(q//2)+1
            a=w0*w0*pow(b0,-1,q)%q
            h=rng.randrange(-q,q)
            num=h*(1<<t)*pow(b0,-1,q)
            coeff=[F(1)]
            for j in range(1,6):
                coeff.append(coeff[-1]*(F(1,2)-j+1)/j)
            w=w0*sum(coeff[j]*num**j for j in range(6))
            assert w.denominator==1
            assert (int(w)**2-a*(b0+(h<<t)))%q==0
            lead=2*w0*coeff[-1]*((1<<t)*pow(b0,-1,q))**5/q
            assert lead.denominator==1<<(s-5*t+7)
            count+=1
    return count


def prime_dual():
    # The Fourier expansion on a finite field before the smooth cutoff.
    # Verify substitution in the complete phase, with integer residue counts.
    count=0
    for p in (3,5,7,11,13,17,19,23,29,31):
        for d in range(1,p):
            for y in range(p):
                left=Counter((-b*d-pow(4*b,-1,p)*y)%p for b in range(1,p))
                right=Counter((x+pow(4*x,-1,p)*d*y)%p for x in range(1,p))
                assert left==right
                count+=1
    return count


def exact_survival(n,triangle):
    # Enumerate every initial set with up to 5 holes, every target subset,
    # and every insertion path by exact state counts. Use the best finite
    # lower bound on j*q_Y(x) over the enumerated states.
    M=min(5,n)
    offsets=[(tri(i) if triangle else i*i)%n for i in range(n)]+list(range(n))
    paths=[[(i+j)%n for j in offsets] for i in range(n)]
    fill={}
    gamma=F(1)
    count=0
    for j in range(1,M+1):
        for T in combinations(range(n),j):
            S=frozenset(T)
            freq=Counter(next(x for x in path if x in S) for path in paths)
            fill[S]=freq
            gamma=min(gamma,F(j*min(freq[x] for x in S),n))
            for k in range(1,n//4+1):
                hit={x:{(x-d)%n for d in offsets[:k]} for x in S}
                for x in S:
                    overlap=sum(len(hit[x]&hit[y]) for y in S if x!=y)
                    assert freq[x]>=k-overlap
                    count+=1
                for r in range(j):
                    for J in combinations(S,r):
                        H=set(range(n)).difference(*(hit[x] for x in J))
                        if not H:
                            continue
                        D=[x for x in S if 2*n*len(hit[x]&H)<k*len(H)]
                        if not D:
                            continue
                        V=sum((n*sum(h in hit[x] for x in D)-k*len(D))**2 for h in range(n))
                        assert 4*V>=len(H)*(k*len(D))**2
                        count+=1
    for initial in combinations(range(n),M):
        cur=Counter({frozenset(initial):1})
        for j in range(M,1,-1):
            nxt=Counter()
            for S,value in cur.items():
                for x,nx in fill[S].items():
                    nxt[S-{x}]+=nx*value
            m=j-1
            denom=n**(M-m)
            assert sum(nxt.values())==denom
            ub=prod(1-gamma*m/t for t in range(m+1,M+1))
            for value in nxt.values():
                assert F(value,denom)<=ub
                count+=1
            cur=nxt
    return count


def barrier(n,triangle):
    seq=[(tri(i) if triangle else i*i)%n for i in range(n)]+list(range(n))
    paths=[[(x+d)%n for d in seq] for x in range(n)]
    count=0
    sizes=range(3,min(n,7)+1)
    for M in sizes:
        # Representative sets containing zero suffice by translation invariance.
        for G0 in combinations(range(1,n),M-1):
            G=(0,)+G0
            qmin={}
            miss={}
            for j in range(2,M+1):
                qmin[j]=n
                miss[j]=Counter()
                for Y in combinations(G,j):
                    hits=Counter()
                    for path in paths:
                        k=next(k for k,x in enumerate(path) if x in Y)
                        hits[path[k]]+=1
                        miss[j][k]+=1
                    qmin[j]=min(qmin[j],min(hits.values()))
            for j in range(3,M+1):
                for s in range(1,j-1):
                    for t in range(1,j-s):
                        hist=miss[s+1]
                        p=F(sum(v for k,v in hist.items() if k>=t),sum(hist.values()))
                        assert F(qmin[j],n)<=F(1,M)+p/(s+1)
                        count+=1
    return count


def powers():
    # Slack for Xi, both interpolation ranges, and 2-adic differencing.
    def d(s):
        return F(s)
    tests=[
        (4*d('.498')+3*d('.5007')-d('3.25'))/144>d('.00165'),
        d('.5007')+d('.00005')-d('.00165')-F(1,2)<=-d('.0009'),
        d('.24901')-d('.24995')<-d('.0008'),
        -d('.0008')*d('.475')+d('.0006')*d('.525')<0,
        d('1.5')-d('.95')*d('.751')-d('1.05')*d('.7497')<0,
        d('.239')-F(1,6)>d('.072'),
        d('.072')/16-d('.0001')>d('.004'),
        d('.984')/6>d('.16'),
    ]
    assert all(tests)
    return len(tests)


if __name__=='__main__':
    print("Ordered triangular pair counts and midpoint bounds:",oriented())
    print("Dyadic stationary-phase reductions:",stationary())
    print("Dyadic polynomial expansions:",expansion())
    print("Prime Kloosterman substitutions:",prime_dual())
    print("Survival, conflict, and coverage bounds:",sum(exact_survival(p,False) for p in [3,5,7,11])+sum(exact_survival(n,True) for n in [4,8]))
    print("Blocking subset inequalities:",sum(barrier(n,t) for n,t in [(5,False),(7,False),(11,False),(4,True),(8,True)]))
    print("Exponent checks:",powers())
    print("All checks passed. Finite checks do not prove the asymptotic theorem.")
