"""Recover the multiset of anonymous profiles by asking intersection counts."""
from itertools import combinations_with_replacement
from encode import check, partitions, write
from order import parity, profile


def recover(width, m, intersection):
    # A request is an integer mask of the exposed pairs in the intersection.
    memo = {0: m}
    recovered = []

    def remaining(positive, negative):
        # Inclusion-exclusion for negative requirements.
        t, total = negative, 0
        while True:
            key = positive | t
            if key not in memo:
                memo[key] = intersection(key)
            total += (-1 if t.bit_count() & 1 else 1)*memo[key]
            if t == 0:
                break
            t = (t-1) & negative
        for p in recovered:
            if p & positive == positive and p & negative == 0:
                total -= 1
        return total

    while len(recovered) < m:
        size = m-len(recovered)
        pos = neg = 0
        while True:
            candidate = 0
            for j in range(width):
                bit = 1 << j
                if (pos | neg) & bit:
                    candidate |= pos & bit
                    continue
                n = remaining(pos | bit, neg)
                check(0 <= n <= size, "inconsistent counts")
                if n == size:
                    candidate |= bit
                elif n:
                    if 2*n <= size:
                        pos |= bit
                        size = n
                    else:
                        neg |= bit
                        size -= n
                    break
            else:
                recovered.extend([candidate]*size)
                break
    return tuple(sorted(recovered)), len(memo)-1, max(q.bit_count() for q in memo)


def test(profiles, width):
    calls = set()
    m = len(profiles)

    def oracle(request):
        check(0 < request < (1 << width) and request.bit_count() <= m.bit_length(), "budget")
        check(request not in calls, "repeated request")
        calls.add(request)
        return sum((p & request) == request for p in profiles)

    answer, count, degree = recover(width, m, oracle)
    check(answer == tuple(sorted(profiles)) and count == len(calls), "reconstruction")
    return count, degree


def run():
    summary = []
    for name, d, pool in (("binary",4,range(16)),
                          ("partition",6,sorted(profile(p) for p in partitions(4)))):
        for m in range(1,6):
            seen = total = largest = highest = 0
            for v in combinations_with_replacement(pool,m):
                count, degree = test(v,d)
                seen += 1
                total += count
                largest = max(largest,count)
                highest = max(highest,degree)
            summary.append((name,d,m,seen,total,largest,highest))
    for k in range(1,6):
        n = 2*(k+1)
        for side in range(2):
            v = [profile(p) for p in parity(k,side)]
            d = n*(n-1)//2
            count, degree = test(v,d)
            check(test(v[::-1],d) == (count,degree), "type order")
            summary.append(("odd" if side else "even",d,len(v),1,count,count,degree))
    write("decode.csv", "family pairs types inputs queries maximum order", summary)
    print("multiset tests including parity controls", sum(r[3] for r in summary))
    print("order used", [(r[0],r[2],r[-1]) for r in summary])
