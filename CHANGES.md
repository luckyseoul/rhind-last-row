# The last row of the Rhind 2/n table: changes from the uploaded draft

Taken from pages 1–3 of the uploaded "Rhind_and_Archimedes" draft on 16 Dec 2026 and made a standalone note, since the Archimedes part is a separate subject (published separately as archimedes-sqrt3-bounds).

## Split
- Own title, abstract and reference list. The Archimedes pages and their cross-references were removed.

## Fixes from the review
- Section 3, primes above 500: the draft said "a multiple of p is required and only p itself could fit". Corrected to say that for p > 500 no representation of 2/p with denominators at most 1000 exists at all, since using 1/p leaves 1/p, which needs a second multiple of p.
- References gathered into a numbered list (Abdulaziz 2008, Burton, Eppstein 2006, Austin and Guillemot).
- scripts/Rhind_endpoint.md: the Burton reference linked to an unofficial PDF copy of the book; the link was removed and the citation kept.

## Checked, no change needed
Theorem 1 (801 ≤ B ≤ 1413 and 801 ≤ B ≤ 1009), the table of alternatives for 2/101, the multiplier-set tables, the four primes 103, 107, 109, 139, and the 43-prime list under the relative cap were all reproduced by independent code (scripts/independent/).

## For you to confirm
- Burton's page numbers (pp. 44–45) and the Austin–Guillemot reference details were not checked against the printed sources.

## scripts/
verify_rhind.py and verify_unrestricted.py (from your bundle, with saved outputs), Rhind_endpoint.md (the longer proof), and independent/ (rhind4.c, rhind_padic.py, rhind_relative.py with outputs).

## Layout and author block
- Author line under the title: Nicholas Perry, ORCID 0009-0006-4412-4445 (linked), Independent researcher, Council Bluffs, Iowa. PDF metadata names the author and title.
- Layout changed from the uploaded draft's style to the house style of the earlier published notes: navy sans-serif title and numbered sections, theorem statements in shaded boxes, "Research draft" running header, author name in the footer, numbered reference list.
- Closing line: "Prepared with AI assistance in the research, writing and code. Independent review is pending."
