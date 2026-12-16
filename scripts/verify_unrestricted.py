"""Sharp maximum-denominator thresholds at 2/101, including unbounded length.
Python 3.10+ standard library only. Run in the same directory as verify_rhind.py.
"""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, lcm
from verify_rhind import TABLE, universal

def require(ok):
    if not ok:
        raise ArithmeticError("failed certificate")

def patterns(p, c, size=None):
    """All possible sets of multipliers. R is the remaining positive sum or 0."""
    require(c < p)
    L = lcm(*range(1,c+1))
    for j in range(1, 1+(c if size is None else min(c,size))):
        for S in combinations(range(1,c+1), j):
            H = 2*L-sum(L//k for k in S)
            if H>=0 and H % p==0:
                yield S, F(H,p*L)

def row(p,ds,cap,terms=None,below=False):
    require(tuple(sorted(set(ds)))==ds and 0<ds[0]<=ds[-1]<=cap)
    require(sum(F(1,d) for d in ds)==F(2,p))
    require(terms is None or len(ds)<=terms)
    require(not below or ds[0]<p)

def main():
    # No positive denominator cap smaller than this works for all precursors.
    for n in range(3,101,2):
        ds=TABLE[n] if n!=89 else (63,267,623,801)
        row(n,ds,801,4,True)
    univ=((1,2,3,6),F(0))
    require(list(patterns(89,8))==[univ])
    require(list(patterns(101,6))==[univ])
    print("Every odd n=3,...,99 has a row starting below n by 801.")
    print("At n=89 cap 800 and n=101 cap 706 only universal survives, any length.")
    # Check every possible residual through 1009 and the first permitted breakthrough.
    for c in (7,8,9,10):
        hits=list(patterns(101,c))
        small=[(S,R) for S,R in hits if R>F(1,101)]
        require(small==([] if c<10 else [((2,6,9,10),F(1,90))]))
        if c<10:
            req={univ, ((1,4,5,6,7),F(1,420))}
            if c>=8: req.add(((2,3,5,8),F(1,120)))
            require(set(hits)==req)
        print("p=101 cap",c*101,"multiplier sets and residuals",hits)
    require(list(patterns(101,13,3))==[])
    require(list(patterns(101,14,3))==[((8,14),F(1,56))])
    data=[(2,5151,(51,5151)),(3,1414,(56,808,1414)),
          (5,1010,(90,202,606,909,1010)),(5,808,(120,202,303,505,808)),
          (6,707,(101,404,420,505,606,707))]
    for t, cap, ds in data:
        row(101,ds,cap,t,cap>=1010)
        require(ds!=universal(101) and max(ds)==cap)
        print(t,"terms, cap",cap,ds)
    # Factorization of (2d-101)(2e-101) = 101^2.
    require([(d,101*d//(2*d-101)) for d in range(51,101) if 101*d%(2*d-101)==0]==[(51,5151)])
    good={}
    for p in range(101,501,2):
        if any(p%q==0 for q in range(2,isqrt(p)+1)):
            continue
        viable=[(S,R) for S,R in patterns(p,1000//p) if R>F(1,p)]
        if viable:
            S,R=next((S,R) for S,R in viable if len(S)<=3 and R.numerator==1)
            ds=(R.denominator,)+tuple(p*k for k in S)
            row(p,ds,1000,4,True)
            good[p]=ds
    require(set(good)=={103,107,109,139})
    print("All prime p>=101 admitting a start below p at cap 1000",good)
    print("PASS")

if __name__=="__main__":
    main()
