# The last row of the Rhind 2/n table

Research note, 16 December 2026 · [PDF](rhind-last-row.pdf) · [LaTeX source](rhind-last-row.tex)

DOI: [10.5281/zenodo.25310046](https://doi.org/10.5281/zenodo.25310046)

**Draft. The arguments have not been peer reviewed.**

## Credit

The table is the 2/n table of the Rhind Mathematical Papyrus; its rows are taken from A. A. Abdulaziz (*Historia Mathematica* 35, 2008). The uniqueness of the last row under 1,000 with at most four terms is discussed by D. M. Burton (*The History of Mathematics*, ch. 2). The proof method extends D. Eppstein's 2006 prime-multiple argument, and the three-term row ending in 1414 also appears in Austin and Guillemot (IREM de Lille). This note builds on their work.

## The question in plain words

Egyptian scribes wrote every fraction as a sum of different unit fractions (fractions with numerator 1). The Rhind papyrus has a ready-made table for 2/n, for every odd n from 3 to 101. In every row from 5 to 99 the first unit fraction is bigger than 1/n. The last row breaks the pattern:

2/101 = 1/101 + 1/202 + 1/303 + 1/606

Why? The scribe's reasoning is lost, but one can ask a precise question: if no denominator may be larger than some cap B, for which caps is 101 the first number where no row can start below n?

![The smallest cap that allows a row starting below n, for each odd n](figures/fig1_caps.png)

The largest denominator anywhere in the papyrus table is 890, in the row for 89. At that cap, 2/101 has no row that starts below 101, however many terms are allowed.

## What was found

- **Exact range of caps.** 101 is the first odd number with no row starting below n exactly when the cap B is between 801 and 1413 (at most four terms), or between 801 and 1009 (any number of terms). So at the papyrus's own maximum, 890, the break at 101 is forced, and with four or fewer terms the recorded row is the only one.
- **Every alternative for 2/101.** The recorded row can first be replaced at cap 5151 (two terms), 1414 (three or four terms), 808 (five) and 707 (six or more). A replacement starting below 101 needs cap 1010 or more.
- **Which other primes behave differently.** With cap 1,000, exactly four primes from 101 up, namely 103, 107, 109 and 139, allow a row starting below p. Above 500 no row exists at all.
- **A rule for all powers.** If every denominator is at most 10 times n and at most four terms are used, there is an exact finite list of 46 prime bases whose powers allow a different row; 101 is not on it.

![When 2/101 can first be written differently, by number of terms](figures/fig2_alternatives.png)

### How the argument runs

```mermaid
flowchart LR
  A["2/n with n = p^a<br/>and a cap B"] --> B["collect the terms whose<br/>denominator is a multiple of n"]
  B --> C["what is left over has to be<br/>divisible by p (a short test)"]
  C --> D{"which sets of multiples<br/>pass the test?"}
  D -->|"only 1, 2, 3, 6"| E["the recorded row<br/>1/n + 1/2n + 1/3n + 1/6n"]
  D -->|"others"| F["list every alternative<br/>and the cap it needs"]
```

## Files

| Path | Contents |
|---|---|
| `rhind-last-row.pdf` / `.tex` | the note |
| `figures/` | the two figures and `make_figures.py` |
| `scripts/verify_rhind.py`, `scripts/verify_unrestricted.py` | the complete finite tests, with saved outputs `*_checks.txt` |
| `scripts/Rhind_endpoint.md` | the longer proof, including higher powers |
| `scripts/independent/` | separate checks written from the statements: `rhind4.c` (exhaustive four-term search), `rhind_padic.py`, `rhind_relative.py`, with outputs |
| `CHANGES.md` | changes from the first draft |

## Running the checks

Python 3.10 or later (standard library); the independent checks also use `sympy` and a C compiler.

```
cd scripts && python3 verify_rhind.py && python3 verify_unrestricted.py
gcc -O2 -o rhind4 independent/rhind4.c
python3 independent/rhind_padic.py
python3 independent/rhind_relative.py ./rhind4
```

## Cite

Nicholas Perry, *The last row of the Rhind 2/n table*, research note, Zenodo, 2026. doi:[10.5281/zenodo.25310046](https://doi.org/10.5281/zenodo.25310046)
