"""The exact test must fail if a sign is changed: replace S = S* - z' by S* + z', or y-z by y+z, or drop the evenness of K."""
import re, subprocess, sys
src = open("exact_identities.py").read()
muts = {
 "S*+z' instead of S*-z'": ("S = {x-zp for x in Sst}", "S = {x+zp for x in Sst}"),
 "argument y+z in (2.4)": ("r = r + Qu.get(y-z, G())", "r = r + Qu.get(y+z, G())"),
 "K not even": ("for j, w in enumerate(a): k[j-i] += x*w", "for j, w in enumerate(a): k[j] += x*w"),
 "h without reflection": ("(u.get(-x, G())-u.get(sh-x, G())).conj()", "(u.get(x, G())-u.get(sh+x, G())).conj()"),
}
for name, (a, b) in muts.items():
    assert a in src
    s = src.replace(a, b)
    if name == "K not even": s = s.replace("assert all(k[t] == k[-t] for t in list(k))", "pass")
    r = subprocess.run([sys.executable, "-c", s, "60", "5"], capture_output=True, text=True)
    print("%-28s ->" % name, "FAILS as it should" if r.returncode else "still passes", "|", (r.stderr.strip().splitlines() or [""])[-1])
