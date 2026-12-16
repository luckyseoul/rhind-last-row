"""Exact certificates for the uniqueness of the Rhind 2/101 row.

Run with Python 3.8+ and assertions enabled. Standard library only.
The data below follow Abdulaziz, Historia Mathematica 35 (2008), Table 1,
https://doi.org/10.1016/j.hm.2007.03.002 . The 3 row is supplemental.
"""
from fractions import Fraction
from itertools import combinations
from math import prod

TABLE = {
    3: (2, 6),
    5: (3, 15),
    7: (4, 28),
    9: (6, 18),
    11: (6, 66),
    13: (8, 52, 104),
    15: (10, 30),
    17: (12, 51, 68),
    19: (12, 76, 114),
    21: (14, 42),
    23: (12, 276),
    25: (15, 75),
    27: (18, 54),
    29: (24, 58, 174, 232),
    31: (20, 124, 155),
    33: (22, 66),
    35: (30, 42),
    37: (24, 111, 296),
    39: (26, 78),
    41: (24, 246, 328),
    43: (42, 86, 129, 301),
    45: (30, 90),
    47: (30, 141, 470),
    49: (28, 196),
    51: (34, 102),
    53: (30, 318, 795),
    55: (30, 330),
    57: (38, 114),
    59: (36, 236, 531),
    61: (40, 244, 488, 610),
    63: (42, 126),
    65: (39, 195),
    67: (40, 335, 536),
    69: (46, 138),
    71: (40, 568, 710),
    73: (60, 219, 292, 365),
    75: (50, 150),
    77: (44, 308),
    79: (60, 237, 316, 790),
    81: (54, 162),
    83: (60, 332, 415, 498),
    85: (51, 255),
    87: (58, 174),
    89: (60, 356, 534, 890),
    91: (70, 130),
    93: (62, 186),
    95: (60, 380, 570),
    97: (56, 679, 776),
    99: (66, 198),
    101: (101, 202, 303, 606),
}

EXTRA = {
    103: (72, 309, 824, 927),
    107: (84, 321, 428, 749),
    109: (70, 545, 763, 1090),
    127: (72, 1016, 1143),
    131: (90, 393, 1179, 1310),
    137: (90, 685, 822, 1233),
    139: (105, 417, 695, 973),
    157: (126, 314, 1099, 1413),
    167: (105, 1002, 1169, 1670),
    173: (120, 519, 1384, 1730),
    181: (120, 905, 1086, 1448),
    193: (120, 1158, 1544, 1930),
    197: (140, 788, 985, 1379),
    199: (126, 1194, 1393, 1791),
    211: (140, 844, 1477, 2110),
    263: (168, 1578, 1841, 2104),
    277: (180, 1108, 2493, 2770),
    313: (210, 1565, 1878, 2191),
    457: (280, 3199, 3656, 4570),
    487: (315, 2435, 3409, 4383),
    563: (360, 2815, 4504, 5067),
    599: (360, 4792, 5391, 5990),
}


def universal(n):
    return n, 2*n, 3*n, 6*n


def verify(n, row, B):
    assert 1 <= len(row) <= 4 and tuple(sorted(set(row))) == row
    assert 1 <= row[0] and row[-1] <= B
    assert sum(Fraction(1, d) for d in row) == Fraction(2, n)


def certificates(c):
    for size in (1, 2, 3):
        for K in combinations(range(1, c+1), size):
            product = prod(K)
            yield K, 2*product - sum(product//k for k in K)


def primes_dividing(n):
    assert n > 0
    d = 2
    while d*d <= n:
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        yield n


def check_residues(p, c, expected):
    assert p > c
    items = list(certificates(c))
    hits = [K for K, N in items if N % p == 0]
    print(f'p={p}, c={c}, examined {len(items)} sets, hits {hits}')
    assert hits == expected


def main():
    if not __debug__:
        raise RuntimeError("Run Python with assertions enabled")
    assert set(TABLE) == set(range(3, 102, 2))
    for n, row in TABLE.items():
        verify(n, row, 890)
        assert (row == universal(n)) == (n == 101)
    print("All 49 rows and the supplemental n=3 identity checked.")
    check_residues(89, 8, [])
    check_residues(79, 9, [])
    check_residues(101, 13, [])
    check_residues(101, 14, [(8, 14)])
    assert (2 - Fraction(1, 8) - Fraction(1, 14))/101 == Fraction(1, 56)
    alternatives = [(56, 808, 1414)]
    for d in range(1, 56):
        if 56**2 % d == 0 and 56 + 56**2//d <= 1414:
            alternatives.append(tuple(sorted([56+d, 56+56**2//d, 808, 1414])))
    assert len(alternatives) == 9
    for row in alternatives:
        verify(101, row, 1414)
        assert row != universal(101)
    print('Alternatives for 101 at B=1414:', alternatives)

    fixed = {**TABLE, 89: (63, 267, 623, 801)}
    relative = {**TABLE, 23: (20, 46, 92, 230), 53: (36, 212, 318, 477)}
    for n in range(3, 101, 2):
        verify(n, fixed[n], 801)
        verify(n, relative[n], 10*n)
        assert universal(n) not in (fixed[n], relative[n])
    print('Every earlier odd n has an alternative at B=801 and at B=10n.')

    items = list(certificates(10))
    assert len(items) == 175 and max(N for _, N in items) == 1198
    possible = {3, 5, 7} | {p for _, N in items for p in primes_dividing(N) if p > 10}
    assert len(possible) == 46 and max(possible) == 599
    print('Exactly 46 exceptional odd prime bases at c=10:', sorted(possible))
    witnesses = {**relative, **EXTRA}
    for p in sorted(possible):
        row = witnesses[p]
        verify(p, row, 10*p)
        assert row != universal(p)
        print(f'{p:3}  {row}')
    for c, p in [(7, 313), (13, 3001)]:
        assert p == 2*c**3 - 9*c**2 + 10*c - 2
        assert list(primes_dividing(p)) == [p]
        row = (c*(c-1)*(c-2), (c-2)*p, (c-1)*p, c*p)
        verify(p, row, c*p)
        assert row != universal(p)
    primitive = (7380, 86756, 109503, 121670)
    verify(23**3, primitive, 10*23**3)
    assert primitive[0] % 23 != 0
    print('Unscaled row at 23 cubed checked:', primitive)
    print('Sharpness examples verified.')


if __name__ == '__main__':
    main()
