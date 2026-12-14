# Constant weight code records — Rafael Portugal Porto

Between 8 and 12 December 2026, working with AI assistants and a home
computer (Ryzen 9 9950X3D + RX 7900 XTX), I found binary constant weight
codes improving entries in Prof. Andries Brouwer's table of bounds for
constant weight codes:

https://aeb.win.tue.nl/codes/Andw.html

Prof. Brouwer accepted and published twenty of them in that period, under
the label **Por**. Nineteen carry the label in the table; the twentieth,
A(53,10,7) ≥ 456, follows from A(52,10,7) ≥ 456 by adding a zero
coordinate. This repository contains the nineteen labelled codes, exactly
as published — nothing that is still awaiting publication is included.

| Code | Lower bound | Published |
|---|---|---|
| A(30,14,14) | 62 | 2026-12-08 |
| A(31,14,15) | 80 | 2026-12-08 |
| A(38,8,6) | 308 | 2026-12-11 |
| A(52,8,6) | 832 | 2026-12-11 |
| A(38,8,7) | 992 | 2026-12-11 |
| A(39,8,7) | 1160 | 2026-12-11 |
| A(52,8,7) | 3878 | 2026-12-11 |
| A(31,10,11) | 713 | 2026-12-11 |
| A(32,10,9) | 320 | 2026-12-11 |
| A(37,10,8) | 262 | 2026-12-11 |
| A(38,10,8) | 292 | 2026-12-11 |
| A(39,10,8) | 325 | 2026-12-11 |
| A(43,10,8) | 489 | 2026-12-11 |
| A(32,14,12) | 60 | 2026-12-11 |
| A(52,10,7) | 456 | 2026-12-12 |
| A(44,6,5) | 1176 | 2026-12-12 |
| A(57,6,5) | 2702 | 2026-12-12 |
| A(60,6,5) | 3108 | 2026-12-12 |
| A(38,6,5) | 721 | 2026-12-12 |

## Method

Two classical, generic programs: a sweep over prescribed automorphism
groups (orbit representatives plus a maximum compatible set), run over
hundreds of groups and many table entries, and local search without
symmetry. The difference was breadth — many groups, many entries, a strong
machine — not a new method. Several of the larger codes come from small
structures: AGL(1,7), AGL(1,8) and relatives, and layer constructions over
6–8 points.

Every code was checked with two independent programs before submission,
and the lists in `codes/` were verified again independently before being
placed here: distinct words, correct weight, and minimum distance checked
over all pairs.

## Files

Word lists in hexadecimal, one word per line, bit i = coordinate i, named
`codes/A_<n>_<d>_<w>_ge_<bound>.hex`.

## Credit

Rafael Portugal Porto, with AI assistants (Claude on the local machine,
Claude Duet, and Atlas) — a human directing the search, machines doing
the searching, and independent verification before anything was claimed.

## Related publication

The 22 improved lower bounds for A(n,4,w) published on 13 December 2026
are archived on Zenodo:

- [Improved lower bounds for A(n,4,w): 22 constant weight codes](https://zenodo.org/records/25155105)
- DOI: [10.5281/zenodo.25155105](https://doi.org/10.5281/zenodo.25155105)
