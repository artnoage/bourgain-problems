"""statistics of all outputs of geohp.py (SUM lines) and of nearfold.py"""
import glob, re, ast, collections
def read(pat):
    tot = collections.Counter(); byr = collections.defaultdict(lambda: [0, 0]); sh = collections.Counter(); ev = collections.Counter(); fi = collections.Counter(); dev = 0; nf = []
    for f in sorted(glob.glob(pat)):
        for l in open(f):
            if l.startswith("NOFOLD"): nf.append((f.split("/")[-1], l.split()[2], l.split()[4]))
            if not l.startswith("SUM"): continue
            m = re.search(r"coins (\d+) bad (\d+) nofold (\d+) \| by r (\{.*?\}) \| first (\{.*?\}) \| all (\{.*?\}) \| shots<= (\{.*?\}) \| max \|ratio-1\| at folds (\S+)", l)
            tot["coins"] += int(m[1]); tot["bad"] += int(m[2]); tot["nofold"] += int(m[3])
            for k, v in ast.literal_eval(m[4]).items(): byr[k][0] += v[0]; byr[k][1] += v[1]
            fi.update(ast.literal_eval(m[5])); ev.update(ast.literal_eval(m[6])); sh.update(ast.literal_eval(m[7])); dev = max(dev, float(m[8]))
    print(pat, dict(tot), "| by r (fold, coins)", {k: tuple(v) for k, v in sorted(byr.items())}, "| first", dict(fi), "| all", dict(ev), "| shots<=", dict(sorted(sh.items())), "| max |ratio-1|", dev, "| NOFOLD", nf)
read("run/geohp_haar_*.txt")
for s in range(1, 9):
    for e in ("0.2", "0.02"):
        read("run/geohp_sp%d_%s.txt" % (s, e))
read("run/geohpT_sp6_*.txt"); read("run/geohpT_haar_*.txt")
for e in ("0.2", "0.02"):
    L = [l for f in sorted(glob.glob("run/near_sp7_%s_coin*.txt" % e)) for l in open(f) if l.strip()]
    c = collections.Counter(re.search(r"geodesic: (\S+)", l)[1] if "geodesic:" in l else "failed" for l in L)
    coins = {f for f in glob.glob("run/near_sp7_%s_coin*.txt" % e) if any("geodesic: fold" in l for l in open(f))}
    print("segments to ideal points, special 7, eps", e, dict(c), "coins with at least one fold", len(coins), "of", len(glob.glob("run/near_sp7_%s_coin*.txt" % e)), "max |ratio-1|", max([abs(float(re.search(r"ratio-1 (\S+)", l)[1])) for l in L if "geodesic: fold" in l] or [0]))
