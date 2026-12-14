# Constant weight code records — Rafael Portugal Porto

Brazilian researcher from Niterói, RJ. Contributor to Prof. Andries
Brouwer's table of bounds for constant weight codes:

https://aeb.win.tue.nl/codes/Andw.html

Since 8 December 2026, working with AI assistants, I have found binary
constant weight codes improving entries in that table. Prof. Brouwer has
accepted and published them under the label **Por**. The table below lists
every published improvement, exactly as published — nothing still awaiting
publication is included. Some entries were later improved again (by me or by
others); the live table is the authoritative source.

| Code | Lower bound | Published |
|---|---|---|
| A(30,14,14) | 62 | 2026-12-08 |
| A(31,14,15) | 80 | 2026-12-08 |
| A(31,10,11) | 713 | 2026-12-11 |
| A(32,10,9) | 320 | 2026-12-11 |
| A(32,14,12) | 60 | 2026-12-11 |
| A(37,10,8) | 262 | 2026-12-11 |
| A(38,10,8) | 292 | 2026-12-11 |
| A(39,10,8) | 325 | 2026-12-11 |
| A(43,10,8) | 489 | 2026-12-11 |
| A(38,8,6) | 308 | 2026-12-11 |
| A(52,8,6) | 832 | 2026-12-11 |
| A(38,8,7) | 992 | 2026-12-11 |
| A(39,8,7) | 1160 | 2026-12-11 |
| A(52,8,7) | 3878 | 2026-12-11 |
| A(52,10,7) | 456 | 2026-12-12 |
| A(44,6,5) | 1176 | 2026-12-12 |
| A(57,6,5) | 2702 | 2026-12-12 |
| A(60,6,5) | 3108 | 2026-12-12 |
| A(38,6,5) | 721 | 2026-12-12 |
| A(29,10,13) | 795 | 2026-12-13 |
| A(29,14,12) | 31 | 2026-12-13 |
| A(30,10,11) | 532 | 2026-12-13 |
| A(30,14,13) | 49 | 2026-12-13 |
| A(31,10,9) | 247 | 2026-12-13 |
| A(31,12,9) | 51 | 2026-12-13 |
| A(45,6,5) | 1242 | 2026-12-13 |
| A(37,8,6) | 287 | 2026-12-13 |
| A(38,8,6) | 310 | 2026-12-13 |
| A(33,8,7) | 564 | 2026-12-13 |
| A(34,8,7) | 623 | 2026-12-13 |
| A(35,8,7) | 682 | 2026-12-13 |
| A(36,8,7) | 797 | 2026-12-13 |
| A(38,8,7) | 1059 | 2026-12-13 |
| A(39,8,7) | 1245 | 2026-12-13 |
| A(40,8,7) | 1324 | 2026-12-13 |
| A(51,8,7) | 3659 | 2026-12-13 |
| A(37,10,7) | 136 | 2026-12-13 |
| A(51,10,7) | 431 | 2026-12-13 |
| A(53,10,7) | 500 | 2026-12-13 |
| A(54,10,7) | 505 | 2026-12-13 |
| A(35,10,8) | 211 | 2026-12-13 |
| A(39,12,8) | 69 | 2026-12-13 |
| A(38,6,5) | 722 | 2026-12-13 |
| A(57,6,5) | 2709 | 2026-12-13 |
| A(52,8,7) | 3941 | 2026-12-13 |
| A(52,10,7) | 490 | 2026-12-13 |
| A(20,4,7) | 4218 | 2026-12-13 |
| A(25,4,10) | 142413 | 2026-12-13 |
| A(25,4,11) | 198445 | 2026-12-13 |
| A(26,4,10) | 222837 | 2026-12-13 |
| A(26,4,11) | 320621 | 2026-12-13 |
| A(26,4,12) | 402239 | 2026-12-13 |
| A(26,4,13) | 431782 | 2026-12-13 |
| A(27,4,8) | 88608 | 2026-12-13 |
| A(27,4,10) | 334893 | 2026-12-13 |
| A(27,4,11) | 518289 | 2026-12-13 |
| A(27,4,12) | 686246 | 2026-12-13 |
| A(27,4,13) | 791563 | 2026-12-13 |
| A(28,4,9) | 263012 | 2026-12-13 |
| A(28,4,10) | 509016 | 2026-12-13 |
| A(28,4,11) | 819102 | 2026-12-13 |
| A(28,4,12) | 1167989 | 2026-12-13 |
| A(28,4,13) | 1420975 | 2026-12-13 |
| A(28,4,14) | 1535806 | 2026-12-13 |
| A(29,4,10) | 728389 | 2026-12-13 |
| A(29,4,12) | 1896917 | 2026-12-13 |
| A(30,4,9) | 514266 | 2026-12-13 |
| A(30,4,13) | 4326558 | 2026-12-13 |

## Method

Mathematics, strategy and large-scale combinatorial optimization: sweeps
over prescribed automorphism groups (orbit representatives plus a maximum
compatible set), iterated local search (insertion of free words, exchange
of one codeword for two, and random perturbations), and partition-based
constructions for distance 4.

Every code was checked with two independent programs before submission:
distinct words, correct weight, and minimum distance checked over all
pairs.

## Files

Word lists in hexadecimal, one word per line, bit i = coordinate i, named
`codes/A_<n>_<d>_<w>_ge_<bound>.hex`. The distance-4 codes are archived on
Zenodo (below) with reconstruction and verification scripts.

## Related publication

The 22 improved lower bounds for A(n,4,w) published on 13 December 2026
are archived on Zenodo:

- [Improved lower bounds for A(n,4,w): 22 constant weight codes](https://zenodo.org/records/25155105)
- DOI: [10.5281/zenodo.25155105](https://doi.org/10.5281/zenodo.25155105)

## Credit

Rafael Portugal Porto, with AI assistants — a human directing the search,
machines doing the searching, and independent verification before anything
was claimed.
