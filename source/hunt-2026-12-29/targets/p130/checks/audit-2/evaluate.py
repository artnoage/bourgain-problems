"""Evaluation of the checked chain runs.  Usage: python3 evaluate.py out_h1.txt [out_h05.txt]"""
import re
import statistics as st
import sys
from collections import defaultdict

num = r"[-+0-9.eEinfa]+"


def read(name):
    rows = {}
    for line in open(name):
        d = dict(re.findall(r"([A-Za-z0-9_|\-]+)\s*=\s*(" + num + r")", line))
        key = (float(d["M"]), float(d["eps"]), int(float(d["seed"])))
        rows[key] = (d, "NONFINITE" in line, line.strip())
    return rows


tables = [read(n) for n in sys.argv[1:]]
for name, rows in zip(sys.argv[1:], tables):
    print("==", name, "runs", len(rows), "nonfinite", sum(r[1] for r in rows.values()))
    groups = defaultdict(list)
    for (M, eps, seed), r in rows.items():
        groups[(M, eps)].append((seed, r))
    for g in sorted(groups, key=lambda t: (t[0], -t[1])):
        fin = [r for s, r in groups[g] if not r[1]]
        bad = [s for s, r in groups[g] if r[1]]
        dev = [float(r[0]["sup_dev"]) for r in fin]
        far = [float(r[0]["far"]) for r in fin]
        err = [float(r[0]["max|H-H0|"]) for r in fin if "max|H-H0|" in r[0]]
        print(f"M={g[0]} eps={g[1]} runs={len(groups[g])} nonfinite={bad} "
              f"median dev={st.median(dev):.4g} median far={st.median(far):.4g} "
              f"max dev={max(dev):.4g} max far={max(far):.4g} "
              f"max energy error={max(err) if err else None}")
if len(tables) == 2:
    both = [k for k in tables[0] if k in tables[1] and not tables[0][k][1] and not tables[1][k][1]]
    diff = sorted(((abs(float(tables[0][k][0]["sup_dev"]) - float(tables[1][k][0]["sup_dev"]))
                    / float(tables[1][k][0]["sup_dev"])), k) for k in both)
    print("compared", len(both), "largest relative differences of sup_dev:", diff[-5:])
