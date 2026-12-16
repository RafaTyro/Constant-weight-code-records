#!/usr/bin/env python3
"""Verify constant weight code files in this repository.

Each code file is named codes/A_<n>_<d>_<w>_ge_<bound>.hex and contains
one hexadecimal word per line (bit i = coordinate i). For every file this
script checks, directly from the words themselves:

  * the number of words is at least <bound>;
  * every word has weight exactly <w> and fits in <n> bits;
  * all words are distinct;
  * the minimum Hamming distance between any two words is at least <d>.

Usage:
    python3 verify.py                 # verify every file in codes/
    python3 verify.py codes/A_30_14_14_ge_62.hex [more files...]

Exit status is 0 only if every checked file passes.
"""

import re
import sys
from itertools import combinations
from pathlib import Path

NAME_RE = re.compile(r"A_(\d+)_(\d+)_(\d+)_ge_(\d+)\.hex$")


def verify(path: Path) -> bool:
    match = NAME_RE.search(path.name)
    if not match:
        print(f"SKIP {path}: filename does not match A_<n>_<d>_<w>_ge_<bound>.hex")
        return False
    n, d, w, bound = (int(group) for group in match.groups())

    words = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if line:
            words.append(int(line, 16))

    problems = []
    if len(words) < bound:
        problems.append(f"only {len(words)} words, bound is {bound}")
    if len(set(words)) != len(words):
        problems.append("duplicate words present")
    limit = 1 << n
    for word in words:
        if word >= limit:
            problems.append(f"word {word:x} does not fit in {n} bits")
            break
        if bin(word).count("1") != w:
            problems.append(f"word {word:x} has weight {bin(word).count('1')}, expected {w}")
            break

    min_distance = None
    if not problems:
        min_distance = min(
            bin(a ^ b).count("1") for a, b in combinations(words, 2)
        ) if len(words) > 1 else None
        if min_distance is not None and min_distance < d:
            problems.append(f"minimum distance is {min_distance}, expected at least {d}")

    label = f"A({n},{d},{w}) >= {bound}"
    if problems:
        print(f"FAIL {path.name} [{label}]: " + "; ".join(problems))
        return False
    print(f"OK   {path.name} [{label}]: {len(words)} words, "
          f"weight {w}, minimum distance {min_distance}")
    return True


def main(argv):
    if len(argv) > 1:
        files = [Path(arg) for arg in argv[1:]]
    else:
        files = sorted(Path(__file__).parent.glob("codes/*.hex"))
    if not files:
        print("No code files found.")
        return 1
    results = [verify(path) for path in files]
    print(f"\n{sum(results)}/{len(results)} files verified.")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
