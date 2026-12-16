"""Relative cap c=10: primes p>10 dividing some F(K), and confirmation of an alternative row at n=p
(at most four terms, denominators <= 10p) using the brute-force searcher rhind4 (mode 1)."""
import sys, subprocess
from itertools import combinations
from math import prod
from sympy import factorint, isprime
c = 10
Fs = []
for size in (1, 2, 3):
    for K in combinations(range(1, c + 1), size):
        P = prod(K); Fs.append((K, 2 * P - sum(P // k for k in K)))
print("number of F(K):", len(Fs)); assert all(f > 0 for _, f in Fs)
primes = sorted({q for _, f in Fs for q in factorint(f) if q > c})
print(len(primes), "primes >10:", primes)
exe = sys.argv[1]
ok = []
for p in primes:
    out = subprocess.check_output([exe, "4", str(10 * p), str(p), str(p), "1"], text=True).split()
    ok.append(int(out[1]) > 0)
print("all have an alternative:", all(ok))
# cubic attainment
for cc in (7, 13):
    cub = 2*cc**3 - 9*cc**2 + 10*cc - 2; K = (cc-2, cc-1, cc); P = prod(K)
    print(cc, cub, isprime(cub), 2*P - sum(P//k for k in K) == cub)
for cc in range(6, 40):
    best = [max(2*prod(K) - sum(prod(K)//k for k in K) for K in combinations(range(1, cc+1), s)) for s in (1,2,3)]
    assert best == [2*cc-1, 2*cc*cc-4*cc+1, 2*cc**3-9*cc**2+10*cc-2] and best[2] >= max(best[:2])
print("max formulas OK for c=6..39")
