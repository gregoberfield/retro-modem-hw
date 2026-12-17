#!/usr/bin/env python3
"""Expand designator ranges (e.g. C2-C12) in a JLCPCB BOM CSV. JLC rejects ranges."""
import csv, re, sys
p = sys.argv[1]
rows = list(csv.reader(open(p, newline="")))
hdr = rows[0]; di = hdr.index("Designator")
def expand(s):
    out = []
    for t in s.split(","):
        t = t.strip()
        m = re.fullmatch(r"([A-Z]+)(\d+)-(?:[A-Z]+)?(\d+)", t)
        out += [f"{m[1]}{n}" for n in range(int(m[2]), int(m[3]) + 1)] if m else [t]
    return out
for r in rows[1:]:
    d = expand(r[di]); r[di] = ",".join(d)
    if "Qty" in hdr: assert int(r[hdr.index("Qty")]) == len(d), r
with open(p, "w", newline="") as f:
    csv.writer(f, quoting=csv.QUOTE_ALL).writerows(rows)
