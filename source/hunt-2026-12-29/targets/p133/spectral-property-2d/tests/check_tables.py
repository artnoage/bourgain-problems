"""Not part of the proof.  Every enclosure "x ± y" quoted in SPECTRAL-PROPERTY-2D.md must occur as "[x +/- y]" in an output file; also the zeros,
the values of Table 2 and the numbers of Section 8 are compared.  The column [Ano] of the table in Section 9 is quoted from the literature and is
not compared.  Exit status 0 only if everything is found."""
import os
import re
import sys
here = os.path.dirname(os.path.abspath(__file__))
top = os.path.join(here, "..")


def read(*path):
    with open(os.path.join(*path), encoding="utf-8") as f:
        return f.read()


md = read(top, "SPECTRAL-PROPERTY-2D.md")
o1, o2, o3 = read(top, "out_sp2.txt"), read(top, "out_sp2_second.txt"), read(top, "out_unique.txt")
bad = 0


def section(a, b):
    i = md.index(a)
    return md[i:md.index(b, i)]


def compare(name, text, source):
    global bad
    tokens = re.findall(r"(-?\d+\.\d+(?:e-\d+)?) ± (\d(?:\.\d+)?e-\d+)", text)
    for x, y in tokens:
        if f"[{x} +/- {y}]" not in source:
            print("NOT FOUND:", name, x, "±", y)
            bad += 1
    print(f"{name}: {len(tokens)} enclosures compared")


def found(ok, text):
    global bad
    if not ok:
        print("NOT FOUND:", text)
        bad += 1


compare("Section 6", section("### 6.6", "## 7."), o1)
last, rows, quoted = section("## 9.", "## 10."), [], False
for line in last.splitlines():
    if line.startswith("|") and "[Ano]" in line:
        quoted = True                                              # the table with the column [Ano]
    elif not line.startswith("|"):
        quoted = False
    rows.append(line[:line.rstrip("|").rindex("|")] if quoted else line)
compare("Section 9", "\n".join(rows), o1+read(here, "out_crosscheck.txt")+read(here, "out_compare_deposits.txt"))
zeros = re.findall(r"\| \((\d+/\d+), (\d+/\d+)\) \|", section("### 6.6", "## 7."))
for a, b in zeros:
    found(f"r0 in ({a}, {b})" in o1, f"zero ({a}, {b})")
print(f"Section 6: {len(zeros)} zeros compared")
# Table 2: compare the digits
numbers = re.findall(r"\d\.\d{6,8}e[+-]\d+", o2)
table2 = section("### 7.5", "## 8.").replace("(= 400 · (-0.441293))", "")
found(all(abs(float(x)/400+0.441293) < 1e-6 for x in re.search(r"\(B'\) \(phi,f\) in \[(\S+), (\S+)\],", o2).groups()), "-0.441293")
values = re.findall(r"-?\d+\.\d{6,}(?:e-\d+)?", table2)
for x in values:
    v, digits = abs(float(x)), x.strip("-").split("e")[0].replace(".", "").lstrip("0")
    found(any(n.split("e")[0].replace(".", "").startswith(digits[:7]) and abs(float(n)-v) <= 1e-6*v for n in numbers), f"Table 2: {x}")
print(f"Table 2: {len(values)} values compared")
for x in ("7331/128", "7595/128"):
    found(x in o1 and x in md, x)
for x in ("459/8", "475/8"):
    found(x in o2 and x in md, x)
for x in ("8 intervals", "256 intervals", "63 intervals", "0.0197", "0.0161", "0.000246"):
    found(x in o3, x)
print("problems:", bad)
sys.exit(1 if bad else 0)
