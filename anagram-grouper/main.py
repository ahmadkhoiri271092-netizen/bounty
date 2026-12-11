#!/usr/bin/env python3
"""Fastest anagram grouper — make.fun bounty u-kin-fastest-anagram-grouper-a14b50a5.

Reads the words from /input/<id>.in, groups words whose casefolded forms
hold exactly the same characters with the same counts, and writes one line
per group to /output/<id>.out.

Groups are in order of their first word's first appearance; words inside a
group stay in input order, repeats kept, written exactly as in the input.
An input with no word gets an empty answer.
"""

import os
from collections import defaultdict

def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        words = f.read().decode().split()
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w.casefold()))].append(w)
    if groups:
        out = ("\n".join(" ".join(g) for g in groups.values()) + "\n").encode()
    else:
        out = b""
    out_name = os.path.splitext(name)[0] + ".out"
    with open(os.path.join("/output", out_name), "wb") as f:
        f.write(out)

main()
