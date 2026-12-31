"""Collect the relative differences of e2e_full.py / e2e_full_small.py (xx: 4 points, xf: 5 points, ff: 6 points) in a table."""
import glob, re

ORDER = ["SS+", "SS-", "EE+", "EE-", "B>", "B<", "C+", "C-"]
D = {}
for f in ["e2e_full.txt"] + sorted(glob.glob("e2e_small_*.txt")) + sorted(glob.glob("e2e_all_*.txt")) + sorted(glob.glob("e2e_neg_*.txt")):
    try:
        L = open(f).read().split("\n")
    except FileNotFoundError:
        continue
    nm = side = None
    for l in L:
        m = re.match(r"=+ (\S+)", l)
        if m:
            nm = m.group(1)
        m = re.match(r"\s+side t([<>])0, t0=(\S+)", l)
        if m:
            side = (m.group(1), float(m.group(2)))
        m = re.match(r"\s+(xx|xf|ff), (\d) points: .*rel\. (\S+)\)", l)
        if m and (m.group(1), m.group(2)) in (("xx", "4"), ("xf", "5"), ("ff", "6")):
            D[(nm, side[1], side[0], m.group(1))] = m.group(3)


def e(x):
    if x is None:
        return "–"
    a, b = x.split("e")
    return "%s·10^{%d}" % (a, int(b))


for t0 in sorted({k[1] for k in D}, reverse=True):
    print("t_0 = %g" % t0)
    for nm in ORDER:
        row = [nm]
        for sd in "><":
            v = [D.get((nm, t0, sd, b)) for b in ("xx", "xf", "ff")]
            if any(v):
                row.append(" / ".join(e(x) for x in v))
            else:
                row.append("–")
        if row[1:] != ["–", "–"]:
            print("| " + " | ".join(row) + " |")
