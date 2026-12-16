"""Independent p-adic check for unit-fraction rows of 2/p with all denominators <= B.
Multiples of p are p*k with k in K, k <= c = B//p < p. The rest R = 2/p - sum 1/(pk) must have
p-adic valuation >= 0 after multiplying by p, i.e. p | numerator of (2 - sum 1/k). A row whose
smallest denominator is below p needs R > 1/p."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
import sys

def survivors(p, B):
    c = B // p
    assert c < p
    out = []
    for size in range(1, c + 1):
        for K in combinations(range(1, c + 1), size):
            s = F(2) - sum(F(1, k) for k in K)
            if s < 0: continue
            if s == 0 or s.numerator % p == 0:
                out.append((K, s / p))
    return out

def can_start_below(p, B):
    return [(K, R) for K, R in survivors(p, B) if R > F(1, p)]

def check_row(n, dens, B=None):
    assert len(set(dens)) == len(dens)
    assert sum(F(1, d) for d in dens) == F(2, n), (n, dens)
    if B: assert max(dens) <= B
    return True

if __name__ == "__main__":
    # 2/89 at cap 800: only K={1,2,3,6} with zero residual
    s = survivors(89, 800); print("89 @800:", s); assert s == [((1, 2, 3, 6), 0)]
    check_row(89, (63, 267, 623, 801), 801)
    for B in (707, 808, 909, 1009):
        print(f"101 @{B}:", [(K, str(R)) for K, R in survivors(101, B)], "start-below:", can_start_below(101, B))
    assert can_start_below(101, 1009) == []
    print("101 @1010 start-below:", [(K, str(R)) for K, R in can_start_below(101, 1010)])
    for row in [(90,202,606,909,1010),(120,202,303,505,808),(101,404,420,505,606,707),(56,808,1414),(51,5151),(101,202,303,606)]:
        check_row(101, row)
    # primes 101..500, cap 1000, any length
    from sympy import primerange
    cand = [p for p in primerange(101, 501) if can_start_below(p, 1000)]
    print("primes 101..500 passing the necessary test at cap 1000:", cand)
    for p, row in [(103,(72,309,824,927)),(107,(90,214,535,963)),(109,(72,436,872,981)),(139,(105,417,695,973))]:
        check_row(p, row, 1000); assert min(row) < p
    print("witnesses OK")
