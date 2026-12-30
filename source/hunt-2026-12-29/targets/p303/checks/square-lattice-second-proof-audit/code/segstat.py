"""Statistics of the outputs of seg2/seg2b/seg3 (segments and corners) and of geo (geodesics)."""
import glob, re, os
from collections import Counter, defaultdict

RUN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "run")
pat = re.compile(r"target (\S+) x (\S+)\s*: (\S+(?: \S+)?) at s=([\d.]+) gap (\S+) h (\S+) h/gap\^\(1/6\) (\S+) pair (\S+) res (\S+)")


def read(files):
    rows = []
    for f in sorted(files):
        r = None
        for line in open(f):
            m = re.match(r"coin \d+ r (\d+) ", line)
            if m:
                r = int(m.group(1))
            m = pat.search(line)
            if m:
                rows.append(dict(file=os.path.basename(f), r=r, t1=m[1], t2=m[2], kind=m[3], s=float(m[4]), gap=float(m[5]), h=float(m[6]), ratio=float(m[7]), pair=m[8], res=float(m[9])))
    return rows


def wall_type(name):
    if name[0] in "bh":
        return "ss" if name in ("b1", "h1x") else name
    return name


for title, pattern in (("segments, mode r", "seg2_r_*.txt"), ("corners, mode c", "seg2_c_*.txt")):
    rows = read(glob.glob(os.path.join(RUN, pattern)))
    print("==", title, "files", len(glob.glob(os.path.join(RUN, pattern))), "targets", len(rows))
    tab = defaultdict(Counter)
    for x in rows:
        tab[x["r"]][x["kind"]] += 1
    for r in sorted(tab):
        print("  r", r, dict(tab[r]))
    print("  all", dict(Counter(x["kind"] for x in rows)))
    fold = [x for x in rows if x["kind"].startswith("fold")]
    if fold:
        print("  folds: ratio %.2f..%.2f, gap max %.1e, res max %.1e, s %.3f..%.6f" % (min(x["ratio"] for x in fold), max(x["ratio"] for x in fold), max(x["gap"] for x in fold), max(x["res"] for x in fold), min(x["s"] for x in fold), max(x["s"] for x in fold)))
        for k in ("fold(pair)", "fold(se)"):
            q = [x["ratio"] for x in fold if x["kind"] == k]
            if q:
                print("   ", k, len(q), "ratio %.2f..%.2f" % (min(q), max(q)))
    end = [x for x in rows if x["kind"] == "end"]
    if end:
        c = defaultdict(Counter)
        for x in end:
            t = (x["t1"] if x["t1"] != "-" else x["t2"])
            c[t[0] + ("-" if x["t1"] != "-" else "+")][x["pair"]] += 1
        print("  ends: closest pair by wall and side:", {k: dict(v) for k, v in sorted(c.items())})
        print("  ends: closest pair", dict(Counter(x["pair"] for x in end)), "gap max %.1e" % max(x["gap"] for x in end), "res max %.1e" % max(x["res"] for x in end))
    other = [x for x in rows if x["kind"] not in ("end",) and not x["kind"].startswith("fold")]
    for x in other:
        print("  OTHER", x)

print("== geodesics")
tot = Counter(); byr = defaultdict(lambda: [0, 0]); first = Counter(); allk = Counter(); shots = Counter()
for f in sorted(glob.glob(os.path.join(RUN, "geo_*.txt"))):
    txt = open(f).read()
    m = re.search(r"SUM.*", txt)
    print(" ", os.path.basename(f), "NOTE lines", txt.count("NOTE "), "NOFOLD", re.findall(r"NOFOLD.*", txt), "|", m.group(0)[:700] if m else "not finished")
    if m and "haar" in f:
        s = m.group(0)
        parts = s.split("|")
        g = re.search(r"coins (\d+) bad (\d+) nofold (\d+)", parts[0])
        tot["coins"] += int(g[1]); tot["bad"] += int(g[2]); tot["nofold"] += int(g[3])
        for a, b, c in re.findall(r"(\d+):(\d+)/(\d+)", parts[1]):
            byr[int(a)][0] += int(b); byr[int(a)][1] += int(c)
        for a, b in re.findall(r"(\S+)=(\d+)", parts[2]):
            first[a] += int(b)
        for a, b in re.findall(r"(\S+)=(\d+)", parts[3]):
            allk[a] += int(b)
        for a, b in re.findall(r"(\d+):(\d+)", parts[4].replace("shots<=:", "")):
            shots[int(a)] += int(b)
print("  Haar total", dict(tot)); print("  by r", {k: tuple(v) for k, v in sorted(byr.items())}); print("  first shot", dict(first)); print("  all", dict(allk)); print("  shots", dict(sorted(shots.items())))
