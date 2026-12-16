# When is the final Rhind row forced?

The last entry of the Rhind table gives the specialization at $n=101$ of

$$
\frac2n=\frac1n+\frac1{2n}+\frac1{3n}+\frac1{6n}.
$$

Write $U(n)=(n,2n,3n,6n)$, listing denominators in increasing order. Allow **at most four distinct positive integer denominators**, each at most an integer $B$. Say $U(n)$ is forced if it is admissible and no other representation of $2/n$ is admissible.

**Theorem 1.** The row $U(101)$ is forced exactly when $606\le B\le1413$. At $B=1414$ there are nine alternatives. Among odd integers $n\ge3$, the first forced $U(n)$ occurs at $101$ exactly when $801\le B\le1413$.

This sharpens the familiar observation for denominators below 1,000 [1]. The proof applies to all representations meeting the conditions. It imposes no preferences on parity, factors or the form of the first term. It does not identify the scribe’s method or explain the choice to stop at 101.

## A small modular test

Let $n=p^a$ with $p$ an odd prime, $a\ge1$ and $c=\lfloor B/n\rfloor<p$. Separate the terms with denominators $nk$ from the others. After multiplying by $n$, each remaining term $n/d$ has reduced numerator divisible by $p$ and denominator coprime to $p$, since $p^a\nmid d$. Thus

$$
2\equiv \sum_{k\in K}\frac1k \pmod p,
\qquad K\subseteq\{1,\ldots,c\}.
$$

If every denominator is a multiple of $n$, the reciprocal sum over $K$ equals 2 exactly. The largest possible sum using just three distinct terms is $1+1/2+1/3<2$. Four terms must include 1 and $1/2$, since even $1+1/3+1/4+1/5<2$. The remaining pair satisfies $(u-2)(v-2)=4$, giving only $(3,6)$ with $u<v$. This is $U(n)$.

Otherwise $1\le |K|\le3$ because the empty sum is zero modulo $p$. Put

$$
P=\prod_{k\in K}k,\qquad N_K=2P-\sum_{k\in K} P/k.
$$

Then $N_K>0$ and $p\mid N_K$. This necessary test can be checked in a few lines of integer arithmetic. For the four cases needed here the results are

| $p$ | $c$ | Sets tested | Sets passing |
|---:|---:|---:|:---|
| 89 | 8 | 92 | none |
| 79 | 9 | 129 | none |
| 101 | 13 | 377 | none |
| 101 | 14 | 469 | $\{8,14\}$ |

The companion program enumerates every subset of each of the three sizes. No search over unrestricted Egyptian fractions is needed.

## Proof of the sharp thresholds

The row $U(101)$ fits starting at $606$. Since $13\cdot101=1313$ and $14\cdot101=1414$, the test at $c=13$ excludes every alternative up through $1413$. At $1414$ the only possible multipliers leave

$$
\frac2{101}-\frac1{808}-\frac1{1414}=\frac1{56}.
$$

The unsplit term gives the first alternative. All other alternatives split $1/56$ into $1/x+1/y$ with $x<y$. The equation $(x-56)(y-56)=56^2$ gives $x=56+t$, $y=56+3136/t$ for a divisor $t<56$. Requiring $y\le1414$ leaves precisely $t=4,7,8,14,16,28,32,49$. All eight pairs are distinct from the two fixed denominators.

For $606\le B<801$, the earlier row $U(89)$ already fits and is forced by the test at $c=8$. At $B=801$ every earlier odd $n$ has an alternative. The recorded rows for $5\le n\le99$ [2] suffice except for $89$, where $(63,267,623,801)$ works. For $3$ use $(2,6)$. These witnesses persist as the cap increases, proving Theorem 1.

**Relative cap.** Under $B=\lfloor cn\rfloor$ for real $c$, the first forced row occurs at $101$ exactly when $10\le c<14$. For $c<6$ the universal row never fits. For $6\le c<10$, $U(79)$ is already forced. At $c=10$ use the recorded earlier rows, replacing $23$ by $(20,46,92,230)$ and $53$ by $(36,212,318,477)$, plus the same supplemental row for 3. The result concerns availability of alternatives. Those two recorded rows exceed the relative cap.

## A general bound and a complete classification at ten times the denominator

**Theorem 2.** For an integer $c\ge6$, every odd prime

$$
p>M(c)=2c^3-9c^2+10c-2
$$

has $U(p^a)$ forced under $B=cp^a$ for every $a\ge1$.

For fixed size at most three, $N_K$ increases strictly with each multiplier because twice the product of the other multipliers exceeds that product times their sum of reciprocals. Its respective maxima for one, two and three terms are $2c-1$, $2c^2-4c+1$ and $M(c)$, obtained by taking the largest available multipliers. The last dominates for $c\ge6$. No positive $N_K$ can be divisible by a larger prime. Whenever $p=M(c)$ is prime, the bound is attained. The row

$$
\big(c(c-1)(c-2),\ p(c-2),\ p(c-1),\ pc\big)
$$

is an alternative for $p$, and scaling denominators by $p^{a-1}$ works for every exponent. Examples include $(c,p)=(7,313)$ and $(13,3001)$.

**Corollary.** At $c=10$, the exact set of exceptional odd prime bases is

> 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 103, 107, 109, 127, 131, 137, 139, 157, 167, 173, 181, 193, 197, 199, 211, 263, 277, 313, 457, 487, 563, 599.

Factoring $N_K$ for the 175 possible subsets gives exactly the 43 listed prime divisors above 10. The program verifies a distinct alternative for each listed prime, including the three smaller ones. Scaling supplies alternatives for all positive exponents. Thus the modular condition is sufficient in this particular case as well as necessary for primes above 10.

**Composite extension.** Let $n=mp^a$, where $m\ge1$ and $p>2(cm)^3$ is prime. Under the cap $cn$, all rows for $n$ are precisely the rows for $m$ under cap $cm$ with every denominator multiplied by $p^a$. Indeed, group the denominators divisible by $p^a$ as $p^a k$, with $k\le cm$. If any other term occurs, then at most three multiples remain and

$$
0 < 2P-m\sum_{k\in K}P/k \le 2(cm)^3 < p.
$$

Positivity follows from the omitted positive terms. Yet the displayed integer is divisible by $p$ by the same reduction modulo $p$, a contradiction. Thus all denominators scale. In particular, infinitely many odd numbers with any given number of distinct prime factors have forced universal rows under $10n$, by starting at 101 and adjoining sufficiently large primes.

## Finite reduction for every relative cap

**Theorem.** Fix an integer $c\ge6$ and an odd prime $p$. For every $a\ge3$, an alternative to $U(p^a)$ under $cp^a$ exists if and only if one exists at $p^3$ under $cp^3$. If $p>2c$, the stronger conclusion holds that the entire set of rows at $p^a$ consists precisely of the rows at $p^3$ scaled by $p^{a-3}$.

Scaling proves one direction. If $p\le2c-1$, the two denominators $(p+1)/2$ and $p(p+1)/2$ already work at $p$, and scaling supplies every power. Assume $p>2c$. For any alternative the modular test leaves either two or three multipliers, because a single multiplier gives $2k-1<p$.

If three multipliers occur, there is one leftover denominator $d$. The rational number

$$
2-\sum_{k\in K}\frac1k=\frac{p^a}{d}
$$

has unreduced numerator $N_K<2c^3<p^3$ on common denominator $P$. Its reduced numerator is therefore a power of $p$ at most $p^2$. Hence $p^{a-2}\mid d$.

If two multipliers occur, write the remaining sum as

$$
2-\sum_{k\in K}\frac1k=\frac{pu}{V}
  =p^a\left(\frac1x+\frac1y\right)
$$

in lowest terms on the left fraction. Then $pu\le N_K<2c^2$, so $u<c$ and $p\nmid uV$. Each of $x,y$ has fewer than $a$ factors of $p$. At least one must have exactly $a-1$, since otherwise the right side would reduce to a numerator divisible by $p^2$. Write $y=p^{a-1}w$ with $p\nmid w$ and $w\le cp$. Let $x=p^{a-1-e}z$ with $p\nmid z$. Thus

$$
0<uw-V=\frac{p^e Vw}{z}<c^2p<p^3.
$$

The integer on the left is divisible by $p^e$, so $e\le2$. Every denominator in the representation is divisible by $p^{a-3}$. Dividing by that factor gives an alternative at $p^3$, as claimed.

**Sharpness for the entire set of rows.** At $c=10$ and $p=23>2c$, take $n=23^3=12167$. Then

$$
\frac{2}{12167}
=\frac1{7380}+\frac1{86756}
+\frac1{109503}+\frac1{121670}.
$$

Here $23\nmid 7380$, so this row does not come from scaling any row at $23^2$. Thus the exponent three is sharp for the assertion about every row. The existence of some alternative is a weaker issue. For this example the row $(20,46,92,230)$ already works at $23$.

## Verification and sources

Run `python3 verify_rhind.py` with Python 3.8 or later and assertions enabled. It uses only integer arithmetic and exact fractions. The finite witnesses and transcript are provided for verification. No claim of historical intent or mathematical priority is made.

1. David M. Burton, *The History of Mathematics: An Introduction*, 6th ed., 2007, chapter 2, “Egyptian Arithmetic,” pp. 44–45. Discussion of uniqueness below 1,000.
2. A. A. Abdulaziz, [“On the Egyptian method of decomposing 2/n into unit fractions”](https://doi.org/10.1016/j.hm.2007.03.002), *Historia Mathematica* 35 (2008), 1–18, Table 1.
